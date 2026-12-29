---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-57198/E-GEOD-57198-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-57198/E-GEOD-57198-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-57198/E-GEOD-57198-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-141</array_design>
        <assay_groups>
            <assay_group id="g1" label="none">
                <assay>GSM1377007</assay>
                <assay>GSM1377006</assay>
                <assay>GSM1377005</assay>
                <assay>GSM1377008</assay>
            </assay_group>
            <assay_group id="g2" label="16 micromolar; geneticin">
                <assay>GSM1377009</assay>
                <assay>GSM1377011</assay>
                <assay>GSM1377012</assay>
                <assay>GSM1377010</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'16 micromolar; geneticin' vs 'none'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
