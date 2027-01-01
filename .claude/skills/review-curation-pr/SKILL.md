---
name: review-curation-pr
description: >-
  Use when reviewing a pull request (or your own diff before opening one) that
  adds or changes curated gene-set interpretations under curation/genesets/.
  A checklist of the findings PR reviews keep raising, with the severity to
  give each. Curation sessions run it as a self-review before opening a PR.
---

# Reviewing a curation PR

A checklist for a diff that touches `curation/genesets/*.yaml`. The rules behind it are in
`.claude/skills/curate-geneset/SKILL.md` and `curation/README.md`; this file
only says what to check and how hard to push.

**Curation sessions:** run this over your own diff (`git diff origin/main`)
before opening the PR, and fix what it finds. Most review rounds so far were
spent on the items below.

Get the change with `gh pr diff` / `gh pr view`. For each item, read the YAML
and, where it says so, the set's membership.

## Severity

- 🔴 **CRITICAL** — wrong results or a broken gate: an obsolete, merged or
  wrong GO id or label; a fabricated PMID, quote or gene; a snippet that is not
  verbatim; a validator failure; a direction or category that is plainly wrong.
- 🟡 **IMPORTANT** — the gold is weaker or less honest than it should be:
  items 1–7 below, a judgment with no reason given.
- 🔵 **SUGGESTION** — clarity, extra coverage, wording.

## Checklist

1. **Gold seeded only from enrichment** (🟡). If every association in a set is
   `seed_source: enrichment_recovered`, the set scores ~100% recall by
   construction. Check the set's name and description: the biology it names
   should be there, as `curator_added` with an honest `recovery_status`. Ask
   only for terms the set's name or description names and the membership
   supports; never ask for terms to be added (or removed) to move a recall
   number.
2. **Series misuse** (🟡). `series`/`series_role` link distinct poles of one
   axis that are expected to resolve differently, with at least two poles
   curated. Flag a series whose members share a study but resolve to the same
   program, or a series with only one curated member.
3. **Direction overridden without a source** (🟡, 🔴 if clearly inverted).
   `X_VS_Y_UP` is higher in X. A YAML that reads the set as the other arm must
   cite the GEO sample assignment or the paper. A few genes, or which terms
   enrichment returned, are not enough.
4. **`insight: mechanistic` on a generic term** (🟡). Apoptosis and its
   regulation, proliferation, generic PI3K/MAPK, response to cytokine,
   inflammatory response and other expected immune terms are `confirmatory`.
5. **No evidence for the source study, or a citation that doesn't fit** (🔵, 🟡 when the YAML makes a claim,
   such as a direction, that rests on the paper). A verified PMID without a
   snippet is fine. Never suggest a PMID you have not resolved; say "if you can
   confirm the PMID". CI checks that a PMID and its title agree, not that the
   paper supports the claim: 🟡 when its title is plainly about something else.
6. **Eval numbers** (no finding). The evals live in
   monarch-initiative/genesets-rs; eval numbers in a curation PR are optional.
   Do not ask for them, and do not ask for an eval README update.
7. **Symbols not in the membership** (🟡, 🔴 if fabricated). Every gene named
   in a note should be in the set (spelled as there, current HGNC symbol), or
   be described as absent. A carrier list should be the members GOA annotates
   to the term, not the whole pathway's membership.
   For a `LIT:` set, the description must also name the table, supplement or
   dataset the genes came from (🔴 if it doesn't, or if the paper has no such list).

Also check:

8. **Ontology ids current.** Every GO/CL/UBERON/MONDO id resolves to its exact
   label and is not obsolete or merged (🔴). The `identifiers` CI job checks this. It
   can't tell that a valid term is the wrong one for the note beside it, so
   check that the two agree.
9. **No manifest edits** (🟡). `curation/genesets/manifest.tsv` is derived from
   the YAML (`just curate-manifest`) and gitignored; a diff that adds it back
   should drop it.
10. **Snippets verbatim or absent** (🔴). Every `snippet` has a `reference`, and
    is the paper's exact text. No snippet is better than a paraphrase.
    The `curation` CI jobs don't check snippets, so confirm the PR
    description reports a passing full `genesets-curate validate` (🟡 if absent).
11. **Gold not refit** (🟡). `category` is the biology; `recovery_status` comes
    from the membership and GOA, not from a tool's output. Notes that justify a
    call by "the enrichment returned X" should be reworded around carrier genes.
12. **Reference cache committed** (🔴). Every reference the diff newly quotes with
    a `snippet` has a file in `curation/references_cache/` in the same PR, written by
    `just curate-fetch-reference`, whose title and abstract match the paper
    (not a bot-check or landing page). The `references` CI check enforces the
    file's presence. Check that the cache files are for the cited papers, but do
    not read the cache diff line by line; it is fetched text, not curation.
13. **Published analyses coded** (🟡). Each `published_analyses` entry the diff
    adds has a `correction_status` and `flaws`, unless a record in the set's
    `study_records` assesses that run (`type: none_identified` if
    checked and clean), and each flaw's `note`, or the entry's `summary` or
    `method`, or the set's `description`, says what supports it. A blank
    `correction` is not evidence of `uncorrected`, and a missing correction
    belongs only in `correction_status`. `outdated_annotations` needs a release
    more than 2 years older than the paper's submission (publication, if
    submission is unknown). `no_length_or_bias_correction` needs evidence of the
    bias; RNA-seq input alone is not enough. Do not ask for the fields on older
    entries the diff leaves alone.

14. **Study flaws in the study record** (🟡). A problem with the paper or with how
    the set was cut (one donor, raw p-values, pooled directions) belongs in
    `curation/studies/`, linked by `study_records`. Flag a diff that writes the
    same problem on two or more sets instead. In a record, check that each
    `problem` rests on the paper or its tables, that the level is right (a list
    MSigDB cut is not the authors' fault), and that a reporting gap is
    `not_reported`, not a `problem`.

## Scope of the review

Say what you could not check. A reviewer that cannot run `uv` or the
validators (as in the CI review sandbox), or cannot fetch the membership,
states that once and relies on the PR's reported `just curate-validate` and
`just curate-test` results; it does not raise their absence as an issue.
When the PR quotes `WARNING:` lines from `genesets-curate validate`,
check that each is either fixed or explained.
