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

The script also reports, per set, the CIRCULARITY measurement quoted in the
interpretations: the fraction of members carrying both the phenotype and the
set's tautological GO term whose two records cite at least one identical WBPaper.
This needs WormBase's own GO association file (``gene_association.WS298.wb.gz``),
because the GO Consortium GAF cites PMIDs while the phenotype file cites WBPaper
ids; WormBase's file carries both. The measurement sees only GO annotations that
carry a WB_REF reference, so it is a lower bound.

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

# The GO term each set's enrichment returns that merely restates its selection
# criterion, and whose circularity the interpretations quote.
TAUTOLOGICAL_TERM = {
    "WBPhenotype:0000061": "GO:0008340",
    "WBPhenotype:0001171": "GO:0008340",
    "WBPhenotype:0000012": "GO:0040024",
    "WBPhenotype:0001719": "GO:0034620",
    "WBPhenotype:0000638": "GO:0018996",
    "WBPhenotype:0001013": "GO:0042742",
    "WBPhenotype:0001014": "GO:0022627",
}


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


def read_go_wb_refs(path: str):
    """Per GO term: gene -> set of WBPaper ids, from WormBase's own GAF."""
    out = collections.defaultdict(lambda: collections.defaultdict(set))
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if line.startswith("!"):
                continue
            f = line.rstrip("\n").split("\t")
            if len(f) < 7 or "NOT" in f[3]:
                continue
            refs = {r.replace("WB_REF:", "") for r in f[5].split("|")
                    if r.startswith("WB_REF:")}
            if refs:
                out[f[4]][f[2]] |= refs
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phenotypes", required=True)
    parser.add_argument("--gaf", required=True)
    parser.add_argument("--wb-gene-association", required=True)
    args = parser.parse_args()

    symbols = gaf_symbols(args.gaf)
    phenotypes = read_phenotypes(args.phenotypes)
    go_refs = read_go_wb_refs(args.wb_gene_association)
    print(f"worm GAF: {len(symbols)} gene symbols", file=sys.stderr)

    for pid, name in SETS.items():
        genes = phenotypes[pid]
        kept = sorted(g for g in genes if g in symbols)
        dropped = sorted(g for g in genes if g not in symbols)
        papers = set().union(*genes.values()) if genes else set()

        term = TAUTOLOGICAL_TERM[pid]
        annotated = go_refs[term]
        both = [g for g in genes if g in annotated]
        shared = [g for g in both if genes[g] & annotated[g]]
        pct = f"{len(shared) / len(both) * 100:.0f}%" if both else "n/a"
        print(
            f"{name}: {len(genes)} genes -> {len(kept)} in GAF ({len(dropped)} not), "
            f"{len(papers)} papers; circularity vs {term}: "
            f"{len(shared)}/{len(both)} share a WBPaper ({pct})",
            file=sys.stderr,
        )
        print("\t".join([name, f"wormbase_phenotype_{RELEASE}:{pid}:taxon6239", *kept]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
