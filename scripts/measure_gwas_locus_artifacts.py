#!/usr/bin/env python3
"""Measure the two GWAS-specific artifact causes for a curated gene set.

Why this exists
---------------
A gene set built from genetic association carries two biases that make GO
enrichment misleading in ways the other `artifact_cause` values do not name:

* **Locus structure.** Variant-to-gene mapping is positional, so one associated
  SNP pulls in every gene near it. A GO term whose carriers all sit in one
  interval is ONE observation reported as many -- an LD block, a histone or
  olfactory-receptor cluster, the MHC. Fisher's exact test counts them as
  independent and returns an extreme p-value for a single finding.
* **Gene length.** Longer genes contain more SNPs (and more coding sequence for
  a rare-variant filter to hit), so they enter association sets more often by
  chance. GO terms loaded with long genes -- synapse, cell adhesion, ion
  channels -- enrich for almost any trait.

For each (set, term) this prints:

* ``carriers``  -- the set's members annotated to the term or any descendant.
* ``loci``      -- how many independent intervals they occupy, merging carriers
  whose gene bodies lie within ``--window`` bp of each other on one chromosome.
  Also the share in the single largest interval, which is the figure that
  matters: 17 carriers in 1 locus is one finding.
* ``length``    -- the carriers' median gene-body length against the median over
  the set's own mappable members, as a ratio, with a Mann-Whitney U p-value.
  The background is the SET, not the genome: the question is whether this term
  is long-gene-driven relative to the rest of the same list.

Coordinates come from the Ensembl REST API (GRCh38) and are cached in a TSV, so
a rerun needs no network. Gene-body length is used rather than CDS length
because the SNP-density bias follows the genomic footprint; for a coding-variant
set this understates the effect on short-CDS/long-intron genes, which is noted
where it matters.

Neither measurement is a verdict on its own. A term can occupy one locus and
still be real biology (the locus may be the mechanism); what the measurement
settles is whether the ENRICHMENT STATISTIC is supported by as many independent
observations as its p-value claims.

CAVEAT, and it cuts against this script's own length test. The Mann-Whitney p
treats the carriers as independent draws, which is exactly the assumption the
locus measurement exists to refute. For a term whose carriers sit in one
interval -- a histone or olfactory-receptor cluster -- the length p is inflated
in the same way a Fisher p is, because tandem paralogs have correlated lengths
as well as correlated positions. Read the length p only for terms the locus
measurement shows are spread over many loci, and quote the ratio rather than
the p where they are not. The two measurements are not independent of each
other and the locus one is the more reliable.

Example invocation. `--gene-terms`, `--closure` and `--labels` come from an
enrichment run's output directory in genesets-rs (`gene_terms.tsv`,
`closure.tsv`, `terms.tsv`); `--coord-cache` may be the committed
`curation/coords/gwas_gene_coords_grch38.tsv`, which already holds every gene
in the sets measured so far, so a rerun over those needs no network:

    uv run python scripts/measure_gwas_locus_artifacts.py \
      --gmt curation/genesets/lit_members.gmt \
      --set REHMAN_2025_MDD_SLEEP_DURATION_SHARED_LOCI \
      --terms GO:0000786 GO:0030527 GO:0031507 GO:0002376 \
      --gene-terms <eval>/all/gene_terms.tsv \
      --closure <eval>/closure.tsv --labels <eval>/terms.tsv \
      --coord-cache curation/coords/gwas_gene_coords_grch38.tsv

A symbol absent from the cache is fetched from Ensembl and appended, so the
cache grows as new sets are measured and should be committed with them.
"""

from __future__ import annotations

import argparse
import collections
import json
import math
import os
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ENSEMBL = "https://rest.ensembl.org/lookup/symbol/homo_sapiens"


def read_cache(path: str) -> dict[str, tuple[str, int, int]]:
    out: dict[str, tuple[str, int, int]] = {}
    if not path or not os.path.exists(path):
        return out
    with open(path) as handle:
        next(handle, None)
        for line in handle:
            f = line.rstrip("\n").split("\t")
            if len(f) >= 4 and f[1]:
                out[f[0]] = (f[1], int(f[2]), int(f[3]))
            elif len(f) >= 2:
                out[f[0]] = ("", 0, 0)  # looked up, genuinely absent
    return out


def write_cache(path: str, coords: dict[str, tuple[str, int, int]]) -> None:
    with open(path, "w") as handle:
        handle.write("symbol\tchrom\tstart\tend\n")
        for sym in sorted(coords):
            c, s, e = coords[sym]
            handle.write(f"{sym}\t{c}\t{s}\t{e}\n")


