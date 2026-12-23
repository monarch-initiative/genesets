#!/usr/bin/env python3
"""Capture C. elegans phenotype gene sets from WormBase bulk phenotype associations.

Source: WormBase release WS298,
https://downloads.wormbase.org/releases/current-production-release/ONTOLOGY/
``phenotype_association.WS298.wb.gz`` (phenotype annotations, GAF-like) and
``phenotype_ontology.WS298.obo.gz`` (WBPhenotype labels).

Seven sets are written, one GMT row each, for
``curation/genesets/model_organism_members.gmt``. Each is a curated AGGREGATE over
every primary paper WormBase has annotated to that phenotype, across both
perturbation types (RNAi and characterised alleles) -- not a single screen:

* ``WORM_EXTENDED_LIFE_SPAN``   / ``WORM_SHORTENED_LIFE_SPAN``  (one series)
* ``WORM_PATHOGEN_SUSCEPTIBILITY_INCREASED`` /
  ``WORM_PATHOGEN_RESISTANCE_INCREASED``                        (one series)
* ``WORM_DAUER_CONSTITUTIVE``, ``WORM_UPR_VARIANT``, ``WORM_MOLT_DEFECT``

Annotations carrying a NOT qualifier are excluded. The curation eval scores
model-organism sets against each species' own GAF keyed on the GAF gene symbol
(column 3), so each gene is kept only if its WormBase public name is a symbol in
the GO Consortium worm GAF; names that are not are reported, not guessed, since
those genes carry no GO annotation and cannot contribute to enrichment either way.

The script also reports the CIRCULARITY measurement quoted in the interpretations,
for EVERY GO term an interpretation makes a circularity claim about -- not only each
set's tautological term. For each (set, term) it prints three numbers:

* ``closure``  -- members annotated to the term or any descendant, by any evidence.
  This is the carrier count the enrichment sees.
* ``testable`` -- members whose annotation to the term or a descendant carries a
  WB_REF reference. Only these can be compared against the phenotype's references,
  so this is the DENOMINATOR of the measurement.
* ``shared``   -- testable members whose GO annotation and phenotype annotation
  cite at least one identical WBPaper.

Reporting ``testable`` is the point. An earlier version of this script compared only
DIRECT annotations to the exact GO id, which silently produced 0/0 -- read as "no
circularity" -- for terms whose carriers arrive through the closure. Two conclusions
in this batch were wrong for that reason. Where ``testable`` is 0 the test is
VACUOUS and says nothing either way; where it is under 10 it is too thin to support
a claim. Both are labelled as such in the output rather than reported as a
percentage.

The measurement needs WormBase's own GO association file
(``gene_association.WS298.wb.gz``), because the GO Consortium GAF cites PMIDs while
the phenotype file cites WBPaper ids; WormBase's file carries both. It sees only
annotations carrying a WB_REF, so a percentage is a lower bound, and annotations
projected computationally (IBA, IEA, ISS, with a GO_REF) are invisible to it. That
is why the pathogen-resistance ribosome terms are vacuous: every ribosomal
annotation there is IBA or IEA, so no WormBase phenotype curator wrote it, and the
result cannot be circular with WormBase phenotype curation in the first place.

Run from the repository root:

    uv run --with requests python scripts/capture_worm_phenotype_sets.py \
        --phenotypes phenotype_association.WS298.wb.gz \
        --gaf wb.gaf.gz --wb-gene-association gene_association.WS298.wb.gz
"""

from __future__ import annotations

import argparse
import collections
import gzip
import sys

RELEASE = "WS298"

SETS = {
    "WBPhenotype:0000061": "WORM_EXTENDED_LIFE_SPAN",
    "WBPhenotype:0001171": "WORM_SHORTENED_LIFE_SPAN",
    "WBPhenotype:0000012": "WORM_DAUER_CONSTITUTIVE",
    "WBPhenotype:0001719": "WORM_UPR_VARIANT",
    "WBPhenotype:0000638": "WORM_MOLT_DEFECT",
    "WBPhenotype:0001013": "WORM_PATHOGEN_SUSCEPTIBILITY_INCREASED",
    "WBPhenotype:0001014": "WORM_PATHOGEN_RESISTANCE_INCREASED",
}

# Every GO term an interpretation makes a circularity claim about. The first of
# each list is the term that merely restates the set's selection criterion; the
# rest are the terms the notes present as informative, which must be measured too
# rather than assumed clean.
MEASURED_TERMS = {
    "WBPhenotype:0000061": ["GO:0008340", "GO:0006412", "GO:0044391"],
    "WBPhenotype:0001171": ["GO:0008340", "GO:0006950"],
    "WBPhenotype:0000012": ["GO:0040024", "GO:0008286", "GO:0007179"],
    "WBPhenotype:0001719": ["GO:0034620", "GO:0005789"],
    "WBPhenotype:0000638": ["GO:0018996", "GO:0006897"],
    "WBPhenotype:0001013": ["GO:0042742", "GO:0050829", "GO:0050830", "GO:0000165",
                           "GO:0038066", "GO:0007254"],
    "WBPhenotype:0001014": ["GO:0022627", "GO:0006412"],
}

# Minimum testable members before a percentage is quoted at all.
MIN_TESTABLE = 10


def gaf_symbols(path: str) -> set[str]:
    """Every gene symbol (GAF column 3) in a GO annotation file."""
    symbols = set()
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if not line.startswith("!"):
                symbols.add(line.split("\t")[2])
    return symbols


def read_phenotypes(path: str):
    """Per phenotype: gene -> set of WBPaper ids, excluding NOT annotations."""
    out = collections.defaultdict(lambda: collections.defaultdict(set))
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if line.startswith("!"):
                continue
            f = line.rstrip("\n").split("\t")
            if len(f) < 9 or "NOT" in f[3]:
                continue
            out[f[4]][f[2]].add(f[5].replace("WB_REF:", ""))
    return out


