---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-42872/E-GEOD-42872-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-42872/E-GEOD-42872-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-42872/E-GEOD-42872-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-141</array_design>
        <assay_groups>
            <assay_group id="g1" label="DMSO">
                <assay>GSM1052617</assay>
                <assay>GSM1052616</assay>
                <assay>GSM1052615</assay>
            </assay_group>
            <assay_group id="g2" label="vemurafenib">
                <assay>GSM1052620</assay>
                <assay>GSM1052618</assay>
                <assay>GSM1052619</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'vemurafenib' vs 'DMSO'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
