---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-2758/E-MTAB-2758.idf.txt
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-2758/E-MTAB-2758.idf.txt"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-2758/E-MTAB-2758.idf.txt

## Content

MAGE-TAB Version	1.1
Investigation Title	Differential gene expression for A2780 human ovarian cancer cells when exposed to a new osmium-based anticancer agent

Experimental Design	time series design	compound treatment design
Experimental Design Term Source REF	EFO	EFO
Experimental Design Term Accession Number	EFO_0001779	EFO_0001755

Experimental Factor Name	time	compound
Experimental Factor Type	time	compound
Experimental Factor Term Source REF		
Experimental Factor Term Accession Number		

Person Last Name	Sadler	Hearn
Person First Name	Peter	Jessica
Person Mid Initials	J	M
Person Email	P.J.Sadler@warwick.ac.uk	jessica.m.hearn@googlemail.com
Person Phone		
Person Fax		
Person Affiliation		Warwick University
Person Address	Department of Chemistry University of Warwick Coventry CV4 7AL UK	Warwick Systems Biology Centre, Warwick University Coventry CV4 7AL UK
Person Roles	investigator	submitter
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

Date of Experiment	2013-04-19
Public Release Date	2016-05-22

PubMed ID	26162681
Publication DOI	10.1073/pnas.1500925112
Publication Author List	Hearn JM, Romero-Canelon I, Munro AF, Fu Y, Pizarro AM, Garnett MJ, McDermott U, Carragher NO, Sadler PJ.
Publication Title	Potent organo-osmium compound shifts metabolism in epithelial ovarian cancer cells
Publication Status	published
Publication Status Term Source REF	
Publication Status Term Accession Number	

Experiment Description	Platinum-based metallodrugs are the most widely used anticancer agents. Their reduced effectiveness after repeat dosing (resistance) constitutes a major clinical problem. In this experiment we study a potent organo-osmium compound with improved activity over cisplatin and no cross-resistance in platinum-resistant cancers. A2780 cells were exposed to an osmium anticancer compound and to a negative control solution, in triplicate. At 0, 4, 12, 24 and 48 h, cells were collected for each condition, and whole cell RNA was extracted. Samples were purified and QC checked before Truseq library preparation and Illumina sequencing. Each sample had approximately 30 million paired-end reads. Samples were mapped to the human genome using Tophat2 and differential expression analysed using edgeR.

Protocol Name	P-MTAB-40121	P-MTAB-40120	P-MTAB-40123	P-MTAB-40122	P-MTAB-40119	P-MTAB-40117	P-MTAB-40118
Protocol Type	nucleic acid sequencing protocol	nucleic acid library construction protocol	normalization data transformation protocol	high throughput sequence alignment protocol	nucleic acid extraction protocol	growth protocol	treatment protocol
Protocol Term Source REF	EFO	EFO	EFO	EFO	EFO	EFO	EFO
Protocol Term Accession Number	EFO_0004170	EFO_0004184	EFO_0003816	EFO_0004917	EFO_0002944	EFO_0003789	EFO_0003969
Protocol Description	Samples were sequenced at 5 samples per lane, using multiplexing, by Oxford Genomics Centre	Libraries were prepped using Truseq by the Oxford Genomics Centre, UK	Bam files were sorted, converted to Sam files and run through HTSeq using htseq_count. Resulting files were analysed for differential expression using edgeR r	Using Tophat2, samples were aligned to the hg19 human genome from USCS genome browser	Between 5  10^6 and 1  10^7 cells in each sample were taken forward for RNA extraction. Using QIAshredder spin columns (Qiagen) the cells were lysed, as per manufacturers instructions. DNA was eliminated from each sample using gDNA spin columns, and the RNA was purified using RNeasy spin columns and buffer solutions (RNeasy plus mini kit, QIagen) as per the manufacturers instructions. RNA was collected in 70 L RNase-free water and stored at -70 C.	A2780 ovarian cancer cells were obtained from ECACC (European Collection of Animal Cell Culture) and grown in RPMI-1640 medium supplemented with 10% (v/v) fetal calf serum, 1% (v/v) 2mL L-glutamine and 1% (v/v) penicillin (10 k units/mL)/streptomycin (10 mg/mL), at 310 K in a humidified atmosphere containing 5% CO2. Maintenance passages were done at ca. 80% confluency.	Cells were seeded at 3  10^6 in P100 petri dishes and left to incubate for 24 h at 310 K in a humidified atmosphere containing 5% CO2. Stock solutions of the negative control and compound 1 were prepared in 5% DMSO, 10% saline, and 85% RPMI-1640 medium. Cells were exposed to compound 1 at a final concentration of 0.15 M. After 4, 12, 24 and 48 h exposure, medium was removed from triplicate compound-exposed and control-exposed dishes, and cells were washed twice with PBS and collected using trypsin.
Protocol Parameters							
Protocol Hardware	Illumina HiSeq 2000						
Protocol Software			samtools, htseq, edgeR	Tophat2			
Protocol Contact							

Term Source Name	EFO	ArrayExpress
Term Source File	http://www.ebi.ac.uk/efo/efo.owl	http://www.ebi.ac.uk/arrayexpress/
Term Source Version	2.38

SDRF File	E-MTAB-2758.sdrf.txt
Comment [Submitted Name]	Differential gene expression for A2780 human ovarian cancer cells when exposed to a new osmium-based anticancer agent
Comment [SecondaryAccession]	ERP015612
Comment [SequenceDataURI]	http://www.ebi.ac.uk/ena/data/view/ERR1413440-ERR1413469
Comment [AEExperimentType]	RNA-seq of coding RNA
Comment[ArrayExpressAccession]	E-MTAB-2758
Comment [AEMINSEQEScore]	3
Comment [AEExperimentDisplayName]	RNA-seq of coding RNA in human ovarian cancer cell lines exposed to a new osmium-based anticancer agent