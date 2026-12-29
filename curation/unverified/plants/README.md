# Unverified plant gene sets

30 plant sets moved out of `curation/plants/` in December 2026. See [`../README.md`](../README.md) for what that
means and how to bring one back.

## What was wrong

- No description says which table, supplement or dataset the genes came from.
- 17 of the lists named a PMID as their source. All 17 belonged to other papers, one of them a study of infant formula.
- 130 notes give a number of carrier genes that disagrees with the enrichment statistics beside them.
- 45 of the PMIDs cited as evidence belonged to unrelated papers.

The citations have been corrected as far as they could be. [`citation_corrections.tsv`](citation_corrections.tsv)
lists every change with its reason. The check was that each citation is the paper it names, on the right
subject. Whether each paper supports each claim it is attached to has not been checked.

As a group these sets scored 0.87 mean core recall. The five potato sets left in `curation/plants/`, whose genes
match the paper's supplement exactly, score 0.33. Don't use the results of a benchmark that included the 30.

## The sets

- ***Arabidopsis thaliana*** (`NCBITaxon:3702`, `ARATH_*`, 14 sets) — primary plant genetic model (single-cell root and leaf atlases, secondary cell wall vs phloem vascular differentiation, abiotic stress regulons, cell-surface/SA/JA immune triad, and Strategy I iron vs PHR1 phosphate root nutrient foraging).
- ***Populus trichocarpa*** (`NCBITaxon:3694`, `POPTR_*`, 4 sets) — black cottonwood, the premier woody perennial bioenergy tree (normal secondary xylem monolignol/laccase lignification vs tension wood gelatinous-layer crystalline cellulose; autumn photoperiodic bud endodormancy & plasmodesmatal callose sphincters vs winter chilling-induced spring bud flush).
- ***Panicum virgatum*** (`NCBITaxon:38727`, `PAVIR_*`, 4 sets) — switchgrass, a flagship perennial C4 bioenergy grass (NAD-malic enzyme C4 Kranz anatomy: mesophyll initial $\text{HCO}_3^-$ fixation vs bundle sheath decarboxylation and Calvin-Benson-Bassham refixation; spring crown/axillary tiller bud outgrowth vs autumn shoot senescence and rhizome nitrogen remobilization).
- ***Sorghum bicolor*** (`NCBITaxon:4558`, `SORBI_*`, 3 sets) — bioenergy and drought-resilient C4 grass (*brown midrib* `bmr2`/`bmr6`/`bmr12` monolignol/secondary cell wall sink vs sweet sorghum soluble stem sucrose accumulation; post-flowering `Stg1`–`Stg4` stay-green drought tolerance).
- ***Thlaspi arvense*** (`NCBITaxon:13288`, `THLAR_*`, 3 sets) — field pennycress, a winter annual Brassicaceae oilseed cover crop engineered for sustainable aviation fuel and edible meal (seed very-long-chain erucic acid/TAG oil storage vs sinigrin glucosinolate defense; winter `FLC`/`VIN3`/`VRN` vernalization and floral transition).
- ***Brachypodium distachyon*** (`NCBITaxon:15368`, `BRADI_*`, 2 sets) — DOE grass and rhizosphere model (commelinid Type II cell wall feruloylated glucuronoarabinoxylan & mixed-linkage glucan biosynthesis; arbuscular mycorrhizal endosymbiosis & periarbuscular membrane phosphate/lipid exchange).

