"""Build and run the validators over an interpretation file."""

from __future__ import annotations

import re
import subprocess
from collections import Counter
from pathlib import Path

from genesets_curation.metrics import effective_recovery_status

TARGET_CLASS = "GeneSetInterpretation"


def ontology_drift_errors(path: Path, oak_config: Path) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for ontology drift in one interpretation.

    The term-validator checks id+label but NOT obsolescence (the OAK sqlite
    builds keep labels for obsolete classes, so an obsolete id with its old
    label still passes), and it accepts synonyms, so a GO relabel passes
    silently. Every obsolete, merged or unknown id is an error, because GOA
    never annotates to it and the term could never be recovered. A relabelled
    live term is only a warning, so a routine GO rename does not break the
    build. Each message names the fix (`just curate-migrate`, or a curator
    `--map` decision).
    """
    from genesets_curation import ontology_drift as od

    prefixes = {tid.split(":", 1)[0] for tid, _ in od.asserted_terms(path)}
    drifts = od.scan([Path(path)], od.load_views(oak_config, prefixes))
    errors, warnings = [], []
    for d in drifts:
        if d.kind == "label_changed":
            warnings.append(f"{d.describe()} (fix: just curate-migrate)")
        elif d.auto_fixable:
            errors.append(f"{d.describe()} (fix: just curate-migrate)")
        else:
            hint = "curator decision: genesets-curate drift --map OLD=NEW"
            errors.append(f"{d.describe()} ({hint}){' reason: ' + d.reason if d.reason else ''}")
    return errors, warnings


GO_RELEASE_HOSTS = ("geneontology.org",)
GAF_SUFFIXES = (".gaf", ".gaf.gz", ".gpad", ".gpad.gz")


def is_go_annotation_release(reference: str | None) -> bool:
    """True when a reference points at a GO annotation file (a GAF or GPAD release).

    Whether a member carries a term is computed from the annotation release;
    `recovery_status` already records it, so it needs no evidence item.
    """
    if not reference:
        return False
    url = reference.removeprefix("url:").split("#")[0].split("?")[0].lower()
    return any(host in url for host in GO_RELEASE_HOSTS) and url.endswith(GAF_SUFFIXES)


def evidence_reference_errors(interp) -> list[str]:
    """Evidence must cite a source for a claim, not the GO annotation release.

    Annotation counts are computed from GOA and recorded by `recovery_status`
    and the curator note; a GAF cited as evidence restates them.
    """
    errors = []
    for assoc in interp.associations:
        for item in assoc.evidence or []:
            if is_go_annotation_release(item.reference):
                errors.append(
                    f"{assoc.term.id}: evidence cites a GO annotation release ({item.reference}); "
                    "annotation status is computed and needs no evidence item"
                )
    return errors


NOISE_CATEGORIES = {"nonspecific", "false_association"}


def noise_label_errors(interp) -> list[str]:
    """Consistency of the noise labels used for precision scoring.

    `artifact_cause` explains why a term is noise, so it is only meaningful on
    `nonspecific` / `false_association` terms. A set that declares
    `hit_adjudication` claims every pooled hit was labelled, so none of its
    associations may be left without a category.
    """
    errors = []
    for assoc in interp.associations:
        if assoc.artifact_cause and assoc.category not in NOISE_CATEGORIES:
            errors.append(
                f"{assoc.term.id}: artifact_cause set on category {assoc.category!r}; "
                "it is only for nonspecific / false_association"
            )
    if interp.hit_adjudication is not None:
        if not interp.hit_adjudication.pooled_variants:
            errors.append("hit_adjudication has no pooled_variants")
        for assoc in interp.associations:
            if not assoc.category:
                errors.append(
                    f"{assoc.term.id}: no category, but hit_adjudication says every hit was labelled"
                )
    return errors


SERIES_LINE = re.compile(r"^series:\s*(\S+)\s*$", re.MULTILINE)
# A gene-like token: upper case, containing a digit (NPC1, ATP6V1A). Words
# without digits (GOA, ER, IFN) are too often not genes to check.
SYMBOL = re.compile(r"(?<![\w-])[A-Z][A-Z0-9-]*[0-9][A-Z0-9-]*(?<!-)(?![\w-])")
# Statuses whose carriers are, by definition, in the set.
IN_SET_STATUSES = {"annotation_supported", "annotation_gap"}


def series_counts(directory: Path) -> Counter:
    """Count curated sets per `series` id among the YAMLs in a directory.

    Reads the `series:` line with a regex rather than loading each YAML
    through the model; each `curate validate` is its own process, so a
    cache would not carry over between files.
    """
    counts = Counter()
    for f in Path(directory).glob("*.yaml"):
        counts.update(SERIES_LINE.findall(f.read_text()))
    return counts


def offline_memberships(directory: Path) -> dict[str, set[str]]:
    """Memberships committed beside the YAMLs (`*_members.gmt`), by set name.

    Only literature and model-organism sets have their genes in the repo;
    MSigDB memberships are fetched from mygeneset.info and are absent here.
    Symbols are upper-cased so mouse and yeast symbols compare too.
    """
    members = {}
    for gmt in Path(directory).glob("*_members.gmt"):
        for line in gmt.read_text().splitlines():
            name, _source, *genes = line.split("\t")
            members[name] = {g.upper() for g in genes}
    return members


def cited_symbols_absent(note: str, members: set[str]) -> list[str]:
    """Gene-like tokens in a note that are not in the membership.

    >>> cited_symbols_absent("NPCA1 and ABCG8 carry it; see GO:0042632", {"NPC1", "ABCG8"})
    ['NPCA1']
    >>> cited_symbols_absent("HLA-DRB1 and HLA-DQA1-AS1 present", {"HLA-DRB1", "HLA-DQA1-AS1"})
    []
    """
    return sorted({t for t in SYMBOL.findall(note) if t.upper() not in members})


def curation_warnings(
    interp,
    series_count: Counter,
    memberships: dict[str, set[str]],
) -> list[str]:
    """Warn-only checks for the findings curation reviews keep raising.

    - every association `enrichment_recovered`: the gold restates the tool's
      output, and the set's named biology is likely missing;
    - a `series` with only one curated member: a series links two or more poles;
    - gene symbols in a carrier note (`annotation_supported`/`annotation_gap`)
      that are not in the membership, when the membership is in the repo.
    """
    warnings = []
    seeds = {a.seed_source for a in interp.associations}
    if seeds == {"enrichment_recovered"}:
        warnings.append(
            "every association is enrichment_recovered: add the set's named biology "
            "as curator_added with an honest recovery_status"
        )
    if interp.series and series_count[interp.series] < 2:
        warnings.append(
            f"series {interp.series} has only this set: a series links two or more "
            "curated poles; add the partner or drop series/series_role"
        )
    members = memberships.get(interp.gene_set_name)
    if members:
        for assoc in interp.associations:
            if effective_recovery_status(assoc) not in IN_SET_STATUSES:
                continue
            absent = cited_symbols_absent(assoc.curator_note or "", members)
            if absent:
                warnings.append(
                    f"{assoc.term.id}: note cites {', '.join(absent)}, not in the "
                    f"membership; check the spelling, or say they are absent"
                )
    return warnings


def build_commands(
    path: Path,
    *,
    schema: Path,
    oak_config: Path,
    cache_dir: Path,
    skip_references: bool,
    ref_config: Path | None = None,
    offline: bool = False,
) -> list[list[str]]:
    """The external validator commands for one file.

    ``offline`` keeps only the structural (schema) check: the term and
    reference validators fetch ontologies and papers.
    """
    structural = [
        "linkml-validate",
        "--schema", str(schema),
        "--target-class", TARGET_CLASS,
        str(path),
    ]
    if offline:
        return [structural]
    commands = [
        structural,
        [
            "linkml-term-validator",
            "validate-data", str(path),
            "-s", str(schema),
            "-t", TARGET_CLASS,
            "--labels",
            "-c", str(oak_config),
        ],
    ]
    if not skip_references:
        reference_command = [
            "linkml-reference-validator",
            "validate", "data", str(path),
            "--schema", str(schema),
            "--target-class", TARGET_CLASS,
            "--cache-dir", str(cache_dir),
        ]
        if ref_config is not None:
            reference_command += ["--config", str(ref_config)]
        commands.append(reference_command)
    return commands


def validate_file(
    path: Path,
    *,
    schema: Path,
    oak_config: Path,
    cache_dir: Path,
    skip_references: bool = False,
    ref_config: Path | None = None,
    offline: bool = False,
) -> int:
    """Run each validator; return 0 if all succeed, else the first non-zero code.

    ``offline`` runs only the gates that need no download: the schema, the
    ranking, the noise labels and the warnings. It skips term id+label,
    reference snippets and ontology drift, which fetch ontologies and papers.
    """
    for command in build_commands(
        path,
        schema=schema,
        oak_config=oak_config,
        cache_dir=cache_dir,
        skip_references=skip_references,
        ref_config=ref_config,
        offline=offline,
    ):
        print(f"$ {' '.join(command)}")
        completed = subprocess.run(command)
        if completed.returncode != 0:
            return completed.returncode

    if offline:
        print("$ offline: skipped term id+label, reference snippets and ontology drift")
    else:
        print("$ ontology drift check (obsolete / merged / relabelled terms)")
        drift_errors, drift_warnings = ontology_drift_errors(path, oak_config)
        for warning in drift_warnings:
            print(f"  WARNING: {warning}")
        if drift_errors:
            for error in drift_errors:
                print(f"  ERROR: {error}")
            return 1

    print("$ ranking check (file, checksum, leading edges, directions)")
    from genesets_curation import model
    from genesets_curation.ranking import ranking_errors

    interp = model.load_interpretation(path)
    errors = ranking_errors(interp, Path(path).parent)
    print("$ noise-label check (artifact_cause, hit_adjudication)")
    errors += noise_label_errors(interp)
    print("$ evidence reference check (no GO annotation releases)")
    errors += evidence_reference_errors(interp)
    print("$ curation warnings (enrichment-only seeds, lone series, note symbols)")
    directory = Path(path).parent
    for warning in curation_warnings(interp, series_counts(directory), offline_memberships(directory)):
        print(f"  WARNING: {warning}")
    for error in errors:
        print(f"  ERROR: {error}")
    return 1 if errors else 0
