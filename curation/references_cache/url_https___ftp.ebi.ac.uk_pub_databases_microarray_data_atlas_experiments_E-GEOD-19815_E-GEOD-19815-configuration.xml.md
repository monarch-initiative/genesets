---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-19815/E-GEOD-19815-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-19815/E-GEOD-19815-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-19815/E-GEOD-19815-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>
<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
	<analytics>
		<array_design>
			A-AFFY-37
		</array_design>
		<assay_groups>
			<assay_group id="g1">
				<assay>GSM494822</assay>
				<assay>GSM494821</assay>
				<assay>GSM494820</assay>
			</assay_group>
			<assay_group id="g2">
				<assay>GSM494825</assay>
				<assay>GSM494824</assay>
				<assay>GSM494823</assay>
			</assay_group>
		</assay_groups>
		<contrasts>
			<contrast id="g1_g2">
				<name>'Late SV40 Factor (LSF) over expression' vs 'wild type'</name>
				<reference_assay_group>g1</reference_assay_group>
				<test_assay_group>g2</test_assay_group>
			</contrast>
		</contrasts>
	</analytics>
</configuration>
