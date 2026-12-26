#!/usr/bin/env python3
"""Capture Drosophila phenotype gene sets from FlyBase, with a circularity measure.

The sets are FBcv phenotype classes from FlyBase's genotype_phenotype_data file,
restricted to SINGLE-ALLELE genotypes so each phenotype is attributable to one
gene. Multi-allele genotypes (transheterozygotes, allele-plus-driver
combinations) are dropped: their phenotype cannot be assigned to one gene
without a judgment the file does not record.

Why these classes. Each was chosen because GO enrichment on it should return a
MECHANISM rather than a restatement of how the set was built. "Abnormal eye
color" does not name pigment-granule biogenesis; "long lived" does not name
insulin signalling. Classes whose enrichment can only restate the selection
criterion (abnormal mitotic cell cycle, increased cell death) are deliberately
not captured, except where a pole is wanted as a control.

CIRCULARITY. Like the worm phenotype sets, a FlyBase phenotype set scored
against FlyBase's own GO annotations is partly circular: the same curator
reading the same paper may have written both records. The measurement here is
the worm one (see scripts/capture_worm_phenotype_sets.py for the full method
note: raw shared-reference rate, mid-rank percentile against lineage-excluded
control terms, and a paper-count-matched permutation null, with the null
governing where the two disagree).

The reference plumbing differs from worm and is the reason this script needs a
third input. FlyBase's phenotype file cites FBrf ids, while the GO Consortium
fly GAF cites PMIDs, so neither can be compared with the other directly; the
FBrf->PMID table joins them. Measured over the whole GAF, its reference forms
are GO_REF (90,409 rows, computational projections citing no paper), PMID
(78,842), Reactome (1,420) and DOI (54). So, unlike worm, a PMID-citing row is
the common case and "testable" covers most curated annotation. An FBrf with no
PMID (an unpublished personal communication, of which FlyBase holds many) is
NOT testable, and is counted separately rather than silently treated as
non-shared.

The invocation that produced the figures quoted in the interpretations, so they can
be re-derived. ``--closure`` and ``--labels`` come from an enrichment run's output
directory in genesets-rs (prepare_go_eval.py with the fly GAF, GO releases/2026-07-26):

    uv run python scripts/capture_fly_phenotype_sets.py \
      --phenotypes genotype_phenotype_data_fb_2026_04.tsv.gz \
      --allele-to-gene fbal_to_fbgn_fb_2026_04.tsv.gz \
      --fbrf-to-pmid fbrf_pmid_pmcid_doi_fb_2026_04.tsv.gz \
      --gaf fb.gaf.gz --closure <eval>/closure.tsv --labels <eval>/terms.tsv \
      --measure "FBcv:0000355=GO:0048072,GO:0030123,GO:0007034,GO:0048757" \
                "FBcv:0000356=GO:0048067,GO:0042417,GO:0007593" \
                "FBcv:0000386=GO:0008340,GO:0008286,GO:0031519" \
                "FBcv:0000385=GO:0008340,GO:0006979" \
                "FBcv:0000370=GO:0007283,GO:0016007,GO:0007291,GO:0007140"

Without ``--closure`` the script emits only the GMT, which is how the committed
membership in model_organism_members.gmt is regenerated.

Two correctness notes, both found while checking this script rather than assumed.
The GAF 2.2 qualifier column reads ``NOT|involved_in`` rather than a bare ``NOT``,
so a filter testing equality keeps every negative annotation as a positive one;
the fly GAF has 913 such rows. And ``paper_matched_null`` must order every
collection it draws from explicitly: built from an unsorted set, its strata made
the sequence of ``rng.sample`` calls depend on Python's per-process string hashing,
so the same data and seed gave p-values differing by about +/-0.03 between runs.
"""

from __future__ import annotations

import argparse
import bisect
import collections
import gzip
import random
import statistics
import sys

