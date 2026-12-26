# Unverified gene sets

Interpretations kept out of the gold standard because they have no gene list, or one that can't be traced to a source. Nothing
here is scored, reported or validated, and nothing here should be cited as curated. The files are kept so the
work isn't lost and a set can be brought back.

A curated set stands on its real membership (see `AGENTS.md`). A list written from general knowledge of a
pathway instead of taken from data has two faults. It says nothing about any experiment, and it scores well for
the wrong reason: textbook genes return their textbook GO terms.

| Folder | Sets | Why it is here |
|---|---:|---|
| [`disease_activity/`](disease_activity/README.md) | 29 | No gene list was ever recorded |
| [`plants/`](plants/README.md) | 30 | No set says which table, supplement or dataset its genes came from |

## Bringing a set back

1. **Check MSigDB.** If it has the paper's list, curate that set under its `MSIGDB:` id and delete the file here.
2. **Otherwise, name the source.** The description gives the paper and the exact table, supplement or dataset, with the
   filter that made the list.
3. **Take the genes from it.** Rebuild the membership from that source, so that someone else gets the same list.
   Keep the script in `scripts/` when it is more than a copy. Don't adjust the source to match the old list.
4. **Curate again.** A real list will differ from this one, so carrier genes, `recovery_status`,
   `enrichment_stats` and the notes all have to be redone against it. Read each cited paper for the claim it supports.
5. **Move it.** Put the YAML in the sub-corpus's `genesets/` folder and its row in the membership file there.
   It must pass `genesets-curate validate`.

If no published list fits, the set stays here or is deleted.
