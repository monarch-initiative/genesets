# Unverified disease-activity and cell-state sets

29 human sets moved out of `curation/genesets/` in December 2026. See [`../README.md`](../README.md) for what that means
and how to bring one back.

## What was wrong

None of them has a gene list. Each describes a published signature and names a few of its genes, but the genes themselves
were never recorded. Most of their terms still say `enrichment_recovered` and `annotation_supported`, with no statistics.
Those labels can't have come from a test, so treat every one of them as a guess.

Two of the original 31 have been curated again from the authors' lists, under their MSigDB ids. They show how much the
labels were worth:

| Set | Before | From the real list |
|---|---|---|
| `SAUL_SEN_MAYO` | 5 terms, all "supported" | 2 right. One gene carries `cellular senescence`, none carries `interleukin-6 production`, and `extracellular matrix organization` is not significant |
| `NABA_CORE_MATRISOME` | 5 terms, all "supported" | 5 right |

## The sets

The papers are the ones each description names. The last column gives MSigDB sets made from the same paper. Start there: an
MSigDB set comes with its genes, and is curated under its own id in `curation/genesets/`. Where the column is empty, look for
the list in the paper's supplement. Some of these papers defined a cell type by a few genes and may never have published one.

| Set | Papers named | MSigDB sets from the same paper |
|---|---|---|
| `LIT_ACTIVATED_HEPATIC_STELLATE_CELL` | PMID:17484886 |  |
| `LIT_BEIGE_ADIPOCYTE` | PMID:22796012 |  |
| `LIT_BROWN_ADIPOCYTE` | PMID:22796012, PMID:18719582 |  |
| `LIT_CD8_EFFECTOR_T_CELL` | PMID:17950003 | `GSE9650_NAIVE_VS_EFF_CD8_TCELL_DN` |
| `LIT_CD8_EXHAUSTED_T_CELL` | PMID:17950003 | `GSE9650_EFFECTOR_VS_EXHAUSTED_CD8_TCELL_DN`, `GSE9650_NAIVE_VS_EXHAUSTED_CD8_TCELL_DN` |
| `LIT_DISEASE_ASSOCIATED_MICROGLIA` | PMID:28602351 |  |
| `LIT_EPITHELIAL_STATE` | PMID:20713713, PMID:23251436 |  |
| `LIT_HOMEOSTATIC_MICROGLIA` | PMID:24316888 |  |
| `LIT_HYPOXIA_METAGENE_BUFFA` | PMID:20087356 | `BUFFA_HYPOXIA_METAGENE` |
| `LIT_INFLAMMATORY_CAF` | PMID:28232471 |  |
| `LIT_ISCHEMIC_REACTIVE_ASTROCYTES_A2` | PMID:22553043, PMID:28099414 |  |
| `LIT_M1_MACROPHAGE_CLASSICAL` | PMID:17082649 | `GSE5099_MONOCYTE_VS_CLASSICAL_M1_MACROPHAGE_DN`, `GSE5099_CLASSICAL_M1_VS_ALTERNATIVE_M2_MACROPHAGE_UP` |
| `LIT_M2_MACROPHAGE_ALTERNATIVE` | PMID:17082649 | `GSE5099_MONOCYTE_VS_ALTERNATIVE_M2_MACROPHAGE_DN`, `GSE5099_CLASSICAL_M1_VS_ALTERNATIVE_M2_MACROPHAGE_DN` |
| `LIT_MESENCHYMAL_STATE` | PMID:20713713, PMID:23251436 |  |
| `LIT_MYOFIBROBLASTIC_CAF` | PMID:28232471 |  |
| `LIT_NAIVE_PLURIPOTENCY` | PMID:25090446, PMID:25215486 |  |
| `LIT_NEUROTOXIC_REACTIVE_ASTROCYTES_A1` | PMID:28099414 |  |
| `LIT_PARTIAL_EMT` | PMID:29198524 |  |
| `LIT_PLURIPOTENCY_CORE` | PMID:16153702 |  |
| `LIT_PRIMED_PLURIPOTENCY` | PMID:25090446, PMID:25215486 |  |
| `LIT_PROLIFERATION_METAGENE` | PMID:12058064 | `WHITFIELD_CELL_CYCLE_G1_S`, `WHITFIELD_CELL_CYCLE_G2_M` |
| `LIT_QUIESCENT_HEPATIC_STELLATE_CELL` | PMID:17484886, PMID:18195085 |  |
| `LIT_REGULATORY_T_CELL` | PMID:12522256, PMID:12612578 |  |
| `LIT_TGF_BETA_RESPONSE` | PMID:11279127, PMID:18394990 | `VERRECCHIA_EARLY_RESPONSE_TO_TGFB1` (curated), `TGFB_UP.V1_UP` (curated) |
| `LIT_TH17_CELL` | PMID:16200070, PMID:16990136 |  |
| `LIT_TH1_CELL` | PMID:2419430, PMID:10761931 |  |
| `LIT_TH2_CELL` | PMID:9160750 |  |
| `LIT_TYPE_I_INTERFERON_SIGNATURE` | PMID:12604793 |  |
| `LIT_WHITE_ADIPOCYTE` | PMID:22796012 |  |
