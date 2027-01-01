from pathlib import Path

import pytest
import yaml
from linkml.validator import Validator
from linkml.validator.plugins import JsonschemaValidationPlugin
from linkml_runtime import SchemaView
from typer.testing import CliRunner

from genesets_curation import cli, studies

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "curation" / "schema" / "study.yaml"
RECORDS = sorted((ROOT / "curation" / "studies").glob("*.yaml"))
ITEM_ENUMS = ("ExperimentItemEnum", "GeneListItemEnum", "EnrichmentItemEnum", "ClaimItemEnum")


@pytest.fixture(scope="module")
def schema_validator():
    return Validator(str(SCHEMA), validation_plugins=[JsonschemaValidationPlugin(closed=True)])


@pytest.fixture(scope="module")
def committed_sets():
    """The ids a record may name, and the files of the sets curated here."""
    curated = studies.curated_sets(ROOT / "curation")
    return studies.known_gene_sets(ROOT / "curation", curated), curated


@pytest.fixture
def study():
    """The smallest record with one part at every level."""
    return {
        "study_id": "PMID:1",
        "title": "T",
        "year": 2020,
        "publication_status": {"status": "current", "checked_on": "2026-01-01"},
        "provenance": {
            "assessor": "human", "assessed_on": "2026-01-01", "checklist_version": "0.1",
            "sources_read": ["full_text"], "review_status": "draft",
        },
        "experiments": [{
            "id": "exp", "description": "D", "taxon": {"id": "NCBITaxon:9606", "label": "Homo sapiens"},
            "assay": "bulk_rna_seq", "replicate_unit": "donor",
            "groups": [{"id": "case", "label": "Case", "n_samples": 6, "n_replicates": 4}, {"id": "control", "label": "Control"}],
        }],
        "gene_lists": [{
            "id": "up", "gene_sets": ["LIT:X"], "made_by": "authors", "experiment": "exp",
            "test_groups": ["case"], "reference_groups": ["control"], "selection": "S",
        }],
        "enrichment_analyses": [{
            "id": "run", "gene_lists": ["up"],
            "assessments": [{"item": "background", "finding": "problem", "effect": "weakens", "note": "N"}],
        }],
        "claims": [{
            "id": "claim", "statement": "S", "quote": {"reference": "PMID:1", "snippet": "Q"},
            "rests_on": ["run"], "strength": "descriptive", "other_support": "none",
        }],
    }


def errors(study, path=Path("PMID_1.yaml")):
    return studies.study_errors(study, path, {"LIT:X"})


def test_a_complete_record_is_valid(study, schema_validator):
    assert schema_validator.validate(study, "Study").results == []
    assert errors(study) == []


@pytest.mark.parametrize(
    "level, change, message",
    [
        ("gene_lists", {"experiment": "nope"}, "up: experiment nope is not defined in this record"),
        ("gene_lists", {"reference_groups": ["nope"]}, "up: reference_groups nope is not defined in this record"),
        ("gene_lists", {"gene_sets": ["MSIGDB:MADE_UP"]}, "up: MSIGDB:MADE_UP is neither an MSigDB set nor curated here"),
        ("enrichment_analyses", {"gene_lists": ["nope"]}, "run: gene_lists nope is not defined in this record"),
        ("claims", {"rests_on": ["nope"]}, "claim: rests_on nope is not defined in this record"),
        ("claims", {"id": "run"}, "id run is used 2 times"),
        ("claims", {"recheck": {"script": "scripts/nope.py"}}, "claim: recheck script scripts/nope.py does not exist"),
        ("experiments", {"groups": [{"id": "case", "n_samples": 4, "n_replicates": 6}, {"id": "control"}]},
         "exp: group case has more replicates than samples"),
    ],
)
def test_study_errors(study, level, change, message):
    study[level][0].update(change)
    assert errors(study) == [message]


def test_file_is_named_after_the_paper(study):
    assert errors(study, Path("PMID_2.yaml")) == ["file should be named PMID_1.yaml"]


def test_an_item_can_only_be_answered_at_its_own_level(study, schema_validator):
    """`background` belongs to the enrichment run, so it can't be charged to the experiment."""
    study["experiments"][0]["assessments"] = [{"item": "background", "finding": "ok"}]
    assert len(schema_validator.validate(study, "Study").results) == 1


