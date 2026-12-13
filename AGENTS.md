# AGENTS.md — orientation for agents and contributors

Guidance for working in this repo. Read this first, then the skills and READMEs it
points to. (Applies to any coding agent; Claude Code also auto-loads the skills in
`.claude/skills/`.)

## What this repo is

- **`genesets-rs`** (Rust, `src/`, `Cargo.toml`) — a fast Fisher-exact GO
  enrichment tool. Build with `cargo build --release`; the binary is `genesets-rs`.
- **`python/genesets-workflows`** — a Python (uv) workflow + curation layer with a
  `genesets-workflows` CLI (typer). Run anything in it via
  `uv run --project python/genesets-workflows --extra curation …`.
- **`curation/`** — a hand-curated **GO-interpretation gold standard**: one
  `genesets/<SET>.yaml` per non-GO gene set recording, per GO term, a curator
  judgment. It doubles as a precision/recall benchmark for the enrichment tool.
- **`evals/`** — evaluations, including `iba_vs_benchmark/` (scoring GOA evidence
  variants against the curated gold).

## The two workflows you'll most likely continue

| Task | Skill | Deep doc |
|---|---|---|
| Add/review a curated GO interpretation of a gene set | `.claude/skills/curate-geneset/SKILL.md` | `curation/README.md` + `curation/schema/genesets_interpretation.yaml` |
| Review a curation PR (or self-review before opening one) | `.claude/skills/review-curation-pr/SKILL.md` | `curation/README.md` |
| Evaluate an enrichment method / GOA evidence variant vs the gold | `.claude/skills/evaluate-enrichment/SKILL.md` | `evals/iba_vs_benchmark/README.md` |

The skills are runbooks; the READMEs are the authority for the schema, the
categories, and the findings. Don't duplicate — extend.

## Conventions (this repo)

- **uv, never `requirements.txt`.** Python commands go through
  `uv run --project python/genesets-workflows …`.
- **`just` over raw commands.** Key targets: `just curate-validate` (5-gate
  validation of every interpretation), `just curate-test` (pytest + doctests),
  `just curate-report` (precision/recall/F1), `just curate-validate-schema`.
- **No try/except cheating.** If something throws unexpectedly, fix the cause;
  don't wrap it to swallow the error.
- **Doctests are tests** — keep them green (`just curate-test`).

## The non-negotiable curation discipline (why this gold standard is trustworthy)

- **Ground in the real membership.** Curate a set from its actual gene list, not
  the cell type's textbook markers. This is what makes `recovery_status` honest.
- **OLS-verify every ontology id+label and reject obsolete terms.** The validator's
  4th gate (ontology drift) checks every term for obsolescence, merges and
  relabels; the `sqlite:obo` builds retain labels for obsolete classes, so
  id+label validation alone is not enough.
- **GO changes are maintenance, not emergencies.** After a GO release, run
  `just curate-drift`, then `just curate-migrate` for what GO declares
  (relabels, merges, single `replaced_by`). Obsoletions without a single
  replacement need a curator `--map OLD=NEW` decision grounded in the members'
  annotations. Every change is logged to `curation/ontology_migrations.tsv`.
  Never hand-edit ids to silence the gate.
- **Evidence snippets are verbatim or absent.** The reference-validator
  substring-checks every `snippet` against the cited paper. Never fabricate a
  quote, a gene, or a PMID.
- **The reference cache is committed; never hand-edit it.** Every reference a
  set cites must have a file in `curation/references_cache/`, committed in the
  same PR. Validation creates the file for a newly cited reference (or run
  `just curate-fetch-reference PMID:<id>`); it never rewrites a committed one
  (`trust_cached_entries`). Before committing a new file, check that it holds the
  paper, not a PMC bot-check or publisher landing page. CI validates snippets
  against this cache with no network, so a missing file fails the PR.