def read_closure(path: str) -> dict[str, set[str]]:
    """term -> its ancestors (inclusive), from the eval's closure table."""
    anc: dict[str, set[str]] = collections.defaultdict(set)
    with open(path) as handle:
        for line in handle:
            child, ancestor = line.rstrip("\n").split("\t")
            anc[child].add(ancestor)
    return anc


def read_go_annotations(path: str):
    """From WormBase's own GAF, per gene: every annotated GO id, the subset whose
    annotation carries a WB_REF (with the WBPaper ids), and the evidence codes.

    WormBase's own GAF carries exactly two reference forms, checked over the whole
    file: ``GO_REF:nnnnnnn`` (282,105 rows, the computational projections) and
    ``WB_REF:WBPapernnnnnnn|PMID:nnnnnnnn`` (30,092 rows, the curated ones). There
    are NO PMID-only rows. So "carries a WB_REF" and "cites a paper at all" are the
    same predicate here, and a gene annotated only through GO_REF cannot share a
    paper with anything. That is why the testable count is not merely a sampling of
    the carriers: it is every carrier whose annotation cites a paper.
    """
    annotated: dict[str, set[str]] = collections.defaultdict(set)
    refs: dict[str, dict[str, set[str]]] = collections.defaultdict(
        lambda: collections.defaultdict(set))
    codes: dict[str, dict[str, set[str]]] = collections.defaultdict(
        lambda: collections.defaultdict(set))
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if line.startswith("!"):
                continue
            f = line.rstrip("\n").split("\t")
            if len(f) < 7 or "NOT" in f[3]:
                continue
            gene, term = f[2], f[4]
            annotated[gene].add(term)
            codes[gene][term].add(f[6])
            papers = {r.replace("WB_REF:", "") for r in f[5].split("|")
                      if r.startswith("WB_REF:")}
            if papers:
                refs[gene][term] |= papers
    return annotated, refs, codes


def circularity(members, term, anc, annotated, refs, codes):
    """closure carriers, testable members, those sharing a WBPaper, evidence codes.

    ``members`` MUST be the scored membership (the GAF-resolved subset), not every
    gene WormBase annotates to the phenotype. An earlier version passed the
    unfiltered list, which let the testable count exceed the enrichment's own
    carrier count for the same term -- impossible within one population, and the
    sign that two different populations were being mixed.

    A member is TESTABLE only if its annotation to this term or one of its
    descendants cites a paper (a WB_REF). Annotations projected computationally cite
    a GO_REF and no paper, so they cannot be compared against phenotype references
    at all; counting them as clean is what made the first version wrong.
    """
    closure, testable, shared, ev = [], [], [], collections.Counter()
    for gene in members:
        hits = [t for t in annotated.get(gene, ()) if term in anc[t]]
        if hits:
            closure.append(gene)
            for t in hits:
                ev.update(codes.get(gene, {}).get(t, ()))
        cited = {t: papers for t, papers in refs.get(gene, {}).items()
                 if term in anc[t]}
        if cited:
            testable.append(gene)
            if members[gene] & set().union(*cited.values()):
                shared.append(gene)
    return closure, testable, shared, ev


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phenotypes", required=True)
    parser.add_argument("--gaf", required=True)
    parser.add_argument("--wb-gene-association", required=True)
    parser.add_argument("--closure", required=True,
                        help="closure.tsv (child<TAB>ancestor) from prepare_go_eval.py")
    args = parser.parse_args()

    symbols = gaf_symbols(args.gaf)
    phenotypes = read_phenotypes(args.phenotypes)
    anc = read_closure(args.closure)
    annotated, refs, codes = read_go_annotations(args.wb_gene_association)
    print(f"worm GAF: {len(symbols)} gene symbols", file=sys.stderr)

    for pid, name in SETS.items():
        genes = phenotypes[pid]
        kept = sorted(g for g in genes if g in symbols)
        dropped = sorted(g for g in genes if g not in symbols)
        papers = set().union(*genes.values()) if genes else set()

        print(
            f"{name}: {len(genes)} genes -> {len(kept)} in GAF ({len(dropped)} not), "
            f"{len(papers)} papers", file=sys.stderr,
        )
        # Measured on `scored`, the GAF-resolved membership the enrichment sees, so
        # the closure count here is the enrichment's own carrier count for the term.
        scored = {g: papers for g, papers in genes.items() if g in symbols}
        for term in MEASURED_TERMS[pid]:
            closure, testable, shared, ev = circularity(
                scored, term, anc, annotated, refs, codes)
            if not testable:
                verdict = ("VACUOUS: not one carrier's annotation cites a paper, so "
                           "the test says nothing either way")
            elif len(testable) < MIN_TESTABLE:
                verdict = (f"TOO THIN to quote ({len(testable)} testable "
                           f"< {MIN_TESTABLE})")
            else:
                verdict = (f"{len(shared) / len(testable) * 100:.0f}% of testable "
                           f"share a WBPaper "
                           f"({len(shared) / len(closure) * 100:.0f}% of all carriers)")
            codes_seen = ", ".join(f"{c}:{n}" for c, n in ev.most_common())
            print(f"    {term}: closure {len(closure)}, testable {len(testable)}, "
                  f"shared {len(shared)} -- {verdict}", file=sys.stderr)
            print(f"        evidence codes over the closure carriers: {codes_seen}",
                  file=sys.stderr)
        print("\t".join([name, f"wormbase_phenotype_{RELEASE}:{pid}:taxon6239", *kept]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
