"""Recompute the numbers quoted by the `recheck` blocks in curation/studies/.

    uv run python scripts/recheck_studies.py            # every study
    uv run python scripts/recheck_studies.py PMID:15516835

One function per study. Each downloads the paper's own deposited data (cached in
.cache/rechecks/) and prints the figures its record quotes, so a reader can
check a finding without trusting whoever wrote it.
"""

from __future__ import annotations

import csv
import gzip
import io
import json
import sys
import urllib.request
import zipfile
from collections import defaultdict
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from math import comb, exp, lgamma, log2
from pathlib import Path
from statistics import mean, median

import openpyxl
import xlrd

CACHE = Path(".cache/rechecks")
PMC = "https://pmc-oa-opendata.s3.amazonaws.com"
GO_RELEASE = "https://release.geneontology.org/2026-08-05"
MSIGDB_SET = "https://www.gsea-msigdb.org/gsea/msigdb/human/download_geneset.jsp?geneSetName={}&fileType=json"
SOURCES = {
    "gse837": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSEnnn/GSE837/matrix/GSE837_series_matrix.txt.gz",
    "u95": "https://data.broadinstitute.org/gsea-msigdb/msigdb/annotations/human/Human_AFFY_HG_U95_MSigDB.v2026.2.Hs.chip",
    "pgf_dn": MSIGDB_SET.format("PGF_UP.V1_DN"),
    "pgf_up": MSIGDB_SET.format("PGF_UP.V1_UP"),
    "kidder": f"{PMC}/PMC13204277.1/brainsci-16-00521-s001.zip",
    "kin_expression": f"{PMC}/PMC6198379.1/12864_2018_5146_MOESM2_ESM.xlsx",
    "kin_go": f"{PMC}/PMC6198379.1/12864_2018_5146_MOESM3_ESM.xlsx",
    "kin_clusters": f"{PMC}/PMC6198379.1/12864_2018_5146_MOESM5_ESM.xlsx",
    "zhen": f"{PMC}/PMC13665701.1/IRNF_A_2729639_SM5892.xlsx",
    "retina_terms": f"{PMC}/PMC13193212.1/iovs-67-5-44_s002.xlsx",
    "durante": f"{PMC}/PMC7065961.1/NIHMS1548185-supplement-Sup_Tables.xlsx",
    "aizarani_markers": f"{PMC}/PMC6687507.1/EMS83302-supplement-Suppl_Data_Table_1.xls",
    "aizarani_clusters": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE124nnn/GSE124395/suppl/GSE124395_clusterpartition.txt.gz",
    "lake_clusters": f"{PMC}/PMC6597610.1/41467_2019_10861_MOESM8_ESM.xlsx",
    "sokhi_ipa": f"{PMC}/PMC3797080.1/pone.0076284.s011.xlsx",
    "baselet_go": f"{PMC}/PMC5404649.1/DataSheet2.XLSX",
    "u133": "https://data.broadinstitute.org/gsea-msigdb/msigdb/annotations/human/Human_AFFY_HG_U133_MSigDB.v2026.2.Hs.chip",
    "gse29618": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE29nnn/GSE29618/matrix/GSE29618_series_matrix.txt.gz",
    "gse17974": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE17nnn/GSE17974/suppl/GSE17974_probesetlevel_normalized_data.txt.gz",
    "go": f"{GO_RELEASE}/ontology/go-basic.obo",
    "dicty_gaf": f"{GO_RELEASE}/annotations/gaf/DICDI-mod.gaf.gz",
}


ARMS = {"UP": 1, "DN": -1}
FLU_SETS = {
    cell: {arm: f"GSE29618_LAIV_VS_TIV_FLU_VACCINE_DAY7_{name}_{arm}" for arm in ARMS}
    for cell, name in (("Bcells", "BCELL"), ("mDC", "MDC"), ("Monocytes", "MONOCYTE"), ("pDC", "PDC"))
}
IL4_SETS = {
    hours: {arm: f"GSE17974_CTRL_VS_ACT_IL4_AND_ANTI_IL12_{hours}H_CD4_TCELL_{arm}" for arm in ARMS}
    for hours in (6, 12, 24, 72)
}
SOURCES |= {
    name: MSIGDB_SET.format(name) for sets in (FLU_SETS, IL4_SETS) for arms in sets.values() for name in arms.values()
}


