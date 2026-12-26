from pathlib import Path

import pytest
import yaml

from genesets_curation import citations, validate

PUBMED = {"1": "Islet amyloid-induced cell death.", "2": "RFX6 in adult human islet α-cells."}


@pytest.fixture
def pubmed(monkeypatch):
    """Stand in for PubMed, recording what was asked of it."""
    asked = []

    def fetch(pmids):
        asked.append(set(pmids))
        return {p: PUBMED[p] for p in asked[-1] if p in PUBMED}

    monkeypatch.setattr(citations, "fetch_titles", fetch)
    return asked


def _write(tmp_path, name="x.yaml", **data) -> Path:
    path = tmp_path / name
    path.write_text(yaml.safe_dump(data, allow_unicode=True))
    return path


@pytest.mark.parametrize(
    "citation, message",
    [
        ({"reference": "PMID:1", "reference_title": "Islet Amyloid-induced Cell Death"}, None),
        ({"reference": "PMID:2", "reference_title": "RFX6 in Adult Human Islet alpha-Cells"}, None),
        ({"reference": "PMID:1", "snippet": "verbatim text"}, None),
        ({"reference": "DOI:10.1/x", "reference_title": "Not in PubMed"}, None),
        ({"reference": "PMID:1", "reference_title": "Regulation of the Arabidopsis CBF regulon"},
         "PMID:1 is 'Islet amyloid-induced cell death.', not 'Regulation of the Arabidopsis CBF regulon'"),
        ({"reference": "PMID:1", "reference_title": "Wrong", "snippet": "verbatim text"}, "not 'Wrong'"),
        ({"reference": "PMID:1"}, "PMID:1 has no reference_title"),
        ({"reference": "PMID:404", "reference_title": "Any"}, "PMID:404 is not in PubMed"),
    ],
)
def test_a_pmid_must_be_the_paper_its_title_names(tmp_path, pubmed, citation, message):
    path = _write(tmp_path, associations=[{"evidence": [citation]}])
    errors, _ = citations.check_files([path])[path]
    assert len(errors) == (message is not None)
    if message:
        assert message in errors[0]


def test_published_analyses_and_study_records_are_checked(tmp_path, pubmed):
    analysis = _write(tmp_path, "a.yaml", published_analyses=[{"reference": "PMID:1", "reference_title": "Wrong"}])
    study = _write(tmp_path, "b.yaml", study_id="PMID:2", title="Wrong")
    found = citations.check_files([analysis, study])
    assert [len(errors) for errors, _ in found.values()] == [1, 1]
    assert pubmed == [{"1", "2"}]  # one request for all the files


def test_a_pmid_only_mentioned_in_prose_is_a_warning(tmp_path, pubmed):
    path = _write(tmp_path, description="Park et al. 2015 (PMID:404); see PMID:1.",
                  evidence=[{"reference": "PMID:1", "reference_title": PUBMED["1"]}])
    errors, warnings = citations.check_files([path])[path]
    assert errors == [] and len(warnings) == 1 and "PMID:404 is mentioned but not cited" in warnings[0]


def test_a_wrong_citation_fails_validation_even_without_the_snippet_check(tmp_path, pubmed, monkeypatch, capsys):
    """The plant sets were validated with --skip-references, which is how 45 wrong PMIDs got in."""
    path = _write(tmp_path, evidence=[{"reference": "PMID:1", "reference_title": "Wrong"}])
    monkeypatch.setattr(validate, "run", lambda command: 0)
    monkeypatch.setattr(validate, "term_problems", lambda paths, oak, offline: {p: ([], []) for p in paths})
    code = validate.validate_file(path, schema=Path("s"), oak_config=Path("o"), cache_dir=Path("c"), skip_references=True)
    assert code == 1 and "ERROR: PMID:1 is" in capsys.readouterr().out