# FBcv class -> (set name for the GMT row, the class's FlyBase label)
PHENOTYPES = {
    "FBcv:0000355": ("FLY_ABNORMAL_EYE_COLOR", "abnormal eye color"),
    "FBcv:0000386": ("FLY_LONG_LIVED", "long lived"),
    "FBcv:0000385": ("FLY_SHORT_LIVED", "short lived"),
    "FBcv:0000370": ("FLY_MALE_STERILE", "male sterile"),
    "FBcv:0000356": ("FLY_ABNORMAL_BODY_COLOR", "abnormal body color"),
}

MIN_TESTABLE = 10


def read_allele_to_gene(path: str) -> dict[str, str]:
    """FBal allele id -> current gene symbol, from fbal_to_fbgn."""
    out: dict[str, str] = {}
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if line.startswith("#") or not line.strip():
                continue
            f = line.rstrip("\n").split("\t")
            if len(f) >= 4 and f[0].startswith("FBal") and f[3]:
                out[f[0]] = f[3]
    return out


def read_fbrf_to_pmid(path: str) -> dict[str, str]:
    """FBrf -> PMID. FlyBase publications with no PMID are absent by construction."""
    out: dict[str, str] = {}
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if line.startswith("#") or not line.strip():
                continue
            f = line.rstrip("\n").split("\t")
            if len(f) >= 2 and f[0].startswith("FBrf") and f[1].strip():
                out[f[0]] = f[1].strip()
    return out


def read_phenotypes(path, allele_to_gene):
    """FBcv id -> {gene symbol -> set of FBrf ids}, single-allele genotypes only.

    Returns the mapping plus the counts the report needs: rows dropped for having
    more than one allele, for an allele this release does not map to a gene, and
    for a non-melanogaster or transgene symbol.
    """
    out = collections.defaultdict(lambda: collections.defaultdict(set))
    foreign = collections.Counter()
    multi = unmapped = 0
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if line.startswith("#") or not line.strip():
                continue
            f = line.rstrip("\n").split("\t")
            if len(f) < 7:
                continue
            fbids, pid, ref = f[1], f[3], f[6]
            if pid not in PHENOTYPES:
                continue
            alleles = [p for p in fbids.split("|") if p.startswith("FBal")]
            if len(alleles) != 1:
                multi += 1
                continue
            gene = allele_to_gene.get(alleles[0])
            if not gene:
                unmapped += 1
                continue
            if "\\" in gene:
                # FlyBase writes a non-melanogaster gene as "Dafs\\w", "Dame\\cn",
                # and a transgene construct as "Ecol\\lacZ". These are dropped
                # explicitly rather than left to fall out of the GAF join, because
                # for some classes they are the MAJORITY: of the 584 genes with an
                # eye-colour phenotype, 391 are other Drosophila species, the
                # classical interspecies eye-colour mutants FlyBase catalogues.
                foreign[gene.split("\\")[0]] += 1
                continue
            for r in ref.split("|"):
                if r.startswith("FBrf"):
                    out[pid][gene].add(r)
            out[pid].setdefault(gene, set())
    return out, multi, unmapped, foreign


def read_gaf(path):
    """Parse the fly GAF once.

    Returns (symbols, cited, codes):
      symbols -- every gene symbol the GAF carries, the resolvable universe
      cited   -- symbol -> {term -> set of PMIDs}, for rows citing a PMID
      codes   -- symbol -> {term -> set of evidence codes}
    """
    symbols = set()
    cited = collections.defaultdict(lambda: collections.defaultdict(set))
    codes = collections.defaultdict(lambda: collections.defaultdict(set))
    no_pmid = collections.Counter()
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if line.startswith("!"):
                continue
            f = line.rstrip("\n").split("\t")
            if len(f) < 15 or "NOT" in f[3]:
                # GAF 2.2 writes the qualifier as "NOT|involved_in", never a bare
                # "NOT", so an equality test here silently keeps every negative
                # annotation as a positive one. The fly GAF has 913 such rows.
                continue
            sym, term, refs, code = f[2], f[4], f[5], f[6]
            symbols.add(sym)
            codes[sym][term].add(code)
            pmids = {p[len("PMID:"):] for p in refs.split("|")
                     if p.startswith("PMID:")}
            if pmids:
                cited[sym][term] |= pmids
            else:
                no_pmid[refs.split(":")[0]] += 1
    return symbols, cited, codes, no_pmid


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