def fetch_coords(symbols, cache, cache_path, pause=0.1):
    """Fill `cache` for any symbol it lacks, from Ensembl. Returns the cache."""
    missing = [s for s in symbols if s not in cache]
    for i, sym in enumerate(missing, 1):
        url = f"{ENSEMBL}/{urllib.parse.quote(sym)}?content-type=application/json"
        try:
            with urllib.request.urlopen(url, timeout=30) as resp:
                d = json.load(resp)
            cache[sym] = (str(d["seq_region_name"]), int(d["start"]), int(d["end"]))
        except urllib.error.HTTPError as exc:
            if exc.code != 400:  # 400 = no such symbol, which is an answer
                raise
            cache[sym] = ("", 0, 0)
        if i % 25 == 0:
            print(f"    ... {i}/{len(missing)} symbols fetched", file=sys.stderr)
            write_cache(cache_path, cache)
        time.sleep(pause)
    if missing:
        write_cache(cache_path, cache)
    return cache


def merge_loci(genes, coords, window):
    """Group genes into intervals, merging those within `window` bp on a chromosome.

    Returns a list of (chrom, start, end, [symbols]) sorted by descending size.
    Genes with no coordinate are excluded and reported separately by the caller.
    """
    by_chrom = collections.defaultdict(list)
    for g in genes:
        c, s, e = coords.get(g, ("", 0, 0))
        if c:
            by_chrom[c].append((s, e, g))
    loci = []
    for chrom, entries in by_chrom.items():
        entries.sort()
        cur_s, cur_e, members = entries[0][0], entries[0][1], [entries[0][2]]
        for s, e, g in entries[1:]:
            if s - cur_e <= window:
                cur_e = max(cur_e, e)
                members.append(g)
            else:
                loci.append((chrom, cur_s, cur_e, members))
                cur_s, cur_e, members = s, e, [g]
        loci.append((chrom, cur_s, cur_e, members))
    loci.sort(key=lambda l: -len(l[3]))
    return loci


def mann_whitney_u(a, b):
    """Two-sided Mann-Whitney U p-value by normal approximation with tie correction.

    Written out rather than imported so the script has no SciPy dependency, in
    keeping with the other capture scripts here. Returns nan when either group
    is empty or the combined n is too small for the approximation.
    """
    n1, n2 = len(a), len(b)
    if n1 == 0 or n2 == 0 or n1 + n2 < 8:
        return float("nan")
    combined = sorted([(v, 0) for v in a] + [(v, 1) for v in b])
    ranks, i, tie_term = {}, 0, 0.0
    flat = [v for v, _ in combined]
    while i < len(flat):
        j = i
        while j + 1 < len(flat) and flat[j + 1] == flat[i]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[k] = avg
        t = j - i + 1
        if t > 1:
            tie_term += t ** 3 - t
        i = j + 1
    r1 = sum(ranks[k] for k, (_, grp) in enumerate(combined) if grp == 0)
    u1 = r1 - n1 * (n1 + 1) / 2.0
    n = n1 + n2
    mu = n1 * n2 / 2.0
    var = n1 * n2 * ((n + 1) - tie_term / (n * (n - 1))) / 12.0
    if var <= 0:
        return float("nan")
    z = (abs(u1 - mu) - 0.5) / var ** 0.5
    return math.erfc(z / math.sqrt(2))  # two-sided normal tail


def read_gmt(path, wanted):
    with open(path) as handle:
        for line in handle:
            f = line.rstrip("\n").split("\t")
            if f and f[0] == wanted:
                return f[2:]
    raise SystemExit(f"{wanted} not found in {path}")


def read_closure(path):
    """term -> set of ancestors (reflexive), from the eval's closure.tsv."""
    anc = collections.defaultdict(set)
    with open(path) as handle:
        header = next(handle).rstrip("\n").split("\t")
        ti = header.index("term_id") if "term_id" in header else header.index("child")
        ai = (header.index("ancestor_id") if "ancestor_id" in header
              else header.index("ancestor"))
        for line in handle:
            f = line.rstrip("\n").split("\t")
            anc[f[ti]].add(f[ai])
    return anc


