"""Typer CLI: `genesets-curate`."""

from __future__ import annotations

from collections import Counter
from pathlib import Path

import typer

from genesets_curation import manifest as manifest_mod
from genesets_curation import report as report_mod
from genesets_curation import validate as validate_mod

OAK_CONFIG = Path("curation/conf/oak_config.yaml")


def corpus_files() -> list[Path]:
    """Every curated file that asserts ontology terms: all sub-corpora, and the study records."""
    root = Path("curation")
    return sorted([*root.glob("genesets/*.yaml"), *root.glob("*/genesets/*.yaml"), *root.glob("studies/*.yaml")])


app = typer.Typer(no_args_is_help=True, add_completion=False, help="Curate GO interpretations of gene sets.")


@app.command()
def report(
    input: list[Path] = typer.Option(None, "--input", "-i", help="Interpretation YAML file(s)."),
    curation_dir: Path = typer.Option(None, "--dir", help="Directory of interpretation YAMLs."),
    output: Path = typer.Option(..., "--output", "-o", help="Output TSV path."),
) -> None:
    """Compute precision/recall/F1 for curated interpretations."""
    paths = list(input or [])
    if curation_dir:
        paths.extend(report_mod.discover(curation_dir))
    if not paths:
        raise typer.BadParameter("provide --input and/or --dir")
    report_mod.write_report(paths, output)
    typer.echo(f"wrote {output}")


@app.command()
def manifest(
    curation_dir: Path = typer.Option(Path("curation/genesets"), "--dir", help="Directory of interpretation YAMLs."),
    output: Path = typer.Option(None, "--output", "-o", help="Output TSV path (default: <dir>/manifest.tsv)."),
) -> None:
    """Write the index of curated sets (manifest.tsv), sorted by gene_set_id."""
    out = output or curation_dir / "manifest.tsv"
    paths = report_mod.discover(curation_dir)
    manifest_mod.write_manifest(paths, out)
    typer.echo(f"wrote {out} ({len(paths)} sets)")


@app.command()
def validate(
    path: Path = typer.Argument(..., help="Interpretation YAML file to validate."),
    schema: Path = typer.Option(Path("curation/schema/genesets_interpretation.yaml"), "--schema"),
    oak_config: Path = typer.Option(OAK_CONFIG, "--oak-config"),
    cache_dir: Path = typer.Option(Path("curation/references_cache"), "--cache-dir"),
    ref_config: Path = typer.Option(Path("curation/conf/reference_validator_config.yaml"), "--ref-config"),
    skip_references: bool = typer.Option(False, "--skip-references", help="Skip the snippet check. PMIDs and titles are still checked."),
    offline: bool = typer.Option(
        False, "--offline",
        help="Only the gates that need no download: schema, species, MSigDB set id, membership, ranking, published analyses, study records, noise labels, warnings.",
    ),
    msigdb_index: Path = typer.Option(Path("curation/conf/msigdb_set_names.tsv.gz"), "--msigdb-index"),
) -> None:
    """Run structural, term, and reference validation on an interpretation file."""
    code = validate_mod.validate_file(
        path,
        schema=schema,
        oak_config=oak_config,
        cache_dir=cache_dir,
        skip_references=skip_references,
        ref_config=ref_config,
        offline=offline,
        msigdb_index=msigdb_index,
    )
    raise typer.Exit(code)


@app.command("validate-studies")
def validate_studies_cmd(
    paths: list[Path] = typer.Argument(None, help="Study records (default: every curation/studies/*.yaml)."),
    curation_dir: Path = typer.Option(Path("curation"), "--curation-dir"),
    offline: bool = typer.Option(False, "--offline", help="Skip reference snippets, citations, and ontology terms other than species."),
) -> None:
    """Validate study records (draft; see curation/studies/README.md)."""
    from genesets_curation import studies

    files = list(paths or sorted((curation_dir / "studies").glob("*.yaml")))
    failed = studies.validate_studies(files, curation_dir, offline=offline)
    typer.echo(f"{len(files) - failed} of {len(files)} study record(s) valid")
    raise typer.Exit(1 if failed else 0)