| Gene Set | Taxon | Collection | Series (`series_role`) | $N_{\text{genes}}$ |
|---|---|---|---|---:|
| `ARATH_ABA_DROUGHT_RESPONSE` | *A. thaliana* (`3702`) | `LIT:PLANT_STRESS_RESPONSE` | `SERIES:ARATH_ABIOTIC_STRESS` (`drought_aba`) | 34 |
| `ARATH_CBF_COLD_ACCLIMATION` | *A. thaliana* (`3702`) | `LIT:PLANT_STRESS_RESPONSE` | `SERIES:ARATH_ABIOTIC_STRESS` (`cold_cbf`) | 23 |
| `ARATH_IRON_DEFICIENCY_FIT_COUMARIN` | *A. thaliana* (`3702`) | `LIT:PLANT_STRESS_RESPONSE` | `SERIES:ARATH_ROOT_NUTRIENT_FORAGING` (`iron_strategy_i_coumarin`) | 39 |
| `ARATH_JA_WOUND_NECROTROPH_DEFENSE` | *A. thaliana* (`3702`) | `LIT:PLANT_IMMUNITY` | `SERIES:ARATH_IMMUNE_SIGNALING` (`ja_wound_necrotroph`) | 34 |
| `ARATH_LEAF_GUARD_CELL` | *A. thaliana* (`3702`) | `LIT:PLANT_CELL_TYPE` | `SERIES:ARATH_LEAF_CELL_TYPES` (`guard_cell`) | 29 |
| `ARATH_LEAF_MESOPHYLL` | *A. thaliana* (`3702`) | `LIT:PLANT_CELL_TYPE` | `SERIES:ARATH_LEAF_CELL_TYPES` (`mesophyll`) | 32 |
| `ARATH_PHLOEM_SIEVE_ELEMENT_COMPANION` | *A. thaliana* (`3702`) | `LIT:PLANT_CELL_TYPE` | `SERIES:ARATH_VASCULAR_TISSUES` (`phloem_sieve_companion`) | 34 |
| `ARATH_PHOSPHATE_STARVATION_PHR1` | *A. thaliana* (`3702`) | `LIT:PLANT_STRESS_RESPONSE` | `SERIES:ARATH_ROOT_NUTRIENT_FORAGING` (`phosphate_phr1_lipid_remodeling`) | 37 |
| `ARATH_PTI_FLG22_IMMUNITY` | *A. thaliana* (`3702`) | `LIT:PLANT_IMMUNITY` | `SERIES:ARATH_IMMUNE_SIGNALING` (`pti_early`) | 35 |
| `ARATH_ROOT_ATRICHOBLAST` | *A. thaliana* (`3702`) | `LIT:PLANT_CELL_TYPE` | `SERIES:ARATH_ROOT_EPIDERMIS` (`atrichoblast`) | 26 |
| `ARATH_ROOT_ENDODERMIS_CASPARIAN` | *A. thaliana* (`3702`) | `LIT:PLANT_CELL_TYPE` | — | 30 |
| `ARATH_ROOT_HAIR_TRICHOBLAST` | *A. thaliana* (`3702`) | `LIT:PLANT_CELL_TYPE` | `SERIES:ARATH_ROOT_EPIDERMIS` (`trichoblast`) | 25 |
| `ARATH_SAR_SALICYLIC_ACID_IMMUNITY` | *A. thaliana* (`3702`) | `LIT:PLANT_IMMUNITY` | `SERIES:ARATH_IMMUNE_SIGNALING` (`sar_salicylic_acid`) | 29 |
| `ARATH_SECONDARY_CELL_WALL_REGULON` | *A. thaliana* (`3702`) | `LIT:PLANT_PATHWAY_REGULON` | `SERIES:ARATH_VASCULAR_TISSUES` (`xylem_secondary_wall`) | 38 |
| `BRADI_ARBUSCULAR_MYCORRHIZAL_SYMBIOSIS` | *B. distachyon* (`15368`) | `LIT:DOE_BER_BIOENERGY` | — | 34 |
| `BRADI_GRASS_TYPE_II_CELL_WALL_FERULATE` | *B. distachyon* (`15368`) | `LIT:DOE_BER_BIOENERGY` | — | 36 |
| `PAVIR_C4_BUNDLE_SHEATH` | *P. virgatum* (`38727`) | `LIT:DOE_BER_BIOENERGY` | `SERIES:PAVIR_C4_KRANZ` (`bundle_sheath_decarboxylation`) | 34 |
| `PAVIR_C4_MESOPHYLL` | *P. virgatum* (`38727`) | `LIT:DOE_BER_BIOENERGY` | `SERIES:PAVIR_C4_KRANZ` (`mesophyll_c4_fixation`) | 33 |
| `PAVIR_RHIZOME_OVERWINTERING_SENESCENCE` | *P. virgatum* (`38727`) | `LIT:DOE_BER_BIOENERGY` | `SERIES:PAVIR_PERENNIAL_BIOMASS_ARCHITECTURE` (`autumn_senescence_rhizome_remobilization`) | 35 |
| `PAVIR_TILLER_AXILLARY_BUD_OUTGROWTH` | *P. virgatum* (`38727`) | `LIT:DOE_BER_BIOENERGY` | `SERIES:PAVIR_PERENNIAL_BIOMASS_ARCHITECTURE` (`spring_tiller_bud_outgrowth`) | 34 |
| `POPTR_AUTUMN_BUD_DORMANCY_ABA` | *P. trichocarpa* (`3694`) | `LIT:DOE_BER_BIOENERGY` | `SERIES:POPTR_SEASONAL_BUD_DORMANCY` (`autumn_endodormancy_aba_callose`) | 34 |
| `POPTR_SECONDARY_XYLEM_LIGNIN` | *P. trichocarpa* (`3694`) | `LIT:DOE_BER_BIOENERGY` | `SERIES:POPTR_WOOD_FORMATION` (`normal_xylem_lignin`) | 35 |
| `POPTR_SPRING_BUD_FLUSH_CHILLING` | *P. trichocarpa* (`3694`) | `LIT:DOE_BER_BIOENERGY` | `SERIES:POPTR_SEASONAL_BUD_DORMANCY` (`spring_bud_flush_ga_glucanase`) | 34 |
| `POPTR_TENSION_WOOD_G_LAYER` | *P. trichocarpa* (`3694`) | `LIT:DOE_BER_BIOENERGY` | `SERIES:POPTR_WOOD_FORMATION` (`tension_wood_g_layer`) | 32 |
| `SORBI_BM_MONOLIGNOL_CELL_WALL` | *S. bicolor* (`4558`) | `LIT:DOE_BER_BIOENERGY` | `SERIES:SORBI_STEM_CARBON_PARTITIONING` (`stem_lignin_cell_wall`) | 40 |
| `SORBI_STAY_GREEN_DROUGHT_TOLERANCE` | *S. bicolor* (`4558`) | `LIT:DOE_BER_BIOENERGY` | — | 33 |
| `SORBI_SWEET_STEM_SUCROSE_ACCUMULATION` | *S. bicolor* (`4558`) | `LIT:DOE_BER_BIOENERGY` | `SERIES:SORBI_STEM_CARBON_PARTITIONING` (`stem_soluble_sucrose`) | 31 |
| `THLAR_GLUCOSINOLATE_BIOSYNTHESIS` | *T. arvense* (`13288`) | `LIT:DOE_BER_BIOENERGY` | `SERIES:THLAR_SEED_DOMESTICATION` (`glucosinolate_defense`) | 30 |
| `THLAR_SEED_ERUCIC_ACID_OIL` | *T. arvense* (`13288`) | `LIT:DOE_BER_BIOENERGY` | `SERIES:THLAR_SEED_DOMESTICATION` (`seed_vlcfa_oil`) | 34 |
| `THLAR_WINTER_VERNALIZATION_FLOWERING` | *T. arvense* (`13288`) | `LIT:DOE_BER_BIOENERGY` | — | 33 |

