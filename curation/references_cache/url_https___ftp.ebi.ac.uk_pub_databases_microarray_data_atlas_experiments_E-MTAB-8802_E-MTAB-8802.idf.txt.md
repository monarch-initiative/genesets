---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8802/E-MTAB-8802.idf.txt
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8802/E-MTAB-8802.idf.txt"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8802/E-MTAB-8802.idf.txt

## Content

MAGE-TAB Version	1.1
Investigation Title	RNA sequencing of human iPSC-derived brain microvascular endothelial cells.

Experimental Design	growth condition design
Experimental Design Term Source REF	EFO
Experimental Design Term Accession Number	EFO_0001759

Experimental Factor Name	growth condition
Experimental Factor Type	growth condition
Experimental Factor Term Source REF	EFO
Experimental Factor Term Accession Number	EFO_0000523

Person Last Name	Hsu	Neal	Cartailler	Lippmann
Person First Name	Lawrence	Emma	Jean-Philippe	Ethan
Person Mid Initials		H		S
Person Email	lawrence.hsu@vanderbilt.edu	emma.h.neal@vanderbilt.edu	jp.cartailler@vanderbilt.edu	ethan.s.lippmann@vanderbilt.edu
Person Phone			615-322-6987
Person Fax			615-343-6645
Person Affiliation	Vanderbilt University Creative Data Solutions	Vanderbilt University	Vanderbilt University Creative Data Solutions	Vanderbilt University
Person Address	9465 MRB-IV 2215 Garland Ave Nashville, TN 37232	303 Olin Hall Nashville, TN 37232	9465 MRB-IV 2215 Garland Ave Nashville, TN 37232	303 Olin Hall Nashville, TN 37232
Person Roles	data analyst	biomaterial provider;experiment performer	data analyst;data coder;submitter	investigator
Person Roles Term Source REF
Person Roles Term Accession Number

Quality Control Type
Quality Control Term Source REF
Quality Control Term Accession Number

Replicate Type
Replicate Term Source REF
Replicate Term Accession Number

Normalization Type
Normalization Term Source REF
Normalization Term Accession Number

Date of Experiment	2019-08-01
Public Release Date	2020-12-31

PubMed ID	31189096
Publication DOI		https://doi.org/10.1016/j.stemcr.2019.05.008
Publication Author List	Neal EH, Lippmann ES	Neal EH, Marinelli NA, Shi Y, McClatchey PM, Balotin KM, Gullett DR, Hagerla KA, Bowman AB, Ess KC, Wikswo JP, Lippmann ES
Publication Title	Manuscript in preparation	A Simplified, Fully Defined Differentiation Scheme for Producing Blood-Brain Barrier Endothelial Cells from Human iPSCs
Publication Status	in preparation	published
Publication Status Term Source REF
Publication Status Term Accession Number

Experiment Description	Induced pluripotent stem cells were differentiated to brain microvascular endothelial cells (BMECs) using previously published protocols with minor changes. RNA was collected from purified BMECs after barrier induction and submitted for sequencing.

Protocol Name	P-MTAB-93885	P-MTAB-93886	P-MTAB-93887	P-MTAB-93881	P-MTAB-93882	P-MTAB-93883	P-MTAB-93884
Protocol Type	nucleic acid sequencing protocol	high throughput sequence alignment protocol	normalization data transformation protocol	treatment protocol	sample collection protocol	nucleic acid extraction protocol	nucleic acid library construction protocol
Protocol Term Source REF	EFO	EFO	EFO	EFO	EFO	EFO	EFO
Protocol Term Accession Number	EFO_0004170	EFO_0004917	EFO_0003816	EFO_0003969	EFO_0005518	EFO_0002944	EFO_0004184
Protocol Description	Pooled libraries were subjected to 150 bp paired-end sequencing according to the manufacturer’s protocol (Illumina NovaSeq6000). Bcl2fastq2 Conversion Software (Illumina) was used to generate de-multiplexed Fastq files.	The Grc38 (mm10) mouse genome assembly was used to generate a genome index with the STAR v2.6.0c alignment software, with the inclusion of evidence-based GENCODE genome annotations (version 4). The paired-end reads were aligned as pairs using the two-pass mapping strategy provided by STAR.	The DESeq2 median of ratios method was used to normalize for sequencing depth and RNA composition. However, for DE experiments, the Generalized Linear Model (GLM) is used against raw counts.	All media conditions were supplemented with 10 micromolar all-trans retinoic acid (RA). DMEM samples were differentiated in DMEM/F12 with glutamax (Thermo Fisher Product #10565018) as the basal media, and NB samples were differentiated in neurobasal medium (Thermo Fisher Product #21103049) as the basal medium. RA for differentiation days 4-6, including 24 h after purification	Cells were harvested post-treatment.	Total RNA was extracted from harvested cells via Maxwell simplyRNA kit (Promega).	RNA was amplified using the SMART-Seq v4 Ultra Low Input RNA Kit (Takara), and cDNA libraries were constructed using the Low Input Library Prep Kit (Takara).
Protocol Parameters
Protocol Hardware	Illumina NovaSeq 6000
Protocol Software		STAR	DESeq2
Protocol Contact

Term Source Name	EFO	ArrayExpress
Term Source File	http://www.ebi.ac.uk/efo/	http://www.ebi.ac.uk/arrayexpress/
Term Source Version	2.38

SDRF File	E-MTAB-8802.sdrf.txt
Comment [TemplateType]	Cell line - High-throughput sequencing
Comment [Submitted Name]	RNA sequencing of human iPSC-derived brain microvascular endothelial cells.
Comment [SecondaryAccession]	ERP120076
Comment [SequenceDataURI]	http://www.ebi.ac.uk/ena/data/view/ERR3932726-ERR3932731
Comment [AEExperimentType]	RNA-seq of coding RNA
Comment[ArrayExpressAccession]	E-MTAB-8802