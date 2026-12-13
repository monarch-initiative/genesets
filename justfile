set shell := ["bash", "-euo", "pipefail", "-c"]

iba_bundle := "notebooks/generated/go_iba_impact_expression5000_diverse"
go5y_bundle := "notebooks/generated/go_impact_5y_expression5000_diverse"
contributes_bundle := "notebooks/generated/go_contributes_to_impact_expression4313_nongo"
default_bundles := iba_bundle + " " + go5y_bundle + " " + contributes_bundle
browser_port := "8765"

# List available recipes.
default:
    @just --list

# Stop a local explorer server on the default port.
browser-stop:
    @pids="$(lsof -tiTCP:{{browser_port}} -sTCP:LISTEN || true)"; \
      if [[ -n "$pids" ]]; then \
        echo "Stopping explorer server on port {{browser_port}}: $pids"; \
        kill $pids; \
      else \
        echo "No explorer server running on port {{browser_port}}"; \
      fi

# Open the web explorer for the default report bundles.
browser: browser-stop
    uv run --project python/genesets-workflows --extra explorer \
      genesets-workflows explore {{default_bundles}} --open --port {{browser_port}}

# Open the web explorer for the current GOA all-vs-IBA comparison.
browser-iba: browser-stop
    uv run --project python/genesets-workflows --extra explorer \
      genesets-workflows explore {{iba_bundle}} --open --port {{browser_port}}

# Open the web explorer for the 2021-vs-2026 GO/GOA comparison.
browser-go5y: browser-stop
    uv run --project python/genesets-workflows --extra explorer \
      genesets-workflows explore {{go5y_bundle}} --open --port {{browser_port}}

# Open the web explorer for the current GOA all-vs-no-contributes_to comparison.
browser-contributes: browser-stop
    uv run --project python/genesets-workflows --extra explorer \
      genesets-workflows explore {{contributes_bundle}} --open --port {{browser_port}}

# Open the web explorer for a specific report bundle.
browser-bundle bundle: browser-stop
    uv run --project python/genesets-workflows --extra explorer \
      genesets-workflows explore {{bundle}} --open --port {{browser_port}}

# --- Curation ---------------------------------------------------------------

curation_schema := "curation/schema/genesets_interpretation.yaml"
curation_oak := "curation/conf/oak_config.yaml"
gw := "uv run --project python/genesets-workflows --extra curation"

# Run the curation test suite (pytest + doctests).
curate-test:
    {{gw}} --with pytest pytest python/genesets-workflows/tests -v
    {{gw}} --with pytest python -m pytest --doctest-modules \
      python/genesets-workflows/src/genesets_workflows/curation -v