def fetch(*names: str) -> list[bytes]:
    """The named sources, downloaded in parallel on first use."""

    def one(name: str) -> bytes:
        path = CACHE / name
        if not path.exists():
            request = urllib.request.Request(SOURCES[name], headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(request, timeout=120) as response:
                content = response.read()
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
        return path.read_bytes()

    with ThreadPoolExecutor(4) as pool:
        return list(pool.map(one, names))


def benjamini_hochberg(p_values: list[float]) -> list[float]:
    order = sorted(range(len(p_values)), key=p_values.__getitem__)
    adjusted, running = [0.0] * len(p_values), 1.0
    for rank in range(len(order), 0, -1):
        i = order[rank - 1]
        running = min(running, p_values[i] * len(order) / rank)
        adjusted[i] = running
    return adjusted


def binomial_p(k: int, n: int, p: float) -> float:
    """Two-sided exact binomial test, summing outcomes no likelier than k."""
    density = [comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(n + 1)]
    return min(1.0, sum(d for d in density if d <= density[k] * (1 + 1e-7)))


def fisher_p(k: int, term: int, query: int, universe: int) -> float:
    """One-sided over-representation p."""

    def log_comb(a: int, b: int) -> float:
        return lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1)

    total = log_comb(universe, query)
    return sum(
        exp(log_comb(term, i) + log_comb(universe - term, query - i) - total)
        for i in range(k, min(term, query) + 1)
    )


def set_genes(name: str) -> set[str]:
    """The human symbols of an MSigDB set."""
    (content,) = fetch(name)
    (entry,) = json.loads(content).values()
    return set(entry["geneSymbols"])


def best_probes(members: set[str], symbol: dict[str, str], change: Callable[[str], float]) -> list[str]:
    """For each member gene, the probe with the largest change."""
    best: dict[str, str] = {}
    for probe, gene in symbol.items():
        if gene in members and (gene not in best or change(probe) > change(best[gene])):
            best[gene] = probe
    return list(best.values())


