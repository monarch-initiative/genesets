---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-16238/E-GEOD-16238-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-16238/E-GEOD-16238-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-16238/E-GEOD-16238-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="SK-MES-1; anti-Evi1 siRNA knockdown">
                <assay>GSM408950</assay>
                <assay>GSM408951</assay>
                <assay>GSM408952</assay>
            </assay_group>
            <assay_group id="g2" label="SK-MES-1; control">
                <assay>GSM408953</assay>
                <assay>GSM408954</assay>
                <assay>GSM408955</assay>
            </assay_group>
            <assay_group id="g3" label="TF-1; anti-Evi1 siRNA knockdown">
                <assay>GSM408957</assay>
                <assay>GSM408958</assay>
                <assay>GSM408956</assay>
            </assay_group>
            <assay_group id="g4" label="TF-1; control">
                <assay>GSM408959</assay>
                <assay>GSM408960</assay>
                <assay>GSM408961</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1">
                <name>'anti-Evi1 siRNA knockdown' vs 'control' in 'SK-MES-1'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g3">
                <name>'anti-Evi1 siRNA knockdown' vs 'control' in 'TF-1'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
