from collections import Counter
from pathlib import Path

import pytest
import yaml

from genesets_curation import citations, model, ontology_drift, validate

SCHEMA = Path(__file__).resolve().parents[1] / "curation" / "schema" / "genesets_interpretation.yaml"


def test_every_ontology_term_in_a_file_is_scanned(tmp_path):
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
    assert terms == {"NCBITaxon:9606": "Homo sapiens", "MONDO:0004976": "amyotrophic lateral sclerosis",
                     "GO:0006909": "phagocytosis", "GO:0005764": "lysosome"}


def _commands(**options):
    return validate.build_commands(Path("f.yaml"), schema=Path("s.yaml"), cache_dir=Path("rc"),
                                   **{"skip_references": False, **options})


def test_build_commands():
    cmds = _commands()
    assert [c[0] for c in cmds] == ["linkml-validate", "linkml-reference-validator"]
    assert "--target-class" in cmds[0] and "GeneSetInterpretation" in cmds[0]
    assert cmds[1][:3] == ["linkml-reference-validator", "validate", "data"]


def test_ref_config_is_wired_into_reference_command():
    reference_command = _commands(ref_config=Path("ref.yaml"))[1]
    assert reference_command[reference_command.index("--config") + 1] == "ref.yaml"


@pytest.mark.parametrize("option", ["skip_references", "offline"])
def test_only_the_schema_check_remains(option):
    assert [c[0] for c in _commands(**{option: True})] == ["linkml-validate"]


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
                flaws=[model.AnalysisFlaw(flaw) for flaw in flaws],
            )
        ],
    )


@pytest.mark.parametrize(
    "correction_status, flaws",
    [
        (None, []),
        ("corrected", ["none_identified"]),
        ("not_stated", ["background_not_reported", "direction_pooled"]),
        ("uncorrected", []),
        ("uncorrected", ["none_identified"]),
        ("uncorrected", ["inappropriate_background"]),
    ],
)
def test_published_analysis_errors_accepts_consistent_coding(correction_status, flaws):
    assert validate.published_analysis_errors(_with_analysis(correction_status, flaws)) == []


@pytest.mark.parametrize(
    "flaws, message",
    [
        (["none_identified", "direction_pooled"], "none_identified can't be combined"),
        (["direction_pooled", "direction_pooled"], "repeated flaws: direction_pooled"),
        (["none_identified", "none_identified"], "repeated flaws: none_identified"),
        (
            ["inappropriate_background", "background_not_reported"],
            "inappropriate_background can't be combined with background_not_reported",
        ),
    ],
)
@pytest.mark.parametrize("correction_status", [None, "corrected", "uncorrected", "not_stated"])
def test_published_analysis_errors_rejects_contradictions(correction_status, flaws, message):
    (error,) = validate.published_analysis_errors(_with_analysis(correction_status, flaws))
    assert message in error and "PMID:1" in error


def test_a_repeated_flaw_is_caught_when_the_notes_differ():
    interp = _with_analysis()
    interp.published_analyses[0].flaws = [
        model.AnalysisFlaw("direction_pooled", note="Figure 1"),
        model.AnalysisFlaw("direction_pooled", note="Figure 2"),
    ]
    (error,) = validate.published_analysis_errors(interp)
    assert "repeated flaws: direction_pooled" in error


def test_flaw_values_named_in_the_validator_are_in_the_schema():
    schema = yaml.safe_load(SCHEMA.read_text())
    flaws = schema["enums"]["AnalysisFlawEnum"]["permissible_values"]
    assert {"none_identified", "inappropriate_background", "background_not_reported"} <= set(flaws)


@pytest.mark.parametrize(
    "flaws, valid",
    [
        ([{"type": "direction_pooled"}], True),
        ([{"type": "direction_pooled", "note": "Figure 1E"}], True),
        ([{"note": "Figure 1E"}], False),
        (["direction_pooled"], False),
        ([{"type": "no_multiple_testing_correction"}], False),
    ],
)
def test_schema_takes_flaws_as_objects(tmp_path, flaws, valid):
    data = {
        "gene_set_id": "LIT:X",
        "gene_set_name": "X",
        "published_analyses": [{"reference": "PMID:1", "analysis_role": "original", "flaws": flaws}],
    }
    path = tmp_path / "x.yaml"
    path.write_text(yaml.safe_dump(data))
    (command,) = validate.build_commands(
        path, schema=SCHEMA, cache_dir=tmp_path, skip_references=True, offline=True
    )
    assert (validate.run(command) == 0) is valid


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
    monkeypatch.setattr(validate, "term_problems", lambda paths, oak, offline: {p: ([], []) for p in paths})
    monkeypatch.setattr(citations, "check_files", lambda paths: {p: ([], []) for p in paths})
    path = tmp_path / "X.yaml"
    model.dump_interpretation(_warn_interp([_warn_assoc(note="NPCA1 carries it")], series="SERIES:LONE"), path)
    (tmp_path / "lit_members.gmt").write_text("X\tcurated\tNPC1\n")
    code = validate.validate_file(path, schema=Path("s"), oak_config=Path("o"), cache_dir=Path("c"))
    out = capsys.readouterr().out
    assert code == 0
    assert out.count("WARNING:") == 3


