---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-56825/E-GEOD-56825-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-56825/E-GEOD-56825-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-56825/E-GEOD-56825-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-141</array_design>
        <assay_groups>
            <assay_group id="g1" label="HUVEC; control">
                <assay>GSM1369930</assay>
                <assay>GSM1369928</assay>
                <assay>GSM1369929</assay>
            </assay_group>
            <assay_group id="g2" label="JINB8; control">
                <assay>GSM1369942</assay>
                <assay>GSM1369940</assay>
                <assay>GSM1369941</assay>
            </assay_group>
            <assay_group id="g3" label="HUVEC; cultured with JINB8 exosomes">
                <assay>GSM1369936</assay>
                <assay>GSM1369934</assay>
                <assay>GSM1369935</assay>
            </assay_group>
            <assay_group id="g4" label="Jurkat; control">
                <assay>GSM1369938</assay>
                <assay>GSM1369939</assay>
                <assay>GSM1369937</assay>
            </assay_group>
            <assay_group id="g5" label="HUVEC; cultured with JK exosomes">
                <assay>GSM1369931</assay>
                <assay>GSM1369932</assay>
                <assay>GSM1369933</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g5">
                <name>'cultured with Jurkat exosomes' vs 'control' in 'HUVEC'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
            <contrast id="g1_g3">
                <name>'cultured with JINB8 exosomes' vs 'control' in 'HUVEC'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g4_g2">
            	<name>'JINB8 exosomes' vs 'Jurkat exosomes'</name>
            	<reference_assay_group>g4</reference_assay_group>
            	<test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
