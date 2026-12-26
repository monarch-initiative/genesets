#!/usr/bin/env python3
"""Capture mouse phenotype gene sets from MGI, with a circularity measure.

The sets are Mammalian Phenotype (MP) classes from MGI_GenePheno.rpt, which is
already resolved to one gene per row (checked: of 286,470 rows, 2 carry more
than one marker id, and those are dropped). Each set is the genes whose mutation
MGI records as showing that phenotype.

Why these classes. Each was chosen because GO enrichment on it should return a
MECHANISM rather than a restatement of how the set was built. "Diluted coat
color" does not name actin-based organelle transport; "situs inversus" does not
name axonemal dynein. Classes whose enrichment could only restate the selection
criterion are not captured: abnormal outer hair cell stereociliary bundle
morphology (MP:0004527, 39 genes) was examined and dropped for that reason, its
only non-ear terms being "cluster of actin-based cell projections" (22 of 237)
and "actin-based cell projection" (21 of 328), which are generalisations of
stereocilia rather than a mechanism behind them.

The four kept form two contrasting pairs. The pigmentation pair tests whether a
narrower phenotype gives a sharper mechanism (diluted coat color against the
general class). The laterality/limb pair tests the opposite: two phenotypes that
both reach "cilium assembly" through different biology, motile cilia driving
nodal flow in one and Hedgehog transduction in the primary cilium in the other.

CROSS-SPECIES. The two pigmentation classes are here to test, against a
different genome and 600 My of divergence, the finding curated in
LIT_FLY_ABNORMAL_EYE_COLOR.yaml: that a pigmentation phenotype resolves to
lysosome-related organelle biogenesis rather than to pigment chemistry. Mouse
coat-colour genetics and fly eye-colour genetics were done independently, so
agreement between them is informative in a way that two classes from one MOD
are not.

CIRCULARITY. Same method as the worm and fly phenotype sets: the raw share of
testable members whose GO annotation cites a PMID also cited by their phenotype
record, that share's mid-rank percentile among control terms with the measured
term's own lineage excluded, and a paper-count-matched permutation null, with
the null governing where the two disagree. See
scripts/capture_fly_phenotype_sets.py for the full method note.

The reference plumbing is simpler than fly's: MGI_GenePheno.rpt carries a
PubMed id per row and the GO Consortium mouse GAF cites PMIDs, so the two join
directly with no identifier mapping. A phenotype row with no PubMed id (MGI
records some from direct submission) is counted as `unpublished-only` rather
than as non-shared, because the test cannot speak for it.

Two traps carried over from the fly script, both worth re-reading before
editing: the GAF 2.2 qualifier column reads ``NOT|involved_in`` rather than a
bare ``NOT``, so an equality test silently keeps every negative annotation; and
``paper_matched_null`` must order every collection it draws from explicitly, or
its strata follow Python's per-process string hashing and the same data and seed
give different p-values between runs.
"""

from __future__ import annotations

import argparse
import bisect
import collections
import gzip
import random
import statistics
import sys

# MP class -> (set name for the GMT row, the class's MP label)
PHENOTYPES = {
    "MP:0002075": ("MOUSE_ABNORMAL_COAT_PIGMENTATION", "abnormal coat/hair pigmentation"),
    "MP:0000371": ("MOUSE_DILUTED_COAT_COLOR", "diluted coat color"),
    "MP:0002766": ("MOUSE_SITUS_INVERSUS", "situs inversus"),
    "MP:0000562": ("MOUSE_POLYDACTYLY", "polydactyly"),
}

MIN_TESTABLE = 10


def read_gaf(path):
    """(symbols, marker_id -> symbol, cited, codes) from the mouse GAF.

    `cited` is symbol -> {term -> PMIDs} over rows citing a PMID; `codes` is
    symbol -> {term -> evidence codes} over every row, so closure counts match
    the carrier counts the enrichment sees.
    """
    symbols, id2sym = set(), {}
    cited = collections.defaultdict(lambda: collections.defaultdict(set))
    codes = collections.defaultdict(lambda: collections.defaultdict(set))
    no_pmid = collections.Counter()
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if line.startswith("!"):
                continue
            f = line.rstrip("\n").split("\t")
            if len(f) < 15 or "NOT" in f[3]:
                continue
            marker, sym, term, refs, code = f[1], f[2], f[4], f[5], f[6]
            symbols.add(sym)
            # PREFER THE GENE-LEVEL SYMBOL. The mouse GAF carries isoform rows whose
            # DB_Object_Symbol is a label like "mMITF/iso:M" alongside the gene's own
            # "Mitf" row, under the SAME marker id. A plain assignment keeps whichever
            # row comes last, so for the 579 markers that have both, the gene symbol
            # was being overwritten by the isoform label -- putting a pseudo-symbol in
            # the membership that matches only the few isoform-level annotations and
            # so drops out of every carrier count. No marker is isoform-only, checked
            # over the whole file, so skipping these never loses a gene.
            if "/iso:" in sym:
                continue
            id2sym[marker] = sym
            codes[sym][term].add(code)
            pmids = {p[len("PMID:"):] for p in refs.split("|") if p.startswith("PMID:")}
            if pmids:
                cited[sym][term] |= pmids
            else:
                no_pmid[refs.split(":")[0]] += 1
    return symbols, id2sym, cited, codes, no_pmid


