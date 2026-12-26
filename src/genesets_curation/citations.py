"""Check that each cited PMID is the paper whose title is written beside it.

A PMID is an opaque number: one wrong digit cites an unrelated paper, and the
file still reads well. The title is what a person checks, so the two must agree
with PubMed. A verbatim `snippet` is checked against the paper separately, so a
citation that has one may leave the title out; any other PMID needs its title.

A PMID mentioned only in a description or note has no title beside it, so it
gets a warning. DOIs, GEO accessions and URLs are not checked.
"""

from __future__ import annotations

import html
import re
import unicodedata
import xml.etree.ElementTree as ET
from collections.abc import Iterable, Iterator
from pathlib import Path

import requests
import yaml
from requests.adapters import HTTPAdapter
from urllib3.util import Retry

from genesets_curation.ontology_drift import YAML_LOADER
from genesets_curation.reference_cache import snippet_references

EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
BATCH = 200
PMID = re.compile(r"PMID: ?(\d+)")


def normalize_title(title: str) -> str:
    """Reduce a title to what identifies it: letters and digits, with Greek letters spelled out.

    >>> normalize_title("RFX6 in Adult Human Islet &#945;-Cells.") == normalize_title("RFX6 in adult human islet alpha cells")
    True
    >>> normalize_title("The <i>Drosophila</i> gène") == normalize_title("[The Drosophila gene].")
    True
    >>> normalize_title("IL-7 and T cells") == normalize_title("IL-2 and T cells")
    False
    """
    text = unicodedata.normalize("NFKD", re.sub(r"<[^>]+>", "", html.unescape(title))).casefold()
    greek = {c: unicodedata.name(c).split()[-1].lower() for c in set(text) if "GREEK SMALL LETTER" in unicodedata.name(c, "")}
    return re.sub(r"[^a-z0-9]", "", "".join(greek.get(c, c) for c in text))


def citations(node: object) -> Iterator[tuple[str, str]]:
    """Every (pmid, title) a curated file cites, at any depth; the title is empty when it is missing.

    Covers a study record's own `study_id` and `title`. A citation with a
    snippet and no title is left to the snippet check.

    >>> list(citations({"study_id": "PMID:1", "title": "A", "evidence": [
    ...     {"reference": "PMID:2", "reference_title": "B"}, {"reference": "PMID:3"},
    ...     {"reference": "PMID:4", "snippet": "verbatim"}, {"reference": "DOI:10.1/x"}]}))
    [('1', 'A'), ('2', 'B'), ('3', '')]
    """
    if isinstance(node, dict):
        for id_slot, title_slot in (("reference", "reference_title"), ("study_id", "title")):
            match = PMID.fullmatch(str(node.get(id_slot, "")))
            title = " ".join(str(node.get(title_slot) or "").split())
            if match and (title or not node.get("snippet")):
                yield match.group(1), title
        for value in node.values():
            yield from citations(value)
    elif isinstance(node, list):
        for item in node:
            yield from citations(item)


def fetch_titles(pmids: Iterable[str]) -> dict[str, str]:
    """PubMed's title for each PMID; one that PubMed doesn't have is left out."""
    # NCBI answers 429 above three requests a second, which shared CI addresses reach.
    retry = Retry(total=6, backoff_factor=1, status_forcelist=(429, 500, 502, 503), allowed_methods=None)
    session = requests.Session()
    session.mount("https://", HTTPAdapter(max_retries=retry))
    wanted = sorted(set(pmids))
    titles = {}
    for start in range(0, len(wanted), BATCH):
        ids = ",".join(wanted[start : start + BATCH])
        response = session.post(EFETCH, data={"db": "pubmed", "id": ids, "retmode": "xml"}, timeout=60)
        response.raise_for_status()
        for article in ET.fromstring(response.content):
            # A GeneReviews chapter is a PubmedBookArticle; it has an ArticleTitle too.
            title = article.find(".//ArticleTitle")
            if title is not None:
                titles[article.findtext(".//PMID")] = "".join(title.itertext())
    return titles


def citation_errors(cited: Iterable[tuple[str, str]], titles: dict[str, str]) -> list[str]:
    """What is wrong with each citation, given PubMed's titles.

    >>> pubmed = {"1": "Islet amyloid-induced cell death."}
    >>> citation_errors([("1", "Islet Amyloid-Induced Cell Death")], pubmed)
    []
    >>> citation_errors([("2", "Any")], pubmed)
    ['PMID:2 is not in PubMed']
    >>> citation_errors([("1", "Cold acclimation in Arabidopsis")], pubmed)[0].split(";")[0]
    "PMID:1 is 'Islet amyloid-induced cell death.', not 'Cold acclimation in Arabidopsis'"
    """
    errors = []
    for pmid, title in dict.fromkeys(cited):
        actual = titles.get(pmid)
        if actual is None:
            errors.append(f"PMID:{pmid} is not in PubMed")
        elif not title:
            errors.append(
                f"PMID:{pmid} has no reference_title, so nothing shows it is the paper meant; "
                f"PubMed has {actual!r}. Add it if that is the paper you read"
            )
        elif normalize_title(title) != normalize_title(actual):
            errors.append(
                f"PMID:{pmid} is {actual!r}, not {title!r}; cite the PMID of the paper you meant, "
                "and change the title only if this is the paper you read"
            )
    return errors


def unchecked_pmids(text: str, data: object) -> list[str]:
    """PMIDs a file mentions, in a description or note, without citing them where they can be checked.

    >>> data = {"description": "See PMID:1 and PMID:2.", "evidence": [{"reference": "PMID:1", "reference_title": "A"}]}
    >>> unchecked_pmids(yaml.safe_dump(data), data)
    ['2']
    """
    checked = {pmid for pmid, title in citations(data) if title}
    checked |= {ref.removeprefix("PMID:") for ref in snippet_references(data)}
    return sorted(set(PMID.findall(text)) - checked - {pmid for pmid, _ in citations(data)})


def check_files(paths: Iterable[Path]) -> dict[Path, tuple[list[str], list[str]]]:
    """(errors, warnings) about the citations in each file, asking PubMed once for all of them."""
    texts = {Path(p): Path(p).read_text() for p in paths}
    loaded = {path: yaml.load(text, Loader=YAML_LOADER) for path, text in texts.items()}
    cited = {path: list(citations(data)) for path, data in loaded.items()}
    titles = fetch_titles(pmid for found in cited.values() for pmid, _ in found)
    return {
        path: (
            citation_errors(cited[path], titles),
            [
                f"PMID:{pmid} is mentioned but not cited with a title, so nothing checks it; "
                "cite it as evidence, or check it by hand"
                for pmid in unchecked_pmids(texts[path], loaded[path])
            ],
        )
        for path in texts
    }
