"""Checks on study records (curation/studies/) that the LinkML schema can't express.

The schema fixes the shape and the allowed values. These rules keep a record
usable as data: local ids resolve, each checklist item is answered once, and a
problem always says why it is one and what it does to the conclusion.
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Collection, Iterator
from pathlib import Path

import yaml

from genesets_curation import citations, msigdb_index, validate

TARGET_CLASS = "Study"
SET_ID_LINE = re.compile(r"^gene_set_id:\s*(\S+)", re.MULTILINE)
LEVELS = ("experiments", "gene_lists", "enrichment_analyses", "claims")


def file_stem(identifier: str) -> str:
    """File name, without suffix, for a CURIE.

    >>> file_stem("PMID:15516835"), file_stem("DOI:10.1007/s10456-004-1677-0")
    ('PMID_15516835', 'DOI_10.1007_s10456-004-1677-0')
    """
    return identifier.replace(":", "_").replace("/", "_")


def parts(study: dict) -> Iterator[tuple[str, dict]]:
    """Every (level, part) of a study: its experiments, lists, analyses and claims."""
    for level in LEVELS:
        for part in study.get(level) or []:
            yield level, part


def assessment_errors(assessments: list[dict]) -> list[str]:
    """Problems with one part's checklist answers.

    >>> assessment_errors([{"item": "background", "finding": "problem"}])
    ['background: a problem needs an effect', 'background: a problem needs a note or a quote']
    >>> assessment_errors([{"item": "background", "finding": "not_reported", "effect": "weakens"}])
    ['background: effect is only for a problem']
    >>> assessment_errors([{"item": "background", "finding": "ok"}] * 2)
    ['background: answered 2 times']
    """
    errors = [
        f"{item}: answered {n} times" for item, n in Counter(a["item"] for a in assessments).items() if n > 1
    ]
    for a in assessments:
        if a["finding"] == "problem":
            if not a.get("effect"):
                errors.append(f"{a['item']}: a problem needs an effect")
            if not (a.get("note") or a.get("quotes")):
                errors.append(f"{a['item']}: a problem needs a note or a quote")
        elif a.get("effect"):
            errors.append(f"{a['item']}: effect is only for a problem")
    return errors


def study_errors(study: dict, path: Path, known_sets: Collection[str]) -> list[str]:
    """Every cross-reference and consistency error in one study record.

    ``known_sets`` holds the gene set ids a list may name: every MSigDB set, and
    the sets curated here.
    """
    errors = []
    if Path(path).stem != file_stem(study["study_id"]):
        errors.append(f"file should be named {file_stem(study['study_id'])}.yaml")

    ids = {level: [part["id"] for part in study.get(level) or []] for level in LEVELS}
    everything = [i for level in LEVELS for i in ids[level]]
    errors += [f"id {i} is used {n} times" for i, n in Counter(everything).items() if n > 1]
    groups = {
        experiment["id"]: [group["id"] for group in experiment["groups"]]
        for experiment in study.get("experiments") or []
    }

    def unresolved(owner: str, slot: str, names: list[str], allowed: Collection[str]) -> list[str]:
        return [f"{owner}: {slot} {name} is not defined in this record" for name in names if name not in allowed]

    for level, part in parts(study):
        owner = part["id"]
        errors += [f"{owner}: {e}" for e in assessment_errors(part.get("assessments") or [])]
        script = (part.get("recheck") or {}).get("script")
        if script and not Path(script).exists():
            errors.append(f"{owner}: recheck script {script} does not exist")
        if level == "experiments":
            for group in part["groups"]:
                if (group.get("n_replicates") or 0) > group.get("n_samples", float("inf")):
                    errors.append(f"{owner}: group {group['id']} has more replicates than samples")
        elif level == "gene_lists":
            errors += unresolved(owner, "experiment", [part["experiment"]], groups)
            if part["experiment"] in groups:
                for slot in ("test_groups", "reference_groups"):
                    errors += unresolved(owner, slot, part.get(slot) or [], groups[part["experiment"]])
            errors += [
                f"{owner}: {gene_set} is neither an MSigDB set nor curated here"
                for gene_set in part.get("gene_sets") or []
                if gene_set not in known_sets
            ]
        elif level == "enrichment_analyses":
            errors += unresolved(owner, "gene_lists", part["gene_lists"], ids["gene_lists"])
        else:
            upstream = ids["experiments"] + ids["gene_lists"] + ids["enrichment_analyses"]
            errors += unresolved(owner, "rests_on", part["rests_on"], upstream)
    return errors


def curated_sets(curation_dir: Path) -> dict[str, Path]:
    """The file of every gene set curated here, by gene set id."""
    return {
        gene_set: path
        for path in sorted(Path(curation_dir).glob("**/genesets/*.yaml"))
        for gene_set in SET_ID_LINE.findall(path.read_text())
    }


def known_gene_sets(curation_dir: Path, curated: Collection[str]) -> set[str]:
    """Ids a gene list may name: every indexed MSigDB set, and every set curated here."""
    index = msigdb_index.read_index(Path(curation_dir) / "conf" / "msigdb_set_names.tsv.gz")
    return {msigdb_index.PREFIX + name for name in index} | set(curated)


def listed_sets(study: dict) -> set[str]:
    """Every gene set a record says was made from the paper."""
    return {gene_set for part in study.get("gene_lists") or [] for gene_set in part.get("gene_sets") or []}


def backlink_errors(study: dict, curated: dict[str, Path]) -> list[str]:
    """Curated sets the record names that don't name it in their `study_records`."""
    return [
        f"{gene_set}: add {study['study_id']} to study_records in {curated[gene_set]}"
        for gene_set in sorted(listed_sets(study) & curated.keys())
        if study["study_id"] not in (yaml.safe_load(curated[gene_set].read_text()).get("study_records") or [])
    ]


