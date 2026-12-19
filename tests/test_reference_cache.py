"""Tests for the committed-reference-cache check."""

from __future__ import annotations

from pathlib import Path

from genesets_curation import reference_cache


def _write(path: Path, text: str) -> Path:
    path.write_text(text)
    return path


def test_snippet_reference_without_cache_entry_is_reported(tmp_path: Path) -> None:
    cache = tmp_path / "cache"
    cache.mkdir()
    cached = _write(cache / "PMID_1.md", "---\nreference_id: PMID:1\n---\n")
    doc = _write(
        tmp_path / "set.yaml",
        "evidence:\n  - reference: PMID:1\n    snippet: x\n  - reference: PMID:2\n    snippet: y\n",
    )
    missing = reference_cache.missing_entries([doc], cache, None, tracked={cached.resolve()})
    assert [(ref, p.name) for _, ref, p in missing] == [("PMID:2", "PMID_2.md")]


def test_reference_without_snippet_needs_no_cache_entry(tmp_path: Path) -> None:
    cache = tmp_path / "cache"
    cache.mkdir()
    doc = _write(
        tmp_path / "set.yaml",
        "evidence:\n  - reference: PMID:2\n    reference_title: T\n"
        "published_analyses:\n  - reference: url:https://example.org/x\n",
    )
    assert reference_cache.missing_entries([doc], cache, None, tracked=set()) == []


def test_untracked_cache_file_counts_as_missing(tmp_path: Path) -> None:
    cache = tmp_path / "cache"
    cache.mkdir()
    _write(cache / "PMID_1.md", "---\nreference_id: PMID:1\n---\n")
    doc = _write(tmp_path / "set.yaml", "evidence:\n  - reference: PMID:1\n    snippet: x\n")
    missing = reference_cache.missing_entries([doc], cache, None, tracked=set())
    assert [ref for _, ref, _ in missing] == ["PMID:1"]
