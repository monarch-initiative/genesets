from collections import Counter
from pathlib import Path

import pytest
import yaml

from genesets_curation import model, validate

SCHEMA = Path(__file__).resolve().parents[1] / "curation" / "schema" / "genesets_interpretation.yaml"


def test_drift_scan_covers_contexts_and_associations_but_not_taxon(tmp_path):
    from genesets_curation import ontology_drift

    interp = model.GeneSetInterpretation(
        gene_set_id="LIT:X",
        gene_set_name="X",
        taxon=model.Term(id="NCBITaxon:9606", label="Homo sapiens"),
        contexts=[
            model.BiologicalContext(
                term=model.Term(id="MONDO:0004976", label="amyotrophic lateral sclerosis"),
                context_type="disease",
            )
        ],
        associations=[
            model.TermAssociation(
                term=model.Term(id="GO:0006909", label="phagocytosis"),
                seed_source="enrichment_recovered",
            ),
            model.TermAssociation(
                term=model.Term(id="GO:0005764", label="lysosome"),
                seed_source="enrichment_recovered",
            ),
        ],
    )
    path = tmp_path / "x.yaml"
    model.dump_interpretation(interp, path)
    terms = dict(ontology_drift.asserted_terms(path))
    assert terms == {"MONDO:0004976": "amyotrophic lateral sclerosis",
                     "GO:0006909": "phagocytosis", "GO:0005764": "lysosome"}
    assert "NCBITaxon" in ontology_drift.SKIP_PREFIXES


def test_build_commands():
    cmds = validate.build_commands(
        Path("f.yaml"),
        schema=Path("s.yaml"),
        oak_config=Path("oak.yaml"),
        cache_dir=Path("rc"),
        skip_references=False,
    )
    names = [c[0] for c in cmds]
    assert names == ["linkml-validate", "linkml-term-validator", "linkml-reference-validator"]
    assert "--target-class" in cmds[0] and "GeneSetInterpretation" in cmds[0]
    assert "validate-data" in cmds[1] and "--labels" in cmds[1]
    assert cmds[2][:3] == ["linkml-reference-validator", "validate", "data"]


def test_ref_config_is_wired_into_reference_command():
    cmds = validate.build_commands(
        Path("f.yaml"),
        schema=Path("s.yaml"),
        oak_config=Path("oak.yaml"),
        cache_dir=Path("rc"),
        skip_references=False,
        ref_config=Path("ref.yaml"),
    )
    assert "--config" in cmds[2]
    assert cmds[2][cmds[2].index("--config") + 1] == "ref.yaml"


def test_skip_references_drops_third_command():
    cmds = validate.build_commands(
        Path("f.yaml"),
        schema=Path("s.yaml"),
        oak_config=Path("oak.yaml"),
        cache_dir=Path("rc"),
        skip_references=True,
    )
    assert len(cmds) == 2


def test_offline_keeps_only_the_schema_check():
    cmds = validate.build_commands(
        Path("f.yaml"),
        schema=Path("s.yaml"),
        oak_config=Path("oak.yaml"),
        cache_dir=Path("rc"),
        skip_references=False,
        offline=True,
    )
    assert [c[0] for c in cmds] == ["linkml-validate"]


def _assoc(term_id, label, category=None, artifact_cause=None):
    return model.TermAssociation(
        term=model.Term(id=term_id, label=label),
        seed_source="enrichment_recovered",
        category=category,
        artifact_cause=artifact_cause,
    )


def test_noise_label_errors_artifact_cause_only_on_noise():
    interp = model.GeneSetInterpretation(
        gene_set_id="LIT:X",
        gene_set_name="X",
        associations=[
            _assoc("GO:0007611", "learning or memory", "false_association", "multifunctional_gene_bias"),
            _assoc("GO:0001764", "neuron migration", "core_process", "wrong_biology"),
        ],
    )
    errors = validate.noise_label_errors(interp)
    assert len(errors) == 1 and errors[0].startswith("GO:0001764")


