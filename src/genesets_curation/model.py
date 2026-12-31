"""Dataclasses mirroring the genesets_interpretation LinkML schema, with
YAML round-trip helpers. Optional (None / empty) fields are omitted on dump."""

from __future__ import annotations

from dataclasses import dataclass, field, fields, is_dataclass
from pathlib import Path
from typing import Any

import yaml


@dataclass
class Term:
    id: str
    label: str


@dataclass
class EnrichmentStats:
    method: str | None = None
    algorithm: str | None = None
    ks_weight: float | None = None
    p_adjust_method: str | None = None
    p_value: float | None = None
    p_adjust: float | None = None
    overlap: int | None = None
    query_size: int | None = None
    target_size: int | None = None
    overlap_genes: list[str] = field(default_factory=list)
    es: float | None = None
    nes: float | None = None
    set_size: int | None = None
    leading_edge_size: int | None = None
    leading_edge_genes: list[str] = field(default_factory=list)
    peak_rank: int | None = None


@dataclass
class EvidenceItem:
    reference: str | None = None
    reference_title: str | None = None
    supports: str | None = None
    evidence_source: str | None = None
    snippet: str | None = None
    explanation: str | None = None


@dataclass
class TermAssociation:
    term: Term
    seed_source: str
    aspect: str | None = None
    category: str | None = None
    confidence: str | None = None
    confidence_score: float | None = None
    specificity: str | None = None
    specificity_score: float | None = None
    direction: str | None = None
    recovery_status: str | None = None
    insight: str | None = None
    enrichment_stats: EnrichmentStats | None = None
    evidence: list[EvidenceItem] = field(default_factory=list)
    artifact_cause: str | None = None
    curator_note: str | None = None


@dataclass
class RankedSignature:
    source: str
    score_type: str
    signed: bool
    gene_id_type: str
    n_ranked: int
    file: str
    sha256: str
    source_detail: str | None = None
    download_url: str | None = None
    score_description: str | None = None


@dataclass
class HitAdjudication:
    pooled_variants: list[str] = field(default_factory=list)
    method: str | None = None
    p_adjust_method: str | None = None
    max_p_adjust: float | None = None
    correction_scope: str | None = None
    annotation_release: str | None = None
    adjudicated_on: str | None = None
    note: str | None = None


@dataclass
class BiologicalContext:
    term: Term
    context_type: str
    role_note: str | None = None


@dataclass
class ReportedTerm:
    reported_label: str
    reported_id: str | None = None
    term: Term | None = None
    p_value: float | None = None
    p_adjust: float | None = None
    p_adjust_corrected: float | None = None
    significant: bool | None = None
    authors_stance: str | None = None
    note: str | None = None


@dataclass
class AnalysisFlaw:
    type: str
    note: str | None = None


@dataclass
class PublishedAnalysis:
    reference: str
    analysis_role: str
    reference_title: str | None = None
    tool: str | None = None
    method: str | None = None
    annotation_source: str | None = None
    annotation_date: str | None = None
    membership_size: int | None = None
    membership_note: str | None = None
    correction: str | None = None
    correction_status: str | None = None
    significance_threshold: float | None = None
    flaws: list[AnalysisFlaw] = field(default_factory=list)
    n_significant: int | None = None
    significant_unit: str | None = None
    data_url: str | None = None
    summary: str | None = None
    snippet: str | None = None
    reported_terms: list[ReportedTerm] = field(default_factory=list)


@dataclass
class GeneSetInterpretation:
    gene_set_id: str
    gene_set_name: str
    collection: str | None = None
    msigdb_release: str | None = None
    taxon: Term | None = None
    direction: str | None = None
    ranking: RankedSignature | None = None
    derived_from: str | None = None
    study_records: list[str] = field(default_factory=list)
    series: str | None = None
    series_role: str | None = None
    n_genes: int | None = None
    description: str | None = None
    contexts: list[BiologicalContext] = field(default_factory=list)
    associations: list[TermAssociation] = field(default_factory=list)
    hit_adjudication: HitAdjudication | None = None
    published_analyses: list[PublishedAnalysis] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return _to_dict(self)


def _to_dict(obj: Any) -> Any:
    """Recursively convert dataclasses to plain dicts, dropping None and empties."""
    if is_dataclass(obj):
        result: dict[str, Any] = {}
        for f in fields(obj):
            value = _to_dict(getattr(obj, f.name))
            if value is None:
                continue
            if isinstance(value, (list, dict)) and len(value) == 0:
                continue
            result[f.name] = value
        return result
    if isinstance(obj, list):
        return [_to_dict(item) for item in obj]
    return obj


def _term(value: dict[str, Any] | None) -> Term | None:
    return None if value is None else Term(**value)


def _association(value: dict[str, Any]) -> TermAssociation:
    value = dict(value)
    value["term"] = Term(**value["term"])
    if "enrichment_stats" in value and value["enrichment_stats"] is not None:
        value["enrichment_stats"] = EnrichmentStats(**value["enrichment_stats"])
    if value.get("evidence"):
        value["evidence"] = [EvidenceItem(**e) for e in value["evidence"]]
    return TermAssociation(**value)


def _context(value: dict[str, Any]) -> BiologicalContext:
    value = dict(value)
    value["term"] = Term(**value["term"])
    return BiologicalContext(**value)


def _reported_term(value: dict[str, Any]) -> ReportedTerm:
    value = dict(value)
    value["term"] = _term(value.get("term"))
    return ReportedTerm(**value)


def _published_analysis(value: dict[str, Any]) -> PublishedAnalysis:
    """Build one published analysis, with its flaws and reported terms.

    >>> analysis = _published_analysis({
    ...     "reference": "PMID:1", "analysis_role": "original",
    ...     "flaws": [{"type": "direction_pooled", "note": "Figure 1E"}]})
    >>> analysis.flaws
    [AnalysisFlaw(type='direction_pooled', note='Figure 1E')]
    """
    value = dict(value)
    value["flaws"] = [AnalysisFlaw(**f) for f in value.get("flaws", [])]
    value["reported_terms"] = [
        _reported_term(r) for r in value.get("reported_terms", [])
    ]
    return PublishedAnalysis(**value)


def from_dict(data: dict[str, Any]) -> GeneSetInterpretation:
    data = dict(data)
    data["taxon"] = _term(data.get("taxon"))
    if data.get("ranking") is not None:
        data["ranking"] = RankedSignature(**data["ranking"])
    data["contexts"] = [_context(c) for c in data.get("contexts", [])]
    data["associations"] = [_association(a) for a in data.get("associations", [])]
    if data.get("hit_adjudication") is not None:
        adj = dict(data["hit_adjudication"])
        if adj.get("adjudicated_on") is not None:
            adj["adjudicated_on"] = str(adj["adjudicated_on"])
        data["hit_adjudication"] = HitAdjudication(**adj)
    data["published_analyses"] = [
        _published_analysis(p) for p in data.get("published_analyses", [])
    ]
    return GeneSetInterpretation(**data)


def load_interpretation(path: str | Path) -> GeneSetInterpretation:
    data = yaml.safe_load(Path(path).read_text())
    return from_dict(data)


def dump_interpretation(interp: GeneSetInterpretation, path: str | Path) -> None:
    text = yaml.safe_dump(interp.to_dict(), sort_keys=False, allow_unicode=True)
    Path(path).write_text(text)
