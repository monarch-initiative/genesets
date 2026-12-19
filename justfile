set shell := ["bash", "-euo", "pipefail", "-c"]

# The enrichment engine, its Python bindings, the workflows and the evals live in
# https://github.com/monarch-initiative/genesets-rs. This justfile covers the
# curated corpus and its tooling (the genesets-curation package in src/).

curation_schema := "curation/schema/genesets_interpretation.yaml"
curation_oak := "curation/conf/oak_config.yaml"
gc := "uv run genesets-curate"

# List available recipes.
default:
    @just --list

# Run the curation test suite (pytest + doctests).
curate-test:
    uv run pytest tests -v
    uv run pytest --doctest-modules src/genesets_curation -v

# Build every curated ranking from its recipe (committed ones are checked to rebuild unchanged).
curate-build-rankings:
    for r in curation/rankings/*.recipe.yaml; do \
      {{gc}} build-ranking "$r" || exit 1; \
    done

# Validate every interpretation YAML under curation/genesets; report every failing file, not just the first.
curate-validate: curate-build-rankings
    failed=(); \
    for f in curation/genesets/*.yaml; do \
      echo "== $f =="; \
      {{gc}} validate "$f" || failed+=("$f"); \
    done; \
    if (( ${#failed[@]} )); then \
      printf 'FAILED (%d):\n' "${#failed[@]}"; printf '  %s\n' "${failed[@]}"; exit 1; \
    fi

# Offline gates (schema, ranking, noise labels, warnings) on the interpretation YAMLs changed since base; what CI runs.
curate-validate-changed base="origin/main":
    #!/usr/bin/env bash
    set -euo pipefail
    files=()
    while IFS= read -r f; do files+=("$f"); done < <(
      git diff --name-only --diff-filter=AMR "{{base}}...HEAD" -- \
        'curation/genesets/*.yaml' 'curation/plants/genesets/*.yaml' 'curation/cgsa/genesets/*.yaml')
    if (( ${#files[@]} == 0 )); then echo "no changed interpretation YAML"; exit 0; fi
    # A ranked set's ranking file is rebuilt from its recipe unless it is committed.
    for f in "${files[@]}"; do
      rnk=$(sed -n 's/^  file: \(.*\.rnk\.gz\)$/\1/p' "$f")
      if [[ -n "$rnk" && ! -e "$(dirname "$f")/$rnk" ]]; then
        {{gc}} build-ranking "$(dirname "$f")/${rnk%.rnk.gz}.recipe.yaml"
      fi
    done
    failed=()
    for f in "${files[@]}"; do
      echo "== $f =="
      {{gc}} validate "$f" --offline || failed+=("$f")
    done
    if (( ${#failed[@]} )); then
      printf 'FAILED (%d):\n' "${#failed[@]}"; printf '  %s\n' "${failed[@]}"; exit 1
    fi
    echo "validated ${#files[@]} changed file(s) offline"

# Print the warn-only curation checks (enrichment-only seeds, lone series, note symbols) across the corpus.
curate-warnings:
    {{gc}} warnings

# Report ontology drift (obsolete / merged / relabelled terms) across the corpus against the current ontologies.
curate-drift:
    {{gc}} drift

# Migrate the drift the ontology itself declares (relabels, merges, single replaced_by); log to curation/ontology_migrations.tsv.
curate-migrate:
    {{gc}} drift --apply

# Write the index of curated sets (manifest.tsv, derived from the YAML; not committed).
curate-manifest:
    {{gc}} manifest --dir curation/genesets
    {{gc}} manifest --dir curation/cgsa/genesets

# Validate the schema's own ontology-term meanings.
curate-validate-schema:
    uv run linkml-term-validator validate-schema {{curation_schema}} -c {{curation_oak}}

# Build the precision/recall report over all curated C8 interpretations.
curate-report out="curation/report.tsv":
    {{gc}} report --dir curation/genesets -o {{out}}

# Validate every plant interpretation YAML under curation/plants/genesets.
curate-validate-plants:
    for f in curation/plants/genesets/*.yaml; do \
      echo "== $f =="; \
      {{gc}} validate "$f" --skip-references || exit 1; \
    done

# Build the precision/recall report over all curated plant interpretations.
curate-report-plants out="curation/plants/report.tsv":
    {{gc}} report --dir curation/plants/genesets -o {{out}}
