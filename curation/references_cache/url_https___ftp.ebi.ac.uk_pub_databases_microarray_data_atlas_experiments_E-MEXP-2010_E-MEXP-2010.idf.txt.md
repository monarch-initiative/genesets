---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-2010/E-MEXP-2010.idf.txt
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-2010/E-MEXP-2010.idf.txt"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-2010/E-MEXP-2010.idf.txt

## Content

Investigation Title	Transcription profiling of human colon cancer cell line SW620 treated with docosahexaenoic acid													
Comment[Submitted Name]	Unsaturated fatty acids up-regulate SREBP2 independent of cholesterol levels and ER stress in human colon cancer cells													
Experimental Design	time_series_design	dose_response_design	in_vitro_design	compound_treatment_design	co-expression_design	transcription profiling by array								
Experimental Design Term Source REF	The MGED Ontology			The MGED Ontology	The MGED Ontology	EFO								
Comment[AEExperimentType]	transcription profiling by array													
Comment[AEExperimentDisplayName]	Transcription profiling by array of human colon cancer cells after treatment with docosahexaenoic acid													
Comment[SecondaryAccession]														
Comment[ArrayExpressReleaseDate]	2009-06-01													
Comment[AEMIAMESCORE]	5													
Comment[ArrayExpressAccession]	E-MEXP-2010													
Comment[MAGETAB TimeStamp_Version]	2010-10-13 22:43:40 Last Changed Rev: 14677													
Experimental Factor Name	compound	time	dose											
Experimental Factor Type	compound	time	dose											
Experimental Factor Term Source REF														
Person Last Name	Pettersen													
Person First Name	Caroline													
Person Mid Initials	H													
Person Email	caroline.h.pettersen@ntnu.no													
Person Phone	+47 40213690													
Person Fax														
Person Address	Department of Laboratory Medicine, Laboratoriesenteret, Erling Skjalgsons gate 1, Trondheim, Norway, N-7006, Norway													
Person Affiliation	The Norwegian University of Science and Technology													
Person Roles	submitter													
Person Roles Term Source REF	The MGED Ontology													
Quality Control Type	biological_replicate													
Quality Control Term Source REF	The MGED Ontology													
Replicate Type														
Replicate Term Source REF														
Normalization Type														
Normalization Term Source REF														
Date of Experiment														
Public Release Date	2009-06-01													
PubMed ID	19582494													
Publication DOI	10.1007/s11745-009-3324-4													
Publication Author List	Størvold GL, Fleten KG, Olsen CG, Follestad T, Krokan HE, Schønberg SA.													
Publication Title	Docosahexaenoic acid activates some SREBP-2 targets independent of cholesterol and ER stress in SW620 colon cancer cells.													
Publication Status	published													
Publication Status Term Source REF	EFO													
Experiment Description	The human colon cancer cell line SW620 was supplemented with DHA (70 µM) or an equal volume of ethanol (control). Total RNA was isolated after 6 h and used for Affymetrix gene expression profiling.													
Protocol Name	P-MTAB-3030	P-MTAB-3025	P-MTAB-3032	P-MTAB-3034	P-MTAB-3024	P-MTAB-3026	P-MTAB-3028	P-MTAB-3027	P-MTAB-3033	P-MTAB-3031	P-AFFY-2	Affymetrix:Protocol:Hybridization-Unknown	P-AFFY-6	P-MTAB-3029
Protocol Type	nucleic_acid_extraction	grow	specified_biomaterial_action	specified_biomaterial_action	specified_biomaterial_action	specified_biomaterial_action	specified_biomaterial_action	specified_biomaterial_action	specified_biomaterial_action	specified_biomaterial_action	labeling	hybridization	feature_extraction	bioassay_data_transformation
Protocol Description	Total RNA was isolated using the High Pure Isolation Kit (Roche, Mannheim, Germany) according to the instruction manual.RNA concentration and quality were determined using the NanoDrop1000 (NanoDrop Technologies, Wilmington, Delaware) and agarose gel electrophoresis.<br>(Parameters: Extracted product = total_RNA, Amplification = none)	Cells were cultured in Leibovitz's L-15 medium with L-glutamine supplemented with FBS (10%) and gentamicin (45 mg/l) and maintained in a humidified atmosphere of 5% CO2: 95% air at 37 degrees C.<br>(Parameters: time unit = seconds, min temperature = 37, temperature unit = C)	Cells were seeded at a concentration of 3,5x10^6 in 175 cm2 flasks and allowed to attach over night. Medium was replaced with media supplemented with DHA (70 µM) and further incubated for 0.5 h.	Cells were seeded at a concentration of 3,5x10^6 in 175 cm2 flasks and allowed to attach over night. Medium was replaced with media supplemented with ethanol as control and further incubated for 0.5 h.	Cells were seeded at a concentration of 3,5x10^6 in 175 cm2 flasks and allowed to attach over night. Medium was replaced with media supplemented with DHA (70 µM) and further incubated for 3 h.	Cells were seeded at a concentration of 3,5x10^6 in 175 cm2 flasks and allowed to attach over night. Medium was replaced with media supplemented with DHA (70 µM) and further incubated for 6h.	Cells were seeded at a concentration of 3,5x10^6 in 175 cm2 flasks and allowed to attach over night. Medium was replaced with media supplemented with DHA (70 µM) and further incubated for 1h.	Cells were seeded at a concentration of 3,5x10^6 in 175 cm2 flasks and allowed to attach over night. Medium was replaced with media supplemented with ethanol as control and further incubated for 3 h.	Cells were seeded at a concentration of 3,5x10^6 in 175 cm2 flasks and allowed to attach over night. Medium was replaced with media supplemented with ethanol as control and further incubated for 1h.	Cells were seeded at a concentration of 3,5x10^6 in 175 cm2 flasks and allowed to attach over night. Medium was replaced with media supplemented with ethanol as control and further incubated for 6h.	Title: Affymetrix in vitro transcription. Description: 	Title: Affymetrix Generic Hybridization. Description: 	Title: Affymetrix CEL analysis. Description: 	For each gene, a linear regression model, including parameters representing time and treatment effects and treatment-time interactions, was fitted to the RMA expression measures. Based on the estimated effects, tests for significant differential expression due to treatment and time were performed using moderated T-tests, in which gene-specific variance estimates were replaced by variance estimates found by borrowing strength from data on the remaining genes.<br><br>To account for multiple testing, we calculated adjusted p-values controlling the False Discovery Rate (FDR. Consequently, selecting differentially expressed genes based on a threshold of e.g. 0.05 on the adjusted p-values means that the expected proportion of genes falsely classified as differential expressed should be approximately 0.05.<br><br>All statistical analyses were performed in the R statistical package, using the Limma and Affy packages from Bioconductor.<br><br>
Protocol Parameters														
Protocol Hardware														
Protocol Software												MicroArraySuite 5.0	MicroArraySuite 5.0	
Protocol Contact														
Protocol Term Source REF												mo		The MGED Ontology
SDRF File	E-MEXP-2010.sdrf.txt													
Term Source Name	NCI_thesaurus	ncbitax	The MGED Ontology	ArrayExpress	The MGED Ontology	EFO	mo							
Term Source File	ncithesaurus.obo.alt	http://www.ncbi.nlm.nih.gov/Taxonomy/taxonomyhome.html	http://mged.sourceforge.net/ontologies/MGEDontology.php	http://www.ebi.ac.uk/arrayexpress	http://mged.sourceforge.net/ontologies/MGEDontology.php	http://www.ebi.ac.uk/efo/	http://mged.sourceforge.net/ontologies/MGEDontology.php							
Term Source Version														
