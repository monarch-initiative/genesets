"""Build the curation index (manifest.tsv) from the per-set interpretation YAML.

The manifest is derived: every column already lives in a set's YAML. It is
not committed; ``just curate-manifest`` writes it on demand. Rows are sorted
by ``gene_set_id`` so the output is deterministic.

>>> from genesets_workflows.curation.model import (
...     BiologicalContext, GeneSetInterpretation, Term)
>>> interp = GeneSetInterpretation(
...     gene_set_id="LIT:X", gene_set_name="X", collection="LIT:DISEASE",
...     series="SERIES:S", series_role="up",
...     contexts=[BiologicalContext(term=Term("MONDO:0004975", "Alzheimer disease"),
...                                 context_type="disease")])
>>> row = manifest_row(interp)
>>> [row[c] for c in COLUMNS]
['LIT:X', 'LIT:DISEASE', 'MONDO:0004975', 'disease', 'Alzheimer disease', 'SERIES:S', 'up']
>>> manifest_row(GeneSetInterpretation(gene_set_id="LIT:Y", gene_set_name="Y"))["context_term"]
''
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable

from genesets_workflows.curation import model

COLUMNS = [
    "gene_set_id",
    "collection",
    "context_term",
    "context_type",
    "context_label",
    "series",
    "series_role",
]


def manifest_row(interp: model.GeneSetInterpretation) -> dict[str, str]:
    """One manifest row; the context columns come from the set's first context."""
    context = interp.contexts[0] if interp.contexts else None
    return {
        "gene_set_id": interp.gene_set_id,
        "collection": interp.collection or "",
        "context_term": context.term.id if context else "",
        "context_type": context.context_type if context else "",
        "context_label": (context.term.label or "") if context else "",
        "series": interp.series or "",
        "series_role": interp.series_role or "",
    }


def manifest_rows(paths: Iterable[Path]) -> list[dict[str, str]]:
    """Rows for every interpretation YAML, sorted by gene_set_id."""
    rows = [manifest_row(model.load_interpretation(p)) for p in paths]
    return sorted(rows, key=lambda r: r["gene_set_id"])


def write_manifest(paths: Iterable[Path], out: Path) -> Path:
    """Write the manifest TSV for ``paths`` to ``out``."""
    rows = manifest_rows(paths)
    with Path(out).open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return Path(out)
