# Marcon et al. (2019), adipogenic induction in human adipose stromal cells

These are the authors’ original enrichment workbooks for the 24-hour adipogenic induction experiment in E-MTAB-6298. The two worksheets used for this pair are `Upregulated Total` and `Downregulated Total` in each workbook. The data descriptor identifies the three donors and their total-RNA samples in Table 4. [Original study](https://doi.org/10.1038/s41598-019-42005-3) · [Data descriptor](https://pubmed.ncbi.nlm.nih.gov/31989002/)

[Table S4](TableS4.xlsx) reports g:Profiler results. Row 3 contains the column headings. Columns A, C, D, G and J give the reported p-value, query size, overlap count, term ID and term name. The table does not identify a term-level correction method. [Original workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC6449374.1/41598_2019_42005_MOESM5_ESM.xlsx)

| Table S4 worksheet | Row | GO term | Query size | Overlap |
|---|---:|---|---:|---:|
| Upregulated Total | 113 | fat cell differentiation | 546 | 21 |
| Upregulated Total | 204 | fatty acid biosynthetic process | 546 | 18 |
| Downregulated Total | 153 | chromosome segregation | 925 | 98 |
| Downregulated Total | 231 | DNA replication | 925 | 60 |

[Table S5](TableS5.xlsx) reports DAVID KEGG results. The `Term`, `PValue`, `List Total`, `Pop Total` and `Benjamini` columns are B, E, G, I and L. Rows 7 and 11 of `Upregulated Total` give fatty acid metabolism and biosynthesis of unsaturated fatty acids. Rows 4 and 8 of `Downregulated Total` give cell cycle and DNA replication. [Original workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC6449374.1/41598_2019_42005_MOESM6_ESM.xlsx)

The original edgeR analysis selected 551 higher- and 942 lower-expression genes. The curated pair uses the released Atlas DESeq2 estimates and its specified effect-size, adjusted P and HGNC mapping criteria. [Atlas signed results](https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6298/E-MTAB-6298-analytics.tsv#g12_g10)

Marcon et al. published this material under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Both workbook files are reproduced unchanged.
