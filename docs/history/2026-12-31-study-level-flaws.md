# Flaws that belong to the study, not the gene set

31 December 2026, on `main` at 449121cb (5,453 curated sets).

Many problems noted on a gene set are problems with the paper it came from, so the
same problem gets written on every set from that paper. **54 papers have such a
problem noted on two or more of their sets. Two of them had a study record.**
The rule that follows from this is in [`curation/studies/README.md`](../../curation/studies/README.md).

## What was counted

| Where the problem is recorded | Papers | Sets |
|---|---|---|
| Coded on the paper's own analysis (`flaws`, or `correction_status: uncorrected`) | 36 | 63 |
| ... on two or more sets | 26 | 53 |
| Listed in the [table beside this report](2026-12-31-study-level-flaws.tsv), on two or more sets | 37 | 134 |
| ... where the fault is in the study | 33 | 108 |
| ... where the fault is in how the set was cut | 4 | 26 |

- **Coded problems** are exact. `just curate-study-flaws --min-sets 2` prints the current list.
- **The table** covers problems beyond reporting gaps. It was made by searching descriptions, notes
  and evidence for design terms (replicate, donor, clone, pooled, nominal, confounded...), then reading each
  match. 27 of its 37 papers have nothing coded. A problem worded some other way was missed, so
  the count is a minimum.
- Later papers' statistics on a set, and our own enrichment p-values, were left out. They made up most of
  the text matches for "nominal p", and say nothing about the source study.

## What the problems are

**Coded, on the paper's own runs (sets):** background not reported 44, tool or settings not reported 13,
raw p-values 9, wrong background 5, up and down pooled 4, terms resting on few genes 4, and seven others with
three or fewer. Of the 26 papers with coded problems on two or more sets, 18 have reporting gaps only. A gap is not a
mistake, so those are low priority.

**In prose.** Most are about the experiment, which `flaws` does not cover:

- Replicates that aren't independent: one donor, one patient, one clone, one array, or RNA pooled before
  measurement (14 papers).
- Two things changing together, such as tissue and passage history, or tetracycline and the transgene (5 papers).
- Genes called on unadjusted p-values or fold change alone (5 papers).
- No untreated reference (1 paper).
- A misidentified cell line: MDA-MB-435 is a melanoma line (1 paper).

## Study or set?

Ask whether the paper's own comparison has the problem.

| Example | Fault in | Why |
|---|---|---|
| PMID:32319113, bronchial cultures | study | Every culture came from one donor, so any list from it has the limit. |
| PMID:15516835, `PGF_UP.V1_UP` | set | The paper paired each donor with its own control. MSigDB pooled the controls. |
| PMID:20620947, 14 GSE17974 sets | set | ImmuneSigDB set 0-hour cells against later stimulated ones, so time and treatment can't be separated. |
| PMID:21743478, 8 GSE29618 sets | set | Each donor had a day 0 sample. ImmuneSigDB compared two vaccine groups on day 7 without it. |

Both kinds go in the study record. The second goes on the `gene_lists` entry, with `made_by: msigdb` or
`curator`, so the paper isn't blamed for it.

## Order of work

1. Papers with a real problem on two or more sets and open full text. The first batch is 12 papers: 32066986,
   31292543, 31249312, 42865039, 42149028, 42420667, 28487652, 30054533, 32642659, 42567675, 24143183 and 32319113.
   Their records were added the same day.
   31249312 has its problem noted on one set only, but its donor table shows that it affects many more.
2. The three remaining papers whose fault is in the derived sets: 20620947, 21743478 and 24604202.
3. The rest of the table. Several have only an abstract available, which is enough for the design
   but not for the methods.
4. The 18 papers with reporting gaps only, when someone is working on them anyway.

## What writing the first 12 records changed

- **One coding was wrong.** The GSEA in PMID:42149028 was coded `uncorrected` on both sets, because the methods give a
  cutoff on "the P-value". The deposited p-values are adjusted. Both sets now say `corrected`.
- **Two atlases have a wider problem than their sets say.** In PMID:31249312 one person supplies 73 to 98% of the nuclei in
  eight clusters. None of those eight sets mentioned it. In PMID:31292543, 597 of 2,413 markers above twofold in 14 small
  clusters miss a corrected p-value of 0.05.
- **Some flaws make no difference.** The pathways named in PMID:24143183 survive correction, and so do the leading
  cell-cycle terms in PMID:28487652.