# Build every curated ranking from its recipe (committed ones are checked to rebuild unchanged).
curate-build-rankings:
    for r in curation/rankings/*.recipe.yaml; do \
      {{gw}} genesets-workflows curate build-ranking "$r" || exit 1; \
    done

# Validate every interpretation YAML under curation/genesets; report every failing file, not just the first.
curate-validate: curate-build-rankings
    failed=(); \
    for f in curation/genesets/*.yaml; do \
      echo "== $f =="; \
      {{gw}} genesets-workflows curate validate "$f" || failed+=("$f"); \
    done; \
    if (( ${#failed[@]} )); then \
      printf 'FAILED (%d):\n' "${#failed[@]}"; printf '  %s\n' "${failed[@]}"; exit 1; \
    fi

# Add --force to rebuild an entry on purpose; validation never rewrites a committed one.
# Cache one cited reference (e.g. PMID:12345678) into curation/references_cache/; commit the new file.
curate-fetch-reference id *args:
    {{gw}} linkml-reference-validator cache reference "{{id}}" \
      --cache-dir curation/references_cache --config curation/conf/reference_validator_config.yaml {{args}}

# Takes interpretation YAMLs (default: all of curation/genesets). Fails if validation leaves a new or changed
# file in curation/references_cache/, i.e. a cited reference whose cache entry was not committed.
# Check every evidence snippet against the committed reference cache, offline (what CI runs).
curate-validate-references-offline *files:
    #!/usr/bin/env bash
    set -euo pipefail
    files=({{files}})
    if (( ${#files[@]} == 0 )); then files=(curation/genesets/*.yaml); fi
    # The validator only opens cache entries for citations with a snippet or title, so check them all first.
    {{gw}} genesets-workflows curate check-reference-cache "${files[@]}"
    {{gw}} linkml-reference-validator validate data "${files[@]}" \
      --schema {{curation_schema}} --target-class GeneSetInterpretation \
      --cache-dir curation/references_cache --config curation/conf/reference_validator_config.yaml \
      --no-full-text
    changed=$(git status --porcelain --untracked-files=all -- curation/references_cache)
    if [[ -n "$changed" ]]; then
      echo "ERROR: validation wrote to curation/references_cache/; commit the cache file for each newly cited reference:"
      echo "$changed"
      exit 1
    fi

# Print the warn-only curation checks (enrichment-only seeds, lone series, note symbols) across the corpus.
curate-warnings:
    {{gw}} genesets-workflows curate warnings

# Warn when a branch that changes curated sets also edits the eval README (refresh it in its own eval PR).
curate-check-eval-readme base="origin/main":
    changed=$(git diff --name-only {{base}}...HEAD); \
    if grep -q '^curation/genesets/' <<< "$changed" && grep -qx 'evals/iba_vs_benchmark/README.md' <<< "$changed"; then \
      echo "WARNING: this branch changes curation/genesets/ and evals/iba_vs_benchmark/README.md; refresh the eval README in its own PR"; \
    fi

# Report ontology drift (obsolete / merged / relabelled terms) across the corpus against the current ontologies.
curate-drift:
    {{gw}} genesets-workflows curate drift

# Migrate the drift the ontology itself declares (relabels, merges, single replaced_by); log to curation/ontology_migrations.tsv.
curate-migrate:
    {{gw}} genesets-workflows curate drift --apply

# Write the index of curated sets (manifest.tsv, derived from the YAML; not committed).
curate-manifest:
    {{gw}} genesets-workflows curate manifest --dir curation/genesets
    {{gw}} genesets-workflows curate manifest --dir curation/cgsa/genesets

# Validate the schema's own ontology-term meanings.
curate-validate-schema:
    {{gw}} linkml-term-validator validate-schema {{curation_schema}} -c {{curation_oak}}

# Build the precision/recall report over all curated C8 interpretations.
curate-report out="curation/report.tsv":
    {{gw}} genesets-workflows curate report --dir curation/genesets -o {{out}}

# Validate every plant interpretation YAML under curation/plants/genesets.
curate-validate-plants:
    for f in curation/plants/genesets/*.yaml; do \
      echo "== $f =="; \
      {{gw}} genesets-workflows curate validate "$f" --skip-references || exit 1; \
    done

# Build the precision/recall report over all curated plant interpretations.
curate-report-plants out="curation/plants/report.tsv":
    {{gw}} genesets-workflows curate report --dir curation/plants/genesets -o {{out}}

# --- Metabolite (chemical-to-GO) enrichment ----------------------------------

chem2go_dir := "evals/chem2go/generated/current"
human_gaf := "http://current.geneontology.org/annotations/goa_human.gaf.gz"

# Build chemical-to-GO tables (GO-plus definitions, Rhea, and the human enzyme bridge).
chem2go-prep gaf_url=human_gaf:
    uv run --project python/genesets-workflows genesets-workflows prepare-chem2go \
      --out-dir {{chem2go_dir}} --gaf-url {{gaf_url}}

# Normalize a metabolite list (HMDB, KEGG, ChEBI, ...) to canonical ChEBI ids.
chem2go-normalize input out:
    uv run --project python/genesets-workflows genesets-workflows normalize-chemicals \
      {{input}} --prep-dir {{chem2go_dir}} --out {{out}} --report {{out}}.report.tsv

# Run the chem2go smoke queries (TCA cycle, urea cycle) against every bridge.
chem2go-smoke:
    bash evals/chem2go/run_smoke.sh {{chem2go_dir}}

# Unit tests and doctests for the chemical layer.
chem2go-test:
    uv run --project python/genesets-workflows --with pytest pytest \
      python/genesets-workflows/tests/test_chem2go.py -v
    uv run --project python/genesets-workflows --with pytest python -m pytest --doctest-modules \
      python/genesets-workflows/src/genesets_workflows/chemid.py \
      python/genesets-workflows/src/genesets_workflows/sources/chem2go.py -v
