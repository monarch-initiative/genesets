"""Build and run the validators over an interpretation file."""

from __future__ import annotations

import re
import subprocess
from collections import Counter
from collections.abc import Iterable
from pathlib import Path

from genesets_curation.metrics import effective_recovery_status

TARGET_CLASS = "GeneSetInterpretation"


def term_problems(
    paths: Iterable[Path], oak_config: Path, *, offline: bool = False
) -> dict[Path, tuple[list[str], list[str]]]:
    """(errors, warnings) from checking every ontology term in each file, by path.

    A term passes when its id is live and its label is the ontology's current
    one. The only warning is a plain rename, where the ontology keeps the
    asserted label as an exact synonym, so a routine GO release does not break
    the build. Everything else is an error, a label that does not belong to the
    id above all: it means the wrong term, or a rename that changed the meaning.

    ``offline`` checks what is committed: the species, and that every prefix
    has an ontology configured.
    """
    from genesets_curation import ontology_drift as od

    paths = [Path(p) for p in paths]
    prefixes = {tid.split(":", 1)[0] for path in paths for tid, _ in od.asserted_terms(path)}
    views = od.load_views(oak_config, prefixes, offline=offline)
    configured = od.configured_prefixes(oak_config)
    problems: dict[Path, tuple[list[str], list[str]]] = {path: ([], []) for path in paths}
    for drift in od.scan(paths, views):
        if offline and drift.kind == "unverifiable" and drift.term_id.split(":", 1)[0] in configured:
            continue
        errors, warnings = problems[Path(drift.file)]
        reason = f" [{drift.reason}]" if drift.reason else ""
        if drift.kind == "label_changed":
            warnings.append(f"{drift.describe()} (fix: just curate-migrate)")
        elif drift.auto_fixable:
            errors.append(f"{drift.describe()} (fix: just curate-migrate){reason}")
        else:
            errors.append(f"{drift.describe()}{reason} (fix: {od.MANUAL_FIX[drift.kind]})")
    return problems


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


def published_analysis_errors(interp) -> list[str]:
    """Consistency of the `flaws` on published analyses, compared by `type`.

    `none_identified` records that the analysis was checked and nothing was
    found, so it stands alone. A background can't be judged inappropriate when
    the paper doesn't report it. A missing multiple-testing correction is not a
    flaw: `correction_status` alone records it.

    >>> from genesets_curation import model
    >>> flaws = [model.AnalysisFlaw("inappropriate_background"),
    ...          model.AnalysisFlaw("background_not_reported")]
    >>> analysis = model.PublishedAnalysis("PMID:1", "original", flaws=flaws)
    >>> published_analysis_errors(
    ...     model.GeneSetInterpretation("LIT:X", "X", published_analyses=[analysis]))
    ["published_analyses[1] PMID:1: inappropriate_background can't be combined with background_not_reported"]
    """
    errors = []
    for number, analysis in enumerate(interp.published_analyses, start=1):
        where = f"published_analyses[{number}] {analysis.reference}"
        types = Counter(flaw.type for flaw in analysis.flaws)
        if "none_identified" in types and len(types) > 1:
            errors.append(f"{where}: none_identified can't be combined with other flaws")
        if {"inappropriate_background", "background_not_reported"} <= types.keys():
            errors.append(f"{where}: inappropriate_background can't be combined with background_not_reported")
        repeated = sorted(flaw for flaw, n in types.items() if n > 1)
        if repeated:
            errors.append(f"{where}: repeated flaws: {', '.join(repeated)}")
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


