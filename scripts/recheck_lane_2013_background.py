#!/usr/bin/env python3
"""Retest LANE_2013_HELA_S_VS_G1_PROTEOME_DN against the proteins the study quantified.

Lane et al. (PLoS One 2013, PMID:23520512) ran DAVID on the proteins that fall
from G1 to S phase with DAVID's default human background. The list could only
contain proteins the mass spectrometer quantified, so this script counts the
carriers of each curated term twice: against every annotated protein-coding
gene, and against the quantified proteins (the four quantified sheets of Table
S1, mapped to HGNC symbols exactly as ``capture_go_hypothesis_sets_batch2.py``
maps the members). It prints the figures quoted in
``curation/genesets/LIT_LANE_2013_HELA_S_VS_G1_PROTEOME_DN.yaml``.

Annotations are propagated over is_a and part_of. P-values are one-sided
hypergeometric, with Benjamini-Hochberg correction over every term that has 5
to 3,000 genes in the background in use.

Run from the repository root (the YAML's figures use GO release 2026-08-05 and
the HGNC complete set of 2026-10-06):

    uv run python scripts/recheck_lane_2013_background.py \
        --hgnc <hgnc_complete_set_2026-10-06.txt> \
        --obo <go-basic.obo> --gaf <HUMAN-uniprot.gaf.gz> \
        --table-s1 <pone.0058456.s005.xls>
"""

from __future__ import annotations

import argparse
import collections
import csv
import gzip
import math

TERMS = [
    "GO:0006396",  # RNA processing
    "GO:0000398",  # mRNA splicing, via spliceosome
    "GO:0000381",  # regulation of alternative mRNA splicing, via spliceosome
    "GO:0005681",  # spliceosomal complex
    "GO:0042254",  # ribosome biogenesis
    "GO:0002181",  # cytoplasmic translation
    "GO:0006414",  # translational elongation
    "GO:0005759",  # mitochondrial matrix
    "GO:1901740",  # negative regulation of myoblast fusion
]
DECREASED = "2. Decrease in S"
QUANTIFIED = ["1. Increase in S", DECREASED, "3. No Change in S", "4. No Change in any condition"]


def load_hgnc(path: str):
    """Approved symbols: locus group, previous and alias symbols, UniProt accessions."""
    locus, previous, alias, by_uniprot = {}, collections.defaultdict(set), collections.defaultdict(set), collections.defaultdict(set)
    csv.field_size_limit(10**9)
    with open(path, encoding="utf-8") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row["status"] != "Approved":
                continue
            symbol = row["symbol"]
            locus[symbol] = row["locus_group"]
            for old in filter(None, row["prev_symbol"].split("|")):
                previous[old].add(symbol)
            for other in filter(None, row["alias_symbol"].split("|")):
                alias[other].add(symbol)
            for accession in filter(None, row["uniprot_ids"].split("|")):
                by_uniprot[accession].add(symbol)
    return locus, previous, alias, by_uniprot


def sheet_genes(workbook, name: str, hgnc) -> list[str]:
    """Genes of one sheet of Table S1, by UniProt accession, then by gene name."""
    locus, previous, alias, by_uniprot = hgnc
    sheet = workbook.sheet_by_name(name)
    genes: list[str] = []
    for index in range(3, sheet.nrows):
        row = sheet.row_values(index)
        accession, gene_name = str(row[0]).strip(), str(row[1]).strip()
        if not accession:
            continue
        candidates: set[str] = set()
        for part in accession.replace(",", ";").split(";"):
            candidates |= by_uniprot.get(part.strip().split("-")[0], set())
        symbol = None
        if len(candidates) == 1:
            symbol = next(iter(candidates))
        elif len(candidates) > 1:
            symbol = gene_name if gene_name in candidates else None
        elif gene_name in locus:
            symbol = gene_name
        elif len(previous.get(gene_name, ())) == 1:
            symbol = next(iter(previous[gene_name]))
        elif len(alias.get(gene_name, ())) == 1 and gene_name not in previous:
            symbol = next(iter(alias[gene_name]))
        if symbol is not None and symbol not in genes:
            genes.append(symbol)
    return genes