## Identifiers and contexts

### Native GAF `db_object_symbol` Gene Identifiers
Each gene set in [`lit_members.gmt`](lit_members.gmt) uses the native gene symbols from that species' official Gene Ontology Annotation (GAF) release so `genesets-rs` can run enrichment directly against each species' GAF without lossy cross-species orthology mapping:
- ***Arabidopsis thaliana*** (`tair.gaf.gz`): TAIR official gene symbols (`RHD6`, `GL2`, `CASP1`, `SLAC1`, `RBCS1A`, `SND1`, `SUC2`, `SEOR1`, `CBF3`, `PYR1`, `FLS2`, `ICS1`, `MYC2`, `FIT`, `F6'H1`, `PHR1`, `IPS1`, etc.).
- ***Populus trichocarpa*** (`goa_populus_trichocarpa.gaf.gz`): JGI/Phytozome locus symbols (`POPTR_0001s075400`, `POPTR_0006s126800`, etc.).
- ***Panicum virgatum*** (`goa_panicum_virgatum.gaf.gz`): Switchgrass v5/AP13 proteome symbols (`PVAP13_Pavir.9KG545200`, `PVAP13_Pavir.2NG449500`, etc.).
- ***Sorghum bicolor*** (`goa_sorghum_bicolor.gaf.gz`): Phytozome v3 locus symbols (`SORBI_3004G062500` [`Bmr2`], `SORBI_3004G071000` [`Bmr6`], `SORBI_3007G047300` [`Bmr12`], `SORBI_3001G469600` [`SbSUT1`], `SORBI_3004G074000` [`SbSWEET13A`], etc.).
- ***Thlaspi arvense*** (`goa_thlaspi_arvense.gaf.gz`): TaV2 genome locus symbols (`TAV2_LOCUS4912` [`FAE1`], `TAV2_LOCUS15555` [`CYP79B2`], `TAV2_LOCUS4073` [`FLC`], `TAV2_LOCUS11997` [`VIN3`], etc.).
- ***Brachypodium distachyon*** (`goa_brachypodium_distachyon.gaf.gz`): Bd21 reference locus symbols (`BRADI_2g36910v3` [`BdPMT1`], `BRADI_1g69327v3` [`BdPT4`], `BRADI_4g33550v3` [`BdSTR1`], etc.).