def _with_analysis(correction_status=None, flaws=()):
    return model.GeneSetInterpretation(
        gene_set_id="LIT:X",
        gene_set_name="X",
        published_analyses=[
            model.PublishedAnalysis(
                reference="PMID:1",
                analysis_role="original",
                correction_status=correction_status,
                flaws=list(flaws),
            )
        ],
    )


@pytest.mark.parametrize(
    "correction_status, flaws",
    [
        (None, []),
        ("corrected", ["none_identified"]),
        ("not_stated", ["background_not_reported", "direction_pooled"]),
        ("uncorrected", ["no_multiple_testing_correction"]),
    ],
)
def test_published_analysis_errors_accepts_consistent_coding(correction_status, flaws):
    assert validate.published_analysis_errors(_with_analysis(correction_status, flaws)) == []


@pytest.mark.parametrize(
    "correction_status, flaws, message",
    [
        ("uncorrected", [], "flaws needs no_multiple_testing_correction"),
        ("uncorrected", ["none_identified"], "flaws needs no_multiple_testing_correction"),
        ("corrected", ["no_multiple_testing_correction"], "needs correction_status: uncorrected"),
        (None, ["no_multiple_testing_correction"], "needs correction_status: uncorrected"),
        ("corrected", ["none_identified", "direction_pooled"], "can't be combined"),
        ("corrected", ["direction_pooled", "direction_pooled"], "repeated flaws: direction_pooled"),
    ],
)
def test_published_analysis_errors_rejects_contradictions(correction_status, flaws, message):
    (error,) = validate.published_analysis_errors(_with_analysis(correction_status, flaws))
    assert message in error and "PMID:1" in error


def test_flaw_values_named_in_the_validator_are_in_the_schema():
    schema = yaml.safe_load(SCHEMA.read_text())
    flaws = schema["enums"]["AnalysisFlawEnum"]["permissible_values"]
    assert {validate.UNCORRECTED_FLAW, "none_identified"} <= set(flaws)
    assert "uncorrected" in schema["enums"]["CorrectionStatusEnum"]["permissible_values"]


def test_noise_label_errors_adjudicated_set_needs_every_category():
    interp = model.GeneSetInterpretation(
        gene_set_id="LIT:X",
        gene_set_name="X",
        hit_adjudication=model.HitAdjudication(pooled_variants=["all", "iba"]),
        associations=[
            _assoc("GO:0001764", "neuron migration", "core_process"),
            _assoc("GO:0005488", "binding"),
        ],
    )
    errors = validate.noise_label_errors(interp)
    assert errors == [
        "GO:0005488: no category, but hit_adjudication says every hit was labelled"
    ]


def test_hit_adjudication_round_trips(tmp_path):
    interp = model.GeneSetInterpretation(
        gene_set_id="LIT:X",
        gene_set_name="X",
        hit_adjudication=model.HitAdjudication(
            pooled_variants=["all", "iba"], max_p_adjust=0.05, adjudicated_on="2026-11-18"
        ),
        associations=[_assoc("GO:0005488", "binding", "nonspecific", "overly_general_term")],
    )
    path = tmp_path / "x.yaml"
    model.dump_interpretation(interp, path)
    back = model.load_interpretation(path)
    assert back.hit_adjudication.pooled_variants == ["all", "iba"]
    assert back.associations[0].artifact_cause == "overly_general_term"


def _warn_assoc(seed="enrichment_recovered", status="annotation_supported", note=None):
    return model.TermAssociation(
        term=model.Term(id="GO:0042632", label="cholesterol homeostasis"),
        seed_source=seed,
        recovery_status=status,
        curator_note=note,
    )


def _warn_interp(associations, series=None):
    return model.GeneSetInterpretation(
        gene_set_id="LIT:X", gene_set_name="X", series=series, associations=associations
    )


@pytest.mark.parametrize(
    "seeds,warned",
    [
        (["enrichment_recovered"], True),
        (["enrichment_recovered", "enrichment_recovered"], True),
        (["enrichment_recovered", "curator_added"], False),
        ([], False),
    ],
)
def test_enrichment_only_warning(seeds, warned):
    found = validate.curation_warnings(_warn_interp([_warn_assoc(seed=s) for s in seeds]), Counter(), {})
    assert any("enrichment_recovered" in w for w in found) == warned