def pgf_donor_sex() -> None:
    """GSE837: is MSigDB's PGF set a PlGF response or a difference between donors?"""
    matrix, chip, dn, up = fetch("gse837", "u95", "pgf_dn", "pgf_up")
    symbol = {row[0]: row[1] for row in csv.reader(io.StringIO(chip.decode()), delimiter="\t")}
    probes: dict[str, list[float]] = {}
    in_table = False
    for row in csv.reader(io.StringIO(gzip.decompress(matrix).decode()), delimiter="\t"):
        if not row:
            continue
        if row[0] == "!Sample_title":
            # "#19 (isolate V rich media control)": the arrays are not in numeric order.
            column = {int(title.split()[0][1:]): i for i, title in enumerate(row[1:])}
        elif row[0] == "ID_REF":
            in_table = True
        elif row[0].startswith("!series_matrix_table_end"):
            break
        elif in_table:
            probes[row[0]] = [float(value) for value in row[1:]]

    plgf, matched = [20, 22, 24, 26, 28, 30], [19, 21, 23, 25, 27, 29]
    vegf_controls, untreated = [1, 3, 5, 7, 9, 11, 13, 15, 17], [31, 32, 33]
    controls = matched + vegf_controls + untreated
    rps4y1 = probes["41214_at"]
    for label, arrays in (("PlGF", plgf), ("matched controls", matched), ("all controls", controls)):
        print(f"  arrays from male donors, {label}: {sum(rps4y1[column[a]] > 500 for a in arrays)}/{len(arrays)}")

    logged = {probe: [log2(max(value, 16)) for value in values] for probe, values in probes.items()}

    def shift(probe: str, treated: list[int], control: list[int]) -> float:
        values = logged[probe]
        return mean(values[column[a]] for a in treated) - mean(values[column[a]] for a in control)

    for label, content, sign in (("DN", dn, -1), ("UP", up, 1)):
        (members,) = (set(entry["geneSymbols"]) for entry in json.loads(content).values())
        print(f"  {label}: sex-linked members {sorted(members & {'XIST', 'DDX3Y', 'RPS4Y1', 'TMSB4Y', 'USP9Y', 'KDM5D'})}")
        best: dict[str, str] = {}
        for probe in logged:
            gene = symbol.get(probe)
            if gene in members:
                pooled = sign * shift(probe, plgf, controls)
                if gene not in best or pooled > sign * shift(best[gene], plgf, controls):
                    best[gene] = probe
        pooled = median(sign * shift(p, plgf, controls) for p in best.values())
        paired = median(sign * shift(p, plgf, matched) for p in best.values())
        print(f"  {label}: median log2 change, {len(best)} genes: {pooled:.2f} against all controls, "
              f"{paired:.2f} against the same donors' controls")
        for name, control in (("matched controls", matched), ("PlGF and VEGF controls pooled", matched + vegf_controls)):
            top: list[str] = []
            for probe in sorted(logged, key=lambda p: -sign * shift(p, plgf, control)):
                gene = symbol.get(probe)
                if gene and gene not in top:
                    top.append(gene)
                if len(top) == 200:
                    break
            print(f"  {label}: top 200 by difference of means with {name}: {len(set(top) & members)} of {len(members)} members")


def kidder_common_variants() -> None:
    """Kidder 2026: how common are the shared variants, and what do the binomial tests compare?"""
    (archive,) = fetch("kidder")
    with zipfile.ZipFile(io.BytesIO(archive)) as supplement:
        sheet = openpyxl.load_workbook(io.BytesIO(supplement.read("TableS4.xlsx")), read_only=True).worksheets[0]
        rows = list(sheet.iter_rows(values_only=True))
        table_s11 = openpyxl.load_workbook(io.BytesIO(supplement.read("TableS11.xlsx")), read_only=True).worksheets[0]
        reported = {row[5] for row in table_s11.iter_rows(min_row=4, values_only=True) if row[0]}
    variants = [dict(zip(rows[2], row)) for row in rows[3:] if row[0]]
    frequency = [v["FREQ.GNOMAD"] for v in variants if isinstance(v["FREQ.GNOMAD"], float | int)]
    print(f"  {len(variants)} variants, {len(frequency)} with a gnomAD allele frequency: "
          f"min {min(frequency):.2f}, median {median(frequency):.2f}, {sum(f >= 0.3 for f in frequency)} at 0.30 or more")

    for label, freq, p_column in (
        ("gnomAD", "FREQ.GNOMAD", "UNADJUSTED.PVAL.EXACT.BINOMIAL.TEST.GNOMAD"),
        ("Epi25", "FREQ.GGE", "UNADJUSTED.PVAL.EXACT.BINOMIAL.TEST.GGE.REF"),
    ):
        # Two variants list several alternate alleles ("2,6"), so their allele count is ambiguous.
        usable = [v for v in variants if isinstance(v[freq], float | int) and isinstance(v["ALTERNATE.ALLELE.COUNTS"], int)]
        same = sum(
            abs(binomial_p(v["N.SAMPLES"], 10, v[freq]) - v[p_column]) <= 1e-3 * v[p_column] for v in usable
        )
        print(f"  {label}: {same} of {len(usable)} printed p-values equal carriers out of 10 patients against the allele frequency")
        raw = [binomial_p(v["ALTERNATE.ALLELE.COUNTS"], v["ALLELE.NUMBER"], v[freq]) for v in usable]
        kept = [v["GENE"] for v, q in zip(usable, benjamini_hochberg(raw)) if q < 0.05]
        print(f"  {label}: alleles against allele frequency, FDR < 0.05: {kept}")
        if label == "Epi25":
            for v, p, q in zip(usable, raw, benjamini_hochberg(raw)):
                if v["GENE"] in reported:
                    print(f"    Table S11 {v['GENE']}: {v['ALTERNATE.ALLELE.COUNTS']}/{v['ALLELE.NUMBER']} alleles, "
                          f"Epi25 {v[freq]:.3f}, gnomAD {v['FREQ.GNOMAD']:.3f}, p {p:.2g}, FDR {q:.2g}")


