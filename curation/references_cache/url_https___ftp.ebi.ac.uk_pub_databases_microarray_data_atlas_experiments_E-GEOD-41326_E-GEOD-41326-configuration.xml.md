---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-41326/E-GEOD-41326-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-41326/E-GEOD-41326-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-41326/E-GEOD-41326-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>
<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
	<analytics>
		<array_design>
			A-AFFY-44
		</array_design>
		<assay_groups>
			<assay_group id="g1">
				<assay>GSM1014794</assay>
				<assay>GSM1014793</assay>
				<assay>GSM1014792</assay>
			</assay_group>
			<assay_group id="g2">
				<assay>GSM1014797</assay>
				<assay>GSM1014796</assay>
				<assay>GSM1014795</assay>
			</assay_group>
		</assay_groups>
		<contrasts>
			<contrast id="g1_g2">
				<name>'RNF43 siRNA' vs 'control'</name>
				<reference_assay_group>g1</reference_assay_group>
				<test_assay_group>g2</test_assay_group>
			</contrast>
		</contrasts>
	</analytics>
</configuration>