def load_go(path: str):
    """Term names, obsolete ids, alternative ids and is_a / part_of parents."""
    names, obsolete, alt, parents = {}, set(), {}, collections.defaultdict(set)
    current = None
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.rstrip("\n")
            if line == "[Term]":
                current = ""
            elif line.startswith("["):
                current = None
            elif current is None:
                continue
            elif line.startswith("id: "):
                current = line[4:]
            elif line.startswith("name: "):
                names[current] = line[6:]
            elif line.startswith("is_obsolete: true"):
                obsolete.add(current)
            elif line.startswith("alt_id: "):
                alt[line[8:]] = current
            elif line.startswith("is_a: "):
                parents[current].add(line[6:16])
            elif line.startswith("relationship: part_of "):
                parents[current].add(line[22:32])
    return names, obsolete, alt, parents


def term_genes(gaf: str, go) -> dict[str, set[str]]:
    """Genes annotated to each term or to one of its is_a / part_of descendants."""
    names, obsolete, alt, parents = go
    ancestors: dict[str, set[str]] = {}

    def closure(term: str) -> set[str]:
        if term not in ancestors:
            found = {term}
            for parent in parents.get(term, ()):
                found |= closure(parent)
            ancestors[term] = found
        return ancestors[term]

    genes = collections.defaultdict(set)
    with gzip.open(gaf, "rt", encoding="utf-8") as handle:
        for line in handle:
            if line.startswith("!"):
                continue
            columns = line.split("\t")
            if "NOT" in columns[3]:
                continue
            term = alt.get(columns[4], columns[4])
            if term in obsolete:
                continue
            for ancestor in closure(term):
                genes[ancestor].add(columns[2])
    return genes


def upper_tail(k: int, total: int, successes: int, draws: int) -> float:
    """P(X >= k) for a hypergeometric draw."""
    def log_choose(n: int, r: int) -> float:
        return math.lgamma(n + 1) - math.lgamma(r + 1) - math.lgamma(n - r + 1)

    tail = sum(
        math.exp(log_choose(successes, i) + log_choose(total - successes, draws - i) - log_choose(total, draws))
        for i in range(k, min(successes, draws) + 1)
    )
    return min(1.0, tail)


def test(members: set[str], universe: set[str], genes: dict[str, set[str]]) -> dict[str, tuple]:
    """Carriers, background count, fold, p and BH-adjusted p for every term of 5 to 3,000 genes."""
    query = members & universe
    rows = {}
    for term, annotated in genes.items():
        background = annotated & universe
        if not 5 <= len(background) <= 3000:
            continue
        carriers = len(query & background)
        expected = len(background) * len(query) / len(universe)
        p = upper_tail(carriers, len(universe), len(background), len(query)) if carriers else 1.0
        rows[term] = [carriers, len(background), carriers / expected, p]
    ranked = sorted(rows, key=lambda term: rows[term][3])
    adjusted = 1.0
    for rank in range(len(ranked), 0, -1):
        term = ranked[rank - 1]
        adjusted = min(adjusted, rows[term][3] * len(ranked) / rank)
        rows[term].append(adjusted)
    return rows


def main() -> None:
    import xlrd

    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--hgnc", required=True, help="HGNC complete set, tab-separated")
    parser.add_argument("--obo", required=True, help="go-basic.obo")
    parser.add_argument("--gaf", required=True, help="human GAF, gzipped")
    parser.add_argument("--table-s1", required=True, help="pone.0058456.s005.xls")
    args = parser.parse_args()

    hgnc = load_hgnc(args.hgnc)
    workbook = xlrd.open_workbook(args.table_s1)
    members = set(sheet_genes(workbook, DECREASED, hgnc))
    quantified: set[str] = set()
    for name in QUANTIFIED:
        quantified |= set(sheet_genes(workbook, name, hgnc))
    go = load_go(args.obo)
    genes = term_genes(args.gaf, go)
    annotated = set().union(*genes.values())
    genome = {gene for gene in annotated if hgnc[0].get(gene) == "protein-coding gene"}
    proteome = quantified & annotated

    print(f"members {len(members)}; quantified genes {len(quantified)}, {len(proteome)} with an annotation")
    print(f"share of quantified genes that are members: {len(members & proteome) / len(proteome):.3f}")
    against_genome = test(members, genome, genes)
    against_proteome = test(members, proteome, genes)
    print("term\tlabel\tcarriers\tgenome_genes\tgenome_fold\tgenome_padj\tquantified_genes\tquantified_fold\tquantified_p\tquantified_padj")
    for term in TERMS:
        g = against_genome[term]
        q = against_proteome[term]
        print(f"{term}\t{go[0][term]}\t{g[0]}\t{g[1]}\t{g[2]:.2f}\t{g[4]:.2g}\t{q[1]}\t{q[2]:.2f}\t{q[3]:.2g}\t{q[4]:.2g}")


if __name__ == "__main__":
    main()