def kin_go_correction() -> None:
    """Kin 2018: which reported GO terms survive correction, and a background of tested genes?"""
    go_tables, expression, clusters, obo, gaf = fetch("kin_go", "kin_expression", "kin_clusters", "go", "dicty_gaf")
    tables = openpyxl.load_workbook(io.BytesIO(go_tables), read_only=True)
    shown = ("small GTPase mediated", "taxis", "GTP binding", "positive regulation of proteasomal ubiquitin-dependent",
             "extracellular matrix org", "autophagosome assembly", "pre-autophagosomal structure", "macroautophagy",
             "cell adhesion", "carbohydrate metabolic process", "lipid binding", "actin cytoskeleton", "macropinocytosis")
    for sheet in tables.worksheets[1:]:
        rows = [row for row in sheet.iter_rows(min_row=2, values_only=True) if row[0]]
        p_values = [float(str(row[5]).replace("<", "")) for row in rows]
        adjusted = benjamini_hochberg(p_values)
        print(f"  {sheet.title}: {len(rows)} terms, {sum(p < 0.01 for p in p_values)} at raw p < 0.01, "
              f"{sum(q < 0.05 for q in adjusted)} at FDR < 0.05")
        for row, p, q in zip(rows, p_values, adjusted):
            if p < 0.01 and row[1].startswith(shown):
                print(f"    {row[0]} {row[1]}: p {p:.2g}, FDR {q:.2g}")

    parents: dict[str, set[str]] = defaultdict(set)
    for line in obo.decode().split("[Typedef]")[0].splitlines():
        if line.startswith("id: GO:"):
            term = line[4:]
        elif line.startswith("is_a: "):
            parents[term].add(line[6:16])
        elif line.startswith("relationship: part_of "):
            parents[term].add(line[22:32])
    closure: dict[str, set[str]] = {}

    def ancestors(term: str) -> set[str]:
        if term not in closure:
            closure[term] = {term}.union(*(ancestors(parent) for parent in parents[term]))
        return closure[term]

    annotated: dict[str, set[str]] = defaultdict(set)
    for line in gzip.decompress(gaf).decode().splitlines():
        if line.startswith("!"):
            continue
        columns = line.split("\t")
        if columns[8] == "P" and columns[6] != "ND" and "NOT" not in columns[3]:
            for key in {columns[1], columns[2], *columns[10].split("|")}:
                annotated[key] |= ancestors(columns[4])

    def genes(content: bytes, sheet: str) -> dict[str, set[str]]:
        rows = openpyxl.load_workbook(io.BytesIO(content), read_only=True)[sheet].iter_rows(min_row=2, values_only=True)
        found = {row[0]: annotated.get(row[0]) or annotated.get(row[1]) for row in rows if row[0]}
        return {gene: terms for gene, terms in found.items() if terms}

    def ids(content: bytes, sheet: str) -> set[str]:
        rows = openpyxl.load_workbook(io.BytesIO(content), read_only=True)[sheet].iter_rows(min_row=2, values_only=True)
        return {row[0] for row in rows if row[0]}

    print(f"  {len(ids(expression, 'edgeR_results'))} of {len(ids(expression, 'TPM'))} genes were tested for expression")
    for prefix, sheet in (("cup", "Cup"), ("st", "Stalk"), ("sp", "Spore"), ("veg", "Vegetative")):
        carriers = {
            gene.strip()
            for aspect in ("BP", "MF", "CC")
            for row in tables[f"{prefix}_{aspect}"].iter_rows(min_row=2, values_only=True)
            for gene in str(row[9] or "").split(";")
            if gene.strip()
        }
        print(f"  {sheet}: {len(carriers & ids(clusters, sheet))} of {len(carriers)} carriers in the GO tables are in the deposited list")

    all_genes, tested = genes(expression, "TPM"), genes(expression, "edgeR_results")
    for sheet, term, label in (
        ("Cup", "GO:0007264", "small GTPase-mediated signal transduction"),
        ("Stalk", "GO:0030198", "extracellular matrix organization"),
        ("Stalk", "GO:0000045", "autophagosome assembly"),
    ):
        members = genes(clusters, sheet)
        for name, background in (("all annotated genes", all_genes), ("genes tested for expression", tested)):
            query = [gene for gene in members if gene in background]
            carriers = sum(term in background[gene] for gene in query)
            total = sum(term in terms for terms in background.values())
            n_terms = len(set().union(*background.values()))
            p = fisher_p(carriers, total, len(query), len(background))
            print(f"  {sheet}, {label}, background {name}: {carriers}/{len(query)} against {total}/{len(background)}, "
                  f"p {p:.2g}, Bonferroni over {n_terms} terms {min(1, p * n_terms):.2g}")


