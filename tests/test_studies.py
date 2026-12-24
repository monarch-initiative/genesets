from pathlib import Path

import pytest
import yaml
from linkml.validator import Validator
from linkml.validator.plugins import JsonschemaValidationPlugin
from linkml_runtime import SchemaView

from genesets_curation import studies

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "curation" / "schema" / "study.yaml"
RECORDS = sorted((ROOT / "curation" / "studies").glob("*.yaml"))
ITEM_ENUMS = ("ExperimentItemEnum", "GeneListItemEnum", "EnrichmentItemEnum", "ClaimItemEnum")


@pytest.fixture(scope="module")
def schema_validator():
    return Validator(str(SCHEMA), validation_plugins=[JsonschemaValidationPlugin(closed=True)])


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
def test_committed_records_are_valid(path, schema_validator, monkeypatch):
    monkeypatch.chdir(ROOT)
    record = yaml.safe_load(path.read_text())
    assert schema_validator.validate(record, "Study").results == []
    known = studies.known_gene_sets(Path("curation"))
    assert studies.study_errors(record, path, known) == []
