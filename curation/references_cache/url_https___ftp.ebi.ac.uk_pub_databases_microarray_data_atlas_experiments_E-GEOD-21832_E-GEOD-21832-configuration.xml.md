---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-21832/E-GEOD-21832-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-21832/E-GEOD-21832-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-21832/E-GEOD-21832-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="control">
                <assay>GSM543399</assay>
                <assay>GSM543398</assay>
                <assay>GSM543397</assay>
            </assay_group>
            <assay_group id="g2" label="transfection with miR-Dmimic">
                <assay>GSM543404</assay>
                <assay>GSM543403</assay>
                <assay>GSM543405</assay>
            </assay_group>
            <assay_group id="g3" label="transfection with miR-Qmimic">
                <assay>GSM543400</assay>
                <assay>GSM543401</assay>
                <assay>GSM543402</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'transfection with miR-Dmimic' vs 'control'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g1_g3">
                <name>'transfection with miR-Qmimic' vs 'control'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
