---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-11476/E-MTAB-11476.idf.txt
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-11476/E-MTAB-11476.idf.txt"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-11476/E-MTAB-11476.idf.txt

## Content

MAGE-TAB Version	1.1
Investigation Title	Axon Guidance Receptor ROBO3 Modulates Subtype Identity and Prognosis via AXL-associated Inflammatory Network in Pancreatic Cancer

Experimental Design	compound treatment design
Experimental Design Term Source REF	EFO
Experimental Design Term Accession Number	EFO:0001755

Experimental Factor Name	RNA interference
Experimental Factor Type	RNA interference
Experimental Factor Term Source REF	EFO
Experimental Factor Term Accession Number	GO_0016246

Person Last Name	Wegwitz
Person First Name	Florian
Person Mid Initials
Person Email	fwegwit@gwdg.de
Person Phone	+49 551 39 69811
Person Fax
Person Affiliation	University medical center Göttingen Department of Gynecology and Obstetrics
Person Address	Robert-Koch-Straße 40  37085 Göttingen Germany
Person Roles	submitter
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

Date of Experiment	2019-03-08
Public Release Date	2022-07-31

PubMed ID
Publication DOI
Publication Author List
Publication Title
Publication Status
Publication Status Term Source REF
Publication Status Term Accession Number

Experiment Description	Recently, genome-wide molecular analyses have identified an altered axon guidance SLIT-ROBO signaling pathway in Pancreatic ductal adenocarcinoma (PDAC). To examine whether ROBO3 signaling is involved in the transcriptional determination of basal-like PDAC-subtype specification and functions, we performed RNA-seq analysis following ROBO3 silencing in the basal-like cell line PANC1.

Protocol Name	P-MTAB-119099	P-MTAB-119096	P-MTAB-119101	P-MTAB-119098	P-MTAB-119097	P-MTAB-119100
Protocol Type	nucleic acid sequencing protocol	sample collection protocol	high throughput sequence alignment protocol	nucleic acid library construction protocol	nucleic acid extraction protocol	normalization data transformation protocol
Protocol Term Source REF	EFO	EFO	EFO	EFO	EFO	EFO
Protocol Term Accession Number	EFO_0004170	EFO_0005518	EFO_0004917	EFO_0004184	EFO_0002944	EFO_0003816
Protocol Description	Multiplexed libraries were adjusted to a concentration of 2 nM and sequenced on a HiSeq 4000 Illumina-Sequencer at the NGS-Integrative Genomics (NIG) at the University Medical Center Göttingen (UMG).	PANC1 cells were seeded in 6-well plates and transfected with 20 nM siRNA (siControl or siROBO3) using Lipofectamine 2000. RNA was extracted 72 hours after transfdection.	Fastq files were processed in the Galaxy environment (https://galaxy.gwdg.de) provided by the “Gesellschaft für wissenschaftliche Datenverarbeitung mbH Göttingen” (GWDG). Sequencing data were trimmed (FASTQ Trimmer tool), aligned to the human reference genome (HG38) with the RNASTAR tool and assigned to their respective genomic features using featurecounts.	mRNA sequencing libraries were generated with the TruSeq RNA Library Prep kits (Illumina) according to the manufacturer’s instructions. The size of the generated libraries was estimated on High Sensitivity DNA chip (Agilent) using a Bioanalyser 2100 (Agilent).	Total RNA was extracted from PANC1 cells with TRIzol (Invitrogen) following the manufacturer's recommendations.	Normalization and differential gene expression was performed with DeSeq2.
Protocol Parameters
Protocol Hardware	Illumina HiSeq 4000
Protocol Software
Protocol Contact

Term Source Name	EFO	ArrayExpress
Term Source File	http://www.ebi.ac.uk/efo/	http://www.ebi.ac.uk/arrayexpress/
Term Source Version	2.38

SDRF File	E-MTAB-11476.sdrf.txt
Comment [TemplateType]	Cell line - High-throughput sequencing
Comment [Submitted Name]	Axon Guidance Receptor ROBO3 Modulates Subtype Identity and Prognosis via AXL-associated Inflammatory Network in Pancreatic Cancer
Comment [SecondaryAccession]	ERP135745
Comment [SequenceDataURI]	http://www.ebi.ac.uk/ena/data/view/ERR8777478-ERR8777483
Comment [AEExperimentType]	RNA-seq of coding RNA
Comment[ArrayExpressAccession]	E-MTAB-11476