def membership_errors(interp, members: set[str] | None) -> list[str]:
    """A set whose genes aren't in the repo has nothing to be curated from.

    MSigDB's releases hold the membership of an `MSIGDB:` set, and a ranked
    signature has its ranking. Every other set needs a row, with genes, in a
    `*_members.gmt` file beside its YAML.
    """
    if interp.gene_set_id.startswith("MSIGDB:") or interp.ranking is not None or members:
        return []
    return [
        f"{interp.gene_set_name} has no gene list: add its row to a *_members.gmt file in this directory, taken "
        "from the table or dataset the description names. A set without a source goes in curation/unverified/"
    ]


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
    cache_dir: Path,
    skip_references: bool,
    ref_config: Path | None = None,
    offline: bool = False,
    target_class: str = TARGET_CLASS,
) -> list[list[str]]:
    """The external validator commands for one file.

    ``offline`` keeps only the structural (schema) check: the reference
    validator may fetch papers. Ontology terms are checked by `term_problems`,
    not by linkml-term-validator, which compares labels only on slots that
    declare `bindings`; these schemas declare none, so it passed any label.
    """
    structural = [
        "linkml-validate",
        "--schema", str(schema),
        "--target-class", target_class,
        str(path),
    ]
    if offline:
        return [structural]
    commands = [structural]
    if not skip_references:
        reference_command = [
            "linkml-reference-validator",
            "validate", "data", str(path),
            "--schema", str(schema),
            "--target-class", target_class,
            "--cache-dir", str(cache_dir),
        ]
        if ref_config is not None:
            reference_command += ["--config", str(ref_config)]
        commands.append(reference_command)
    return commands


def run(command: list[str]) -> int:
    """Echo and run one validator; return its exit code."""
    print(f"$ {' '.join(command)}", flush=True)
    return subprocess.run(command).returncode


def validate_file(
    path: Path,
    *,
    schema: Path,
    oak_config: Path,
    cache_dir: Path,
    skip_references: bool = False,
    ref_config: Path | None = None,
    offline: bool = False,
    msigdb_index: Path = Path("curation/conf/msigdb_set_names.tsv.gz"),
    studies_dir: Path = Path("curation/studies"),
) -> int:
    """Run each validator; return 0 if all succeed, else the first non-zero code.

    ``offline`` runs only the gates that need no download: the schema, the
    species, the MSigDB set id, the membership, the ranking, the published
    analyses, the study records, the noise labels and the warnings.
    It skips the other ontology terms, the citations and the reference
    snippets, which need ontologies, PubMed and papers.
    """
    for command in build_commands(
        path,
        schema=schema,
        cache_dir=cache_dir,
        skip_references=skip_references,
        ref_config=ref_config,
        offline=offline,
    ):
        if code := run(command):
            return code

    if offline:
        print("$ offline: skipped reference snippets, citations, and every ontology term but the species")
    print("$ ontology term check (every id live, every label the ontology's own)")
    term_errors, term_warnings = term_problems([path], oak_config, offline=offline)[Path(path)]
    for warning in term_warnings:
        print(f"  WARNING: {warning}")
    for error in term_errors:
        print(f"  ERROR: {error}")
    if term_errors:
        return 1

    if not offline:
        from genesets_curation.citations import check_files

        print("$ citation check (each PMID is the paper its title names)")
        citation_errors, citation_warnings = check_files([path])[Path(path)]
        for warning in citation_warnings:
            print(f"  WARNING: {warning}")
        for error in citation_errors:
            print(f"  ERROR: {error}")
        if citation_errors:
            return 1

    from genesets_curation import model
    from genesets_curation.msigdb_index import read_index, set_id_problems
    from genesets_curation.ranking import ranking_errors
    from genesets_curation.studies import study_record_errors

    interp = model.load_interpretation(path)
    print("$ set id check (an MSIGDB: id names a set in an MSigDB release)")
    errors, id_warnings = set_id_problems(interp.gene_set_id, interp.msigdb_release, read_index(msigdb_index))
    for warning in id_warnings:
        print(f"  WARNING: {warning}")
    directory = Path(path).parent
    memberships = offline_memberships(directory)
    print("$ membership check (a set outside MSigDB has its genes in a *_members.gmt file)")
    errors += membership_errors(interp, memberships.get(interp.gene_set_name))
    print("$ ranking check (file, checksum, leading edges, directions)")
    errors += ranking_errors(interp, Path(path).parent)
    print("$ published-analysis check (flaws)")
    errors += published_analysis_errors(interp)
    print("$ study-record check (each record exists and names this set)")
    errors += study_record_errors(interp.gene_set_id, interp.study_records, studies_dir)
    print("$ noise-label check (artifact_cause, hit_adjudication)")
    errors += noise_label_errors(interp)
    print("$ curation warnings (enrichment-only seeds, lone series, note symbols)")
    for warning in curation_warnings(interp, series_counts(directory), memberships):
        print(f"  WARNING: {warning}")
    for error in errors:
        print(f"  ERROR: {error}")
    return 1 if errors else 0
