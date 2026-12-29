---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-20318/E-GEOD-20318-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-20318/E-GEOD-20318-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-20318/E-GEOD-20318-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="YWHAZ overexpression vector">
                <assay>GSM509170</assay>
                <assay>GSM509169</assay>
                <assay>GSM509168</assay>
            </assay_group>
            <assay_group id="g2" label="control">
                <assay>GSM509165</assay>
                <assay>GSM509166</assay>
                <assay>GSM509167</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1">
                <name>'YWHAZ overexpression vector' vs 'control'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