def _write(tmp_path, *terms, taxon=("NCBITaxon:9606", "Homo sapiens")):
    path = tmp_path / "X.yaml"
    interp = _warn_interp([_warn_assoc(note="no symbols")])
    interp.taxon = model.Term(*taxon)
    interp.contexts = [model.BiologicalContext(term=model.Term(*term), context_type="cell_type") for term in terms]
    model.dump_interpretation(interp, path)
    (tmp_path / "lit_members.gmt").write_text(f"{interp.gene_set_name}\tcurated\tNPC1\n")
    return path


OAK_CONFIG = Path(__file__).resolve().parents[1] / "curation" / "conf" / "oak_config.yaml"


@pytest.fixture
def small_ontologies(monkeypatch):
    """Stand in for the downloaded ontologies: every configured prefix sees the same few terms."""
    table = ontology_drift.TableView(
        {"CL:1": "T cell", "CL:2": "B cell", "GO:0042632": "cholesterol homeostasis"}, exact={"CL:1": ["T lymphocyte"]}
    )
    monkeypatch.setattr(ontology_drift, "OakView", lambda adapter: table)


@pytest.mark.parametrize(
    "term, level, message",
    [
        (("CL:1", "T cell"), None, None),
        (("CL:1", "T lymphocyte"), "warning", "label_changed -> CL:1 'T cell'"),
        (("CL:1", "B cell"), "error", "label_mismatch; consider CL:2 [CL:1 is 'T cell']"),
        (("CL:1", "zzz nonsense"), "error", "label_mismatch [CL:1 is 'T cell']"),
        (("CL:404", "T cell"), "error", "missing"),
        (("XYZ:1", "T cell"), "error", "no ontology is configured for this prefix"),
    ],
)
def test_term_problems(tmp_path, small_ontologies, term, level, message):
    path = _write(tmp_path, term)
    errors, warnings = validate.term_problems([path], OAK_CONFIG)[path]
    assert (len(errors), len(warnings)) == (level == "error", level == "warning")
    if level:
        assert message in (errors + warnings)[0]


def test_a_wrong_label_fails_validation(tmp_path, monkeypatch, small_ontologies, capsys):
    import subprocess

    monkeypatch.setattr(validate.subprocess, "run", lambda cmd: subprocess.CompletedProcess(cmd, 0))
    path = _write(tmp_path, ("CL:1", "B cell"))
    assert validate.validate_file(path, schema=Path("s"), oak_config=OAK_CONFIG, cache_dir=Path("c")) == 1
    assert "ERROR: CL:1 'B cell': label_mismatch" in capsys.readouterr().out


def test_offline_validation_loads_no_ontology_but_checks_the_species(tmp_path, monkeypatch, capsys):
    import subprocess

    calls = []
    monkeypatch.setattr(validate.subprocess, "run", lambda cmd: calls.append(cmd) or subprocess.CompletedProcess(cmd, 0))

    def no_download(adapter):
        raise AssertionError("offline validation must not load ontologies")

    monkeypatch.setattr(ontology_drift, "OakView", no_download)

    def code(path):
        return validate.validate_file(path, schema=Path("s"), oak_config=OAK_CONFIG, cache_dir=Path("c"), offline=True)

    assert code(_write(tmp_path, ("CL:1", "not checked offline"))) == 0
    assert [c[0] for c in calls] == ["linkml-validate"]
    assert code(_write(tmp_path, taxon=("NCBITaxon:9606", "Mus musculus"))) == 1
    assert "consider NCBITaxon:10090 [NCBITaxon:9606 is 'Homo sapiens']" in capsys.readouterr().out


@pytest.mark.parametrize(
    "gene_set_id, members, ranked, fails",
    [
        ("LIT:X", {"NPC1"}, False, False),
        ("LIT:X", None, False, True),
        ("LIT:X", set(), False, True),
        ("MYGENESET:X", None, False, True),
        ("MSIGDB:X", None, False, False),  # its genes are in the MSigDB release
        ("LIT:X", None, True, False),  # its genes are in the ranking
    ],
)
def test_a_set_outside_msigdb_needs_its_gene_list(gene_set_id, members, ranked, fails):
    ranking = model.RankedSignature(
        source="PMID:1", score_type="z_score", signed=True, gene_id_type="HGNC symbol", n_ranked=1, file="x", sha256="0"
    )
    interp = model.GeneSetInterpretation(gene_set_id=gene_set_id, gene_set_name="X", ranking=ranking if ranked else None)
    errors = validate.membership_errors(interp, members)
    assert len(errors) == fails and all("X has no gene list" in e for e in errors)


def test_validation_fails_a_literature_set_without_a_gene_list(tmp_path, monkeypatch, capsys):
    """31 disease-activity sets were curated this way, most claiming that enrichment recovered their terms."""
    monkeypatch.setattr(validate, "run", lambda command: 0)
    path = _write(tmp_path)
    (tmp_path / "lit_members.gmt").unlink()
    code = validate.validate_file(path, schema=Path("s"), oak_config=OAK_CONFIG, cache_dir=Path("c"), offline=True)
    assert code == 1 and "has no gene list" in capsys.readouterr().out
