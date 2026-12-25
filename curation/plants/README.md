# Plant Gene Set GO-Interpretation Gold Standard (`curation/plants/`)

Curated GO interpretations of plant gene sets, using the same schema
([`curation/schema/genesets_interpretation.yaml`](../schema/genesets_interpretation.yaml)) and 5-gate validator as the
human gold standard. They live in their own directory so that human benchmark numbers are unaffected.

There are five sets, all from potato. Their membership was compared with the paper's Data S5 in December 2026 and
matches it gene for gene.

Another 30 sets, from *Arabidopsis* and five bioenergy and oilseed species, were moved to
[`curation/unverified/plants/`](../unverified/plants/README.md) because their gene lists can't be traced to a source.
Plant benchmark results from before that move rest almost entirely on them.

## Gene identifiers

- ***Solanum tuberosum*** (SpudDB DM v6.1 GO, built by [`scripts/build_spuddb_potato_gaf.py`](../../scripts/build_spuddb_potato_gaf.py)): DM v6.1 gene ids (`Soltu.DM.06G012170` [`FSD1`], `Soltu.DM.12G008980` [`JAZ1`], etc.). The next section says why this is not a UniProt GOA GAF.

---

## Potato on lunar regolith simulants (`SOLTU_*`, 5 sets)

Five leaf DEG sets from Handy et al. 2026, *Growth and molecular responses of potato to lunar regolith
simulants* (npj Microgravity, PMID:43058136). Potato cv. Modoc was grown in lunar regolith simulants
amended with 5% v/v vermicompost, or in a terrestrial sandy soil (Adkins series) as the control, and
upper-canopy leaves were profiled by RNA-seq at 39 days after planting. Membership is the paper's Data S5
(DESeq2 padj < 0.05), split by direction and captured in `lit_members.gmt`. They form one series,
`SERIES:SOLTU_LUNAR_REGOLITH_LEAF`, with the unchanged soil plants as the shared reference.

| Gene set | Simulant | Dir | n | What the curation records |
|---|---|---|---:|---|
| `SOLTU_LEAF_LMS1E_LUNAR_MARE_REGOLITH_UP` | LMS-1E (mare) | UP | 566 | Receptor-kinase signalling (protein phosphorylation) and the Ca2+- and ethylene-signalling arms of the general stress regulon (CML37/38, WRKY33/40, ZAT10, ERF). "Response to chitin" and "hypoxia" are kept only as labelled stimulus hits |
| `SOLTU_LEAF_LMS1E_LUNAR_MARE_REGOLITH_DN` | LMS-1E (mare) | DN | 831 | Cell-wall and cellulose synthesis (CESA, CSLG, COBRA-like, expansins); JA biosynthesis (AOS, AOC, LOX) and peptidase inhibition (Kunitz, potato inhibitor I/II, cystatins) |
| `SOLTU_LEAF_JSC1A_LUNAR_MARE_REGOLITH_UP` | JSC-1A (mare) | UP | 431 | Intracellular copper ion homeostasis (CSD1/CSD2 up, the copper-replete half of the SPL7 switch; a GO gap on this pole) and the Fe-to-Cu/Zn SOD swap |
| `SOLTU_LEAF_JSC1A_LUNAR_MARE_REGOLITH_DN` | JSC-1A (mare) | DN | 527 | Light-harvesting antenna; FSD1, COPT1/5 and CCH down (SPL7 copper-deficiency regulon off); PAL cluster |
| `SOLTU_LEAF_OPRH4W30_LUNAR_HIGHLAND_REGOLITH_DN` | OPRH4W30 (highland) | DN | 79 | Cinnamic acid biosynthesis (nine PALs) and peptidase inhibition with threonine deaminase and LAP, the Solanaceae JA anti-nutritive defence (mostly a GO gap) |

**Direction.** Data S5 does not say which way its log2FoldChange runs. It is read here as regolith
relative to soil, which is DESeq2's default because `ADK` is the alphabetically first level. The copper
switch confirms this: FSD1 falls and CSD1/CSD2 rise most in JSC-1A, the only simulant with significantly
higher tuber Cu (Table 1 of the paper), and not at all in LHS-1E, whose tuber Cu was unchanged. Read this
way, the jasmonate wound-defence module is *lower* in regolith than in soil in three of the four simulants
(JAZ1 down 5.5-8.6 log2). Leaves therefore show no sign of the abrasion-driven wounding the authors propose.

**Annotation.** UniProt's potato proteomes are built on older assemblies, and an exact or near-exact sequence
match covers only ~16,100 of 32,917 DM v6.1 genes. Enrichment therefore uses SpudDB's own DM v6.1 GO
file, the annotation the authors used: Arabidopsis best-hit projection, all IEA, 31,069 genes. Only the
`all` variant is meaningful. Because only DEGs were released, the background is the annotated genome,
not the expressed genes. Statistics are `genesets-rs` Fisher with Bonferroni, `min_overlap 2`.

**What makes these sets useful for the benchmark.** Best-hit projection of Arabidopsis PAL annotations
fires `lignin catabolic process`, `drought recovery`, `salicylic acid catabolic process` and `response to
UV-B` on any potato PAL cluster. In OPRH4W30 they are the top-ranked hits (p_adj ~ 1e-15), so they are
recorded as `false_association` traps. The copper mechanism carries only 2-3 genes per set, so it is a
curator-added core term that whole-term enrichment misses.

**Mechanism terms, not stimulus terms.** Following the house rule ("Name the mechanism, not the stimulus" in
[`curation/README.md`](../README.md)), no set uses a "response to X" term as its core biology. Response to
wounding, metal ion and chitin are kept only as labelled `marker_driven_plausible` hits. The mechanism terms
that replace them are harder to recover, largely because the carrier genes lack the annotation: potato type II
proteinase inhibitors have no GO annotation, and threonine deaminase and LAP lack their defence role. Core
recall is therefore 0.0 on LMS-1E UP and JSC-1A UP, 0.5 on JSC-1A DN and OPRH4W30 DN, and 0.67 on LMS-1E DN.

**Not curated.** The LHS-1E list (360 DEGs) largely repeats the LMS-1E down-regulated JA module and the
PAL cluster, so it adds no new pole. The authors' Data S6 GSEA table for OPRH4W30 is a near-verbatim copy of
the LHS-1E table (identical set sizes and enrichment scores), so it was not used as evidence.

---

## Validation and reporting

```bash
just curate-validate-plants
just curate-report-plants      # writes curation/plants/report.tsv
```
