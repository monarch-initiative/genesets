# Study records (draft)

One file per paper: the experiment, how each gene list was cut from it, the
enrichment analyses run on the lists, and what the authors concluded, with an
assessment of rigor at each level. The schema is `../schema/study.yaml`.

**Status: draft.** The records are not scored, and they never set `category`,
`recovery_status` or `insight` in a gene set.

## When to write one

Write or update the record when you find a `problem` with a set's paper, or with
how the set was cut from the paper's data. Don't restate the problem on each set.

| The problem | Goes in |
|---|---|
| The experiment: replicates, donors, controls, cell line, handling | the record, `experiments` |
| How a list was cut, by the authors, MSigDB, Expression Atlas or us | the record, `gene_lists` (`made_by` says who) |
| A whole enrichment run: background, correction, pooled directions | the record, `enrichment_analyses` |
| What the authors conclude | the record, `claims` |
| One set's terms only, e.g. they rest on one gene cluster | the set, `published_analyses[].flaws` |
| Why one enriched term is noise | the set, `artifact_cause` |

A gap in reporting alone (background or settings not stated) doesn't need a
record. Code it on the set, unless the paper has a record already.

**Steps**

1. `just curate-study-flaws PMID:<id>` shows what is already coded on the paper's sets, and
   the record if there is one.
2. Copy the closest record below. Read the full text and the deposited tables, and
   answer only the items you checked.
3. List every curated set made from the paper in `gene_lists[].gene_sets`, and add
   `study_records: [PMID:<id>]` to each of those sets. Validation checks both directions.
4. In a set's `description`, keep at most one sentence on what the problem means for
   reading that set. The details stay in the record.
5. `just curate-validate-studies curation/studies/PMID_<id>.yaml`, and commit the reference cache file.

## Why a record per paper

- Many gene sets share a paper: about 2,700 of the MSigDB sets here come from about 400.
  A fault recorded on each set would be repeated, and counted, many times.
- The fault may not be the paper's. MSigDB cut most C6 and C7 sets from
  deposited data itself, so each list records who made it (`made_by`).
- A paper can be assessed without any of its gene sets being curated. That is
  what a random sample of the literature needs, and only a random sample can
  say how common a problem is. The gene sets here were chosen, not sampled.

A record names the gene sets made from the paper (`gene_lists[].gene_sets`), and
each of those curated here names the record (`study_records`).

## Four levels

Each checklist item belongs to one level, so a fault is charged once, where it
happened. The schema lists every item with its question.

| Level | Asks | Example of a problem |
|---|---|---|
| `experiments` | Could it answer the question? | no comparison group |
| `gene_lists` | Does the list capture the contrast it is named for? | paired samples compared as if unpaired |
| `enrichment_analyses` | Was the analysis run properly? | raw p-values called significant |
| `claims` | Does the conclusion follow? | activity inferred from expression alone |

## Answering an item

- `finding` is `ok`, `problem`, `not_reported` or `not_applicable`. **Leave an
  item out if you did not check it.** An absent item never means "no problem".
- `not_reported` means you looked and the paper doesn't say. It is not a
  mistake, and is never added to a count of problems. If you read only the
  abstract, leave methods items out instead.
- A `problem` needs an `effect` (`none`, `weakens`, `overturns`, `unknown`) and a
  note or a quote. `none` is common: a flawed method can still give a right answer.
- Set `acknowledged_by_authors` when the paper states the limitation itself.
- Describe the analysis, not the authors. Quote the paper's own words.
- Judge a paper against the practice of its year, and give the year with any rate.

`recheck` records what happened when a result was tested again (`holds`,
`weakened`, `does_not_hold`, `not_testable`), with the figures. When the figures
come from a computation, `script` names the code that prints them.

`provenance` says who assessed the paper, from what text, and against which
version of the checklist. A `draft` record has not been reviewed: don't count it
or cite it.

## Examples

| Record | Shows |
|---|---|
| `PMID_15516835` | A sound paired design. The fault is in the lists MSigDB derived from it, which mostly capture differences between donors, including sex. |
| `PMID_30348074` | Uncorrected p-values, with full tables deposited. The headline survives correction and other claims don't. |
| `PMID_42192833` | A filter that selects common variants, so the enriched terms aren't about the disease. The authors state the main limitation. |
| `PMID_31249312` | A cell atlas. One person supplies most nuclei in eight clusters, which the supplement shows and the marker tests ignore. |
| `PMID_31292543` | Markers listed at raw p-values. Harmless for large clusters, not for small ones. |
| `PMID_42865039` | Gene lists with almost nothing past correction. The authors say so. |
| `PMID_42420667` | The authors' own second analysis removes the enrichment that the abstract reports. |
| `PMID_24143183` | Three replicate arrays of a single clone, and pathway p-values that hold up when corrected. |

```bash
just curate-validate-studies              # schema, cross-references, term labels, PMID and title, quotes
just curate-validate-studies --offline    # schema, cross-references and species only
uv run python scripts/recheck_studies.py  # reprint every figure the rechecks quote
```

CI runs the offline checks on every record, the term labels and PMIDs on changed
records, and the quotes against the committed reference cache.

## Relation to `published_analyses`

`published_analyses` stays in the gene set files: it holds what a run returned
for that set, term by term. What is true of the whole run belongs here, so leave
`correction_status` and `flaws` out of the set's entry when the record assesses
the run. When the sets already carry them, move both fields into the new record,
after checking each against the paper. A flaw that shows only in one set's terms
stays on that set.

Every flaw `type` has an item here, which also records that an item was
checked and found sound:

| Value there | Item | Finding |
|---|---|---|
| `correction_status: uncorrected` | `multiple_testing` | `problem` |
| `inappropriate_background` / `background_not_reported` | `background` | `problem` / `not_reported` |
| `no_length_or_bias_correction` | `gene_level_bias` | `problem` |
| `input_differs_from_published_list` | `input_list` | `problem` |
| `direction_pooled` | `direction_separated` | `problem` |
| `locus_or_cluster_not_collapsed` | `independent_carriers` | `problem` |
| `terms_driven_by_few_genes` | `carriers_per_term` | `problem` |
| `selection_filter_drives_result` | `selection_neutrality` (gene list) | `problem` |
| `circular_selection` | `selection_independence` (gene list) | `problem` |
| `outdated_annotations` | `annotation_currency` | `problem` |
| `direct_annotations_only` | `annotation_propagation` | `problem` |
| `redundant_terms_counted_separately` | `redundancy` | `problem` |
| `tool_or_settings_not_reported` | `settings_reported` | `not_reported` |
| `none_identified` | every item answered `ok` | |

## Not settled

- Whether `published_analyses` should name the run here instead of repeating its tool and settings.
- Where to record other groups' use of a set as a GSEA target. It says nothing about the set's own paper.
- How well two assessors agree. Until that is measured, treat findings as one reader's opinion.
- Filling in species, platform and GEO accession from MSigDB's database, which has them for most sets.
