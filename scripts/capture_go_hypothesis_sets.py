#!/usr/bin/env python3
"""Capture three gene sets from papers where a GO result supplied the hypothesis.

Each paper reports a Gene Ontology enrichment that the authors then tested at
the bench. One GMT row is written per set, for ``curation/genesets/lit_members.gmt``:

* ``SAHA_2022_TRIM5_APEX2_PROXIMITY_INTERACTOME`` -- Saha et al., Cell Rep 2022,
  PMID:35545034. Table S1 (``NIHMS1806837-supplement-2.xlsx``): proteins enriched
  at least 1.6-fold with rhesus TRIM5-APEX2 over APEX2 alone. UniProt accessions
  are mapped through HGNC. Dropped: the bait row (macaque TRIM5), rows whose
  accessions HGNC assigns to more than one gene, and rows with no HGNC gene.
  Three unreviewed accessions absent from HGNC were looked up in the EBI
  Proteins API (``TREMBL`` below); one of them, B8ZZC5 (GLS), names a gene that
  another row already supplies.
* ``KHATRI_2023_U12_INTRON_GENES`` -- Khatri et al., PNAS 2023, PMID:36802443.
  The paper does not publish its list of U12-intron genes. Dataset S1
  (``pnas.2102569120.sd01.xlsx``) is its full topGO output and names, for every
  enriched term, the U12 genes annotated to it with their Ensembl ids. The set
  is the union of those ids over the biological process and cellular component
  sheets, mapped through HGNC.
* ``SCARFO_2024_CD32_VS_DLL4_HEMOGENIC_ENDOTHELIUM_UP`` -- Scarfo et al., Nat Cell
  Biol 2024, PMID:38594587. Supplementary Table 7 of
  ``41556_2024_1403_MOESM3_ESM.xlsx``, columns "Upregulated in CD32+", kept at
  log2 fold change above 1: every gene in the authors' enrichment table
  (Supplementary Table 17) passes that cutoff, which the paper does not state.

The three workbooks are at
``https://pmc-oa-opendata.s3.amazonaws.com/<PMCID>.1/<file>`` for PMC9136943,
PMC9992838 and PMC11098737. Symbols are normalised to approved HGNC symbols from
a pinned monthly release; an unmatched name is mapped through a unique previous
symbol, then a unique alias, and names matching neither are counted and dropped.

Run from the repository root:

    uv run python scripts/capture_go_hypothesis_sets.py \
        --trim5-xlsx NIHMS1806837-supplement-2.xlsx \
        --u12-xlsx pnas.2102569120.sd01.xlsx \
        --cd32-xlsx 41556_2024_1403_MOESM3_ESM.xlsx \
        --hgnc hgnc_complete_set_2026-10-06.txt
"""

from __future__ import annotations

import argparse
import collections
import csv
import sys

import openpyxl

SOURCE = "curated_literature_membership"
TRIM5_BAIT = "Q0PF16"
# Unreviewed accessions of Table S1 that HGNC does not list, with the gene the
# EBI Proteins API (https://www.ebi.ac.uk/proteins/api/proteins/<accession>)
# gave on 2026-12-30.
TREMBL = {"S4R329": "EMC4", "A0A2R8Y738": "RPL15", "B8ZZC5": "GLS"}
U12_SHEETS = ("TopGO_BP_U12vsU2", "TopGO_CC_U12vsU2")
CD32_MIN_LOG2FC = 1.0


class Hgnc:
    """Approved symbols with their UniProt, Ensembl, previous and alias names."""

    def __init__(self, path: str) -> None:
        self.approved: set[str] = set()
        self.by_uniprot: dict[str, set[str]] = collections.defaultdict(set)
        self.by_ensembl: dict[str, str] = {}
        self.previous: dict[str, set[str]] = collections.defaultdict(set)
        self.alias: dict[str, set[str]] = collections.defaultdict(set)
        csv.field_size_limit(10**9)
        with open(path, newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle, delimiter="\t"):
                if row["status"] != "Approved":
                    continue
                symbol = row["symbol"]
                self.approved.add(symbol)
                for accession in filter(None, row["uniprot_ids"].split("|")):
                    self.by_uniprot[accession].add(symbol)
                if row["ensembl_gene_id"]:
                    self.by_ensembl[row["ensembl_gene_id"]] = symbol
                for name in filter(None, row["prev_symbol"].split("|")):
                    self.previous[name].add(symbol)
                for name in filter(None, row["alias_symbol"].split("|")):
                    self.alias[name].add(symbol)

    def symbol(self, name: str) -> str | None:
        """The approved symbol for a name, or None when it is unknown or ambiguous."""
        if name in self.approved:
            return name
        if len(self.previous.get(name, ())) == 1:
            return next(iter(self.previous[name]))
        if name not in self.previous and len(self.alias.get(name, ())) == 1:
            return next(iter(self.alias[name]))
        return None