def study_record_errors(gene_set_id: str, study_records: list[str], studies_dir: Path) -> list[str]:
    """`study_records` entries of a gene set that have no record, or whose record doesn't name the set."""
    errors = []
    for study_id in study_records:
        path = Path(studies_dir) / f"{file_stem(study_id)}.yaml"
        if not path.exists():
            errors.append(f"study_records: {study_id} has no record at {path}")
        elif gene_set_id not in listed_sets(yaml.safe_load(path.read_text())):
            errors.append(f"study_records: {path} does not list {gene_set_id} in gene_lists[].gene_sets")
    return errors


def coded_flaws(curation_dir: Path) -> dict[str, dict[str, set[str]]]:
    """Flaws coded on the gene sets' own published analyses: paper -> gene set -> flaw types.

    Only the paper's own runs count (`analysis_role: original`): a reanalysis
    by others says nothing about the study. `uncorrected` stands for
    `correction_status: uncorrected`.
    """
    papers: dict[str, dict[str, set[str]]] = {}
    for path in sorted(Path(curation_dir).glob("**/genesets/*.yaml")):
        text = path.read_text()
        if "flaws:" not in text and "correction_status: uncorrected" not in text:
            continue
        gene_set = yaml.safe_load(text)
        for analysis in gene_set.get("published_analyses") or []:
            types = {flaw["type"] for flaw in analysis.get("flaws") or []} - {"none_identified"}
            if analysis.get("correction_status") == "uncorrected":
                types.add("uncorrected")
            if types and analysis["analysis_role"] == "original":
                papers.setdefault(analysis["reference"], {}).setdefault(gene_set["gene_set_id"], set()).update(types)
    return papers


def validate_studies(paths: list[Path], curation_dir: Path, *, offline: bool = False) -> int:
    """Run every check on each record; return the number of records that fail.

    ``offline`` skips reference snippets, citations, and every ontology term but the species.
    """
    curated = curated_sets(curation_dir)
    known = known_gene_sets(curation_dir, curated)
    problems = validate.term_problems(paths, curation_dir / "conf" / "oak_config.yaml", offline=offline)
    citation_problems = {} if offline else citations.check_files(paths)
    failed = 0
    for path in paths:
        print(f"== {path} ==")
        commands = validate.build_commands(
            path,
            schema=curation_dir / "schema" / "study.yaml",
            cache_dir=curation_dir / "references_cache",
            ref_config=curation_dir / "conf" / "reference_validator_config.yaml",
            skip_references=False,
            offline=offline,
            target_class=TARGET_CLASS,
        )
        # A record that breaks the schema may lack the fields the other checks read.
        if any(validate.run(command) for command in commands):
            failed += 1
            continue
        errors, warnings = (
            terms + cited for terms, cited in zip(problems[Path(path)], citation_problems.get(Path(path), ([], [])))
        )
        study = yaml.safe_load(path.read_text())
        errors += study_errors(study, path, known) + backlink_errors(study, curated)
        for warning in warnings:
            print(f"  WARNING: {warning}")
        for error in errors:
            print(f"  ERROR: {error}")
        failed += bool(errors)
    return failed
