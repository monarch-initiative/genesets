---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-22533/E-GEOD-22533-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-22533/E-GEOD-22533-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-22533/E-GEOD-22533-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="MCF-7/LTED; fulvestrant">
                <assay>GSM559511</assay>
                <assay>GSM559510</assay>
                <assay>GSM559512</assay>
            </assay_group>
            <assay_group id="g2" label="HCC-1428/LTED; ethanol">
                <assay>GSM559513</assay>
                <assay>GSM559514</assay>
                <assay>GSM559515</assay>
            </assay_group>
            <assay_group id="g3" label="HCC-1428/LTED; fulvestrant">
                <assay>GSM559517</assay>
                <assay>GSM559518</assay>
                <assay>GSM559516</assay>
            </assay_group>
            <assay_group id="g4" label="MCF-7/LTED; ethanol">
                <assay>GSM559508</assay>
                <assay>GSM559509</assay>
                <assay>GSM559507</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g4_g1">
                <name>'fulvestrant' vs 'ethanol' in 'MCF-7/LTED'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g2_g3">
                <name>'fulvestrant' vs 'ethanol' in 'HCC-1428/LTED'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