def rows_of(path: str, sheet: str | None = None) -> list[tuple]:
    workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
    worksheet = workbook[sheet] if sheet else workbook.worksheets[0]
    return [tuple(row) for row in worksheet.iter_rows(values_only=True)]


def trim5(path: str, hgnc: Hgnc) -> list[str]:
    """Table S1: a title row, a header row, then one protein group per row."""
    members: set[str] = set()
    dropped = collections.Counter()
    for row in rows_of(path)[2:]:
        if not row or not row[0]:
            continue
        accessions = str(row[0]).split(";")
        if TRIM5_BAIT in accessions:
            dropped["bait"] += 1
            continue
        genes: set[str] = set()
        for accession in accessions:
            genes |= hgnc.by_uniprot.get(accession, set())
            if accession in TREMBL:
                genes.add(TREMBL[accession])
        if len(genes) == 1:
            members |= genes
        else:
            dropped["several genes" if genes else "no HGNC gene"] += 1
    print(f"TRIM5: {len(members)} members; dropped rows {dict(dropped)}", file=sys.stderr)
    return sorted(members)


def u12(path: str, hgnc: Hgnc) -> list[str]:
    """Dataset S1: column 8 holds the U12 gene symbols of a term, column 9 their Ensembl ids."""
    names: dict[str, str] = {}
    for sheet in U12_SHEETS:
        for row in rows_of(path, sheet)[1:]:
            if len(row) < 9 or not row[7] or not row[8]:
                continue
            symbols, ids = str(row[7]).split(","), str(row[8]).split(",")
            if len(symbols) != len(ids):
                raise ValueError(f"{sheet} {row[0]}: {len(symbols)} symbols for {len(ids)} ids")
            names.update(zip(ids, symbols))
    members: set[str] = set()
    unmapped = []
    for ensembl, printed in sorted(names.items()):
        symbol = hgnc.by_ensembl.get(ensembl) or hgnc.symbol(printed)
        if symbol:
            members.add(symbol)
        else:
            unmapped.append(f"{ensembl} ({printed})")
    print(f"U12: {len(names)} Ensembl ids, {len(members)} members; no HGNC gene: {unmapped}", file=sys.stderr)
    return sorted(members)


def cd32(path: str, hgnc: Hgnc) -> list[str]:
    """Supplementary Table 7: the CD32+ block is columns G to J, from the fifth row."""
    members: list[str] = []
    counts = collections.Counter()
    for row in rows_of(path, "Suppl Table 7")[4:]:
        if len(row) < 10 or not row[6]:
            continue
        counts["listed"] += 1
        if float(row[7]) <= CD32_MIN_LOG2FC or float(row[9]) >= 0.05:
            continue
        counts["kept"] += 1
        symbol = hgnc.symbol(str(row[6]))
        if symbol is None:
            counts["no HGNC gene"] += 1
        elif symbol not in members:
            members.append(symbol)
    print(f"CD32: {dict(counts)}, {len(members)} members", file=sys.stderr)
    return members


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--trim5-xlsx", required=True, help="Table S1 of PMID:35545034")
    parser.add_argument("--u12-xlsx", required=True, help="Dataset S1 of PMID:36802443")
    parser.add_argument("--cd32-xlsx", required=True, help="Supplementary tables workbook of PMID:38594587")
    parser.add_argument("--hgnc", required=True, help="Pinned HGNC complete set TSV")
    args = parser.parse_args()
    hgnc = Hgnc(args.hgnc)
    sets = {
        "SAHA_2022_TRIM5_APEX2_PROXIMITY_INTERACTOME": trim5(args.trim5_xlsx, hgnc),
        "KHATRI_2023_U12_INTRON_GENES": u12(args.u12_xlsx, hgnc),
        "SCARFO_2024_CD32_VS_DLL4_HEMOGENIC_ENDOTHELIUM_UP": cd32(args.cd32_xlsx, hgnc),
    }
    for name, genes in sets.items():
        print("\t".join([name, SOURCE, *genes]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
