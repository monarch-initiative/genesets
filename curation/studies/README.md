# Study records (draft)

One file per paper: the experiment, how each gene list was cut from it, the
enrichment analyses run on the lists, and what the authors concluded, with an
assessment of rigor at each level. The schema is `../schema/study.yaml`.

**Status: draft.** The schema has been tried on three papers, and nothing reads
these files yet. The records are not scored, and they never set `category`,
`recovery_status` or `insight` in a gene set.

## Why a record per paper

- Many gene sets share a paper: about 2,700 of the MSigDB sets here come from about 400.
  A fault recorded on each set would be repeated, and counted, many times.
- The fault may not be the paper's. MSigDB cut most C6 and C7 sets from
  deposited data itself, so each list records who made it (`made_by`).
- A paper can be assessed without any of its gene sets being curated. That is
  what a random sample of the literature needs, and only a random sample can
  say how common a problem is. The gene sets here were chosen, not sampled.

A record names the gene sets made from the paper (`gene_lists[].gene_sets`). The
gene set files don't point back, so their schema, and the copy of it in
genesets-rs, are unchanged.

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

## The three examples

| Record | Shows |
|---|---|
| `PMID_15516835` | A sound paired design. The fault is in the lists MSigDB derived from it, which mostly capture differences between donors, including sex. |
| `PMID_30348074` | Uncorrected p-values, with full tables deposited. The headline survives correction and other claims don't. |
| `PMID_42192833` | A filter that selects common variants, so the enriched terms aren't about the disease. The authors state the main limitation. |

```bash
just curate-validate-studies              # schema, cross-references, term labels, PMID and title, quotes
just curate-validate-studies --offline    # schema, cross-references and species only
uv run python scripts/recheck_studies.py  # reprint every figure the rechecks quote
```

CI runs the offline checks on every record, the term labels and PMIDs on changed
records, and the quotes against the committed reference cache.

## Relation to `published_analyses` and PR #1769

`published_analyses` stays in the gene set files: it holds what a run returned
for that set, term by term. What is true of the whole run belongs here.

PR #1769 adds `correction_status` and a list of `flaws` to each published
analysis. Every flaw `type` has an item here, which also records that an item was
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