def nakaya_baseline() -> None:
    """GSE29618: is the day 7 difference between the vaccine groups already there on day 0?"""
    matrix, chip = fetch("gse29618", "u133")
    traits: list[list[str]] = []
    values: dict[str, list[float]] = {}
    in_table = False
    for row in csv.reader(io.StringIO(gzip.decompress(matrix).decode()), delimiter="\t"):
        if not row:
            continue
        if row[0] == "!Sample_characteristics_ch1":
            traits.append(row[1:])
        elif row[0] == "ID_REF":
            in_table = True
        elif row[0].startswith("!series_matrix_table_end"):
            break
        elif in_table:
            values[row[0]] = [float(value) for value in row[1:]]
    samples = [dict(trait.split(": ", 1) for trait in sample if ": " in trait) for sample in zip(*traits)]
    symbol = {row[0]: row[1] for row in csv.reader(io.StringIO(chip.decode()), delimiter="\t") if row[0] in values}
    for cell, sets in FLU_SETS.items():

        def difference(probe: str, day: str) -> float:
            groups: dict[bool, list[float]] = {True: [], False: []}
            for sample, value in zip(samples, values[probe]):
                if sample["cell type"] == cell and sample["time point"] == day:
                    groups["FluMist" in sample["vaccine"]].append(value)
            return mean(groups[True]) - mean(groups[False])

        for arm, sign in ARMS.items():
            probes = best_probes(set_genes(sets[arm]), symbol, lambda p: sign * difference(p, "Day7"))
            day7, day0 = ([sign * difference(p, day) for p in probes] for day in ("Day7", "Day0"))
            half = sum(before >= after / 2 for after, before in zip(day7, day0))
            # Noise on day 0 is as likely to point the other way, so this count is what noise alone would give.
            reverse = sum(before <= -after / 2 for after, before in zip(day7, day0))
            print(f"  {cell} {arm}: {len(probes)} genes, median LAIV minus TIV {median(day7):.2f} log2 on day 7 and "
                  f"{median(day0):.2f} on day 0; {half} show at least half of it on day 0, {reverse} as much in the other direction")


