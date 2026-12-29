---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-22030/E-GEOD-22030-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-22030/E-GEOD-22030-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-22030/E-GEOD-22030-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AGIL-28</array_design>
        <assay_groups>
            <assay_group id="g1" label="none; control">
                <assay>GSM547659</assay>
                <assay>GSM547663</assay>
                <assay>GSM547667</assay>
            </assay_group>
            <assay_group id="g2" label="none; overexpression of HO-1">
                <assay>GSM547669</assay>
                <assay>GSM547661</assay>
                <assay>GSM547665</assay>
            </assay_group>
            <assay_group id="g3" label="tumor necrosis factor; 30 nanogram per milliliter; control">
                <assay>GSM547664</assay>
                <assay>GSM547668</assay>
                <assay>GSM547660</assay>
            </assay_group>
            <assay_group id="g4" label="tumor necrosis factor; 30 nanogram per milliliter; overexpression of HO-1">
                <assay>GSM547662</assay>
                <assay>GSM547670</assay>
                <assay>GSM547666</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g4">
                <name>'overexpression of HO-1' vs 'control' in '30 nanogram per milliliter; tumor necrosis factor'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g1_g2">
                <name>'overexpression of HO-1' vs 'control' in '0 nanogram per milliliter; tumor necrosis factor'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