def read_genepheno(path, id2sym):
    """MP id -> {symbol -> set of PMIDs}, one gene per row.

    Returns the mapping plus the counts the report needs: rows dropped for
    carrying more than one marker id, and rows whose marker the GAF does not
    carry (so the gene is not in the scorable universe).
    """
    out = collections.defaultdict(lambda: collections.defaultdict(set))
    multi = unmapped = 0
    with open(path) as handle:
        for line in handle:
            f = line.rstrip("\n").split("\t")
            if len(f) < 7 or not f[4].startswith("MP:"):
                continue
            mp, pmid, markers = f[4], f[5].strip(), f[6]
            if mp not in PHENOTYPES:
                continue
            ids = [m for m in markers.split(",") if m.startswith("MGI:")]
            if len(ids) != 1:
                multi += 1
                continue
            sym = id2sym.get(ids[0])
            if not sym:
                unmapped += 1
                continue
            out[mp].setdefault(sym, set())
            if pmid.isdigit():
                out[mp][sym].add(pmid)
    return out, multi, unmapped


def read_closure(path):
    anc = collections.defaultdict(set)
    with open(path) as handle:
        header = next(handle).rstrip("\n").split("\t")
        ci = header.index("child") if "child" in header else header.index("term_id")
        ai = (header.index("ancestor") if "ancestor" in header
              else header.index("ancestor_id"))
        for line in handle:
            f = line.rstrip("\n").split("\t")
            anc[f[ci]].add(f[ai])
    return anc


def mid_rank_percentile(rate: float, rates: list[float]) -> float:
    """Mid-rank percentile of `rate` within sorted `rates`, ties averaged."""
    if not rates:
        return float("nan")
    below = bisect.bisect_left(rates, rate)
    equal = bisect.bisect_right(rates, rate) - below
    return 100.0 * (below + 0.5 * equal) / len(rates)


def paper_matched_null(members, carriers, cited, trials=2000, seed=0):
    """Empirical p for the carriers' shared rate, matched on phenotype-paper count.

    A term enriched in a phenotype set preferentially carries much-studied genes,
    and such a gene shares a paper with almost any annotation it has, so a high
    percentile alone does not establish curator echo. Every collection drawn from
    here is ordered explicitly: built from an unsorted set, the strata follow
    Python's per-process string hashing and the same data and seed give different
    p-values between runs. Do not replace these with set iteration.
    """
    pool: dict[int, list[str]] = collections.defaultdict(list)
    shared_flag: dict[str, bool] = {}
    for gene in sorted(members):
        ann = cited.get(gene, {})
        if not ann:
            continue
        pool[len(members[gene])].append(gene)
        shared_flag[gene] = bool(members[gene] & set().union(*ann.values()))
    carriers = sorted(carriers)
    for k in pool:
        pool[k].sort()
    want = collections.Counter(len(members[g]) for g in carriers)
    if any(len(pool.get(k, ())) < v for k, v in want.items()):
        return float("nan")
    observed = sum(1 for g in carriers if shared_flag.get(g)) / len(carriers)
    rng = random.Random(seed)
    at_least = 0
    for _ in range(trials):
        drawn = [g for k in sorted(want) for g in rng.sample(pool[k], want[k])]
        if sum(1 for g in drawn if shared_flag[g]) / len(drawn) >= observed:
            at_least += 1
    return at_least / trials


def circularity(members, term, anc, cited, codes):
    """Carriers of `term` as closure / testable / shared / unpublished-only."""
    closure, testable, shared, unpublished = set(), set(), set(), set()
    for gene, pmids in members.items():
        if any(term in anc.get(t, ()) for t in codes.get(gene, ())):
            closure.add(gene)
        ann = cited.get(gene, {})
        hits = {t for t in ann if term in anc.get(t, ())}
        if not hits:
            continue
        if not pmids:
            unpublished.add(gene)
            continue
        testable.add(gene)
        if pmids & set().union(*(ann[t] for t in hits)):
            shared.add(gene)
    return closure, testable, shared, unpublished


