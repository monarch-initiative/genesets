#!/usr/bin/env python3
"""Capture three literature sets whose paper followed up a Gene Ontology result.

Each set is the gene list the paper's own GO analysis ran on, taken from the
paper's supplement and mapped to current HGNC symbols. One GMT row per set is
printed for ``curation/genesets/lit_members.gmt``.

* ``KWON_2018_YBX1_KNOCKDOWN_KERATINOCYTE_POLYSOME_ONLY`` -- Kwon et al., Nat
  Commun 2018, PMID:29712925. Supplementary Data 4
  (``41467_2018_4092_MOESM7_ESM.xlsx``): the 39 rows spanned by the merged
  label cell "Changing Differentially in Polysome" (J3:J41).
* ``LULLI_2016_EGFR_INHIBITOR_TNF_KERATINOCYTE_UP`` -- Lulli et al., Oncotarget
  2016, PMID:27322144. Supplementary Table S4 (``oncotarget-07-47777-s005.xls``,
  sheet "with gene descr."): rows with a fold change above 2.0.
* ``LANE_2013_HELA_S_VS_G1_PROTEOME_DN`` -- Lane et al., PLoS One 2013,
  PMID:23520512. Table S1 (``pone.0058456.s005.xls``), sheet "2. Decrease in S".
  Rows are mapped by UniProt accession, then by gene name. A row whose
  accession HGNC assigns to several genes is dropped unless the table's gene
  name is one of them.

Symbols are mapped with one HGNC complete set (the corpus pins
``hgnc_complete_set_2026-10-06.txt``): an approved symbol is kept, a previous
symbol is used when it points to one gene, an alias when it points to one gene
and is nobody's previous symbol. Anything else is dropped and reported.

The supplements are served from ``https://pmc-oa-opendata.s3.amazonaws.com/``
under ``PMC5928080.1/``, ``PMC5216978.1/`` and ``PMC3592840.1/``. Run from the
repository root:

    uv run python scripts/capture_go_hypothesis_sets_batch2.py \
        --hgnc <hgnc_complete_set_2026-10-06.txt> \
        --kwon <41467_2018_4092_MOESM7_ESM.xlsx> \
        --lulli <oncotarget-07-47777-s005.xls> \
        --lane <pone.0058456.s005.xls>

GMT rows go to stdout and a mapping report to stderr.
"""

from __future__ import annotations

import argparse
import collections
import csv
import sys

BUCKET = "https://pmc-oa-opendata.s3.amazonaws.com/"
SOURCES = {
    "KWON_2018_YBX1_KNOCKDOWN_KERATINOCYTE_POLYSOME_ONLY": BUCKET + "PMC5928080.1/41467_2018_4092_MOESM7_ESM.xlsx",
    "LULLI_2016_EGFR_INHIBITOR_TNF_KERATINOCYTE_UP": BUCKET + "PMC5216978.1/oncotarget-07-47777-s005.xls",
    "LANE_2013_HELA_S_VS_G1_PROTEOME_DN": BUCKET + "PMC3592840.1/pone.0058456.s005.xls",
}


class Hgnc:
    """Approved symbols with their previous symbols, aliases and UniProt accessions."""

    def __init__(self, path: str) -> None:
        self.approved: set[str] = set()
        self.previous: dict[str, set[str]] = collections.defaultdict(set)
        self.alias: dict[str, set[str]] = collections.defaultdict(set)
        self.by_uniprot: dict[str, set[str]] = collections.defaultdict(set)
        csv.field_size_limit(10**9)
        with open(path, encoding="utf-8") as handle:
            for row in csv.DictReader(handle, delimiter="\t"):
                if row["status"] != "Approved":
                    continue
                symbol = row["symbol"]
                self.approved.add(symbol)
                for old in filter(None, row["prev_symbol"].split("|")):
                    self.previous[old].add(symbol)
                for other in filter(None, row["alias_symbol"].split("|")):
                    self.alias[other].add(symbol)
                for accession in filter(None, row["uniprot_ids"].split("|")):
                    self.by_uniprot[accession].add(symbol)

    def symbol(self, name: str) -> str | None:
        """The approved symbol for a name, or None when it is unknown or ambiguous."""
        if name in self.approved:
            return name
        if len(self.previous.get(name, ())) == 1:
            return next(iter(self.previous[name]))
        if len(self.alias.get(name, ())) == 1 and name not in self.previous:
            return next(iter(self.alias[name]))
        return None


