---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-7216/E-GEOD-7216-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-7216/E-GEOD-7216-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-7216/E-GEOD-7216-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>
<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
	<analytics>
		<array_design>
			A-AFFY-44
		</array_design>
		<assay_groups>
			<assay_group id="g1">
				<assay>Untreated PRB11897 (HGU133P)</assay>
				<assay>Untreated PRB11895 (HGU133P)</assay>
				<assay>Untreated PRB11896 (HGU133P)</assay>
			</assay_group>
			<assay_group id="g2">
				<assay>Treated with IL19 PRB11898 (HGU133P)</assay>
				<assay>Treated with IL19 PRB11899 (HGU133P)</assay>
				<assay>Treated with IL19 PRB11900 (HGU133P)</assay>
			</assay_group>
			<assay_group id="g3">
				<assay>Treated with IL20 PRB11903 (HGU133P)</assay>
				<assay>Treated with IL20 PRB11902 (HGU133P)</assay>
				<assay>Treated with IL20 PRB11901 (HGU133P)</assay>
			</assay_group>
			<assay_group id="g4">
				<assay>Treated with IL24 PRB11908 (HGU133P)</assay>
				<assay>Treated with IL24 PRB11909 (HGU133P)</assay>
				<assay>Treated with IL24 PRB11907 (HGU133P)</assay>
			</assay_group>
			<assay_group id="g5">
				<assay>Treated with IL26d PRB11910 (HGU133P)</assay>
				<assay>Treated with IL26d PRB11912 (HGU133P)</assay>
				<assay>Treated with IL26d PRB11911 (HGU133P)</assay>
			</assay_group>
			<assay_group id="g6">
				<assay>Treated with KGF PRB11913 (HGU133P)</assay>
				<assay>Treated with KGF PRB11914 (HGU133P)</assay>
				<assay>Treated with KGF PRB11915 (HGU133P)</assay>
			</assay_group>
			<assay_group id="g7">
				<assay>Treated with IL22 PRB11906 (HGU133P)</assay>
				<assay>Treated with IL22 PRB11905 (HGU133P)</assay>
				<assay>Treated with IL22 PRB11904 (HGU133P)</assay>
			</assay_group>
		</assay_groups>
		<contrasts>
			<contrast id="g1_g2">
				<name>'interleukin 19' vs 'none'</name>
				<reference_assay_group>g1</reference_assay_group>
				<test_assay_group>g2</test_assay_group>
			</contrast>
			<contrast id="g1_g3">
				<name>'interleukin 20' vs 'none'</name>
				<reference_assay_group>g1</reference_assay_group>
				<test_assay_group>g3</test_assay_group>
			</contrast>
			<contrast id="g1_g4">
				<name>'interleukin 24' vs 'none'</name>
				<reference_assay_group>g1</reference_assay_group>
				<test_assay_group>g4</test_assay_group>
			</contrast>
			<contrast id="g1_g5">
				<name>'interleukin 26' vs 'none'</name>
				<reference_assay_group>g1</reference_assay_group>
				<test_assay_group>g5</test_assay_group>
			</contrast>
			<contrast id="g1_g6">
				<name>'keratinocyte growth factor' vs 'none'</name>
				<reference_assay_group>g1</reference_assay_group>
				<test_assay_group>g6</test_assay_group>
			</contrast>
			<contrast id="g1_g7">
				<name>'interleukin 22' vs 'none'</name>
				<reference_assay_group>g1</reference_assay_group>
				<test_assay_group>g7</test_assay_group>
			</contrast>
		</contrasts>
	</analytics>
</configuration>
