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

The script also reports the CIRCULARITY measurement quoted in the interpretations,
for EVERY GO term an interpretation makes a circularity claim about -- not only each
set's tautological term. For each (set, term) it prints three numbers:

* ``closure``  -- members annotated to the term or any descendant, by any evidence.
  This is the carrier count the enrichment sees.
* ``testable`` -- members whose annotation to the term or a descendant carries a
  WB_REF reference. Only these can be compared against the phenotype's references,
  so this is the DENOMINATOR of the measurement.
* ``shared``   -- testable members whose GO annotation and phenotype annotation
  cite at least one identical WBPaper.

Reporting ``testable`` is the point. A test that compares only DIRECT annotations to
the exact GO id silently produces 0/0 -- read as "no circularity" -- for every term
whose carriers arrive through the closure, which is most of them here. Where
``testable`` is 0 the test is VACUOUS and says nothing either way; where it is under
``MIN_TESTABLE`` (10) it is too thin to support a claim. Both are labelled as such in
the output rather than reported as a percentage.

Two further numbers place that rate in context, because a raw share means little on
its own:

* the term's MID-RANK PERCENTILE among every GO term with at least ``MIN_TESTABLE``
  testable carriers in the same set, EXCLUDING the term's own ancestors and
  descendants (otherwise the comparison is padded with same-family terms written from
  the same papers). Mid-rank, not "share at or below", because rates over 10-15
  carriers are coarse and ties would inflate the figure. The top ten terms of each
  distribution are printed with labels, so what a percentile is measured against can
  be read rather than assumed.
* an empirical p from a PAPER-COUNT-MATCHED NULL (``paper_matched_null``), resampling
  carrier sets of the same size from the set's testable members matched gene by gene
  on how many phenotype papers each gene has.

The null is the test; the percentile is description. A term enriched in a phenotype
set preferentially carries much-studied genes, and such a gene shares a paper with
almost any annotation it has, so a high percentile alone does not establish curator
echo. Where the two disagree the null governs, and the interpretations say so.

The measurement needs WormBase's own GO association file
(``gene_association.WS298.wb.gz``), because the GO Consortium GAF cites PMIDs while
the phenotype file cites WBPaper ids; WormBase's file carries both. That file holds
exactly two reference forms, checked over the whole file: ``GO_REF:nnnnnnn``
(282,105 rows, computational projections citing no paper) and
``WB_REF:WBPapernnnnnnn|PMID:nnnnnnnn`` (30,092 rows, curated). There are NO
PMID-only rows, so a percentage here is NOT a lower bound on the share among all
carriers: a GO_REF carrier cannot share a paper, so the all-carrier share is lower.
Both ratios are printed. That is also why the pathogen-resistance ribosome terms are
vacuous -- their carriers carry IBA, IEA and ISS codes only, so no WormBase
phenotype curator cited a paper for them, and the result cannot be circular with
WormBase phenotype curation in the first place.

The script also prints, per term, the carriers it sees that the enrichment did not,
so the small systematic gap between this file and the GO Consortium GAF is shown
rather than asserted.

Run from the repository root. ``--closure`` is the child<TAB>ancestor table written
by ``scripts/prepare_go_eval.py`` in monarch-initiative/genesets-rs (not this repo);
any equivalent GO ancestor-closure table works. No network access is needed, so no
extra dependencies: plain ``uv run python``.

    uv run python scripts/capture_worm_phenotype_sets.py \
        --phenotypes phenotype_association.WS298.wb.gz \
        --gaf wb.gaf.gz --wb-gene-association gene_association.WS298.wb.gz \
        --closure closure.tsv
