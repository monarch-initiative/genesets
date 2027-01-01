---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-33950/E-GEOD-33950-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-33950/E-GEOD-33950-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-33950/E-GEOD-33950-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="control">
                <assay>GSM839355</assay>
                <assay>GSM839356</assay>
                <assay>GSM839354</assay>
                <assay>GSM839353</assay>
            </assay_group>
            <assay_group id="g2" label="depleted of HIF1a and HIF2a">
                <assay>GSM839357</assay>
                <assay>GSM839358</assay>
                <assay>GSM839360</assay>
                <assay>GSM839359</assay>
            </assay_group>
            <assay_group id="g3" label="overexpressing Sharp1">
                <assay>GSM839364</assay>
                <assay>GSM839362</assay>
                <assay>GSM839363</assay>
                <assay>GSM839361</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'depleted of HIF1a and HIF2a' vs 'control'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g1_g3">
                <name>'overexpressing Sharp1' vs 'control'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