def term_distribution(members, anc, cited, min_testable=MIN_TESTABLE):
    """Per-term (testable, shared) for every term with >= min_testable carriers."""
    per_t, per_s = collections.defaultdict(set), collections.defaultdict(set)
    for gene, pmids in members.items():
        ann = cited.get(gene, {})
        if not ann or not pmids:
            continue
        for t, refs in ann.items():
            hit = bool(pmids & refs)
            for a in anc.get(t, ()):
                per_t[a].add(gene)
                if hit:
                    per_s[a].add(gene)
    return {t: (len(g), len(per_s.get(t, ()))) for t, g in per_t.items()
            if len(g) >= min_testable}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--genepheno", required=True, help="MGI_GenePheno.rpt")
    ap.add_argument("--gaf", required=True, help="GO Consortium mgi.gaf.gz")
    ap.add_argument("--closure", help="closure.tsv; circularity is skipped without it")
    ap.add_argument("--labels", help="terms.tsv for naming GO terms")
    ap.add_argument("--release", default="MGI_2026-12",
                    help="MGI snapshot label, for the GMT tag")
    ap.add_argument("--measure", nargs="*", default=[],
                    help="MP:id=GO:id[,GO:id...] terms to measure per set")
    args = ap.parse_args()

    symbols, id2sym, cited, codes, no_pmid = read_gaf(args.gaf)
    pheno, multi, unmapped = read_genepheno(args.genepheno, id2sym)
    print(f"GAF: {len(symbols)} symbols, {len(id2sym)} marker ids", file=sys.stderr)
    print(f"dropped {multi} rows with >1 marker id and {unmapped} whose marker the "
          f"GAF does not carry", file=sys.stderr)
    print(f"GAF rows citing no PMID, by prefix: {dict(no_pmid.most_common(4))}",
          file=sys.stderr)

    measure = {}
    for spec in args.measure:
        mp, _, terms = spec.partition("=")
        measure[mp] = [t for t in terms.split(",") if t]
    anc = read_closure(args.closure) if args.closure else {}
    labels = {}
    if args.labels:
        with open(args.labels) as handle:
            next(handle, None)
            for line in handle:
                f = line.rstrip("\n").split("\t")
                if len(f) >= 2:
                    labels[f[0]] = f[1]
    for terms in measure.values():
        for t in terms:
            if anc and t not in anc.get(t, ()):
                raise SystemExit(f"{t} is not its own ancestor in {args.closure}: the "
                                 "closure is not reflexive, so carrier counts would "
                                 "miss direct annotations.")

    for mp, (name, label) in sorted(PHENOTYPES.items(), key=lambda kv: kv[1][0]):
        genes = pheno.get(mp, {})
        print(f"\n{name} ({mp} {label}): {len(genes)} genes in the GAF universe",
              file=sys.stderr)
        print("\t".join([name, f"mgi_phenotype_{args.release}:{mp}:taxon10090"]
                        + sorted(genes)))
        if not (anc and measure.get(mp)):
            continue
        dist = term_distribution(genes, anc, cited)
        rates = sorted(100.0 * s / t for t, s in dist.values())
        print(f"    CONTROL: {len(dist)} terms with >= {MIN_TESTABLE} testable "
              f"carriers; rates {min(rates):.0f}%-{max(rates):.0f}%, "
              f"median {statistics.median(rates):.0f}%", file=sys.stderr)
        for t, (te, sh) in sorted(dist.items(), key=lambda kv: -kv[1][1]/kv[1][0])[:6]:
            print(f"        {t} {labels.get(t,'?')}: {sh}/{te} ({100*sh/te:.0f}%)",
                  file=sys.stderr)
        for term in measure[mp]:
            clo, tes, sha, unp = circularity(genes, term, anc, cited, codes)
            line = (f"    {term} {labels.get(term,'')}: closure {len(clo)}, "
                    f"testable {len(tes)}, shared {len(sha)}, "
                    f"unpublished-only {len(unp)}")
            if not tes:
                line += " -- VACUOUS, the test cannot speak"
            elif len(tes) < MIN_TESTABLE:
                line += f" -- TOO THIN (<{MIN_TESTABLE})"
            else:
                rate = 100.0 * len(sha) / len(tes)
                lineage = {t for t in dist if t == term or term in anc.get(t, ())
                           or t in anc.get(term, ())}
                ctrl = sorted(100.0 * sh / te for t, (te, sh) in dist.items()
                              if t not in lineage)
                p = paper_matched_null(genes, tes, cited)
                line += (f" -- {rate:.0f}% of testable share a PMID "
                         f"({100*len(sha)/len(clo):.0f}% of all carriers); "
                         f"{mid_rank_percentile(rate, ctrl):.0f}%ile of {len(ctrl)} "
                         f"control terms (lineage of {len(lineage)} excluded); "
                         f"matched null "
                         + ("p=n/a" if p != p else
                            ("p<0.001" if p < 0.001 else f"p={p:.3f}")))
            print(line, file=sys.stderr)
            ev = collections.Counter()
            for g in clo:
                seen = set()
                for t in codes.get(g, ()):
                    if term in anc.get(t, ()):
                        seen |= codes[g][t]
                ev.update(seen)
            print(f"        evidence, distinct genes per code: {dict(ev.most_common())}",
                  file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
