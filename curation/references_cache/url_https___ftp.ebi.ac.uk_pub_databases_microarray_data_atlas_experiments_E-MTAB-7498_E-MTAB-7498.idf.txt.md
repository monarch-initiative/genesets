---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7498/E-MTAB-7498.idf.txt
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7498/E-MTAB-7498.idf.txt"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7498/E-MTAB-7498.idf.txt

## Content

MAGE-TAB Version	1.1
Investigation Title	PHF3 binds RNA polymerase II via the SPOC domain and regulates transcription of neuronal genes - RNAseq

Experimental Design	genetic modification design
Experimental Design Term Source REF	EFO
Experimental Design Term Accession Number	EFO:0001758

Experimental Factor Name	genotype
Experimental Factor Type	genotype
Experimental Factor Term Source REF	EFO
Experimental Factor Term Accession Number	EFO_0000513

Person Last Name	Slade	Franke
Person First Name	Dea	Vedran
Person Mid Initials
Person Email	dea.slade@univie.ac.at	vedran.franke@gmail.com
Person Phone
Person Fax
Person Affiliation	MFPL	Max Delbrueck Center
Person Address	Vienna	Berlin
Person Roles	submitter	submitter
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

Date of Experiment	2018-12-03
Public Release Date	2021-09-07

PubMed ID
Publication DOI
Publication Author List
Publication Title
Publication Status
Publication Status Term Source REF
Publication Status Term Accession Number

Experiment Description	Total RNA sequencing of WT, PHF3 KO and dSPOC, HEK293 cells

Protocol Name	P-MTAB-81462	P-MTAB-81463	P-MTAB-81464	P-MTAB-81465	P-MTAB-81461	P-MTAB-81460	P-MTAB-81459
Protocol Type	nucleic acid sequencing protocol	growth protocol	treatment protocol	treatment protocol	nucleic acid library construction protocol	nucleic acid extraction protocol	sample collection protocol
Protocol Term Source REF	EFO	EFO	EFO	EFO	EFO	EFO	EFO
Protocol Term Accession Number	EFO_0004170	EFO_0003789	EFO_0003969	EFO_0003969	EFO_0004184	EFO_0002944	EFO_0005518
Protocol Description	Sequencing was performed on Illumina HiSeq 2500 (VBCF NGS facility).	HEK293T cells were grown in Dulbecco’s Modified Eagle’s Medium (DMEM 4.5 g/l glucose) (Sigma) supplemented with 10% fetal bovine serum (Sigma), 1% L-glutamine (Sigma), 1% penicillin-streptomycin (Sigma) under 5% CO2 at 37°C.	To generate CRISPR/Cas9 PHF3 KO, gRNA targeting exon 3 was cloned between BbsI sites under the U6 promoter in the plasmid encoding Cas9-EGFP (PX45870). gRNA sequence for human PHF3 was 5’-TGATACTAGTACTTTTGGAC-3’ and for mouse PHF3 5’-ATTCGGGTTCCTCGGCCGTC-3’. 48h after transfection with polyethylenimine (PEI; Polysciences), GFP-positive HEK293T cells were FACS-sorted and allowed to recover in culture for 4 to 7 days. Cells were subsequently FACS-sorted and GFP-negative cells were seeded 1 cell/well in 96-wells plates. After 14 to 20 days, surviving clones were expanded in culture, genomic DNA was isolated and PCR-amplified Cas9 target region was sequenced.  To generate CRISPR/Cas9 PHF3ΔSPOC, one gRNA target site on either side of the SPOC domain was selected in such a way that the PAMs are within the deleted fragment (5’-TGGCTCGATTGAACTTCATC-3’ and 5’-GGTCCATCAAAAGGCACAAG-3’). A 150 bp ssDNA repair template was designed which introduces an XhoI restriction site at the junction of the two breaks without shifting the reading frame or altering the amino acid sequence (5’-TTAGGCTTTTTAATGTCATTTTCTAGTCCAGAGATGCCTGGAACTGTTGAAGTTGAGTCTACCTTTCTGGCTCGAGTGCCTTTTGATGGACCTGGTAGGTATACGTTTTAATAATAGGATAAGAATGAAATAACATGGGAGGTGGGACCA-3’). S-phase synchronized HEK293T cells were electroporated with 10 µg of purified Cas9, 12 µg of each in vitro transcribed gRNA and 4 µM repair template. Genomic DNA from the clones was PCR-amplified to check for the deletion of 4.5 kb and digested with XhoI to ensure that the repair template was used for homologous recombination-mediated repair.	8x10^6 HEK293 cells was mixed with 2x10^6 Drosophila S2 cells for spike-in normalization	Total isolated RNA was first treated with recombinant DNaseI (Roche), cleaned up using peqGOLD PhaseTrap A tubes (Peqlab), and rRNA-depleted using RiboZero kit (Epicentre)	RNA was isolated from harvested cells using TRI reagent (Sigma) according to the manufacturer’s instructions. RNA-seq libraries for HEK293T WT and PHF3 KO samples were prepared using SENSE Total RNA-Seq Library Prep Kit (Lexogen) according to the manufacturer’s instructions.	RNA was collected from WT, PHF3-KO, and dSPOC HEK293 cell. Each biological condition was collected in three biological replicates.
Protocol Parameters
Protocol Hardware	Illumina HiSeq 2500
Protocol Software
Protocol Contact

Term Source Name	EFO	ArrayExpress
Term Source File	http://www.ebi.ac.uk/efo/	http://www.ebi.ac.uk/arrayexpress/
Term Source Version	2.38

SDRF File	E-MTAB-7498.sdrf.txt
Comment [Submitted Name]	PHF3 binds RNA polymerase II via the SPOC domain and regulates transcription of neuronal genes - RNAseq
Comment [SecondaryAccession]	ERP112687
Comment [SequenceDataURI]	http://www.ebi.ac.uk/ena/data/view/ERR2985144-ERR2985152
Comment [AEExperimentType]	RNA-seq of coding RNA
Comment[ArrayExpressAccession]	E-MTAB-7498
Comment [ExperimentType]	Cell line - High-throughput sequencing
Comment [RelatedExperiment]	E-MTAB-7501
Comment [RelatedExperiment]	E-MTAB-7500