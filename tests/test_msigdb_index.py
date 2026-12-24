from pathlib import Path

import pytest

from genesets_curation import model, msigdb_index, validate

ROOT = Path(__file__).resolve().parents[1]
COMMITTED = ROOT / "curation" / "conf" / "msigdb_set_names.tsv.gz"


def test_index_round_trips_and_rebuilds_byte_identically(tmp_path):
    index = {"B_DN": {"v2.Hs", "v1.Hs"}, "A_UP": {"v1.Hs"}}
    path = tmp_path / "index.tsv.gz"
    msigdb_index.write_index(index, path)
    first = path.read_bytes()
    assert msigdb_index.read_index(path) == index
    msigdb_index.write_index(msigdb_index.read_index(path), path)
    assert path.read_bytes() == first


def test_refreshing_a_release_drops_the_names_it_no_longer_has():
    index = {"KEPT": {"v1.Hs"}, "GONE": {"v1.Hs"}, "ELSEWHERE": {"v1.Hs", "v2.Hs"}}
    msigdb_index.add_release(index, "v1.Hs", ["KEPT"])
    assert index == {"KEPT": {"v1.Hs"}, "ELSEWHERE": {"v2.Hs"}}


@pytest.mark.parametrize("name, code", [("HALLMARK_HYPOXIA", 0), ("KEGG_RHEUMATOID_ARTHRITIS", 1)])
def test_validate_rejects_an_msigdb_id_that_was_never_a_set(tmp_path, capsys, name, code):
    """KEGG_RHEUMATOID_ARTHRITIS was once curated here; MSigDB has no such set."""
    path = tmp_path / f"{name}.yaml"
    model.dump_interpretation(
        model.GeneSetInterpretation(
            gene_set_id=f"MSIGDB:{name}",
            gene_set_name=name,
            msigdb_release="v2026.2.Hs",
            associations=[
                model.TermAssociation(
                    term=model.Term(id="GO:0001666", label="response to hypoxia"), seed_source="curator_added"
                )
            ],
        ),
        path,
    )
    result = validate.validate_file(
        path,
        schema=ROOT / "curation" / "schema" / "genesets_interpretation.yaml",
        oak_config=ROOT / "curation" / "conf" / "oak_config.yaml",
        cache_dir=ROOT / "curation" / "references_cache",
        offline=True,
        msigdb_index=COMMITTED,
    )
    assert result == code
    assert ("is not a set in any indexed MSigDB release" in capsys.readouterr().out) == bool(code)