def read_gene_terms(path):
    """gene symbol -> set of directly annotated GO terms."""
    out = collections.defaultdict(set)
    with open(path) as handle:
        header = next(handle).rstrip("\n").split("\t")
        gi = header.index("gene") if "gene" in header else header.index("gene_id")
        ti = header.index("term_id")
        for line in handle:
            f = line.rstrip("\n").split("\t")
            out[f[gi]].add(f[ti])
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gmt", required=True, help="GMT holding the set's membership")
    ap.add_argument("--set", required=True, help="set name, the GMT's first column")
    ap.add_argument("--terms", required=True, nargs="+", help="GO ids to measure")
    ap.add_argument("--gene-terms", required=True,
                    help="gene_terms.tsv from the eval (gene_id, term_id)")
    ap.add_argument("--closure", required=True, help="closure.tsv (child, ancestor)")
    ap.add_argument("--coord-cache", required=True,
                    help="TSV cache of Ensembl coordinates; created if absent")
    ap.add_argument("--window", type=int, default=1_000_000,
                    help="bp gap below which two carriers count as one locus "
                         "(default 1 Mb, the scale of a typical GWAS LD block)")
    ap.add_argument("--labels", help="terms.tsv for term names")
    args = ap.parse_args()

    members = read_gmt(args.gmt, args.set)
    anc = read_closure(args.closure)
    direct = read_gene_terms(args.gene_terms)
    labels = {}
    if args.labels:
        with open(args.labels) as handle:
            next(handle, None)
            for line in handle:
                f = line.rstrip("\n").split("\t")
                if len(f) >= 2:
                    labels[f[0]] = f[1]

    for t in args.terms:
        if t not in anc.get(t, ()):
            raise SystemExit(
                f"{t} is not its own ancestor in {args.closure}: the closure is not "
                "reflexive, so carrier counts here would miss direct annotations. "
                "Refusing to report numbers from it.")

    print(f"{args.set}: {len(members)} members", file=sys.stderr)
    cache = read_cache(args.coord_cache)
    print(f"  coordinate cache: {len(cache)} symbols", file=sys.stderr)
    fetch_coords(members, cache, args.coord_cache)

    placed = [g for g in members if cache.get(g, ("", 0, 0))[0]]
    unplaced = [g for g in members if not cache.get(g, ("", 0, 0))[0]]
    bg_len = [cache[g][2] - cache[g][1] for g in placed]
    print(f"  {len(placed)} members placed on GRCh38, {len(unplaced)} not"
          + (f" ({', '.join(sorted(unplaced)[:8])}"
             + (", ..." if len(unplaced) > 8 else "") + ")" if unplaced else ""),
          file=sys.stderr)
    print(f"  set background gene-body length: median "
          f"{statistics.median(bg_len)/1000:.0f} kb over {len(bg_len)} genes",
          file=sys.stderr)

    for term in args.terms:
        carriers = sorted(g for g in members
                          if any(term in anc.get(d, ()) for d in direct.get(g, ())))
        name = labels.get(term, "")
        print(f"\n  {term} {name}: {len(carriers)} carriers of {len(members)} members")
        if not carriers:
            print("    no carriers in this membership -- nothing to measure")
            continue
        print(f"    carriers: {', '.join(carriers)}")

        loci = merge_loci(carriers, cache, args.window)
        n_placed = sum(len(l[3]) for l in loci)
        if not loci:
            print("    LOCUS: no carrier has a coordinate; cannot measure")
        else:
            top = loci[0]
            span = (top[2] - top[1]) / 1e6
            print(f"    LOCUS: {len(loci)} independent loci over {n_placed} placed "
                  f"carriers (window {args.window/1e6:.1f} Mb); largest holds "
                  f"{len(top[3])}/{n_placed} "
                  f"({100*len(top[3])/n_placed:.0f}%) on chr{top[0]} "
                  f"{top[1]/1e6:.2f}-{top[2]/1e6:.2f} Mb ({span:.2f} Mb)")
            for chrom, s, e, mem in loci[:4]:
                print(f"        chr{chrom}:{s/1e6:.2f}-{e/1e6:.2f} Mb  "
                      f"{len(mem)} gene(s): {', '.join(sorted(mem))}")

        carrier_set = set(carriers)
        lens = [cache[g][2] - cache[g][1] for g in carriers if cache.get(g, ("", 0, 0))[0]]
        others = [cache[g][2] - cache[g][1] for g in placed if g not in carrier_set]
        if lens and others:
            ratio = statistics.median(lens) / statistics.median(others)
            p = mann_whitney_u(lens, others)
            shown = "n/a" if p != p else ("p<0.001" if p < 0.001 else f"p={p:.3f}")
            print(f"    LENGTH: carrier median {statistics.median(lens)/1000:.0f} kb vs "
                  f"{statistics.median(others)/1000:.0f} kb for the set's other "
                  f"{len(others)} placed members, ratio {ratio:.2f}x, "
                  f"Mann-Whitney {shown}")
        elif lens:
            print(f"    LENGTH: every placed member carries this term; no within-set "
                  f"comparison is possible")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
