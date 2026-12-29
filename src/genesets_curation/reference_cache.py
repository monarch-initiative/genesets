"""Check that every reference quoted by a snippet has a committed cache entry.

A snippet is checked verbatim against the cited paper, so the paper must be in
the committed cache for the offline check to mean anything; a citation whose
entry is missing would be fetched (and fail) or silently skipped. A reference
cited without a snippet makes no verbatim claim and needs no cache entry.
"""

from __future__ import annotations

import subprocess
from collections.abc import Iterable, Iterator
from pathlib import Path
from typing import Any

import yaml


def snippet_references(data: Any) -> Iterator[str]:
    """Yield the ``reference`` of every citation that carries a non-empty ``snippet``, at any depth.

    >>> doc = {"evidence": [{"reference": "PMID:1", "snippet": "x"}, {"reference": "PMID:2"},
    ...                     {"reference": "PMID:3", "reference_title": "T"}],
    ...        "published_analyses": [{"reference": "PMID:1"}], "name": "reference"}
    >>> sorted(set(snippet_references(doc)))
    ['PMID:1']
    """
    if isinstance(data, dict):
        if isinstance(data.get("reference"), str) and data.get("snippet"):
            yield data["reference"]
        for value in data.values():
            yield from snippet_references(value)
    elif isinstance(data, list):
        for item in data:
            yield from snippet_references(item)


def tracked_files(directory: Path) -> set[Path]:
    """Files under ``directory`` that git tracks or has staged, as resolved paths."""
    out = subprocess.run(
        ["git", "ls-files", "-z", "--", str(directory)],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return {Path(p).resolve() for p in out.split("\0") if p}


def missing_entries(
    files: Iterable[Path],
    cache_dir: Path,
    config_path: Path | None,
    tracked: set[Path] | None = None,
) -> list[tuple[Path, str, Path]]:
    """Return ``(file, reference, expected cache path)`` for each snippet citation without a committed entry.

    ``tracked`` defaults to what git tracks under ``cache_dir``; an untracked file
    counts as missing because CI checks out only committed files.
    """
    from linkml_reference_validator.cli.shared import load_validation_config
    from linkml_reference_validator.etl.reference_fetcher import ReferenceFetcher

    config = load_validation_config(config_path)
    config.cache_dir = cache_dir
    fetcher = ReferenceFetcher(config)
    if tracked is None:
        tracked = tracked_files(cache_dir)
    missing = []
    for path in files:
        data = yaml.safe_load(path.read_text())
        for ref in sorted(set(snippet_references(data))):
            cache_path = fetcher.find_cache_file(fetcher.normalize_reference_id(ref))
            if not cache_path.exists() or cache_path.resolve() not in tracked:
                missing.append((path, ref, cache_path))
    return missing
