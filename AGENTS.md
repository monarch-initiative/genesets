# AGENTS.md — orientation for agents and contributors

Guidance for working in this repo. Read this first, then the skills and READMEs it
points to. (Applies to any coding agent; Claude Code also auto-loads the skills in
`.claude/skills/`.)

## What this repo is

This repo holds curated gene set interpretations.

- **`curation/`** — a hand-curated **GO-interpretation gold standard**: one
  `genesets/<SET>.yaml` per non-GO gene set recording, per GO term, a curator
  judgment. It doubles as a precision/recall benchmark for enrichment methods.
- **`curation/studies/`** — one record per source paper (draft): its experiments, how each
  gene list was cut, its enrichment runs and claims, each assessed for rigor. Sets
  point to it with `study_records`.
- **`src/genesets_curation`** — the curation tooling, a small Rust-free Python
  (uv) package with a `genesets-curate` CLI (typer): validate, drift/migrate,
  manifest, report, rankings, drafting. Run it via `uv run genesets-curate …`.

The code lives in
[monarch-initiative/genesets-rs](https://github.com/monarch-initiative/genesets-rs):
the `genesets-rs` enrichment engine and CLI, the `genesets` Python package, the
workflows, the evals (including `evals/iba_vs_benchmark/`, which scores GOA
evidence variants against this gold) and the `evaluate-enrichment` skill. Its
evals read `curation/` here at a pinned tag or commit. Drafting needs the
`genesets-rs` CLI (`uv run --extra draft …`); nothing else here needs Rust.

## The two workflows you'll most likely continue

| Task | Skill | Deep doc |
|---|---|---|
| Add/review a curated GO interpretation of a gene set | `.claude/skills/curate-geneset/SKILL.md` | `curation/README.md` + `curation/schema/genesets_interpretation.yaml` |
| Record a flaw in a paper, or in how its sets were cut | `.claude/skills/curate-geneset/SKILL.md` | `curation/studies/README.md` |
| Review a curation PR (or self-review before opening one) | `.claude/skills/review-curation-pr/SKILL.md` | `curation/README.md` |
| Evaluate an enrichment method / GOA evidence variant vs the gold | `evaluate-enrichment`, in genesets-rs | `evals/iba_vs_benchmark/README.md` in genesets-rs |

The skills are runbooks; the READMEs are the authority for the schema, the
categories, and the findings. Don't duplicate — extend.

## Conventions (this repo)

- **uv, never `requirements.txt`.** Python commands go through `uv run …`.
- **`just` over raw commands.** Key targets: `just curate-validate` (5-gate
  validation of every interpretation), `just curate-test` (pytest + doctests),
  `just curate-report` (precision/recall/F1), `just curate-validate-schema`.
- **No try/except cheating.** If something throws unexpectedly, fix the cause;
  don't wrap it to swallow the error.
- **Doctests are tests** — keep them green (`just curate-test`).

## The non-negotiable curation discipline (why this gold standard is trustworthy)

- **Ground in the real membership.** Curate a set from its actual gene list, not
  the cell type's textbook markers. This is what makes `recovery_status` honest.
- **Every gene list has a source someone can check.** A literature set's description names
  the paper and the exact table, supplement or dataset its genes were taken from. Never
  write a gene list from memory. Validation fails a set outside MSigDB that has no row in
  a `*_members.gmt` file. Sets without a source are in `curation/unverified/`,
  which nothing scores; its README says how to bring one back.
- **OLS-verify every ontology id+label and reject obsolete terms.** Validation and
  CI fail any term whose id is not live, or whose label is not the ontology's own
  label for that id. A mismatch usually means the wrong id: find the right one,
  and never edit the label to match the id.
- **GO changes are maintenance, not emergencies.** After a GO release, run
  `just curate-drift`, then `just curate-migrate` for what GO declares
  (plain renames, merges, single `replaced_by`). Label mismatches, and obsoletions
  without a single replacement, need a curator `--map OLD=NEW` decision grounded in the members'
  annotations. Every change is logged to `curation/ontology_migrations.tsv`.
  Never hand-edit ids to silence the gate.
- **A PMID is cited with the title of the paper you read.** Validation and CI ask
  PubMed for each PMID's title and fail when it isn't the `reference_title` beside
  it. Look a PMID up; never write one from memory. If they disagree, cite the paper
  you meant, or drop the citation. A PMID only in a description gets a warning.
- **Evidence snippets are verbatim or absent.** The reference-validator
  substring-checks every `snippet` against the cited paper. Never fabricate a
  quote, a gene, or a PMID.
- **The reference cache is committed; never hand-edit it.** Every reference a
  set quotes with a `snippet` must have a file in `curation/references_cache/`,
  committed in the same PR; a reference cited without a snippet needs none. Validation creates the file for a newly cited reference (or run
  `just curate-fetch-reference PMID:<id>`); it never rewrites a committed one
  (`trust_cached_entries`). Before committing a new file, check that it holds the
  paper, not a PMC bot-check or publisher landing page. CI validates snippets
  against this cache with no network, so a missing file fails the PR.
- **A flaw of the paper is recorded once.** Write it in the paper's study record
  (`curation/studies/PMID_<id>.yaml`) and link every curated set from that paper with
  `study_records`, instead of restating it per set. `just curate-study-flaws` lists
  papers whose flaws are repeated on their sets.
- **The eval measures the gold; it must never refit it.** `category` (biology) is
  the scored authority. `recovery_status`/`insight` are curator judgments
  adjudicated on GOA facts, never auto-updated to match a tool's output — that
  would make recall-vs-gold circular. See the Guardrail section in
  `evals/iba_vs_benchmark/README.md` (in genesets-rs). **If you are editing the gold to raise a
  recall number, stop.**

## Before you open / extend a PR

1. `just curate-validate` — all interpretation YAMLs pass the 5 gates, and
   `just curate-validate-studies` if you touched a study record
   (`just curate-drift` must report no unresolved drift).
2. `just curate-test` — unit + doctests pass.
   Report the results of 1 and 2 in the PR description (the CI reviewer
   cannot run them).
3. Do not edit `curation/genesets/manifest.tsv`: it is derived from the YAML and
   not committed. Run `just curate-manifest` if you need the index locally.
4. Eval numbers are optional in a curation PR. If you have them (the
   **evaluate-enrichment** pipeline in genesets-rs, pointed at your branch with
   `GENESETS_CURATION`), put them in the PR description with the GO release;
   the eval README's headline numbers are refreshed in genesets-rs, not here.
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
  stance), with a coded `correction_status` (the only place a missing
  multiple-testing correction is recorded) and `flaws` in how each was run, each
  a `type` with an optional `note`. A historical record, never scored and never
  used to set the axes above.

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
against that species' GAF by `scripts/run_model_organism_eval.py` in genesets-rs;
see `evals/model_organism_benchmark/README.md` there. Never put them in a `goa_human` run.

## Gotchas

- Two GO versions are in play: OAK's `sqlite:obo:go` build (validation, here)
  and the release `prepare_go_eval.py` downloads (eval, in genesets-rs). Pin the eval with
  `--go-release YYYY-MM-DD` and check the scorer's `eval GO version` line.
  The dated-release archive moved the human GAF to
  `annotations/gaf/HUMAN-uniprot.gaf.gz` in mid-2026; `go_release_urls()`
  resolves either layout.

- `cmungall/genesets-rs` is an old name that **redirects to
  `monarch-initiative/genesets`** (this repo), not to the new
  `monarch-initiative/genesets-rs`; pushes to it print a "repository moved"
  notice but succeed, and PRs land here.
- CI (`.github/workflows/curation.yml`) validates only the YAMLs a PR changes:
  the offline gates, and in a job of its own the ontology term and citation
  gates, which need the network. Run the full
  `genesets-curate validate` locally before a PR.
- The Descartes fetal atlas (`DESCARTES_FETAL_*` sets) is **PMID:33184181**, not
  `32848094` (a Dravet-syndrome paper) — a citation that's easy to get wrong.
