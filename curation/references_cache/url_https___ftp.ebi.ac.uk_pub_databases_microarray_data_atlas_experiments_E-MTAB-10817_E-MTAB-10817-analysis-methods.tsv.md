---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-10817/E-MTAB-10817-analysis-methods.tsv
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-10817/E-MTAB-10817-analysis-methods.tsv"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-10817/E-MTAB-10817-analysis-methods.tsv

## Content

Pipeline version	<a href="http://nunofonseca.github.io/irap/">iRAP</a> 1.0.3 
Analyzed Libraries	See <a href="Experiment Design">experiment design</a>
Filtering Step 1	Discard reads below minimum quality threshold
Filtering Step 2	Check of bacterial contamination; discard offending reads
Filtering Step 3	Discard reads with common uncalled characters (e.g. N)
Filtering Step 4	Remove reads from pair-end libraries that were orphaned by filtering steps 1-3
Read Mapping	Against genome reference (Ensembl release: 107) tophat2 version: 2.1.1
Quantification	htseq version: 0.11.0
Differential Expression	DESeq2 version: 1.22.1
Gene Set Overlap	Fisher (non-directional), FDR &lt; 0.1 using <a href="http://www.bioconductor.org/packages/release/bioc/html/piano.html">piano</a> version 1.20.1