@pytest.mark.parametrize(
    "count,warned", [(1, True), (2, False), (5, False)]
)
def test_lone_series_warning(count, warned):
    found = validate.curation_warnings(
        _warn_interp([_warn_assoc(seed="curator_added")], series="SERIES:S"), Counter({"SERIES:S": count}), {}
    )
    assert any("SERIES:S" in w for w in found) == warned


@pytest.mark.parametrize(
    "status,note,absent",
    [
        ("annotation_supported", "NPC1 and ABCG8 carry it", None),
        ("annotation_supported", "NPCA1 and ABCG8 carry it", "NPCA1"),
        ("annotation_gap", "NPC1, LDLR2 present", "LDLR2"),
        ("membership_gap", "SREBF2 is absent from the set", None),
        ("annotation_supported", None, None),
        (None, "NPCA1 carries it", "NPCA1"),
    ],
)
def test_note_symbol_warning(status, note, absent):
    found = validate.curation_warnings(
        _warn_interp([_warn_assoc(seed="enrichment_recovered" if status is None else "curator_added",
                                  status=status, note=note)]),
        Counter(),
        {"X": {"NPC1", "ABCG8"}},
    )
    assert [w for w in found if "note cites" in w] == (
        [f"GO:0042632: note cites {absent}, not in the membership; check the spelling, or say they are absent"]
        if absent else []
    )


def test_note_symbols_skipped_without_offline_membership():
    found = validate.curation_warnings(
        _warn_interp([_warn_assoc(seed="curator_added", note="NPCA1 carries it")]), Counter(), {}
    )
    assert found == []


def test_corpus_readers(tmp_path):
    (tmp_path / "a.yaml").write_text("gene_set_id: LIT:A\nseries: SERIES:S\nseries_role: up\n")
    (tmp_path / "b.yaml").write_text("gene_set_id: LIT:B\nseries: SERIES:S\n")
    (tmp_path / "c.yaml").write_text("gene_set_id: LIT:C\n")
    (tmp_path / "lit_members.gmt").write_text("A\tcurated\tNPC1\tAbcg8\n")
    assert validate.series_counts(tmp_path) == Counter({"SERIES:S": 2})
    assert validate.offline_memberships(tmp_path) == {"A": {"NPC1", "ABCG8"}}


def test_validate_file_stays_warn_only(tmp_path, monkeypatch, capsys):
    import subprocess

    monkeypatch.setattr(validate.subprocess, "run", lambda cmd: subprocess.CompletedProcess(cmd, 0))
    monkeypatch.setattr(validate, "ontology_drift_errors", lambda path, oak: ([], []))
    path = tmp_path / "X.yaml"
    model.dump_interpretation(_warn_interp([_warn_assoc(note="NPCA1 carries it")], series="SERIES:LONE"), path)
    (tmp_path / "lit_members.gmt").write_text("X\tcurated\tNPC1\n")
    code = validate.validate_file(path, schema=Path("s"), oak_config=Path("o"), cache_dir=Path("c"))
    out = capsys.readouterr().out
    assert code == 0
    assert out.count("WARNING:") == 3


def test_validate_file_offline_skips_drift(tmp_path, monkeypatch, capsys):
    import subprocess

    calls = []
    monkeypatch.setattr(validate.subprocess, "run", lambda cmd: calls.append(cmd) or subprocess.CompletedProcess(cmd, 0))

    def no_drift(path, oak):
        raise AssertionError("offline validation must not load ontologies")

    monkeypatch.setattr(validate, "ontology_drift_errors", no_drift)
    path = tmp_path / "X.yaml"
    model.dump_interpretation(_warn_interp([_warn_assoc(note="no symbols")]), path)
    code = validate.validate_file(path, schema=Path("s"), oak_config=Path("o"), cache_dir=Path("c"), offline=True)
    assert code == 0
    assert [c[0] for c in calls] == ["linkml-validate"]
    assert "offline: skipped" in capsys.readouterr().out
