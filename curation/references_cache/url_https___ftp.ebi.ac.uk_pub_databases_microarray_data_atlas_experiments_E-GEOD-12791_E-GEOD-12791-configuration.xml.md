---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-12791/E-GEOD-12791-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-12791/E-GEOD-12791-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-12791/E-GEOD-12791-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-33</array_design>
        <assay_groups>
            <assay_group id="g1" label="treated with 30 nM Paclitaxel">
                <assay>GSM320839</assay>
                <assay>GSM320847</assay>
                <assay>GSM320851</assay>
                <assay>GSM320843</assay>
            </assay_group>
            <assay_group id="g2" label="treated with 30 nM Paclitaxel and 1 micromolar Targretin">
                <assay>GSM320848</assay>
                <assay>GSM320844</assay>
                <assay>GSM320840</assay>
                <assay>GSM320852</assay>
            </assay_group>
            <assay_group id="g3" label="untreated">
                <assay>GSM320837</assay>
                <assay>GSM320849</assay>
                <assay>GSM320841</assay>
                <assay>GSM320845</assay>
            </assay_group>
            <assay_group id="g4" label="vehicle">
                <assay>GSM320838</assay>
                <assay>GSM320846</assay>
                <assay>GSM320850</assay>
                <assay>GSM320842</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g1">
                <name>'treated with 30 nM Paclitaxel' vs 'untreated'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g1">
                <name>'treated with 30 nM Paclitaxel' vs 'vehicle'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g3_g2">
                <name>'treated with 30 nM Paclitaxel and 1 micromolar Targretin' vs 'untreated'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g4_g2">
                <name>'treated with 30 nM Paclitaxel and 1 micromolar Targretin' vs 'vehicle'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
