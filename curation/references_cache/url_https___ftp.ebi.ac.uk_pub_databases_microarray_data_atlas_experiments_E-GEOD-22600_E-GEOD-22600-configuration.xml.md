---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-22600/E-GEOD-22600-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-22600/E-GEOD-22600-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-22600/E-GEOD-22600-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="estrogen; negative">
                <assay>GSM560770</assay>
                <assay>GSM560763</assay>
                <assay>GSM560769</assay>
                <assay>GSM560762</assay>
            </assay_group>
            <assay_group id="g2" label="estrogen; positive">
                <assay>GSM560760</assay>
                <assay>GSM560772</assay>
                <assay>GSM560764</assay>
                <assay>GSM560765</assay>
            </assay_group>
            <assay_group id="g3" label="placebo; negative">
                <assay>GSM560767</assay>
                <assay>GSM560761</assay>
                <assay>GSM560766</assay>
                <assay>GSM560768</assay>
            </assay_group>
            <assay_group id="g4" label="placebo; positive">
                <assay>GSM560771</assay>
                <assay>GSM560774</assay>
                <assay>GSM560773</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g4_g2">
                <name>'estrogen' vs 'placebo' in 'estrogen receptor positive'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g3_g1">
                <name>'estrogen' vs 'placebo' in 'estrogen receptor negative'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