def paper_matched_null(members, carriers, cited, fbrf2pmid, trials=2000, seed=0):
    """Empirical p for the carriers' shared rate, matched on phenotype-paper count.

    See the worm script for why a percentile alone cannot establish curator echo:
    an enriched term preferentially carries much-studied genes, and such a gene
    shares a paper with almost any annotation it has.
    """
    pool = collections.defaultdict(list)
    shared_flag: dict[str, bool] = {}
    for gene in sorted(members):
        ann = cited.get(gene, {})
        if not ann:
            continue
        pmids = {fbrf2pmid[r] for r in members[gene] if r in fbrf2pmid}
        pool[len(pmids)].append(gene)
        shared_flag[gene] = bool(pmids & set().union(*ann.values()))
    # DETERMINISM. `carriers` arrives as a set, and iterating a set of strings
    # follows Python's per-process string hashing, so building the strata from it
    # unsorted made the order of rng.sample calls -- and therefore the p-value --
    # vary between runs of the same data with the same seed, by about +/-0.03.
    # Every collection this function draws from is ordered explicitly for that
    # reason; do not replace these with set iteration.
    carriers = sorted(carriers)
    for k in pool:
        pool[k].sort()
    want = collections.Counter(
        len({fbrf2pmid[r] for r in members[g] if r in fbrf2pmid}) for g in carriers)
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


def circularity(members, term, anc, cited, codes, fbrf2pmid):
    """Carriers of `term` split into closure / testable / shared / unpublished.

    `closure` counts every member annotated to the term or a descendant by ANY
    evidence, so it matches the carrier count the enrichment sees; it is read
    from `codes`, which holds every GAF row, not from `cited`, which holds only
    the PMID-citing ones.

    `testable` means the gene's annotation to the term or a descendant cites a
    PMID *and* at least one of its phenotype FBrfs has a PMID, so the two can be
    compared at all. A gene whose phenotype references are all PMID-less
    (FlyBase holds many personal communications) is counted in `unpublished`,
    not as non-shared, because the test cannot speak for it.
    """
    closure, testable, shared, unpublished = set(), set(), set(), set()
    for gene, fbrfs in members.items():
        if any(term in anc.get(t, ()) for t in codes.get(gene, ())):
            closure.add(gene)
        ann = cited.get(gene, {})
        hits = {t for t in ann if term in anc.get(t, ())}
        if not hits:
            continue
        pheno_pmids = {fbrf2pmid[r] for r in fbrfs if r in fbrf2pmid}
        if not pheno_pmids:
            unpublished.add(gene)
            continue
        testable.add(gene)
        if pheno_pmids & set().union(*(ann[t] for t in hits)):
            shared.add(gene)
    return closure, testable, shared, unpublished


