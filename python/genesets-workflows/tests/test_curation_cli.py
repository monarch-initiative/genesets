from pathlib import Path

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
    for name in ("draft", "validate", "report"):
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
