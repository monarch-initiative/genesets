# genesets

Curated GO interpretations of non-GO gene sets.

Each file in `curation/genesets/` records what one gene set (an MSigDB
single-cell, pathway, hallmark or phenotype set, a literature disease-activity
program, a GWAS/CRISPR convergence, or a ranked signature) means in Gene
Ontology terms: the GO terms that describe its biology, with a curator
judgment for each (`category`, `confidence`, `specificity`, `recovery_status`,
`insight`), the enrichment statistics that seeded it, and literature evidence
quoted verbatim. Every file is validated against a LinkML schema, its ontology
ids and labels, ontology drift (obsolete, merged and relabelled terms) and its
evidence snippets.

The corpus serves as a gold standard: a precision/recall benchmark for GO
enrichment methods and annotation variants, and content for a curated gene set
browser.

The enrichment engine and the evals that score methods against this corpus are
in [monarch-initiative/genesets-rs](https://github.com/monarch-initiative/genesets-rs)
(Rust CLI, the `genesets` Python package on PyPI, workflows, evals, docs). The
evals there read this repository's `curation/` directory at a pinned tag or
commit.

## Layout

```text
curation/
  genesets/         one YAML per curated human (and model-organism) set, plus
                    lit_members.gmt / model_organism_members.gmt memberships
  plants/           plant interpretations (potato)
  cgsa/             interpretations of the cGSA LLM-benchmark panel
  unverified/       sets whose gene lists have no traceable source; never scored
  rankings/         ranked-signature recipes (and the few committed .rnk.gz)
  schema/           the LinkML schema (genesets_interpretation.yaml)
  conf/             OAK and reference-validator configuration
  sources/          source material for some sets
  ontology_migrations.tsv   log of every ontology-drift migration
src/genesets_curation/   the curation tooling (`genesets-curate` CLI)
tests/                   its tests
scripts/                 capture and drafting helpers
docs/                    curation workflow, schema notes, design history
```

## Curation tooling

`genesets-curation` is a small Python package (no Rust) with a
`genesets-curate` CLI: validate, drift report and migration, manifest, report,
ranking builds and checks, and enrichment-seeded drafting.

```bash
uv run genesets-curate --help
just curate-validate          # every gate, every curated set
just curate-validate-changed  # offline gates on the sets changed since origin/main (what CI runs)
just curate-drift             # ontology drift report; just curate-migrate applies what the ontology declares
just curate-report            # precision/recall/F1
just curate-test              # pytest + doctests
```

Drafting from enrichment output (`genesets-curate draft`, `draft-ranked`,
`scripts/cgsa_draft/`) uses the optional `draft` extra
(`uv run --extra draft ...`) and the `genesets-rs` CLI from
monarch-initiative/genesets-rs (`cargo install --git
https://github.com/monarch-initiative/genesets-rs`).

## Contributing

Start from **`AGENTS.md`**, then the runbook skills in `.claude/skills/`:
`curate-geneset` (adding or reviewing an interpretation) and
`review-curation-pr` (the checklist PR review applies). `curation/README.md` is
the authority for the schema, the axes and the curation discipline.
