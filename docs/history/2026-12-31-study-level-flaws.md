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
| PMID:21743478, 8 GSE29618 sets | set | Each donor had a day 0 sample. ImmuneSigDB compared two vaccine groups on day 7 without it. The data show that this did little harm. |

Both kinds go in the study record. The second goes on the `gene_lists` entry, with `made_by: msigdb` or
`curator`, so the paper isn't blamed for it.

## Status

**Every paper in this report now has a study record.** The counts above are from before most of
them were written.

| Group | Papers | Record |
|---|---|---|
| In the table | 37 | all |
| Reporting gaps only, on two or more sets | 18, one of them also in the table | all |
| PMID:31249312, noted on one set only | 1 | yes |

With PMID:42192833, which has a single set, that makes 56 records.

Two columns in the table say whether a paper has a record and whether its flaw held up when the
paper was read. All the records are drafts. Papers curated after
31 December may have new flaws: `just curate-study-flaws --min-sets 2` lists them.

The papers with reporting gaps only are PMID 18276018, 20388878, 20497237, 21533155, 22914623, 23175708, 23893515,
24018557, 24068959, 24143183, 25885555, 26595768, 28931834, 29017520, 30948750, 31515493, 34716922 and 36882421.
Several turned out to have more than a gap. For example, 18276018 called genes on uncorrected p-values,
24143183 and 29017520 compare single clones, and 34716922 has two replicates left in one group.

## What writing the first 12 records changed

- **One coding was wrong.** The GSEA in PMID:42149028 was coded `uncorrected` on both sets, because the methods give a
  cutoff on "the P-value". The deposited p-values are adjusted. Both sets now say `corrected`.
- **Two atlases have a wider problem than their sets say.** In PMID:31249312 one person supplies 73 to 98% of the nuclei in
  eight clusters. None of those eight sets mentioned it. In PMID:31292543, 597 of 2,413 markers above twofold in 14 small
  clusters miss a corrected p-value of 0.05.
- **Some flaws make no difference.** The pathways named in PMID:24143183 survive correction, and so do the leading
  cell-cycle terms in PMID:28487652.

## What the other 41 changed

- **Four suspected flaws did not hold up**, because the note on the set was wrong or the design was sound:
  PMID:16849555, 21852960, 21645573 and 18519682. The table says why. In 18519682 reading turned up two other problems.
- **One was worse than noted.** PMID:32416070 reports two COVID-19 patients. GEO says that both lung samples come
  from one man and are technical replicates.
- **Two faults in ImmuneSigDB sets were tested on the deposited data, with opposite results.** The eight GSE17974
  sets named for IL-4 are lists of T-cell activation: IL-4 adds a median of -0.04 to 0.09 log2 to changes of about 1.
  The eight GSE29618 vaccine sets are mostly sound: the two groups differ by at most 0.11 log2 before vaccination.
- **Coded flaws moved.** Where a new record assesses a run, `correction_status` and `flaws` are now only there, and no
  longer on the sets. PMID:20497237 keeps them on its sets, because only its abstract could be read.

The lesson for curators is that a flaw noted from an abstract or a data deposit is a lead, not a finding.
Read the methods before recording it.
