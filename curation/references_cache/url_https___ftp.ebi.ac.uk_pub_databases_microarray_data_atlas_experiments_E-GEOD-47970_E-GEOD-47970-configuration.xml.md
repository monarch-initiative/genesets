---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-47970/E-GEOD-47970-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-47970/E-GEOD-47970-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-47970/E-GEOD-47970-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="100 micromolar; 24 hour; EMD">
                <assay>GSM1163917</assay>
                <assay>GSM1163929</assay>
                <assay>GSM1163923</assay>
            </assay_group>
            <assay_group id="g2" label="100 micromolar; 72 hour; EMD">
                <assay>GSM1163920</assay>
                <assay>GSM1163926</assay>
                <assay>GSM1163932</assay>
            </assay_group>
            <assay_group id="g3" label="24 hour; 30 micromolar; EMD">
                <assay>GSM1163928</assay>
                <assay>GSM1163922</assay>
                <assay>GSM1163916</assay>
            </assay_group>
            <assay_group id="g4" label="24 hour; DMSO">
                <assay>GSM1163927</assay>
                <assay>GSM1163921</assay>
                <assay>GSM1163915</assay>
            </assay_group>
            <assay_group id="g5" label="30 micromolar; 72 hour; EMD">
                <assay>GSM1163919</assay>
                <assay>GSM1163925</assay>
                <assay>GSM1163931</assay>
            </assay_group>
            <assay_group id="g6" label="72 hour; DMSO">
                <assay>GSM1163930</assay>
                <assay>GSM1163918</assay>
                <assay>GSM1163924</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g4_g3">
                <name>'EMD; 30 micromolar' vs 'DMSO' at '24 hour'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g6_g5">
                <name>'EMD; 30 micromolar' vs 'DMSO' at '72 hour'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
            <contrast id="g4_g1">
                <name>'EMD; 100 micromolar' vs 'DMSO' at '24 hour'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g6_g2">
                <name>'EMD; 100 micromolar' vs 'DMSO' at '72 hour'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
