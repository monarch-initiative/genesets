# Curate the HL60 500 nM pictilisib (GDC-0941) at 1 h phosphoproteome

31 December 2026. Curated with OpenAI Codex, model `gpt-6.2-astra`, reasoning effort `xhigh`.

HL60, 500 nM pictilisib (GDC-0941) for 1 h versus DMSO. The published supplement gives “HL60 PI3Ki_vs_HL60 Control.fold” in Log2FoldChange. Dataset 1 reports three biological replicates with two technical runs per condition. Join matched rows from ids, pvalues and Log2FoldChange. Require a reported P < 0.05, absolute log2 change > 1, and explicit serine, threonine or tyrosine site assignments throughout the site label. Require the listed UniProt accessions to resolve to one approved HGNC gene. Drop genes with qualifying sites in opposite directions. The workbook labels the statistic pvalue and does not document an adjusted value for this column. Site intensity can reflect protein abundance as well as phosphorylation. 1417 source rows met the table and measurement criteria. 62 rows lacked an unambiguous gene assignment. 67 distinct genes had qualifying rows in both directions.

The verified extract contains 262 UP and 485 DN genes. Download SHA-256 `f16ec3fd01f9221344bb4ac9405df25b53594c4998101434926c45ddd2fea07e`. [Paper](https://pubmed.ncbi.nlm.nih.gov/35513296/) · [Supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC9184568.1/mmc2.zip)