def elo_activation() -> None:
    """GSE17974: how much of the IL-4 sets' change does activation alone produce?"""
    table, chip = fetch("gse17974", "u133")
    symbols = {row[0]: row[1] for row in csv.reader(io.StringIO(chip.decode()), delimiter="\t")}
    _titles, header, *rows = (line.split("\t") for line in gzip.decompress(table).decode().splitlines())
    values = {row[0]: [float(value) for value in row[1:]] for row in rows if row[0] in symbols}
    symbol = {probe: symbols[probe] for probe in values}
    # GEO: these two samples were left out of the analysis for poor quality.
    discarded = {"Th0.4h.1", "Th2.6h.1"}
    for hours, sets in IL4_SETS.items():
        columns = {
            treatment: [i for i, name in enumerate(header[1:]) if name.startswith(f"{treatment}.{hours}h.") and name not in discarded]
            for treatment in ("Th0", "Th2")
        }

        def change(probe: str, treatment: str) -> float:
            return mean(values[probe][i] for i in columns[treatment])

        for arm, sign in ARMS.items():
            # The sets put resting cells first, so UP means lower after treatment.
            probes = best_probes(set_genes(sets[arm]), symbol, lambda p: -sign * change(p, "Th2"))
            il4, alone = ([-sign * change(p, treatment) for p in probes] for treatment in ("Th2", "Th0"))
            half = sum(a >= b / 2 for a, b in zip(alone, il4))
            print(f"  {hours} h {arm}: {len(probes)} genes, median change {median(il4):.2f} log2 with IL-4 and {median(alone):.2f} "
                  f"without; median IL-4 effect {median(b - a for a, b in zip(alone, il4)):.2f}; "
                  f"{half} reach at least half through activation alone")


def sheet_rows(content: bytes, sheet: str) -> list[tuple]:
    book = openpyxl.load_workbook(io.BytesIO(content), read_only=True, data_only=True)
    return list(book[sheet].iter_rows(values_only=True))


def zhen_fdr() -> None:
    """Zhen 2026: how many genes in each CRISPR list pass FDR 0.05?"""
    (tables,) = fetch("zhen")
    for screen, sheet in (("Adriamycin", "Table S1"), ("H2O2", "Table S2")):
        _title, header, *rows = sheet_rows(tables, sheet)
        genes = [dict(zip(header, row)) for row in rows if row[0] is not None]
        for side, label in (("neg", "depleted"), ("pos", "enriched")):
            listed = [g for g in genes if g["direction"] == side]
            passing = [(g["gene"], g["num"]) for g in listed if float(g[f"{side}|fdr"]) < 0.05]
            others = [float(g[f"{side}|fdr"]) for g in listed if float(g[f"{side}|fdr"]) >= 0.05]
            print(f"  {screen}, {label}: {len(listed)} genes, FDR < 0.05 (gene, guides): {passing}, lowest other FDR {min(others):.2f}")


def retina_adjusted_p() -> None:
    """Molinero-Sicilia 2026: are the GSEA p-values adjusted, and how many genes carry each term?"""
    (tables,) = fetch("retina_terms")
    for sheet in ("Table S11", "Table S12"):
        rows = [row for row in sheet_rows(tables, sheet)[3:] if row[1]]
        ratios = [round(float(row[6]) / float(row[4]), 3) for row in rows]
        print(f"  {sheet}: {len(rows)} terms, q-value / printed p-value (count): "
              f"{ {ratio: ratios.count(ratio) for ratio in sorted(set(ratios))} }, highest q {max(float(row[6]) for row in rows):.3f}")
    for sheet in ("Table S7", "Table S8"):
        rows = [row for row in sheet_rows(tables, sheet)[3:] if row[1]]
        print(f"  {sheet}: {sum(int(row[2]) <= 3 for row in rows)} of {len(rows)} terms rest on two or three genes")


def durante_donors() -> None:
    """Durante 2020: what share of each cluster comes from one of the four donors?"""
    (tables,) = fetch("durante")
    for cluster, *cells in sheet_rows(tables, "SI Table 2")[2:]:
        print(f"  {cluster}: {max(cells)} of {sum(cells)} cells ({max(cells) / sum(cells):.0%}) from one donor")


