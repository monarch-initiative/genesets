---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-50693/E-GEOD-50693-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-50693/E-GEOD-50693-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-50693/E-GEOD-50693-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-37</array_design>
        <assay_groups>
            <assay_group id="g1" label="0 hour; ">
                <assay>GSM1226525</assay>
                <assay>GSM1226522</assay>
                <assay>GSM1226524</assay>
                <assay>GSM1226523</assay>
            </assay_group>
            <assay_group id="g2" label="24 hour; estradiol">
                <assay>GSM1226540</assay>
                <assay>GSM1226538</assay>
                <assay>GSM1226541</assay>
                <assay>GSM1226539</assay>
            </assay_group>
            <assay_group id="g3" label="24 hour; vehicle">
                <assay>GSM1226535</assay>
                <assay>GSM1226537</assay>
                <assay>GSM1226536</assay>
                <assay>GSM1226534</assay>
            </assay_group>
            <assay_group id="g4" label="3 hour; estradiol">
                <assay>GSM1226530</assay>
                <assay>GSM1226532</assay>
                <assay>GSM1226533</assay>
                <assay>GSM1226531</assay>
            </assay_group>
            <assay_group id="g5" label="3 hour; vehicle">
                <assay>GSM1226526</assay>
                <assay>GSM1226529</assay>
                <assay>GSM1226527</assay>
                <assay>GSM1226528</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g4">
                <name>'estradiol' at '3 hour' vs '0 hour'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g5_g4">
                <name>'estradiol' at '3 hour' vs 'vehicle' at '3 hour'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g1_g2">
                <name>'estradiol' at '24 hour' vs '0 hour'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g3_g2">
                <name>'estradiol' at '24 hour' vs 'vehicle' at '24 hour'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