@app.command("study-flaws")
def study_flaws_cmd(
    papers: list[str] = typer.Argument(None, help="Only these papers, e.g. PMID:42149028 (default: all)."),
    min_sets: int = typer.Option(1, "--min-sets", help="Only papers with flaws coded on at least this many sets. Ignored when papers are named."),
    curation_dir: Path = typer.Option(Path("curation"), "--curation-dir"),
) -> None:
    """List the flaws coded on gene sets by the paper they come from, and its study record if it has one."""
    from genesets_curation import studies

    found = studies.coded_flaws(curation_dir)
    # A paper asked for by name is always listed, so that empty output never hides its record.
    for paper in papers or []:
        found.setdefault(paper, {})
    typer.echo("paper\tn_sets\tflaws\tstudy_record")
    for paper, sets in sorted(found.items(), key=lambda item: (-len(item[1]), item[0])):
        if paper not in papers if papers else len(sets) < min_sets:
            continue
        counts = Counter(flaw for flaws in sets.values() for flaw in flaws)
        flaws = ", ".join(f"{flaw} ({n})" for flaw, n in sorted(counts.items(), key=lambda c: (-c[1], c[0])))
        record = curation_dir / "studies" / f"{studies.file_stem(paper)}.yaml"
        typer.echo(f"{paper}\t{len(sets)}\t{flaws or '-'}\t{record if record.exists() else '-'}")


@app.command("msigdb-index")
def msigdb_index_cmd(
    releases: list[str] = typer.Argument(..., help="MSigDB releases to add or refresh, e.g. v2026.2.Hs."),
    index_path: Path = typer.Option(Path("curation/conf/msigdb_set_names.tsv.gz"), "--index"),
) -> None:
    """Add MSigDB releases to the index of real set names that `validate` checks ids against."""
    from genesets_curation import msigdb_index as mi

    index = mi.read_index(index_path) if index_path.exists() else {}
    for release in releases:
        names = mi.fetch_release_names(release)
        mi.add_release(index, release, names)
        typer.echo(f"{release}: {len(names)} sets")
    mi.write_index(index, index_path)
    typer.echo(f"wrote {index_path} ({len(index)} set names)")


@app.command("warnings")
def warnings_cmd(
    paths: list[Path] = typer.Argument(None, help="Interpretation YAMLs (default: every curation/genesets/*.yaml)."),
) -> None:
    """Print the warn-only curation checks (the ones `validate` also prints); always exits 0."""
    from genesets_curation import model

    files = list(paths or sorted(Path("curation/genesets").glob("*.yaml")))
    series = {d: validate_mod.series_counts(d) for d in {f.parent for f in files}}
    members = {d: validate_mod.offline_memberships(d) for d in series}
    total = 0
    for f in files:
        found = validate_mod.curation_warnings(model.load_interpretation(f), series[f.parent], members[f.parent])
        for warning in found:
            typer.echo(f"WARNING {f.name}: {warning}")
        total += len(found)
    typer.echo(f"warnings: {total}, files: {len(files)}")


@app.command("check-reference-cache")
def check_reference_cache(
    paths: list[Path] = typer.Argument(None, help="Interpretation YAMLs (default: every curation/genesets/*.yaml)."),
    cache_dir: Path = typer.Option(Path("curation/references_cache"), "--cache-dir"),
    ref_config: Path = typer.Option(Path("curation/conf/reference_validator_config.yaml"), "--ref-config"),
) -> None:
    """Fail if any reference quoted by a snippet has no committed cache entry."""
    from genesets_curation import reference_cache

    files = list(paths or sorted(Path("curation/genesets").glob("*.yaml")))
    missing = reference_cache.missing_entries(files, cache_dir, ref_config)
    for path, ref, cache_path in missing:
        typer.echo(f"ERROR {path.name}: {ref} has no committed cache file ({cache_path})")
    if missing:
        typer.echo("Add each with `just curate-fetch-reference <id>` and commit the file.")
        raise typer.Exit(1)
    typer.echo(f"every reference quoted by a snippet in {len(files)} file(s) has a committed cache entry")


