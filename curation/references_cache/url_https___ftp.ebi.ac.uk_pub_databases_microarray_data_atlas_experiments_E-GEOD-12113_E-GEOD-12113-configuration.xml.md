---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-12113/E-GEOD-12113-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-12113/E-GEOD-12113-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-12113/E-GEOD-12113-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>
<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
	<analytics>
		<array_design>
			A-AFFY-44
		</array_design>
		<assay_groups>
			<assay_group id="g1">
				<assay>Untreated, replicate 1, set 1</assay>
				<assay>Untreated, replicate 2, set 1</assay>
				<assay>Untreated, replicate 2, set 3</assay>
				<assay>Untreated, replicate 1, set 2</assay>
				<assay>Untreated, replicate 2, set 4</assay>
				<assay>Untreated, replicate 1, set 3</assay>
				<assay>Untreated, replicate 2, set 2</assay>
				<assay>Untreated, replicate 1, set 5</assay>
				<assay>Untreated, replicate 1, set 4</assay>
				<assay>Untreated, replicate 2, set 5</assay>
			</assay_group>
			<assay_group id="g2">
				<assay>Treated set 4</assay>
				<assay>Treated set 5</assay>
				<assay>Treated set 1</assay>
				<assay>Treated set 3</assay>
				<assay>Treated set 2</assay>
			</assay_group>
		</assay_groups>
		<contrasts>
			<contrast id="g1_g2">
				<name>'IPI504' vs 'vehicle'</name>
				<reference_assay_group>g1</reference_assay_group>
				<test_assay_group>g2</test_assay_group>
			</contrast>
		</contrasts>
	</analytics>
</configuration>
