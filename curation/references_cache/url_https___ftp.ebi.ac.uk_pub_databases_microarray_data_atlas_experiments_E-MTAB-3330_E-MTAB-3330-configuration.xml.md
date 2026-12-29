---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-3330/E-MTAB-3330-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-3330/E-MTAB-3330-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-3330/E-MTAB-3330-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-141</array_design>
        <assay_groups>
            <assay_group id="g1" label="doxycycline-mediated repression of CTNNB1">
                <assay>BR46_HuGene_1_0_st_v1</assay>
                <assay>BR41_HuGene_1_0_st_v1</assay>
                <assay>BR59_HuGene_1_0_st_v1</assay>
            </assay_group>
            <assay_group id="g2" label="wild type">
                <assay>BR33_HuGene_1_0_st_v1</assay>
                <assay>BR36_HuGene_1_0_st_v1</assay>
                <assay>BR57_HuGene_1_0_st_v1</assay>
                <assay>BR37_HuGene_1_0_st_v1</assay>
                <assay>BR45_HuGene_1_0_st_v1</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1" cttv_primary="0">
                <name>'doxycycline-mediated repression of CTNNB1' vs 'wild type'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