def aizarani_uncorrected() -> None:
    """Aizarani 2019: how many markers above twofold miss FDR 0.05, by cluster size?"""
    markers, partition = fetch("aizarani_markers", "aizarani_clusters")
    assigned = [int(line.split()[1]) for line in gzip.decompress(partition).decode().splitlines()[1:]]
    all_selected = all_missing = 0
    for sheet in xlrd.open_workbook(file_contents=markers).sheets():
        number = int(sheet.name.removeprefix("Cluster "))
        rows = [sheet.row_values(i) for i in range(1, sheet.nrows)]
        adjusted = [row[5] for row in rows if row[3] > 2]
        missing = sum(q >= 0.05 for q in adjusted)
        all_selected, all_missing = all_selected + len(adjusted), all_missing + missing
        print(f"  cluster {number}: {assigned.count(number)} cells, {len(adjusted)} markers above twofold, {missing} at FDR >= 0.05")
    print(f"  all clusters: {all_missing} of {all_selected} at FDR >= 0.05")


def lake_donors() -> None:
    """Lake 2019: what share of each cluster comes from one of the 15 individuals, and from dissociated tissue?"""
    (table,) = fetch("lake_clusters")
    rows = [[cell for cell in row if cell is not None] for row in sheet_rows(table, "Supplementary Data 6")]
    header = next(row for row in rows if row and row[0] == "Abbn")
    for row in rows:
        if len(row) == len(header) and row is not header:
            count = {name: int(value) for name, value in zip(header[2:], row[2:])}
            individuals = {name: count[name] for name in header[header.index("DissocTC") + 1 : header.index("Total")]}
            top = max(individuals, key=individuals.get)
            print(f"  cluster {row[1]} ({row[0]}): {individuals[top]} of {count['Total']} nuclei "
                  f"({individuals[top] / count['Total']:.0%}) from individual {top}, "
                  f"{(count['DissocPC'] + count['DissocTC']) / count['Total']:.0%} from dissociated tissue")


def sokhi_pathways() -> None:
    """Sokhi 2013: do the named IPA pathways survive correction over every pathway listed?"""
    (tables,) = fetch("sokhi_ipa")
    rows = sorted((10 ** -float(row[1]), row[0]) for row in sheet_rows(tables, "S1c")[2:] if row[0])
    adjusted = benjamini_hochberg([p for p, _name in rows])
    print(f"  {len(rows)} pathways listed, {sum(q < 0.05 for q in adjusted)} at FDR < 0.05")
    for (p, name), q in zip(rows, adjusted):
        if name.startswith(("EIF2 Sig", "Cholesterol Biosynthesis I", "Integrin Sig", "Mitochondrial Dys")):
            print(f"    {name}: p {p:.2g}, FDR {q:.2g}")


def baselet_p_values() -> None:
    """Baselet 2017: what do the deposited GO p-values look like one day after 2 Gy?"""
    (tables,) = fetch("baselet_go")
    for sheet in ("D1 2 Gy UP", "D1 2 Gy Down"):
        values = sorted(float(row[3]) for row in sheet_rows(tables, sheet)[1:] if row[0])
        print(f"  {sheet}: {len(values)} terms, printed -log10(p) from {values[0]:.2f} to {values[-1]:.2f}, {sum(v < 0 for v in values)} negative")


STUDIES = {
    "PMID:15516835": pgf_donor_sex,
    "PMID:20620947": elo_activation,
    "PMID:21743478": nakaya_baseline,
    "PMID:24143183": sokhi_pathways,
    "PMID:28487652": baselet_p_values,
    "PMID:30348074": kin_go_correction,
    "PMID:31249312": lake_donors,
    "PMID:31292543": aizarani_uncorrected,
    "PMID:32066986": durante_donors,
    "PMID:42149028": retina_adjusted_p,
    "PMID:42192833": kidder_common_variants,
    "PMID:42865039": zhen_fdr,
}

if __name__ == "__main__":
    for study in sys.argv[1:] or STUDIES:
        print(study)
        STUDIES[study]()
