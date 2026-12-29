---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8604/E-MTAB-8604.idf.txt
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8604/E-MTAB-8604.idf.txt"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8604/E-MTAB-8604.idf.txt

## Content

MAGE-TAB Version	1.1
Investigation Title	Endothelial cell heterogeneity in pathological angiogenesis characterized by metabolic transcriptome diversity

Experimental Design	genetic modification design
Experimental Design Term Source REF	EFO
Experimental Design Term Accession Number	EFO:0001758

Experimental Factor Name	RNA interference
Experimental Factor Type	RNA interference
Experimental Factor Term Source REF
Experimental Factor Term Accession Number

Person Last Name	Rohlenova
Person First Name	Katerina
Person Mid Initials
Person Email	transbioinfo@kuleuven.vib.be
Person Phone	32465733610
Person Fax
Person Affiliation	Laboratory of Angiogenesis and Vascular Metabolism VIB-KU Leuven Center for Cancer Biology (CCB)
Person Address	Laboratory of Angiogenesis and Vascular Metabolism, Leuven, Belgium
Person Roles	data analyst;submitter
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

Date of Experiment	2019-10-19
Public Release Date	2020-03-31

PubMed ID
Publication DOI
Publication Author List
Publication Title
Publication Status
Publication Status Term Source REF
Publication Status Term Accession Number

Experiment Description	Endothelial cell (EC) metabolism is an emerging target for anti-angiogenic therapy in tumor and choroidal neovascularization (CNV), but little is known about individual EC metabolic transcrip-tomes. Here, by scRNA-sequencing 28,337 murine choroidal ECs (CECs) and sprouting CNV-ECs, we constructed a taxonomy to characterize their heterogeneity. Comparison with murine lung tumor ECs (TECs) revealed congruent marker gene expression by distinct EC phenotypes across tissues and diseases, suggesting similar angiogenic mechanisms. Trajectory inference of CNV-ECs revealed that differentiation of venous to angiogenic ECs was accompanied by metabolic transcriptome plasticity. EC phenotypes displayed metabolic transcriptome heterogeneity. Hypothesizing that conserved genes are more important, we used an integrated analysis, based on congruent transcriptome analysis, CEC-tailored genome scale metabolic modeling, and gene expression me-ta-analysis in multiple cross-species datasets, followed by functional validation, to identify the top-ranking metabolic targets SQLE and ALDH18A1, involved in EC proliferation and collagen production, respectively, as novel angiogenic targets.

Protocol Name	P-MTAB-92028	P-MTAB-92029	P-MTAB-92026	P-MTAB-92027
Protocol Type	nucleic acid library construction protocol	nucleic acid sequencing protocol	sample collection protocol	nucleic acid extraction protocol
Protocol Term Source REF	EFO	EFO	EFO	EFO
Protocol Term Accession Number	EFO_0004184	EFO_0004170	EFO_0005518	EFO_0002944
Protocol Description	RNA libraries were created using the KAPA mRNA stranded library prep kit according to the manufacturer’s instructions.	The first 100 bases of the libraries were sequenced on an MGI2000RS sequencer using pair-end strategy, and mapped to the human genome (build GRCh38). The raw sequenced reads were mapped to the human reference transcriptome and genome (build GRCh38) using the Bowtie TopHat pipeline. Mapped reads were assigned to ensemble gene IDs by HTSeq.	Human umbilical vein endothelial cells (HUVECs) were freshly isolated from umbilical cords obtained from multiple donors (with approval from the Medical Ethical Committee KU Leuven / UZ Leuven and informed consent obtained from all subjects) as previously described (Schoors et al., 2015), and were regularly tested for mycoplasma. The ECs were maintained on 0.1% gelatin-coated dishes in M199 medium (1 mg/ml D-glucose) (Thermo Fisher Scientific) supplemented with 20% fetal bovine serum (FBS) (Merck-Biochrom), 2 mM L-glutamine (Thermo Fisher Scientific), Endothelial Cell Growth Supplement (ECGS)/ Heparin (PromoCell), 100 IU/ml penicillin and 100 µg/ml streptomycin (Thermo Fisher Scientific) or in endothelial cell basal medium (EGM2) (PromoCell) supplemented with endothelial cell growth medium supplement pack (PromoCell). In all experiments, HUVECs were always used as single-donor cultures and were used between passage (p) 1 and 4. To silence the expression of ALDH18A1 or SQLE, gene-specific oligonucleotides were cloned into the pLKO-shRNA2 vector (Clontech). All constructs were sequence verified. Lentiviral particles were produced in 293T cells and a MOI of 20-25 was used for lentiviral transduction. Transductions were performed on day 0 in the evening, cells were refed with fresh medium on day 1 in the morning and cells were harvested from day 3 or 4 onwards. Knockdown efficiency was monitored for each experiment either at the mRNA (qRT-PCR) or protein level or both and compared to expression in cells transduced with a negative control shRNA. Control (pLKO-transduced), ALDH18A1 and SQLE silenced cells were collected to perform RNA-seq.	RNA was extracted and purified with the PureLink RNA Mini Kit (Thermo Fisher Scientific).
Protocol Parameters
Protocol Hardware		BGISEQ-500
Protocol Software
Protocol Contact

Term Source Name	EFO	ArrayExpress
Term Source File	http://www.ebi.ac.uk/efo/	http://www.ebi.ac.uk/arrayexpress/
Term Source Version	2.38

SDRF File	E-MTAB-8604.sdrf.txt
Comment [TemplateType]	Cell line - High-throughput sequencing
Comment [Submitted Name]	Endothelial cell heterogeneity in pathological angiogenesis characterized by metabolic transcriptome diversity
Comment [SecondaryAccession]	ERP118995
Comment [SequenceDataURI]	http://www.ebi.ac.uk/ena/data/view/ERR3770454-ERR3770468
Comment [AEExperimentType]	RNA-seq of coding RNA
Comment[ArrayExpressAccession]	E-MTAB-8604
Comment [RelatedExperiment]	E-MTAB-8119