### Plant context Ontologies (`PO`, `TO`, `PECO`, `CHEBI`)
Plant anatomical structures, cell types, and agronomic traits are represented in `contexts` using OLS/OAK-validated terms from:
- **Plant Ontology (`PO`)**: e.g., `PO:0000262` (`trichoblast`), `PO:0000256` (`root hair cell`), `PO:0000263` (`non-hair root epidermal cell`), `PO:0000252` (`endodermis`), `PO:0000293` (`guard cell`), `PO:0004006` (`mesophyll cell`), `PO:0006023` (`bundle sheath`), `PO:0005848` (`secondary xylem`), `PO:0005417` (`phloem`), `PO:0000289` (`sieve element`), `PO:0000071` (`companion cell`), `PO:0000055` (`shoot system bud`), `PO:0004542` (`rhizome`), `PO:0009010` (`seed`).
- **Plant Trait Ontology (`TO`)**: e.g., `TO:0000303` (`low temperature stress response`), `TO:0000276` (`drought tolerance`), `TO:0000731` (`lignin content`), `TO:0000328` (`sucrose content`).
- **Plant Experimental Conditions Ontology (`PECO`)**: e.g., `PECO:0007163` (`cold temperature exposure`), `PECO:0007174` (`iron deficiency exposure`), `PECO:0007105` (`phosphate deficiency exposure`).
- **ChEBI (`CHEBI`)**: e.g., `CHEBI:6457` (`lignin`), `CHEBI:2365` (`(+)-abscisic acid`), `CHEBI:16914` (`salicylic acid`), `CHEBI:18292` (`jasmonic acid`), `CHEBI:24279` (`glucosinolate`), `CHEBI:27623` (`ferulic acid`), `CHEBI:17709` (`scopoletin`), `CHEBI:25520` (`nicotianamine`).
