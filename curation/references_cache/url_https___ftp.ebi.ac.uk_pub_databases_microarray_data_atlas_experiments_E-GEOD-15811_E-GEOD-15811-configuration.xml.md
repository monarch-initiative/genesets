---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-15811/E-GEOD-15811-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-15811/E-GEOD-15811-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-15811/E-GEOD-15811-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="MIG control">
                <assay>GSM397303</assay>
                <assay>GSM397307</assay>
                <assay>GSM397311</assay>
            </assay_group>
            <assay_group id="g2" label="expression of BCR/ABL1">
                <assay>GSM397312</assay>
                <assay>GSM397308</assay>
                <assay>GSM397304</assay>
            </assay_group>
            <assay_group id="g3" label="expression of BCR/FGFR1">
                <assay>GSM397302</assay>
                <assay>GSM397310</assay>
                <assay>GSM397306</assay>
            </assay_group>
            <assay_group id="g4" label="expression of ZMYM2/FGFR1">
                <assay>GSM397313</assay>
                <assay>GSM397305</assay>
                <assay>GSM397309</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g4">
                <name>'expression of ZMYM2/FGFR1' vs 'MIG control'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g1_g3">
                <name>'expression of BCR/FGFR1' vs 'MIG control'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g1_g2">
                <name>'expression of BCR/ABL1' vs 'MIG control'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
