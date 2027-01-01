---
name: curate-geneset
description: >-
  Use when curating or reviewing a GO-term interpretation of a non-GO gene set
  (MSigDB C8/C2/H, literature disease-activity, or GWAS/CRISPR genetics), or of
  a ranked signature (a score per gene: DE contrast, gene-level GWAS/exome
  statistics, CRISPR screen), for the curation/ gold standard in this repo.
  Covers grounding in the real membership or leading edge, OLS term
  verification, the category / recovery_status / insight axes, evidence,
  series, the 5-gate validator, and folding the set into the eval.
---

# Curating a GO interpretation of a gene set

You are adding (or reviewing) one `curation/genesets/<SET>.yaml` — a curator's
GO-term interpretation of a non-GO gene set — to a hand-curated gold standard
that doubles as a precision/recall benchmark for `genesets-rs`. One YAML per set.

**Read first:** `curation/README.md` (the categories, recovery_status, insight,
sources, series, evidence — the authority) and the schema
`curation/schema/genesets_interpretation.yaml` (slots + enums). Match the house
style of an existing file, e.g. `curation/genesets/TRAVAGLINI_LUNG_CILIATED_CELL.yaml`.

## The one rule that governs everything: ground in the *actual* membership

**Before asserting any biology, read the set's real gene list.** Do not curate
from the cell type's textbook markers — curate from what is actually in the set.
This is what makes `recovery_status` honest and is the most common way agents go
wrong (e.g. a fetal "photoreceptor" set that lacks RHO/PDE6; a "chromaffin" set
that lacks TH/DBH; a "pro-B" set dominated by cell-cycle genes).

How to get the membership:
- **MSigDB sets** (`MSIGDB:<NAME>`, collections C8/C2/H/…): `_id` on
  mygeneset.info equals the MSigDB set name. Fetch with
  `genesets-workflows fetch-mygeneset` from genesets-rs (or query `_id:"<NAME>"` on
  mygeneset.info directly). The full
  list is also what gets folded into the eval.
  If the name returns nothing, the set does not exist: stop, and never curate
  from the cell type or pathway the name suggests. The validator checks every
  `MSIGDB:` id against MSigDB's own list of names.
- **Literature sets** (`LIT:` ids): the defining paper *is* the identity,
  membership, and evidence. For short, explicit lists (GWAS loci, CRISPR hits,
  causal-gene panels) capture the genes verbatim from the primary source,
  HGNC-normalize, and append to `curation/genesets/lit_members.gmt` (tab-sep:
  `<gene_set_name>\tcurated_literature_membership\tGENE1\tGENE2…`). The GMT
  `set_id` MUST equal the YAML `gene_set_name`. Name the table, supplement or
  dataset the genes came from in the `description`, with any filter you applied,
  so the list can be rebuilt. No source, no set: never assemble genes from memory.
  Validation fails a `LIT:` set with no GMT row. Check MSigDB first: when it has
  the paper's list, curate that set under its `MSIGDB:` id instead.

Every gene symbol you write in a note must be in the membership, spelled as it
is there (`NPC1`, not `NPCA1`; current HGNC, not an old alias), unless the note
says it is absent. A carrier list names the members GOA actually annotates to
that term, not every member of the pathway.

**Keep the set's direction as named.** `X_VS_Y_UP` is higher in X; `_DN` is
higher in Y. Reinterpret the sign only from the GEO sample assignment or the
paper, cited in the YAML. A few genes, or which terms enrichment returned,
never settle a direction. When the name has no explicit contrast (a bare
`_UP`/`_DN`, a time point), take the comparison from the GEO record or paper
(usually vs baseline or control) and say which it is in the description.

## Ranked signatures: ground in the leading edge

When the source scores every measured gene, curate the ranking rather than a
thresholded list (full detail: "Ranked signatures" in `curation/README.md`).

