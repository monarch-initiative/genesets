---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-11791/E-GEOD-11791-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-11791/E-GEOD-11791-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-11791/E-GEOD-11791-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="17beta-estradiol; 100 nanomolar; wild type">
                <assay>MCF7_E2_rep3</assay>
                <assay>MCF7_E2_rep1</assay>
                <assay>MCF7_E2_rep2</assay>
            </assay_group>
            <assay_group id="g2" label="ethanol; ; wild type">
                <assay>MCF7_EtOH_rep3</assay>
                <assay>MCF7_EtOH_rep2</assay>
                <assay>MCF7_EtOH_rep1</assay>
            </assay_group>
            <assay_group id="g3" label="zinc; 75 millimolar; empty vector">
                <assay>Vector_Zn_rep1</assay>
                <assay>Vector_Zn_rep2</assay>
                <assay>Vector_Zn_rep3</assay>
            </assay_group>
            <assay_group id="g4" label="zinc; 75 millimolar; p-delta-MT-Myc">
                <assay>Myc_Zn_rep1</assay>
                <assay>Myc_Zn_rep3</assay>
                <assay>Myc_Zn_rep2</assay>
            </assay_group>
            <assay_group id="g5" label="zinc; 75 millimolar; p-delta-MT-Zip">
                <assay>Zip_Zn_rep3</assay>
                <assay>Zip_Zn_rep1</assay>
                <assay>Zip_Zn_rep2</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g4">
                <name>'zinc; 75 millimolar; p-delta-MT-Myc' vs 'zinc; 75 millimolar; empty vector'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g3_g5">
                <name>'zinc; 75 millimolar; p-delta-MT-Zip' vs 'zinc; 75 millimolar; empty vector'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
            <contrast id="g2_g1">
                <name>'17beta-estradiol; 100 nanomolar; wild type' vs 'ethanol; wild type'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