@app.command()
def drift(
    paths: list[Path] = typer.Argument(None, help="Curated YAMLs (default: every interpretation, plant and cGSA included, and every study record)."),
    oak_config: Path = typer.Option(OAK_CONFIG, "--oak-config"),
    apply_fixes: bool = typer.Option(False, "--apply", help="Rewrite the changes the ontology declares (relabels, merges, single replaced_by)."),
    remaps: list[str] = typer.Option(None, "--map", help="Curator decision OLD=NEW for a term that can't be fixed automatically (repeatable; implies --apply for it). OLD=OLD confirms a rename."),
    note: str = typer.Option("", "--note", help="Free-text note recorded in the migration log for --map decisions."),
    log: Path = typer.Option(Path("curation/ontology_migrations.tsv"), "--log", help="Migration log (TSV) every applied change is appended to."),
) -> None:
    """Report (and optionally migrate) ontology drift: obsoleted, merged and relabelled terms.

    Exits 1 while any drift remains unresolved, so it works as a CI check.
    """
    from genesets_curation import ontology_drift as od

    files = list(paths or corpus_files())
    prefixes = {tid.split(":", 1)[0] for f in files for tid, _ in od.asserted_terms(f)}
    views = od.load_views(oak_config, prefixes)
    for prefix, view in views.items():
        typer.echo(f"{prefix}: {view.version()}")
    drifts = od.scan(files, views)

    decisions = {}
    for item in remaps or []:
        old, sep, new = item.partition("=")
        if not sep:
            raise typer.BadParameter(f"--map expects OLD=NEW, got {item!r}")
        decisions[old.strip()] = new.strip()
    unmatched = set(decisions) - {d.term_id for d in drifts}
    if unmatched:
        raise typer.BadParameter(f"--map ids are not drifted terms: {', '.join(sorted(unmatched))}")

    to_apply, remaining = [], []
    for d in drifts:
        if d.term_id in decisions:
            new_id = decisions[d.term_id]
            view = views.get(new_id.split(":", 1)[0])
            if view is None:
                raise typer.BadParameter(f"no ontology to check {new_id} against; see {oak_config}")
            to_apply.append(od.remap(d, new_id, view))
        elif apply_fixes and d.auto_fixable:
            to_apply.append(d)
        else:
            remaining.append(d)

    for d in od.apply(to_apply, log, note=note):
        typer.echo(f"FIXED   {Path(d.file).name}: {d.describe()}")
    for d in remaining:
        tag = "AUTO   " if d.auto_fixable else "MANUAL "
        typer.echo(f"{tag} {Path(d.file).name}: {d.describe()}")
        if d.reason:
            typer.echo(f"          reason: {d.reason}")
        if d.kind in od.MANUAL_FIX:
            typer.echo(f"          fix: {od.MANUAL_FIX[d.kind]}")
        if d.tracker:
            typer.echo(f"          tracker: {d.tracker}")
    if remaining:
        auto = sum(d.auto_fixable for d in remaining)
        typer.echo(f"{len(remaining)} unresolved ({auto} auto-fixable with --apply, "
                   f"{len(remaining) - auto} need a curator --map OLD=NEW)")
        raise typer.Exit(1)
    typer.echo("no unresolved ontology drift")


@app.command("check-terms")
def check_terms(
    paths: list[Path] = typer.Argument(None, help="Curated YAMLs (default: the whole corpus)."),
    oak_config: Path = typer.Option(OAK_CONFIG, "--oak-config"),
) -> None:
    """Run only `validate`'s ontology term check, on many files at once.

    Fails on any id or label that is wrong; a plain rename is a warning. Unlike
    `drift`, it never changes a file.
    """
    files = list(paths or corpus_files())
    problems = validate_mod.term_problems(files, oak_config)
    for path, (errors, warnings) in problems.items():
        for warning in warnings:
            typer.echo(f"WARNING {path}: {warning}")
        for error in errors:
            typer.echo(f"ERROR {path}: {error}")
    failed = sum(bool(errors) for errors, _ in problems.values())
    typer.echo(f"{len(files) - failed} of {len(files)} file(s) have only valid ontology terms")
    raise typer.Exit(1 if failed else 0)


@app.command("check-citations")
def check_citations(
    paths: list[Path] = typer.Argument(None, help="Curated YAMLs (default: the whole corpus)."),
) -> None:
    """Run only `validate`'s citation check: each PMID is the paper its title names, per PubMed."""
    from genesets_curation.citations import check_files

    files = list(paths or corpus_files())
    found = check_files(files)
    for path, (errors, warnings) in found.items():
        for warning in warnings:
            typer.echo(f"WARNING {path}: {warning}")
        for error in errors:
            typer.echo(f"ERROR {path}: {error}")
    failed = sum(bool(errors) for errors, _ in found.values())
    typer.echo(f"{len(files) - failed} of {len(files)} file(s) cite the papers they name")
    raise typer.Exit(1 if failed else 0)


@app.command("add-taxon")
def add_taxon(
    ids: list[str] = typer.Argument(..., help="NCBITaxon ids, e.g. NCBITaxon:9606."),
    table: Path = typer.Option(Path("curation/conf/taxa.tsv"), "--table"),
) -> None:
    """Add species to the table `taxon` is checked against, with the names NCBI gives them."""
    from genesets_curation import ontology_drift as od

    rows = dict(line.split("\t") for line in table.read_text().splitlines()) if table.exists() else {}
    rows |= od.fetch_taxa(ids)
    ordered = sorted(rows.items(), key=lambda row: int(row[0].split(":")[1]))
    table.write_text("".join(f"{curie}\t{name}\n" for curie, name in ordered))
    typer.echo(f"wrote {table} ({len(rows)} species)")