def map_symbols(names: list[str], hgnc: Hgnc, label: str) -> list[str]:
    """Map source symbols in order, dropping repeats and reporting what was lost."""
    members: list[str] = []
    dropped = []
    for name in names:
        symbol = hgnc.symbol(name)
        if symbol is None:
            dropped.append(name)
        elif symbol not in members:
            members.append(symbol)
    print(f"{label}: {len(names)} rows, {len(members)} members, dropped {dropped}", file=sys.stderr)
    return members


def kwon(path: str, hgnc: Hgnc) -> list[str]:
    import openpyxl

    sheet = openpyxl.load_workbook(path)["diff. expressed mRNAs_polysomal"]
    # The label "Changing Differentially in Polysome" is one merged cell in
    # column J; the rows it spans are the flagged block.
    spans = [r for r in sheet.merged_cells.ranges if r.min_col == 10 and r.max_col == 10]
    if len(spans) != 1:
        raise SystemExit(f"expected one merged label cell in column J, found {len(spans)}")
    label = sheet.cell(row=spans[0].min_row, column=10).value
    if label != "Changing Differentially in Polysome":
        raise SystemExit(f"unexpected block label: {label!r}")
    names = [
        str(sheet.cell(row=index, column=1).value).strip()
        for index in range(spans[0].min_row, spans[0].max_row + 1)
    ]
    return map_symbols(names, hgnc, "kwon")


def lulli(path: str, hgnc: Hgnc) -> list[str]:
    import xlrd

    sheet = xlrd.open_workbook(path).sheet_by_name("with gene descr.")
    names = []
    for index in range(3, sheet.nrows):
        row = sheet.row_values(index)
        if str(row[0]).strip() and float(row[5]) > 2.0:
            names.append(str(row[0]).strip())
    return map_symbols(names, hgnc, "lulli")


def lane(path: str, hgnc: Hgnc) -> list[str]:
    import xlrd

    sheet = xlrd.open_workbook(path).sheet_by_name("2. Decrease in S")
    members: list[str] = []
    dropped = []
    for index in range(3, sheet.nrows):
        row = sheet.row_values(index)
        accession, name = str(row[0]).strip(), str(row[1]).strip()
        if not accession:
            continue
        candidates: set[str] = set()
        for part in accession.replace(",", ";").split(";"):
            candidates |= hgnc.by_uniprot.get(part.strip().split("-")[0], set())
        if len(candidates) == 1:
            symbol = next(iter(candidates))
        elif len(candidates) > 1:
            symbol = name if name in candidates else None
        else:
            symbol = hgnc.symbol(name)
        if symbol is None:
            dropped.append((accession, name))
        elif symbol not in members:
            members.append(symbol)
    print(f"lane: {len(members)} members, dropped {dropped}", file=sys.stderr)
    return members


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--hgnc", required=True, help="HGNC complete set, tab-separated")
    parser.add_argument("--kwon", required=True, help="41467_2018_4092_MOESM7_ESM.xlsx")
    parser.add_argument("--lulli", required=True, help="oncotarget-07-47777-s005.xls")
    parser.add_argument("--lane", required=True, help="pone.0058456.s005.xls")
    args = parser.parse_args()
    hgnc = Hgnc(args.hgnc)
    sets = {
        "KWON_2018_YBX1_KNOCKDOWN_KERATINOCYTE_POLYSOME_ONLY": kwon(args.kwon, hgnc),
        "LULLI_2016_EGFR_INHIBITOR_TNF_KERATINOCYTE_UP": lulli(args.lulli, hgnc),
        "LANE_2013_HELA_S_VS_G1_PROTEOME_DN": lane(args.lane, hgnc),
    }
    for name, members in sets.items():
        print("\t".join([name, SOURCES[name], *members]))


if __name__ == "__main__":
    main()
