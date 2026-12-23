#!/usr/bin/env python3
"""Capture the Dictyostelium discoideum cell-type gene sets (Kin et al. 2018).

Source: Kin K, Forbes G, Cassidy A, Schaap P. "Cell-type specific RNA-Seq reveals
novel roles and regulatory programs for terminally differentiated Dictyostelium
cells." BMC Genomics 19:764 (2018), PMID:30348074, doi:10.1186/s12864-018-5146-3
(open access, CC BY 4.0). Membership comes from Additional file 5
(``12864_2018_5146_MOESM5_ESM.xlsx``), the k-means cluster assignment of
cell-type-enriched genes, one sheet per cell type.

Four sets are written, one GMT row each, for
``curation/genesets/model_organism_members.gmt``:

* ``DICTY_SPORE_CELL``       -- "Spore" sheet (787 rows)
* ``DICTY_STALK_CELL``       -- "Stalk" sheet (751 rows)
* ``DICTY_CUP_CELL``         -- "Cup" sheet (737 rows)
* ``DICTY_VEGETATIVE_CELL``  -- "Vegetative" sheet (1585 rows)

The sheets identify genes by dictyBase DDB_G id plus a common gene name. The
curation eval scores model-organism sets against each species' own GAF keyed on
the GAF gene symbol (column 3), so each row is resolved to a symbol present in
the dictyBase GAF, preferring the sheet's Gene Name, then its DDB_G id (many
uncharacterised genes carry the id as their symbol), then a synonym. A row that
resolves to none of those is reported, not guessed: those genes carry no GO
annotation at all and so cannot contribute to enrichment either way.

Run from the repository root:

    uv run --with openpyxl python scripts/capture_dicty_cell_type_sets.py \
        --xlsx <path to 12864_2018_5146_MOESM5_ESM.xlsx> \
        --gaf <path to dictybase.gaf.gz>

It prints the GMT rows on stdout and the per-set resolution report on stderr.
"""

from __future__ import annotations

import argparse
import gzip
import sys

SOURCE_TAG = "dictybase_celltype_rnaseq:PMID30348074:taxon44689"

# Sheet name -> gene set name, in the order the rows are emitted.
SHEETS = [
    ("Spore", "DICTY_SPORE_CELL"),
    ("Stalk", "DICTY_STALK_CELL"),
    ("Cup", "DICTY_CUP_CELL"),
    ("Vegetative", "DICTY_VEGETATIVE_CELL"),
]


def gaf_symbols(path: str) -> set[str]:
    """Every gene symbol (GAF column 3) in a GO annotation file."""
    symbols = set()
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if not line.startswith("!"):
                symbols.add(line.split("\t")[2])
    return symbols


def sheet_rows(workbook, sheet: str) -> list[tuple[str, str, str]]:
    """(DDB_G id, gene name, synonyms) for each data row of one sheet."""
    worksheet = workbook[sheet]
    rows = []
    seen_header = False
    for row in worksheet.iter_rows(values_only=True):
        if not seen_header:
            # The header is the first row whose first cell mentions "Gene"
            # ("Gene ID" on some sheets, "Gene_ID" on others).
            if row and row[0] is not None and "Gene" in str(row[0]):
                seen_header = True
            continue
        if row[0] is None:
            continue
        name = str(row[1]).strip() if len(row) > 1 and row[1] else ""
        synonyms = str(row[2]).strip() if len(row) > 2 and row[2] else ""
        rows.append((str(row[0]).strip(), name, synonyms))
    if not seen_header:
        raise ValueError(f"no header row found in sheet {sheet!r}")
    return rows


def resolve(row: tuple[str, str, str], symbols: set[str]) -> tuple[str | None, str]:
    """Map one sheet row to a dictyBase GAF symbol, and say how it was found."""
    ddb_g, name, synonyms = row
    if name in symbols:
        return name, "name"
    if ddb_g in symbols:
        return ddb_g, "id"
    for synonym in synonyms.replace(";", ",").split(","):
        synonym = synonym.strip()
        if synonym and synonym in symbols:
            return synonym, "synonym"
    return None, "unresolved"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--xlsx", required=True, help="Additional file 5 of PMID:30348074")
    parser.add_argument("--gaf", required=True, help="dictybase.gaf.gz from current.geneontology.org")
    args = parser.parse_args()

    import openpyxl

    symbols = gaf_symbols(args.gaf)
    print(f"dictyBase GAF: {len(symbols)} gene symbols", file=sys.stderr)
    workbook = openpyxl.load_workbook(args.xlsx, read_only=True, data_only=True)

    for sheet, set_name in SHEETS:
        rows = sheet_rows(workbook, sheet)
        resolved, how = [], {"name": 0, "id": 0, "synonym": 0, "unresolved": 0}
        for row in rows:
            symbol, kind = resolve(row, symbols)
            how[kind] += 1
            if symbol is not None:
                resolved.append(symbol)
        members = sorted(set(resolved))
        print(
            f"{set_name}: {len(rows)} rows -> {len(members)} distinct GAF symbols "
            f"(by name {how['name']}, by DDB_G id {how['id']}, by synonym "
            f"{how['synonym']}; {how['unresolved']} unresolved)",
            file=sys.stderr,
        )
        print("\t".join([set_name, SOURCE_TAG, *members]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