@app.command()
def draft(
    gene_set_id: str = typer.Argument(..., help="e.g. MSIGDB:HAY_BONE_MARROW_DENDRITIC_CELL"),
    enrichment_tsv: Path = typer.Option(..., "--enrichment-tsv", help="genesets-rs enrich TSV for this set."),
    output: Path = typer.Option(..., "--output", "-o"),
    collection: str = typer.Option("C8", "--collection"),
) -> None:
    """Build a draft interpretation from a precomputed enrichment TSV."""
    from genesets_curation import draft as draft_mod
    from genesets_curation import model
    from genesets_curation.enrichment import parse_enrichment_tsv

    rows = parse_enrichment_tsv(Path(enrichment_tsv).read_text())
    name = gene_set_id.split(":", 1)[-1]
    interp = draft_mod.assemble_draft(
        gene_set_id=gene_set_id,
        gene_set_name=name,
        collection=collection,
        rows=rows,
    )
    model.dump_interpretation(interp, output)
    typer.echo(f"wrote {output} ({len(interp.associations)} associations)")


@app.command("draft-ranked")
def draft_ranked(
    gene_set_id: str = typer.Argument(..., help="e.g. LIT:SCHIZOPHRENIA_SCHEMA_EXOME"),
    gsea_tsv: Path = typer.Option(..., "--gsea-tsv", help="genesets-rs gsea TSV, run with --leading-edge-genes."),
    ranks: Path = typer.Option(..., "--ranks", help="The gzipped gene/score TSV the run used."),
    source: str = typer.Option(..., "--source", help="PMID/DOI/accession of the scores."),
    score_type: str = typer.Option(..., "--score-type", help="A ScoreTypeEnum value."),
    signed: bool = typer.Option(..., "--signed/--unsigned", help="Whether negative scores are meaningful."),
    method: str = typer.Option("gsea_ks", "--method", help="gsea_ks or wilcoxon, as run."),
    algorithm: str = typer.Option("classic", "--algorithm", help="classic, elim or weight01, as run."),
    weight: float = typer.Option(1.0, "--weight", help="The gsea --weight the run used (gsea_ks only)."),
    gene_id_type: str = typer.Option("HGNC symbol", "--gene-id-type"),
    output: Path = typer.Option(..., "--output", "-o"),
) -> None:
    """Build a draft ranked-signature interpretation from `genesets-rs gsea` output."""
    import os

    from genesets_curation import draft as draft_mod
    from genesets_curation import model
    from genesets_curation.enrichment import parse_gsea_tsv
    from genesets_curation.ranking import read_ranking, sha256_file

    if method not in draft_mod.P_ADJUST_METHOD:
        raise typer.BadParameter(f"--method must be one of {sorted(draft_mod.P_ADJUST_METHOD)}")
    ranking = model.RankedSignature(
        source=source,
        score_type=score_type,
        signed=signed,
        gene_id_type=gene_id_type,
        n_ranked=len(read_ranking(ranks)),
        file=os.path.relpath(Path(ranks).resolve(), Path(output).resolve().parent),
        sha256=sha256_file(ranks),
    )
    interp = draft_mod.assemble_ranked_draft(
        gene_set_id=gene_set_id,
        gene_set_name=gene_set_id.split(":", 1)[-1],
        ranking=ranking,
        rows=parse_gsea_tsv(Path(gsea_tsv).read_text()),
        method=method,
        algorithm=algorithm,
        ks_weight=weight,
    )
    model.dump_interpretation(interp, output)
    typer.echo(f"wrote {output} ({len(interp.associations)} associations)")


@app.command("build-ranking")
def build_ranking(
    recipe: Path = typer.Argument(..., help="curation/rankings/<NAME>.recipe.yaml"),
    cache_dir: Path = typer.Option(Path(".cache/rankings"), "--cache-dir", help="Download cache."),
) -> None:
    """Build <NAME>.rnk.gz beside a ranking recipe, from its pinned downloads."""
    from genesets_curation.build_ranking import build

    report = build(recipe, cache_dir)
    typer.echo(report.summary())
    typer.echo(f"sha256 {report.sha256}")
