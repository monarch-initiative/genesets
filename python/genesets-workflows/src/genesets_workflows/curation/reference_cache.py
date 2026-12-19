"""Check that every cited reference has a committed entry in the reference cache.

linkml-reference-validator only opens a cache entry for a citation that carries a
``snippet`` or ``reference_title``, so a bare ``reference:`` is never looked up and
an offline validation run says nothing about it. This check covers every
``reference`` value in the interpretation files, whatever else the citation holds.
"""

from __future__ import annotations

import subprocess
from collections.abc import Iterable, Iterator
from pathlib import Path
from typing import Any

import yaml


def cited_references(data: Any) -> Iterator[str]:
    """Yield every string value of a ``reference`` key, at any depth.

    >>> doc = {"evidence": [{"reference": "PMID:1", "snippet": "x"}, {"reference": "PMID:2"}],
    ...        "published_analyses": [{"reference": "PMID:1"}], "name": "reference"}
    >>> sorted(set(cited_references(doc)))
    ['PMID:1', 'PMID:2']
    """
    if isinstance(data, dict):
        for key, value in data.items():
            if key == "reference" and isinstance(value, str):
                yield value
            else:
                yield from cited_references(value)
    elif isinstance(data, list):
        for item in data:
            yield from cited_references(item)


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
    """Return ``(file, reference, expected cache path)`` for each citation without a committed entry.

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
        for ref in sorted(set(cited_references(data))):
            cache_path = fetcher.find_cache_file(fetcher.normalize_reference_id(ref))
            if not cache_path.exists() or cache_path.resolve() not in tracked:
                missing.append((path, ref, cache_path))
    return missing
