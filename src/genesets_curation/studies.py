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

from genesets_curation import msigdb_index, ontology_drift, validate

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


def asserted_terms(node: object) -> Iterator[tuple[str, str]]:
    """Every ontology term (id, label) in a record, at any depth.

    Groups and claims have an `id` too; only a CURIE beside a label is a term.

    >>> list(asserted_terms({"id": "cup", "label": "Cup cells", "terms": [{"id": "GO:1", "label": "a"}]}))
    [('GO:1', 'a')]
    """
    if isinstance(node, dict):
        if "label" in node and ":" in str(node.get("id", "")):
            yield node["id"], node["label"]
        for value in node.values():
            yield from asserted_terms(value)
    elif isinstance(node, list):
        for item in node:
            yield from asserted_terms(item)


def term_errors(study: dict, views: dict[str, ontology_drift.OntologyView]) -> list[str]:
    """Terms whose id is unknown, obsolete or merged, or whose label is not the ontology's.

    >>> view = ontology_drift.FakeView({"GO:1": "angiogenesis"})
    >>> term_errors({"terms": [{"id": "GO:1", "label": "cell migration"}]}, {"GO": view})
    ["GO:1 'cell migration': label_changed -> GO:1 'angiogenesis'"]
    >>> term_errors({"terms": [{"id": "GO:1", "label": "angiogenesis"}]}, {"GO": view})
    []
    """
    errors = []
    for term_id, label in dict.fromkeys(asserted_terms(study)):
        view = views.get(term_id.split(":", 1)[0])
        drift = ontology_drift.classify(term_id, label, view) if view else None
        if drift:
            errors.append(drift.describe())
    return errors


def known_gene_sets(curation_dir: Path) -> set[str]:
    """Ids a gene list may name: every indexed MSigDB set, and every set curated here."""
    index = msigdb_index.read_index(Path(curation_dir) / "conf" / "msigdb_set_names.tsv.gz")
    known = {msigdb_index.PREFIX + name for name in index}
    for path in Path(curation_dir).glob("**/genesets/*.yaml"):
        known.update(SET_ID_LINE.findall(path.read_text()))
    return known


def validate_studies(paths: list[Path], curation_dir: Path, *, offline: bool = False) -> int:
    """Run every check on each record; return the number of records that fail.

    ``offline`` skips term id+label and reference snippets, which may download.
    """
    known = known_gene_sets(curation_dir)
    oak_config = curation_dir / "conf" / "oak_config.yaml"
    views: dict[str, ontology_drift.OntologyView] = {}
    failed = 0
    for path in paths:
        print(f"== {path} ==")
        commands = validate.build_commands(
            path,
            schema=curation_dir / "schema" / "study.yaml",
            oak_config=oak_config,
            cache_dir=curation_dir / "references_cache",
            ref_config=curation_dir / "conf" / "reference_validator_config.yaml",
            skip_references=False,
            offline=offline,
            target_class=TARGET_CLASS,
        )
        # linkml-term-validator compares labels only for slots with `bindings`,
        # which these schemas don't declare; term_errors does that check instead.
        commands = [command for command in commands if command[0] != "linkml-term-validator"]
        # A record that breaks the schema may lack the fields the other checks read.
        if any(validate.run(command) for command in commands):
            failed += 1
            continue
        study = yaml.safe_load(path.read_text())
        errors = study_errors(study, path, known)
        if not offline:
            prefixes = {term_id.split(":", 1)[0] for term_id, _ in asserted_terms(study)}
            views |= ontology_drift.load_views(oak_config, prefixes - set(views))
            errors += term_errors(study, views)
        for error in errors:
            print(f"  ERROR: {error}")
        failed += bool(errors)
    return failed
