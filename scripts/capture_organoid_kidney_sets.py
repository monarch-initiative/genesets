#!/usr/bin/env python3
"""Capture human kidney-organoid gene sets (Lassé et al. 2023) as NAM gene sets.

Source: Lassé M, El Saghir J, Berthier CC, et al. "An integrated organoid omics map
extends modeling potential of kidney disease." Nat Commun 14:4747 (2023),
PMID:37580326, doi:10.1038/s41467-023-39740-7 (open access, CC BY 4.0).
Membership comes from Supplementary Data 4
(``41467_2023_39740_MOESM4_ESM.xlsx``).

These are New Approach Methodology (NAM) gene sets: a human iPSC-derived in vitro
model standing in for animal testing. Five sets are written, one GMT row each, for
``curation/genesets/lit_members.gmt``:

* ``ORGANOID_KIDNEY_TNFA_RESPONSE`` -- sheet ``ST10_322_prot_tnfa_sig``, the 322
  proteins responding to the TNF-alpha cytokine stressor: the exposure-response
  set.
* ``ORGANOID_KIDNEY_PODOCYTE`` and ``ORGANOID_KIDNEY_PROXIMAL_TUBULAR`` -- the
  ON-TARGET nephron clusters of sheet ``ST4_org_cell_types_scRNA_Seq``.
* ``ORGANOID_KIDNEY_OFFTARGET_NEURAL`` and ``ORGANOID_KIDNEY_OFFTARGET_MUSCLE`` --
  the OFF-TARGET clusters of the same sheet: neural and striated-muscle
  populations that a nephron differentiation protocol was not meant to produce.
  Off-target cells are the best-known failure mode of organoid NAMs, so the gold
  standard carries the artifact explicitly and not only the intended biology.

Cell-type markers are kept at adjusted p < 0.05 and avg_log2FC > 0.25. All symbols
are normalised to approved HGNC symbols from a pinned monthly release, mapping an
unmatched name through a unique alias or previous symbol; names matching neither
are reported, not guessed.

Four entries of the proximal-tubular sheet are Excel date serials (five digits)
rather than gene symbols -- the familiar corruption of SEPT- and MARCH-family names
by spreadsheet autoformatting. They are dropped and reported, since the original
identity cannot be recovered from the serial alone.

Run from the repository root:

    uv run --with openpyxl python scripts/capture_organoid_kidney_sets.py \
        --xlsx 41467_2023_39740_MOESM4_ESM.xlsx \
        --hgnc hgnc_complete_set_2026-12-01.txt
"""

from __future__ import annotations

import argparse
import collections
import csv
import re
import sys

REFERENCE = "PMID37580326"
EXCEL_DATE = re.compile(r"^\d{5}$")

# Sheet key -> gene set name. 'tnfa' is the TNF-alpha table; the rest are
# cluster_cell_type values of the single-cell marker sheet.
SETS = {
    "tnfa": "ORGANOID_KIDNEY_TNFA_RESPONSE",
    "Maturing podocyte": "ORGANOID_KIDNEY_PODOCYTE",
    "Proximal tubular": "ORGANOID_KIDNEY_PROXIMAL_TUBULAR",
    "Neural-1": "ORGANOID_KIDNEY_OFFTARGET_NEURAL",
    "Muscle": "ORGANOID_KIDNEY_OFFTARGET_MUSCLE",
}


def load_hgnc(path: str) -> tuple[set[str], dict[str, str]]:
    """Approved symbols, and a map from unambiguous alias/previous symbol to it."""
    approved: set[str] = set()
    other: dict[str, set[str]] = collections.defaultdict(set)
    with open(path, newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row["status"] != "Approved":
                continue
            approved.add(row["symbol"])
            for field in ("alias_symbol", "prev_symbol"):
                for name in (row[field] or "").split("|"):
                    if name.strip():
                        other[name.strip()].add(row["symbol"])
    unambiguous = {k: next(iter(v)) for k, v in other.items()
                   if len(v) == 1 and k not in approved}
    return approved, unambiguous


def read_sheets(xlsx: str) -> dict[str, list[str]]:
    import openpyxl
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)

    ws = wb["ST10_322_prot_tnfa_sig"]
    rows = list(ws.iter_rows(values_only=True))
    hdr = [str(c) if c is not None else "" for c in rows[0]]
    gi = hdr.index("gene_first")
    tnfa = [str(r[gi]).strip() for r in rows[1:] if r and r[gi]]
    tnfa_blank = sum(1 for r in rows[1:] if not r or not r[gi])
    print(f"ST10: {len(rows) - 1} rows -> {len(tnfa)} protein rows "
          f"({tnfa_blank} with an empty gene_first)", file=sys.stderr)
    out: dict[str, list[str]] = {"tnfa": tnfa}

    ws = wb["ST4_org_cell_types_scRNA_Seq"]
    rows = list(ws.iter_rows(values_only=True))
    hdr = [str(c) if c is not None else "" for c in rows[0]]
    gi, ci = hdr.index("gene"), hdr.index("cluster_cell_type")
    pi, fi = hdr.index("p_val_adj"), hdr.index("avg_log2fc")
    clusters: dict[str, list[str]] = collections.defaultdict(list)
    blank, unparsed = 0, 0
    for r in rows[1:]:
        if not r or r[gi] is None or r[ci] is None:
            blank += 1
            continue
        # A statistic that is not a number is a defect in the sheet, not a row to
        # drop quietly: count it and report it below, as with the Excel date serials.
        try:
            padj, lfc = float(r[pi]), float(r[fi])
        except (TypeError, ValueError):
            unparsed += 1
            continue
        if padj < 0.05 and lfc > 0.25:
            clusters[str(r[ci]).strip()].append(str(r[gi]).strip())
    kept = sum(len(v) for v in clusters.values())
    print(f"ST4: {len(rows) - 1} rows -> {kept} marker rows at p_val_adj < 0.05 and "
          f"avg_log2FC > 0.25 ({blank} rows with no gene or cluster, {unparsed} with an "
          f"unparseable p_val_adj or avg_log2fc)", file=sys.stderr)
    out.update(clusters)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--xlsx", required=True, help="Supplementary Data 4 of PMID:37580326")
    parser.add_argument("--hgnc", required=True, help="Pinned HGNC complete set TSV")
    args = parser.parse_args()

    approved, alias = load_hgnc(args.hgnc)
    sheets = read_sheets(args.xlsx)
    print(f"HGNC: {len(approved)} approved symbols, {len(alias)} unambiguous aliases",
          file=sys.stderr)

    for key, name in SETS.items():
        raw = sheets[key]
        kept, excel, unmapped, via_alias = [], [], [], 0
        for gene in raw:
            if EXCEL_DATE.match(gene):
                excel.append(gene)
            elif gene in approved:
                kept.append(gene)
            elif gene in alias:
                kept.append(alias[gene])
                via_alias += 1
            else:
                unmapped.append(gene)
        members = sorted(set(kept))
        print(f"{name}: {len(raw)} rows -> {len(members)} HGNC symbols "
              f"(alias-mapped {via_alias}, excel-date serials {len(excel)}, "
              f"unmatched {len(unmapped)})", file=sys.stderr)
        if excel:
            print(f"    dropped Excel date serials: {sorted(set(excel))}", file=sys.stderr)
        if unmapped:
            print(f"    unmatched names: {sorted(set(unmapped))[:10]}", file=sys.stderr)
        print("\t".join([name, f"curated_literature_membership:{REFERENCE}", *members]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
