"""Check that an `MSIGDB:` id names a set MSigDB really published.

The committed index (`curation/conf/msigdb_set_names.tsv.gz`) lists every set
name in the releases the corpus uses, so the check runs offline in CI and a PR
that adds a set never has to touch the index. Add a release with
`just curate-msigdb-index v2026.2.Hs`.
"""

from __future__ import annotations

import gzip
import json
import urllib.request
from collections.abc import Iterable, Mapping
from pathlib import Path

RELEASE_URL = "https://data.broadinstitute.org/gsea-msigdb/msigdb/release/{number}/msigdb.{release}.json"
PREFIX = "MSIGDB:"

# Set name -> the indexed releases that contain it.
Index = dict[str, set[str]]


def read_index(path: Path) -> Index:
    """Read the index: one `<set name>\\t<release>,<release>` line per set."""
    index: Index = {}
    with gzip.open(path, "rt") as handle:
        for line in handle:
            name, releases = line.rstrip("\n").split("\t")
            index[name] = set(releases.split(","))
    return index


def write_index(index: Mapping[str, Iterable[str]], path: Path) -> None:
    """Write the index sorted and without a timestamp, so a rebuild is byte-identical."""
    text = "".join(f"{name}\t{','.join(sorted(index[name]))}\n" for name in sorted(index))
    Path(path).write_bytes(gzip.compress(text.encode(), compresslevel=9, mtime=0))


def add_release(index: Index, release: str, names: Iterable[str]) -> None:
    """Record that `release` contains exactly `names`.

    >>> index = {"A_UP": {"v1.Hs"}, "OLD": {"v2.Hs"}}
    >>> add_release(index, "v2.Hs", ["A_UP", "B_DN"])
    >>> {name: sorted(releases) for name, releases in sorted(index.items())}
    {'A_UP': ['v1.Hs', 'v2.Hs'], 'B_DN': ['v2.Hs']}
    """
    for releases in index.values():
        releases.discard(release)
    for name in names:
        index.setdefault(name, set()).add(release)
    for name in [name for name, releases in index.items() if not releases]:
        del index[name]


def fetch_release_names(release: str) -> list[str]:
    """Every set name in one MSigDB release, e.g. `v2026.2.Hs`, from the Broad's JSON file."""
    url = RELEASE_URL.format(number=release.removeprefix("v"), release=release)
    with urllib.request.urlopen(url, timeout=120) as response:
        return sorted(json.load(response))


def set_id_problems(gene_set_id: str, release: str | None, index: Index) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for one interpretation's `gene_set_id` and `msigdb_release`.

    A name in no indexed release is an error: there is no such set, so nothing
    in the file can be grounded in its membership. A real set with a missing or
    wrong release is a warning.

    >>> index = {"A_UP": {"v1.Hs"}, "B_DN": {"v1.Hs", "v2.Hs"}}
    >>> set_id_problems("MSIGDB:B_DN", "v2.Hs", index)
    ([], [])
    >>> set_id_problems("MSIGDB:MADE_UP", "v2.Hs", index)[0][0].split(";")[0]
    'MSIGDB:MADE_UP is not a set in any indexed MSigDB release (v1.Hs, v2.Hs)'
    >>> set_id_problems("MSIGDB:A_UP", "v2.Hs", index)[1]
    ['msigdb_release is v2.Hs, but MSigDB has A_UP in v1.Hs']
    >>> set_id_problems("LIT:ANYTHING", None, index)
    ([], [])
    """
    if not gene_set_id.startswith(PREFIX):
        return [], []
    name = gene_set_id.removeprefix(PREFIX)
    if name not in index:
        indexed = ", ".join(sorted(set().union(*index.values())))
        return [
            f"{gene_set_id} is not a set in any indexed MSigDB release ({indexed}); check the "
            "name on the MSigDB site, or index a newer release with `just curate-msigdb-index`"
        ], []
    if release not in index[name]:
        return [], [f"msigdb_release is {release}, but MSigDB has {name} in {', '.join(sorted(index[name]))}"]
    return [], []
