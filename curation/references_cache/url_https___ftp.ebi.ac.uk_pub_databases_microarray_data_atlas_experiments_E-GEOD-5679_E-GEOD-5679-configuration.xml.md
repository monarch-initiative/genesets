---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-5679/E-GEOD-5679-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-5679/E-GEOD-5679-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-5679/E-GEOD-5679-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>
<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
	<analytics>
		<array_design>
			A-AFFY-44
		</array_design>
		<assay_groups>
			<assay_group id="g1">
				<assay>DC3</assay>
				<assay>DC1</assay>
				<assay>DC2</assay>
			</assay_group>
			<assay_group id="g2">
				<assay>DC1 AM</assay>
				<assay>DC2 AM</assay>
				<assay>DC3 AM</assay>
			</assay_group>
			<assay_group id="g3">
				<assay>DC1 RSG</assay>
				<assay>DC2 RSG</assay>
				<assay>DC3 RSG</assay>
			</assay_group>
		</assay_groups>
		<contrasts>
			<contrast id="g1_g2">
				<name>'AM580' vs 'none'</name>
				<reference_assay_group>g1</reference_assay_group>
				<test_assay_group>g2</test_assay_group>
			</contrast>
			<contrast id="g1_g3">
				<name>'rosiglitazone' vs 'none'</name>
				<reference_assay_group>g1</reference_assay_group>
				<test_assay_group>g3</test_assay_group>
			</contrast>
		</contrasts>
	</analytics>
</configuration>