def test_no_item_appears_at_two_levels():
    view = SchemaView(str(SCHEMA))
    items = [item for enum in ITEM_ENUMS for item in view.get_enum(enum).permissible_values]
    assert len(items) == len(set(items))


@pytest.mark.parametrize("path", RECORDS, ids=lambda p: p.stem)
def test_committed_records_are_valid(path, schema_validator, committed_sets, monkeypatch):
    monkeypatch.chdir(ROOT)
    known, curated = committed_sets
    record = yaml.safe_load(path.read_text())
    assert schema_validator.validate(record, "Study").results == []
    assert studies.study_errors(record, path, known) == []
    assert studies.backlink_errors(record, curated) == []


@pytest.fixture
def corpus(tmp_path, study):
    """A curation directory with one record and the set it was made from, linked both ways."""
    (tmp_path / "genesets").mkdir()
    (tmp_path / "studies").mkdir()
    (tmp_path / "studies" / "PMID_1.yaml").write_text(yaml.safe_dump(study))
    (tmp_path / "genesets" / "X.yaml").write_text(yaml.safe_dump({
        "gene_set_id": "LIT:X", "study_records": ["PMID:1"],
        "published_analyses": [
            {"reference": "PMID:1", "analysis_role": "original", "correction_status": "uncorrected",
             "flaws": [{"type": "direction_pooled"}]},
            {"reference": "PMID:2", "analysis_role": "original", "correction_status": "corrected",
             "flaws": [{"type": "none_identified"}]},
            {"reference": "PMID:3", "analysis_role": "reanalysis", "flaws": [{"type": "direction_pooled"}]},
        ],
    }))
    return tmp_path


def test_a_linked_set_and_record_agree(corpus, study):
    assert studies.backlink_errors(study, studies.curated_sets(corpus)) == []
    assert studies.study_record_errors("LIT:X", ["PMID:1"], corpus / "studies") == []


def test_a_curated_set_must_point_back(corpus, study):
    path = corpus / "genesets" / "X.yaml"
    path.write_text("gene_set_id: LIT:X\n")
    assert studies.backlink_errors(study, studies.curated_sets(corpus)) == [
        f"LIT:X: add PMID:1 to study_records in {path}"
    ]


@pytest.mark.parametrize(
    "gene_set, study_id, message",
    [
        ("LIT:X", "PMID:9", "PMID:9 has no record at"),
        ("LIT:Y", "PMID:1", "does not list LIT:Y"),
    ],
)
def test_study_record_errors(corpus, gene_set, study_id, message):
    (error,) = studies.study_record_errors(gene_set, [study_id], corpus / "studies")
    assert message in error


def test_coded_flaws_count_the_papers_own_runs_only(corpus):
    assert studies.coded_flaws(corpus) == {"PMID:1": {"LIT:X": {"direction_pooled", "uncorrected"}}}


@pytest.mark.parametrize(
    "args, expected",
    [
        ([], ["PMID:1\t1\tdirection_pooled (1), uncorrected (1)\t{0}/PMID_1.yaml"]),
        (["--min-sets", "2"], []),
        (["PMID:1"], ["PMID:1\t1\tdirection_pooled (1), uncorrected (1)\t{0}/PMID_1.yaml"]),
        # Named papers are listed with nothing coded, whether they have a record or not.
        (["PMID:7"], ["PMID:7\t0\t-\t{0}/PMID_7.yaml"]),
        (["PMID:9"], ["PMID:9\t0\t-\t-"]),
    ],
)
def test_study_flaws_command(corpus, args, expected):
    (corpus / "studies" / "PMID_7.yaml").write_text("study_id: PMID:7\n")
    result = CliRunner().invoke(cli.app, ["study-flaws", *args, "--curation-dir", str(corpus)])
    assert result.exit_code == 0, result.output
    header, *rows = result.output.splitlines()
    assert header.split("\t") == ["paper", "n_sets", "flaws", "study_record"]
    assert rows == [row.format(corpus / "studies") for row in expected]