def term_distribution(members, anc, cited, fbrf2pmid, min_testable=MIN_TESTABLE):
    """Per-term (testable, shared) over every term with >= min_testable testable
    carriers in this set: the control distribution a measured term is placed in."""
    per_testable = collections.defaultdict(set)
    per_shared = collections.defaultdict(set)
    for gene, fbrfs in members.items():
        ann = cited.get(gene, {})
        if not ann:
            continue
        pheno_pmids = {fbrf2pmid[r] for r in fbrfs if r in fbrf2pmid}
        if not pheno_pmids:
            continue
        for t, pmids in ann.items():
            hit = bool(pheno_pmids & pmids)
            for a in anc.get(t, ()):
                per_testable[a].add(gene)
                if hit:
                    per_shared[a].add(gene)
    return {t: (len(g), len(per_shared.get(t, ())))
            for t, g in per_testable.items() if len(g) >= min_testable}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--phenotypes", required=True, help="genotype_phenotype_data.tsv.gz")
    ap.add_argument("--allele-to-gene", required=True, help="fbal_to_fbgn.tsv.gz")
    ap.add_argument("--fbrf-to-pmid", required=True, help="fbrf_pmid_pmcid_doi.tsv.gz")
    ap.add_argument("--gaf", required=True, help="GO Consortium fb.gaf.gz")
    ap.add_argument("--closure", help="closure.tsv; circularity is skipped without it")
    ap.add_argument("--labels", help="terms.tsv for naming control terms")
    ap.add_argument("--release", default="FB2026_04", help="FlyBase release, for the GMT tag")
    ap.add_argument("--measure", nargs="*", default=[],
                    help="FBcv:id=GO:id[,GO:id...] terms to measure per set")
    args = ap.parse_args()

    a2g = read_allele_to_gene(args.allele_to_gene)
    fbrf2pmid = read_fbrf_to_pmid(args.fbrf_to_pmid)
    phenotypes, multi, unmapped, foreign = read_phenotypes(args.phenotypes, a2g)
    symbols, cited, codes, no_pmid = read_gaf(args.gaf)
    print(f"allele->gene {len(a2g)}, FBrf->PMID {len(fbrf2pmid)}, "
          f"GAF symbols {len(symbols)}", file=sys.stderr)
    print(f"dropped {multi} rows with >1 allele (phenotype not attributable to one "
          f"gene) and {unmapped} whose allele this release does not map to a gene",
          file=sys.stderr)
    print(f"dropped {sum(foreign.values())} rows on non-melanogaster or transgene "
          f"symbols, top prefixes: {dict(foreign.most_common(6))}", file=sys.stderr)
    print(f"GAF rows citing no PMID, by reference prefix: "
          f"{dict(no_pmid.most_common(5))}", file=sys.stderr)

    measure = {}
    for spec in args.measure:
        pid, _, terms = spec.partition("=")
        measure[pid] = [t for t in terms.split(",") if t]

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
                raise SystemExit(
                    f"{t} is not its own ancestor in {args.closure}: the closure is "
                    "not reflexive, so carrier counts would miss direct annotations.")

    for pid, (name, label) in sorted(PHENOTYPES.items(), key=lambda kv: kv[1][0]):
        genes = phenotypes.get(pid, {})
        scored = {g: refs for g, refs in genes.items() if g in symbols}
        print(f"\n{name} ({pid} {label}): {len(genes)} genes -> {len(scored)} in GAF "
              f"({len(genes) - len(scored)} not)", file=sys.stderr)
        print("\t".join([name, f"flybase_phenotype_{args.release}:{pid}:taxon7227"]
                        + sorted(scored)))
        if not (anc and measure.get(pid)):
            continue
        dist = term_distribution(scored, anc, cited, fbrf2pmid)
        rates = sorted(100.0 * sh / te for te, sh in dist.values())
        print(f"    CONTROL: {len(dist)} terms with >= {MIN_TESTABLE} testable "
              f"carriers; rates {min(rates):.0f}%-{max(rates):.0f}%, "
              f"median {statistics.median(rates):.0f}%", file=sys.stderr)
        for t, (te, sh) in sorted(dist.items(), key=lambda kv: -kv[1][1] / kv[1][0])[:8]:
            print(f"        {t} {labels.get(t,'?')}: {sh}/{te} ({100*sh/te:.0f}%)",
                  file=sys.stderr)
        for term in measure[pid]:
            clo, tes, sha, unp = circularity(scored, term, anc, cited, codes, fbrf2pmid)
            line = (f"    {term} {labels.get(term,'')}: closure {len(clo)}, "
                    f"testable {len(tes)}, shared {len(sha)}, "
                    f"unpublished-only {len(unp)}")
            if not tes:
                line += " -- VACUOUS, the test cannot speak"
            elif len(tes) < MIN_TESTABLE:
                line += f" -- TOO THIN (<{MIN_TESTABLE})"
            else:
                rate = 100.0 * len(sha) / len(tes)
                lineage = {t for t in dist
                           if t == term or term in anc.get(t, ()) or t in anc.get(term, ())}
                ctrl = sorted(100.0 * sh / te for t, (te, sh) in dist.items()
                              if t not in lineage)
                p = paper_matched_null(scored, tes, cited, fbrf2pmid)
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
            print(f"        evidence, distinct genes per code: "
                  f"{dict(ev.most_common())}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
