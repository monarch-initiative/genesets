---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-44934/E-GEOD-44934-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-44934/E-GEOD-44934-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-44934/E-GEOD-44934-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-141</array_design>
        <assay_groups>
            <assay_group id="g1" label="5-Aza-deoxycytidine; A4573">
                <assay>GSM1094132</assay>
                <assay>GSM1094128</assay>
                <assay>GSM1094130</assay>
            </assay_group>
            <assay_group id="g2" label="5-Aza-deoxycytidine; TC71">
                <assay>GSM1094138</assay>
                <assay>GSM1094142</assay>
                <assay>GSM1094140</assay>
            </assay_group>
            <assay_group id="g3" label="A4573; none">
                <assay>GSM1094127</assay>
                <assay>GSM1094129</assay>
                <assay>GSM1094131</assay>
            </assay_group>
            <assay_group id="g4" label="TC71; none">
                <assay>GSM1094137</assay>
                <assay>GSM1094141</assay>
                <assay>GSM1094139</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g1">
                <name>'5-Aza-deoxycytidine' vs 'none' in 'A4573'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g2">
                <name>'5-Aza-deoxycytidine' vs 'none' in 'TC71'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
