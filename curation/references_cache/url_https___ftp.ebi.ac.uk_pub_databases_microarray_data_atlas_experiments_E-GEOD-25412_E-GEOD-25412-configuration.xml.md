---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-25412/E-GEOD-25412-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-25412/E-GEOD-25412-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-25412/E-GEOD-25412-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-141</array_design>
        <assay_groups>
            <assay_group id="g1" label="resveratrol; 150 millimolar">
                <assay>GSM624011</assay>
                <assay>GSM624013</assay>
                <assay>GSM624012</assay>
            </assay_group>
            <assay_group id="g2" label="resveratrol; 250 millimolar">
                <assay>GSM624014</assay>
                <assay>GSM624016</assay>
                <assay>GSM624015</assay>
            </assay_group>
            <assay_group id="g3" label="vehicle; ">
                <assay>GSM624009</assay>
                <assay>GSM624008</assay>
                <assay>GSM624010</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g1">
                <name>'resveratrol; 150 millimolar' vs 'vehicle; '</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g3_g2">
                <name>'resveratrol; 250 millimolar' vs 'vehicle; '</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
