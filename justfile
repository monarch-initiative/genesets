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

# Add MSigDB releases (e.g. v2026.2.Hs) to the index of real set names that validation checks ids against.
curate-msigdb-index +releases:
    {{gc}} msigdb-index {{releases}}

# Add --force to rebuild an entry on purpose; validation never rewrites a committed one.
# Cache one cited reference (e.g. PMID:12345678) into curation/references_cache/; commit the new file.
curate-fetch-reference id *args:
    uv run linkml-reference-validator cache reference "{{id}}" \
      --cache-dir curation/references_cache --config curation/conf/reference_validator_config.yaml {{args}}

# Takes interpretation YAMLs (default: all of curation/genesets, and the study records). Fails if validation leaves a new or changed
# file in curation/references_cache/, i.e. a cited reference whose cache entry was not committed.
# Check every evidence snippet against the committed reference cache, offline (what CI runs).
curate-validate-references-offline *files:
    #!/usr/bin/env bash
    set -euo pipefail
    files=({{files}})
    studies=()
    if (( ${#files[@]} == 0 )); then files=(curation/genesets/*.yaml); studies=(curation/studies/*.yaml); fi
    # Every reference quoted by a snippet must have a committed cache entry; check that first.
    {{gc}} check-reference-cache "${files[@]}" "${studies[@]}" \
      --cache-dir curation/references_cache --ref-config curation/conf/reference_validator_config.yaml
    uv run linkml-reference-validator validate data "${files[@]}" \
      --schema {{curation_schema}} --target-class GeneSetInterpretation \
      --cache-dir curation/references_cache --config curation/conf/reference_validator_config.yaml \
      --no-full-text
    if (( ${#studies[@]} )); then
      uv run linkml-reference-validator validate data "${studies[@]}" \
        --schema curation/schema/study.yaml --target-class Study \
        --cache-dir curation/references_cache --config curation/conf/reference_validator_config.yaml \
        --no-full-text
    fi
    changed=$(git status --porcelain --untracked-files=all -- curation/references_cache)
    if [[ -n "$changed" ]]; then
      echo "ERROR: validation wrote to curation/references_cache/; commit the cache file for each newly cited reference:"
      echo "$changed"
      exit 1
    fi

# Offline gates (schema, species, MSigDB set id, membership, ranking, published analyses, study records, noise labels, warnings) on the interpretation YAMLs changed since base; what CI runs.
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

# Validate the study records in curation/studies (draft). --offline skips snippets, citations, and term labels other than species.
curate-validate-studies *args:
    {{gc}} validate-studies {{args}}

# Papers whose coded flaws repeat across gene sets, and which have a study record. E.g. `just curate-study-flaws --min-sets 2`.
curate-study-flaws *args:
    @{{gc}} study-flaws {{args}}

# Print the warn-only curation checks (enrichment-only seeds, lone series, note symbols) across the corpus.
curate-warnings:
    {{gc}} warnings

# Check every ontology id and label, on the files given or the whole corpus.
curate-check-terms *files:
    {{gc}} check-terms {{files}}

# Check that every cited PMID is the paper its title names, on the files given or the whole corpus.
curate-check-citations *files:
    {{gc}} check-citations {{files}}

# Both checks on the curated files changed since base; what CI runs.
curate-check-identifiers-changed base="origin/main":
    #!/usr/bin/env bash
    set -euo pipefail
    mapfile -t files < <(git diff --name-only --diff-filter=AMR "{{base}}...HEAD" -- \
      'curation/genesets/*.yaml' 'curation/*/genesets/*.yaml' 'curation/studies/*.yaml')
    if (( ${#files[@]} == 0 )); then echo "no changed curated YAML"; exit 0; fi
    failed=0
    {{gc}} check-terms "${files[@]}" || failed=1
    {{gc}} check-citations "${files[@]}" || failed=1
    exit $failed

# Add species (e.g. NCBITaxon:9606) to the table `taxon` is checked against, with NCBI's names.
curate-add-taxon +ids:
    {{gc}} add-taxon {{ids}}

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
      {{gc}} validate "$f" || exit 1; \
    done

# Build the precision/recall report over all curated plant interpretations.
curate-report-plants out="curation/plants/report.tsv":
    {{gc}} report --dir curation/plants/genesets -o {{out}}
