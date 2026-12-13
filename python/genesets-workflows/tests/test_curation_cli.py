from pathlib import Path

import pytest

from typer.testing import CliRunner

from genesets_workflows.curation import cli as curation_cli
from genesets_workflows.cli import dispatch

ROOT = Path(__file__).resolve().parents[3]
EXAMPLE = ROOT / "curation" / "genesets" / "HAY_BONE_MARROW_DENDRITIC_CELL.yaml"

runner = CliRunner()


def test_report_command_writes_tsv(tmp_path):
    out = tmp_path / "r.tsv"
    result = runner.invoke(curation_cli.app, ["report", "--input", str(EXAMPLE), "--output", str(out)])
    assert result.exit_code == 0, result.output
    assert out.exists()
    assert "precision" in out.read_text().splitlines()[0]


def test_help_lists_subcommands():
    result = runner.invoke(curation_cli.app, ["--help"])
    assert result.exit_code == 0
    for name in ("draft", "validate", "report", "manifest"):
        assert name in result.output


def test_dispatcher_routes_curate(tmp_path):
    # curate is dispatched lazily (mirrors the `explore` extra pattern), so the
    # routed handler runs the curate CLI end-to-end rather than being identical
    # to curation_cli.main.
    out = tmp_path / "r.tsv"
    rc = dispatch("curate")(["report", "-i", str(EXAMPLE), "-o", str(out)])
    assert rc == 0
    assert out.exists()


def test_warnings_command(tmp_path):
    interp = tmp_path / "X.yaml"
    interp.write_text(
        "gene_set_id: LIT:X\ngene_set_name: X\nseries: SERIES:LONE\n"
        "associations:\n- term: {id: 'GO:0042632', label: cholesterol homeostasis}\n"
        "  seed_source: enrichment_recovered\n  recovery_status: annotation_supported\n"
        "  curator_note: NPCA1 carries it\n"
    )
    (tmp_path / "lit_members.gmt").write_text("X\tcurated\tNPC1\n")
    result = runner.invoke(curation_cli.app, ["warnings", str(interp)])
    assert result.exit_code == 0, result.output
    assert "every association is enrichment_recovered" in result.output
    assert "series SERIES:LONE has only this set" in result.output
    assert "note cites NPCA1" in result.output
    assert "warnings: 3, files: 1" in result.output


def test_manifest_command_is_sorted_and_derived(tmp_path):
    for set_id, series in (("LIT:B", "SERIES:S"), ("LIT:A", "")):
        name = set_id.split(":")[1]
        body = f"gene_set_id: {set_id}\ngene_set_name: {name}\ncollection: LIT:GENETIC\n"
        if series:
            body += f"series: {series}\nseries_role: up\n"
        body += (
            "contexts:\n- term: {id: 'MONDO:0004975', label: Alzheimer disease}\n"
            "  context_type: disease\n"
        )
        (tmp_path / f"{name}.yaml").write_text(body)
    out = tmp_path / "manifest.tsv"
    result = runner.invoke(curation_cli.app, ["manifest", "--dir", str(tmp_path), "-o", str(out)])
    assert result.exit_code == 0, result.output
    assert out.read_text().splitlines() == [
        "gene_set_id\tcollection\tcontext_term\tcontext_type\tcontext_label\tseries\tseries_role",
        "LIT:A\tLIT:GENETIC\tMONDO:0004975\tdisease\tAlzheimer disease\t\t",
        "LIT:B\tLIT:GENETIC\tMONDO:0004975\tdisease\tAlzheimer disease\tSERIES:S\tup",
    ]


@pytest.mark.parametrize("subdir", ["genesets", "cgsa/genesets"])
def test_manifest_covers_every_curated_set(tmp_path, subdir):
    out = tmp_path / "manifest.tsv"
    curated = ROOT / "curation" / subdir
    result = runner.invoke(curation_cli.app, ["manifest", "--dir", str(curated), "-o", str(out)])
    assert result.exit_code == 0, result.output
    rows = out.read_text().splitlines()[1:]
    assert len(rows) == len(list(curated.glob("*.yaml")))
    ids = [r.split("\t")[0] for r in rows]
    assert ids == sorted(ids)