- **The eval measures the gold; it must never refit it.** `category` (biology) is
  the scored authority. `recovery_status`/`insight` are curator judgments
  adjudicated on GOA facts, never auto-updated to match a tool's output — that
  would make recall-vs-gold circular. See the Guardrail section in
  `evals/iba_vs_benchmark/README.md`. **If you are editing the gold to raise a
  recall number, stop.**

## Before you open / extend a PR

1. `just curate-validate` — all interpretation YAMLs pass the 5 gates
   (`just curate-drift` must report no unresolved drift).
2. `just curate-test` — unit + doctests pass.
   Report the results of 1 and 2 in the PR description (the CI reviewer
   cannot run them).
3. Do not edit `curation/genesets/manifest.tsv`: it is derived from the YAML and
   not committed. Run `just curate-manifest` if you need the index locally.
4. If you added evaluable sets, re-run the **evaluate-enrichment** pipeline and
   put the numbers in the PR description. Do not edit
   `evals/iba_vs_benchmark/README.md` in a curation PR: its numbers move with
   GO/GOA releases as well as with the gold, and concurrent curation PRs
   conflict on it. Refresh it in a separate eval PR, with the
   **evaluate-enrichment** skill.
5. Self-review with `.claude/skills/review-curation-pr/SKILL.md` (the checklist
   the PR reviewer applies).

## Schema axes at a glance (full detail in `curation/README.md`)

- `category` — the biology (core/supporting/nonspecific/…); authoritative.
- `recovery_status` — `annotation_supported` / `annotation_gap` / `membership_gap`;
  grounded in the actual membership; orthogonal to `category`.
- `insight` — `confirmatory` vs `mechanistic`; the eval's recall splits on this
  (mechanistic insight is ~2× harder to recover).
- `series` / `series_role` — link contrasting poles of one axis (both poles get the
  field) so the eval can check they resolve to contrasting interpretations.
- `published_analyses` — enrichment runs earlier papers reported on the set
  (tool, annotations, membership, correction, reported terms and the authors'
  stance). A historical record, never scored and never used to set the axes
  above.

## Sources in the corpus

MSigDB (`MSIGDB:` — C8 single-cell, C2 pathways, H hallmark, C5:HPO phenotypes)
and literature (`LIT:` — `DISEASE_ACTIVITY` cell-state programs and `GENETIC`
GWAS/CRISPR convergences, with membership captured into
`curation/genesets/lit_members.gmt`). Ranked signatures (a score per gene,
analyzed with `genesets-rs gsea`) carry a `ranking` block pointing at
`curation/rankings/<NAME>.rnk.gz`; see "Ranked signatures" in
`curation/README.md`.

Non-human sets (mouse MSigDB M2 and rat-symbol MSigDB sets, CTD chemical-gene sets for worm/fly/zebrafish
as `MYGENESET:` ids, and budding/fission yeast deletion screens as `LIT:YEAST_*` /
`LIT:POMBE_*` from SGD / PomBase phenotypes) carry their own `taxon`. Their membership is in
`curation/genesets/model_organism_members.gmt`, and they are scored per species
against that species' GAF by `scripts/run_model_organism_eval.py`; see
`evals/model_organism_benchmark/README.md`. Never put them in a `goa_human` run.

## Gotchas

- Two GO versions are in play: OAK's `sqlite:obo:go` build (validation) and the
  release `prepare_go_eval.py` downloads (eval). Pin the eval with
  `--go-release YYYY-MM-DD` and check the scorer's `eval GO version` line.
  The dated-release archive moved the human GAF to
  `annotations/gaf/HUMAN-uniprot.gaf.gz` in mid-2026; `go_release_urls()`
  resolves either layout.

- `origin` (`cmungall/genesets-rs`) **redirects to `monarch-initiative/genesets`**;
  pushes print a "repository moved" notice but succeed, and PRs land there.
- The Descartes fetal atlas (`DESCARTES_FETAL_*` sets) is **PMID:33184181**, not
  `32848094` (a Dravet-syndrome paper) — a citation that's easy to get wrong.