"""

from __future__ import annotations

import argparse
import bisect
import collections
import gzip
import random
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

# Every GO term an interpretation makes a circularity claim about. The first of
# each list is the term that merely restates the set's selection criterion; the
# rest are the terms the notes present as informative, which must be measured too
# rather than assumed clean.
MEASURED_TERMS = {
    "WBPhenotype:0000061": ["GO:0008340", "GO:0006412", "GO:0044391"],
    "WBPhenotype:0001171": ["GO:0008340", "GO:0006950"],
    "WBPhenotype:0000012": ["GO:0040024", "GO:0061065", "GO:0008286", "GO:0007179"],
    "WBPhenotype:0001719": ["GO:0034620", "GO:0005789"],
    "WBPhenotype:0000638": ["GO:0018996", "GO:0042303", "GO:0006897"],
    "WBPhenotype:0001013": ["GO:0042742", "GO:0050829", "GO:0050830", "GO:0000165",
                           "GO:0038066", "GO:0007254"],
    "WBPhenotype:0001014": ["GO:0022627", "GO:0006412"],
}

# Minimum testable members before a percentage is quoted at all.
MIN_TESTABLE = 10


def gaf_symbols(path: str) -> set[str]:
    """Every gene symbol (GAF column 3) in a GO annotation file."""
    symbols = set()
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if not line.startswith("!"):
                symbols.add(line.split("\t")[2])
    return symbols


def gaf_annotations(path: str) -> dict[str, set[str]]:
    """gene -> annotated GO ids, from a GO annotation file (NOT rows excluded).

    Read from the GO Consortium GAF so the script can show which carriers WormBase's
    own file sees that the enrichment did not, instead of asserting that the two
    "differ slightly in coverage".
    """
    out: dict[str, set[str]] = collections.defaultdict(set)
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if line.startswith("!"):
                continue
            f = line.rstrip("\n").split("\t")
            if len(f) < 7 or "NOT" in f[3]:
                continue
            out[f[2]].add(f[4])
    return out


def wbpapers(field: str) -> set[str]:
    """The WBPaper ids in a GAF reference field, whatever else it holds.

    Used for BOTH files, because parsing them differently is a bug waiting to happen.
    The phenotype file's field is ``WB_REF:WBPapernnnnnnn`` (421,174 rows) or
    ``WB:WBVarnnnnnnn`` (18,750 rows -- a variant, not a paper). WormBase's GO file's
    is ``GO_REF:nnnnnnn`` or ``WB_REF:WBPapernnnnnnn|PMID:nnnnnnnn``. An earlier
    version stripped the ``WB_REF:`` prefix from the phenotype field as a whole while
    splitting the GO field on ``|``, so a pipe-joined phenotype reference would never
    have matched, and WBVar ids were counted as papers.
    """
    return {part[len("WB_REF:"):] for part in field.split("|")
            if part.startswith("WB_REF:WBPaper")}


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
            out[f[4]][f[2]] |= wbpapers(f[5])
    return out


def read_closure(path: str) -> dict[str, set[str]]:
    """term -> its ancestors (inclusive), from the eval's closure table."""
    anc: dict[str, set[str]] = collections.defaultdict(set)
    with open(path) as handle:
        for line in handle:
            child, ancestor = line.rstrip("\n").split("\t")
            anc[child].add(ancestor)
    return anc


def read_go_annotations(path: str):
    """From WormBase's own GAF, per gene: every annotated GO id, the subset whose
    annotation carries a WB_REF (with the WBPaper ids), and the evidence codes.

    WormBase's own GAF carries exactly two reference forms, checked over the whole
    file: ``GO_REF:nnnnnnn`` (282,105 rows, the computational projections) and
    ``WB_REF:WBPapernnnnnnn|PMID:nnnnnnnn`` (30,092 rows, the curated ones). There
    are NO PMID-only rows. So "carries a WB_REF" and "cites a paper at all" are the
    same predicate here, and a gene annotated only through GO_REF cannot share a
    paper with anything. That is why the testable count is not merely a sampling of
    the carriers: it is every carrier whose annotation cites a paper.
    """
    annotated: dict[str, set[str]] = collections.defaultdict(set)
    refs: dict[str, dict[str, set[str]]] = collections.defaultdict(
        lambda: collections.defaultdict(set))
    codes: dict[str, dict[str, set[str]]] = collections.defaultdict(
        lambda: collections.defaultdict(set))
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if line.startswith("!"):
                continue
            f = line.rstrip("\n").split("\t")
            if len(f) < 7 or "NOT" in f[3]:
                continue
            gene, term = f[2], f[4]
            annotated[gene].add(term)
            codes[gene][term].add(f[6])
            papers = wbpapers(f[5])
            if papers:
                refs[gene][term] |= papers
    return annotated, refs, codes


