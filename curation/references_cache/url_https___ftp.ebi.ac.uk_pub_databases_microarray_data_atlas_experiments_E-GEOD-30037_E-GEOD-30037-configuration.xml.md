---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-30037/E-GEOD-30037-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-30037/E-GEOD-30037-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-30037/E-GEOD-30037-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-141</array_design>
        <assay_groups>
            <assay_group id="g1" label="TFPI alpha overexpression">
                <assay>GSM743674</assay>
                <assay>GSM743673</assay>
                <assay>GSM743675</assay>
            </assay_group>
            <assay_group id="g2" label="TFPI beta overexpression">
                <assay>GSM743677</assay>
                <assay>GSM743676</assay>
                <assay>GSM743678</assay>
            </assay_group>
            <assay_group id="g3" label="empty vector">
                <assay>GSM743679</assay>
                <assay>GSM743680</assay>
                <assay>GSM743681</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g1">
                <name>'TFPI alpha overexpression' vs 'empty vector'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g3_g2">
                <name>'TFPI beta overexpression' vs 'empty vector'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