1. Write `curation/rankings/<NAME>.recipe.yaml` (copy an existing one: source
   URL + SHA-256, table format, gene/score columns, id type, transform, pinned
   HGNC release) and run `genesets-curate build-ranking` on it. It
   writes `<NAME>.rnk.gz` reproducibly and reports rows dropped for a missing
   score or symbol; put those counts in `score_description`.
2. Decide `signed`: is the low end a second program (fold change, t) or just
   "not associated" (p-values, MAGMA Z)? Unsigned rankings get UP associations
   only.
3. Run `genesets-rs gsea ... --leading-edge-genes` (the CLI from
   monarch-initiative/genesets-rs), with both `--statistic ks`
   and `--statistic wilcoxon`. KS suits a concentrated top, Wilcoxon a broad
   shift. If KS finds nothing and Wilcoxon does, the signal is diffuse: use
   Wilcoxon and say so in the description.
4. `genesets-curate draft-ranked` from the significant rows, then
   adjudicate as below. The leading edge plays the membership's role: read it
   and name its genes in `curator_note`.
5. Watch for score confounds. Burden and GWAS gene scores track gene length
   and constraint, so a modest shift across long neuronal genes is not yet
   biology; keep confidence at medium or below and say why. For GWAS gene
   scores count independent loci in each leading edge (an HLA or APOE block is
   one finding, however many genes), and for p-value-derived scores do not
   trust weighted KS (`--weight 1`): use Wilcoxon or `--weight 0`.
   Biologically core terms that whole-term tests miss (a strong gene diluted in
   a big term) still go in, as curator-added CORE terms with their nominal
   stats, so the ranked benchmark measures the miss. For CRISPR screens, score
   small complexes with `--min-size 5`, and record fitness, non-expression and
   shared-guide artefacts as `nonspecific`/`false_association` (see "Ranked
   signatures" in `curation/README.md`); they are useful negative controls.
6. `universe_gap` replaces `membership_gap` (genes not measured). Measured but
   unmoved is a result: put it in the description, not in a gap.

## Per-term: the three orthogonal axes

For each association set `category`, `confidence`, `specificity`, `seed_source`,
`recovery_status`, and (on core/supporting terms) `insight`, plus a `curator_note`
and optional `evidence`. Aim for ~5–7 associations: the cell/state's defining
core terms (a process + a component), 1–2 supporting, at most one `nonspecific`
*only if* the membership clearly carries it (don't invent a housekeeping hit).

**Do not seed the gold only from enrichment.** A set whose every association is
`enrichment_recovered` scores ~100% recall by construction. Read the set's name
and description: the biology it names (a Hallmark's titular process, the
transport or sterol-regulation genes its description calls out) goes in as
`curator_added`, with the `recovery_status` the membership and GOA give it.

**Exception: fully adjudicated sets.** When the set is being made scoreable for
precision, label *every* pooled hit of the compared variants instead, however
many there are, give every noise term an `artifact_cause`, and add a
`hit_adjudication` block. Label blind to which variant reported each hit. See
"Noise labels and precision" in `curation/README.md`.

1. **`category` — the biology** (authoritative; NOT driven by annotation state).
   `core_process` / `core_component` / `supporting_process` /
   `marker_driven_plausible` / `nonspecific` / `false_association`. A term that is
   biologically core stays core even if no annotation supports it. Noise terms
   (`nonspecific`, `false_association`) also get an `artifact_cause`.

2. **`recovery_status` — grounded in the actual membership** (orthogonal to
   category). Name the specific present/absent genes in the `curator_note`:
   - `annotation_supported` — carrier genes are in the set; enrichment recovers it.
     Look the carriers up in GOA and name them. A gene famous for a process often
     lacks the term: FN1 has no `extracellular matrix organization` annotation.
   - `annotation_gap` — relevant genes ARE in the set but GO annotation is too
     shallow. The gap is GO's (a GO-annotation curation target). `seed_source: curator_added`.
   - `membership_gap` — the carrier genes are NOT in the set (legacy/incomplete
     set, or a fetal signature lacking its mature effectors). The term still
     belongs in a complete description. `seed_source: curator_added`.

3. **`insight` — interpretive value** (only on core/supporting). The tightened rule:
   - `confirmatory` — entailed by the set's construction/identity (the default for
     a marker signature; ALL generic hallmarks — proliferation, apoptosis and its
     regulation, generic PI3K/MAPK, known disease OXPHOS, expected immune terms
     such as response to cytokine or inflammatory response).
   - Do not name a set's biology with a "response to X" term that restates the
     experiment (response to wounding, metal ion, chitin...). Name the mechanism
     BP instead (JA biosynthesis, peptidase inhibition, copper ion homeostasis).
     Add it as a curator-added `annotation_gap` if the genes lack it. Keep an
     enriched stimulus term only as `marker_driven_plausible`/`nonspecific`. See
     "Name the mechanism, not the stimulus" in `curation/README.md`.
   - `mechanistic` — a SPECIFIC, non-obvious process not entailed by construction;
     a genuine enrichment insight. Use sparingly (~10% of terms corpus-wide). When
     in doubt, it's confirmatory.

## Anti-hallucination discipline (non-negotiable)

- **OLS-verify every ontology id+label** (GO/CL/UBERON/MONDO/…) before writing it.
  Use the OLS MCP (`mcp__claude_ai_OLS__search` / `fetch`). Confirm the id resolves
  to the *exact* label and is **not obsolete**. Never invent ids; if unsure, search
  by label and use the returned id.
- **The validator fails any wrong term.** An id that is obsolete, merged or
  unknown fails, and so does a label that is not the ontology's own for that id.
  On `label_mismatch`, look up the label you meant and use its id; never edit the
  label to match the id. A new species needs `just curate-add-taxon NCBITaxon:<id>`,
  committed with the set. When GO changes under existing files, don't
  hand-edit: `just curate-drift` reports and `just curate-migrate` applies what GO
  declares. For an obsoletion with no single replacement, pick the replacement
  from the members' actual annotations and record it with
  `genesets-curate drift FILE --map OLD=NEW --note "..."`, then update
  the `curator_note` and re-check `recovery_status`. Every change lands in
  `curation/ontology_migrations.tsv`.
- **Evidence snippets are verbatim or absent.** Include an `evidence` item with a
  `snippet` ONLY if you retrieved the exact text from the cited paper (PubMed MCP)
  and copied it character-for-character — the reference-validator substring-checks
  it and fails on any mismatch. Otherwise use `curator_note` only. Never fabricate.
  Any item with a `snippet` must also carry a `reference`.
- **Cite the source study.** Put the set's defining paper (or the GEO
  record's paper) on at least one association as `evidence` with a verified
  `reference`; a reference without a snippet is fine. If you cannot resolve a
  PMID, leave it out and say so in the PR; never guess one.
- **Cite the right paper.** Look each PMID up and copy the title into
  `reference_title`; validation fails when PubMed has a different title for that
  PMID. If it fails, find the paper you meant. Change the title only if the PMID
  is the paper you read. (The Descartes fetal atlas is
  `PMID:33184181`, not `32848094` — a recurring trap.)

## Flaws of the paper go in its study record

When a problem belongs to the paper, or to how the set was cut from its data (one
donor, no control, genes called on raw p, pooled directions, donor pairing dropped
by MSigDB), write it once in `curation/studies/PMID_<id>.yaml` and add
`study_records: [PMID:<id>]` to every curated set from that paper. Don't restate it on
each set. Before curating a set, check whether its paper has a record:

```bash
just curate-study-flaws PMID:<id>     # flaws already coded on the paper's sets, and its record
```

`curation/studies/README.md` has the steps and says which problems stay on the set.

## Prior enrichment results (`published_analyses`)

If the defining paper, or a later paper, ran enrichment on the set, record
each run under `published_analyses`, one entry per paper and setting: tool,
annotation source and date, membership size and how it differs from yours,
correction, threshold, number significant, and the terms the argument rests
on (`reported_terms`, with `authors_stance`). Unless the paper's study record
assesses the run, set `correction_status`
(`corrected` / `uncorrected` / `not_stated`) and `flaws`, from the paper's
methods and result tables: check the correction, the background, the input
list, pooled directions, loci or gene clusters, and terms resting on one to
three genes. Each flaw is a `type` plus an optional `note` saying where in the
paper or its tables it shows. Significance called on raw p-values is
`correction_status: uncorrected`, not a flaw. Three types have a strict test:
`outdated_annotations` needs a release more than 2 years older than the paper's
submission (publication, if submission is unknown);
`no_length_or_bias_correction` needs evidence of the bias, listed with a worked
example in `curation/README.md`; and `inappropriate_background` needs a known
universe, so it never goes with `background_not_reported`. Use a single
`type: none_identified` when you checked and found nothing, even if
`correction_status` is `uncorrected`; leave
either field out only when you could not read the paper. Copy `reported_id` and
`reported_label` as printed; map each to a current, OLS-verified, non-obsolete
GO `term`, or leave the mapping out. Fetch deposited result tables when
available (`data_url`) and take stats from them rather than from prose. This
block is a record, not gold: it never sets category or recovery_status. See
"Published analyses" in `curation/README.md`.

## Pairs / series

Link contrasting poles of one axis with `series` (a shared `SERIES:<NAME>` id) and
`series_role` (this set's pole, free text). Add the field to *both/all* poles
(edit the partner files too). Only use it when at least two poles are curated
and they are expected to resolve differently (UP vs DN, A vs B, distinct time
points). Sets that only share a study, or that all resolve to the same program,
get no series; nor does a lone pole. The eval checks that opposite poles resolve to
contrasting GO interpretations — e.g. `SERIES:PANCREATIC_ISLET` alpha/beta/delta,
`SERIES:MYELINATING_GLIA` central/peripheral.

## Validate

```bash
# 5 gates: linkml structural, references (snippets verbatim, each PMID the paper
# its title names), ontology terms (id live, label exact), MSigDB set id, ranking
# (file, checksum, leading edges, directions; ranked entries only)
uv run genesets-curate validate curation/genesets/<SET>.yaml   # exit 0 = pass
```
Iterate until exit 0. Validate the whole corpus before a PR with `just curate-validate`.

Validation writes a file to `curation/references_cache/` for each newly cited
reference. Commit the files for references you quote with a `snippet` (others
need none) with the set (check each holds the paper, not a
bot-check page); never hand-edit or regenerate a committed one. CI re-runs the
reference check offline against the committed cache (`just curate-validate-references-offline`).
Then self-review the diff with `.claude/skills/review-curation-pr/SKILL.md`, the
checklist the PR reviewer applies, and fix what it finds before opening the PR.

Run `just curate-test`. Do not add or edit `curation/genesets/manifest.tsv`: the
index is derived from the YAML, gitignored, and written on demand by
`just curate-manifest`. A curation PR touches only the set's own files.

## Fold the set into the eval (so it becomes scoreable)

A set is only evaluable if its membership is in the eval's `queries.gmt`. MSigDB
sets come from the mygeneset base; `LIT:` sets come from `lit_members.gmt`. The
evals live in monarch-initiative/genesets-rs and read this corpus at a pinned
ref, so a new set is scored when that pin moves past it; nothing else is needed
in the curation PR. Eval numbers in the PR description are optional: if you
want them, run genesets-rs's **evaluate-enrichment** skill with
`GENESETS_CURATION` pointing at your branch's `curation/`, and quote the GO
release.
Ranked signatures need no membership: `evals/gsea_benchmark` (in genesets-rs)
scores every entry with a `ranking` block on its real scores.

## The guardrail (read `evals/iba_vs_benchmark/README.md` in genesets-rs)

The eval *measures* the gold; it must never *refit* it. `category` is the scored
truth. `recovery_status`/`insight` are curator judgments adjudicated against GOA
facts during curation — never auto-updated to match whatever a tool happened to
recover (that would make recall-vs-gold circular). When the eval surfaces a
disagreement (a `gap_recovered` term), it is a review item, decided on the merits,
not an automatic relabel.