def read_labels(path: str) -> dict[str, str]:
    """term_id -> name, from the eval's terms.tsv, for naming control terms."""
    out = {}
    with open(path) as handle:
        next(handle, None)
        for line in handle:
            f = line.rstrip("\n").split("\t")
            if len(f) >= 2:
                out[f[0]] = f[1]
    return out


def term_distribution(members, anc, refs, min_testable=MIN_TESTABLE):
    """Shared-paper rate of EVERY term with >= min_testable testable carriers here.

    THE LIKE-FOR-LIKE CONTROL. An earlier version compared a per-term rate against
    the rate over the UNION of each member's paper-citing annotations, which is not
    the same quantity: per gene, "shares a paper via term T" implies "shares a paper
    via some annotation", so the union rate is an upper bound and an arbitrary term
    is EXPECTED to fall below it. Four "below or on baseline" readings were drawn
    from that comparison and did not follow from it.

    This instead builds the distribution of the SAME statistic -- shared/testable,
    computed as circularity() computes it -- over every GO term with at least
    min_testable testable carriers among these members. A measured term is then
    placed by its percentile in that distribution: like compared with like.

    Returns {term: (testable, shared)}.
    """
    per_term_testable: dict[str, set[str]] = collections.defaultdict(set)
    per_term_shared: dict[str, set[str]] = collections.defaultdict(set)
    for gene in members:
        cited = refs.get(gene, {})
        if not cited:
            continue
        phenotype_papers = members[gene]
        for t, papers in cited.items():
            hit = bool(phenotype_papers & papers)
            for a in anc.get(t, ()):
                per_term_testable[a].add(gene)
                if hit:
                    per_term_shared[a].add(gene)
    return {t: (len(genes), len(per_term_shared.get(t, ())))
            for t, genes in per_term_testable.items() if len(genes) >= min_testable}


def mid_rank_percentile(rate: float, rates: list[float]) -> float:
    """Mid-rank percentile of `rate` within `rates` (sorted), ties averaged.

    An earlier version counted rates <= rate, which inflates a percentile whenever
    several terms tie -- and with 10-15 testable carriers the possible rates are
    coarse, so ties are common. It also counted the measured term inside its own
    distribution. `rates` here EXCLUDES the measured term and its lineage.
    """
    if not rates:
        return float("nan")
    below = bisect.bisect_left(rates, rate)
    equal = bisect.bisect_right(rates, rate) - below
    return 100.0 * (below + 0.5 * equal) / len(rates)


def paper_matched_null(members, carriers, refs, trials=2000, seed=0):
    """Empirical p for the shared rate of `carriers`, matched on phenotype-paper count.

    THE CONFOUND A PERCENTILE CANNOT ADDRESS. A term enriched in a phenotype set
    preferentially carries genes with MANY phenotype papers, and such a gene shares a
    paper with almost any annotation it has. So an enriched term is expected to rank
    high among ordinary terms even with no curator echo at all, which means a high
    percentile alone does not show circularity.

    This resamples carrier sets of the same size from the set's testable members,
    matched stratum by stratum on how many phenotype papers each gene has, and
    returns the share of resamples whose shared rate is at least the observed one.
    A small p means the overlap exceeds what the carriers' own paper counts explain.
    """
    pool: dict[int, list[str]] = collections.defaultdict(list)
    shared_flag: dict[str, bool] = {}
    for gene in members:
        cited = refs.get(gene, {})
        if not cited:
            continue
        pool[len(members[gene])].append(gene)
        shared_flag[gene] = bool(members[gene] & set().union(*cited.values()))
    want: dict[int, int] = collections.Counter(len(members[g]) for g in carriers)
    if any(len(pool.get(k, ())) < v for k, v in want.items()):
        return float("nan")  # cannot match the strata; do not pretend to a p-value
    observed = sum(1 for g in carriers if shared_flag.get(g)) / len(carriers)
    rng = random.Random(seed)
    at_least = 0
    for _ in range(trials):
        drawn = [g for k, v in want.items() for g in rng.sample(pool[k], v)]
        if sum(1 for g in drawn if shared_flag[g]) / len(drawn) >= observed:
            at_least += 1
    return at_least / trials


