---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-44946/E-GEOD-44946-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-44946/E-GEOD-44946-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-44946/E-GEOD-44946-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="BRD7552; 6 hour">
                <assay>GSM1094291</assay>
                <assay>GSM1094289</assay>
                <assay>GSM1094290</assay>
            </assay_group>
            <assay_group id="g2" label="BRD7552; 72 hour">
                <assay>GSM1094293</assay>
                <assay>GSM1094294</assay>
                <assay>GSM1094292</assay>
            </assay_group>
            <assay_group id="g3" label="DMSO; ">
                <assay>GSM1094286</assay>
                <assay>GSM1094288</assay>
                <assay>GSM1094287</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g1">
                <name>'BRD7552' at '6 hour' vs 'DMSO'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g3_g2">
                <name>'BRD7552' at '72 hour' vs 'DMSO'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
