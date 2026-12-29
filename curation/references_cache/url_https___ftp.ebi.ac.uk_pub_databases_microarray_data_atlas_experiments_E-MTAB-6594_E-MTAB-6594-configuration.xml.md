---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6594/E-MTAB-6594-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6594/E-MTAB-6594-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6594/E-MTAB-6594-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="miR control">
                <assay>S0508F005</assay>
                <assay>S0508F007</assay>
                <assay>S0508F003</assay>
            </assay_group>
            <assay_group id="g2" label="miR-106a-3p mimic">
                <assay>S0508F008</assay>
                <assay>S0508F006</assay>
                <assay>S0508F004</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2" cttv_primary="0">
                <name>'miR-106a-3p mimic' vs 'miR control'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