def circularity(members, term, anc, annotated, refs, codes):
    """closure carriers, testable members, those sharing a WBPaper, evidence codes.

    ``members`` MUST be the scored membership (the GAF-resolved subset), not every
    gene WormBase annotates to the phenotype. An earlier version passed the
    unfiltered list, which let the testable count exceed the enrichment's own
    carrier count for the same term -- impossible within one population, and the
    sign that two different populations were being mixed.

    A member is TESTABLE only if its annotation to this term or one of its
    descendants cites a paper (a WB_REF). Annotations projected computationally cite
    a GO_REF and no paper, so they cannot be compared against phenotype references
    at all; counting them as clean is what made the first version wrong.
    """
    closure, testable, shared, ev = [], [], [], collections.Counter()
    for gene in members:
        hits = [t for t in annotated.get(gene, ()) if term in anc.get(t, ())]
        if hits:
            closure.append(gene)
            # DISTINCT GENES per evidence code, not annotation rows. An earlier
            # version did ev.update(...) inside this loop over every descendant
            # term, counting (gene, term, code) triples: the totals then exceeded
            # the carrier count (159 rows over 66 carriers for translation) while
            # being labelled as carriers, so "only IMP:3" read as 3 genes when it
            # was 3 rows.
            gene_codes = set()
            for t in hits:
                gene_codes |= set(codes.get(gene, {}).get(t, ()))
            ev.update(gene_codes)
        cited = {t: papers for t, papers in refs.get(gene, {}).items()
                 if term in anc.get(t, ())}
        if cited:
            testable.append(gene)
            if members[gene] & set().union(*cited.values()):
                shared.append(gene)
    return closure, testable, shared, ev


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phenotypes", required=True)
    parser.add_argument("--gaf", required=True)
    parser.add_argument("--wb-gene-association", required=True)
    parser.add_argument("--labels", help="terms.tsv (term_id<TAB>name) for naming "
                                        "the control terms in the report")
    parser.add_argument("--closure", required=True,
                        help="closure.tsv (child<TAB>ancestor) from prepare_go_eval.py")
    args = parser.parse_args()

    symbols = gaf_symbols(args.gaf)
    consortium = gaf_annotations(args.gaf)
    phenotypes = read_phenotypes(args.phenotypes)
    anc = read_closure(args.closure)
    labels = read_labels(args.labels) if args.labels else {}
    # The closure table MUST be reflexive (t -> t), or direct annotations drop out
    # silently -- the same failure mode as the original direct-only bug, which
    # returned 0/0 for closure-fed terms and was read as "no circularity".
    for terms in MEASURED_TERMS.values():
        for t in terms:
            assert t in anc.get(t, ()), (
                f"closure table is not reflexive: {t} is not its own ancestor, so "
                f"direct annotations to it would be dropped")
    annotated, refs, codes = read_go_annotations(args.wb_gene_association)
    print(f"worm GAF: {len(symbols)} gene symbols", file=sys.stderr)

    for pid, name in SETS.items():
        genes = phenotypes[pid]
        kept = sorted(g for g in genes if g in symbols)
        dropped = sorted(g for g in genes if g not in symbols)
        papers = set().union(*genes.values()) if genes else set()

        print(
            f"{name}: {len(genes)} genes -> {len(kept)} in GAF ({len(dropped)} not), "
            f"{len(papers)} papers", file=sys.stderr,
        )
        # Measured on `scored`, the GAF-resolved membership the enrichment sees.
        # The closure count here is close to, but not identical with, the
        # enrichment's own carrier count: the enrichment reads the GO Consortium GAF
        # and this reads WormBase's own file, which differ by a few genes per term
        # (the per-term diagnostic below names them).
        scored = {g: papers for g, papers in genes.items() if g in symbols}
        dist = term_distribution(scored, anc, refs)
        rates = sorted(100.0 * sh / te for te, sh in dist.values())
        if rates:
            mid = rates[len(rates) // 2]
            top = sorted(dist.items(), key=lambda kv: -kv[1][1] / kv[1][0])[:10]
            print("    top of the control distribution (what a high percentile is "
                  "measured against):", file=sys.stderr)
            for t, (te, sh) in top:
                print(f"        {t} {labels.get(t, '?')}: {sh}/{te} "
                      f"({100 * sh / te:.0f}%)", file=sys.stderr)
            print(f"    CONTROL DISTRIBUTION: {len(dist)} GO terms have >= "
                  f"{MIN_TESTABLE} testable carriers in this set; their shared-paper "
                  f"rates run {rates[0]:.0f}%-{rates[-1]:.0f}%, median {mid:.0f}%. "
                  f"Measured terms are placed by percentile in THIS, not against a "
                  f"union-over-all-terms rate, which is an upper bound and so makes "
                  f"any single term look low.", file=sys.stderr)
        for term in MEASURED_TERMS[pid]:
            closure, testable, shared, ev = circularity(
                scored, term, anc, annotated, refs, codes)
            if not testable:
                verdict = ("VACUOUS: not one carrier's annotation cites a paper, so "
                           "the test says nothing either way")
            elif len(testable) < MIN_TESTABLE:
                verdict = (f"TOO THIN to quote ({len(testable)} testable "
                           f"< {MIN_TESTABLE})")
            else:
                verdict = (f"{len(shared) / len(testable) * 100:.0f}% of testable "
                           f"share a WBPaper "
                           f"({len(shared) / len(closure) * 100:.0f}% of all carriers)")
            if len(testable) >= MIN_TESTABLE and dist:
                # EXCLUDE the term's own lineage from its control. The distribution
                # otherwise contains the term itself, its ancestors, its descendants
                # and same-family siblings annotated from the same papers, so a high
                # percentile could just mean the set has a circular cluster in it.
                lineage = {t for t in dist
                           if t == term or term in anc.get(t, ())
                           or t in anc.get(term, ())}
                ctrl = sorted(100.0 * sh / te for t, (te, sh) in dist.items()
                              if t not in lineage)
                rate = 100.0 * len(shared) / len(testable)
                pct = mid_rank_percentile(rate, ctrl)
                pval = paper_matched_null(scored, testable, refs)
                verdict += (f"; {pct:.0f}%ile of {len(ctrl)} control terms "
                            f"(lineage of {len(lineage)} excluded)"
                            f"; paper-count-matched null p="
                            + ("n/a" if pval != pval else f"{pval:.3f}"))
            codes_seen = ", ".join(f"{c}:{n}" for c, n in ev.most_common())
            print(f"    {term}: closure {len(closure)}, testable {len(testable)}, "
                  f"shared {len(shared)} -- {verdict}", file=sys.stderr)
            print(f"        evidence codes, DISTINCT GENES per code (a gene with "
                  f"two codes is counted under both, so the total can exceed the "
                  f"carrier count): {codes_seen}",
                  file=sys.stderr)
            # Diagnose the gap against the enrichment rather than asserting it:
            # which carriers does WormBase's file see that the Consortium GAF
            # does not, and vice versa?
            cons = {g for g in scored
                    if any(term in anc.get(t, ()) for t in consortium.get(g, ()))}
            only_wb = sorted(set(closure) - cons)
            only_cons = sorted(cons - set(closure))
            if only_wb or only_cons:
                print(f"        vs GO Consortium GAF ({len(cons)} carriers): "
                      f"only in WormBase {only_wb or '-'}; "
                      f"only in Consortium {only_cons or '-'}", file=sys.stderr)
        print("\t".join([name, f"wormbase_phenotype_{RELEASE}:{pid}:taxon6239", *kept]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
