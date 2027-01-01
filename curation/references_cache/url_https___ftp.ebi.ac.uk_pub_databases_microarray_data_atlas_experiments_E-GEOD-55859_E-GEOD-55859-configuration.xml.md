---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-55859/E-GEOD-55859-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-55859/E-GEOD-55859-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-55859/E-GEOD-55859-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="acquired TRAIL-resistance">
                <assay>GSM1347631</assay>
                <assay>GSM1347633</assay>
                <assay>GSM1347634</assay>
                <assay>GSM1347632</assay>
            </assay_group>
            <assay_group id="g2" label="control">
                <assay>GSM1347628</assay>
                <assay>GSM1347629</assay>
                <assay>GSM1347630</assay>
                <assay>GSM1347627</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1">
                <name>'acquired TRAIL-resistance' vs 'control'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
