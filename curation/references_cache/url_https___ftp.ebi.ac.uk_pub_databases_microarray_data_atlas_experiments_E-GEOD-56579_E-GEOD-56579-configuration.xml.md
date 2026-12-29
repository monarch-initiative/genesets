---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-56579/E-GEOD-56579-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-56579/E-GEOD-56579-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-56579/E-GEOD-56579-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AGIL-28</array_design>
        <assay_groups>
            <assay_group id="g1" label="DMSO">
                <assay>GSM1364211</assay>
                <assay>GSM1364212</assay>
                <assay>GSM1364213</assay>
                <assay>GSM1364214</assay>
            </assay_group>
            <assay_group id="g2" label="ETP-45658">
                <assay>GSM1364218</assay>
                <assay>GSM1364215</assay>
                <assay>GSM1364216</assay>
                <assay>GSM1364217</assay>
            </assay_group>
            <assay_group id="g3" label="PI-103">
                <assay>GSM1364221</assay>
                <assay>GSM1364220</assay>
                <assay>GSM1364222</assay>
                <assay>GSM1364219</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'ETP-45658' vs 'DMSO'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g1_g3">
                <name>'PI-103' vs 'DMSO'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
