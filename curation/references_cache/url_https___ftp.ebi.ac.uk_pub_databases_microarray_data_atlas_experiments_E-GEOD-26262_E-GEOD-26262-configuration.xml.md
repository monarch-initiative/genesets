---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-26262/E-GEOD-26262-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-26262/E-GEOD-26262-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-26262/E-GEOD-26262-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-37</array_design>
        <assay_groups>
            <assay_group id="g1" label="Pin1 knockout">
                <assay>GSM645038</assay>
                <assay>GSM645040</assay>
                <assay>GSM645039</assay>
            </assay_group>
            <assay_group id="g2" label="control">
                <assay>GSM645043</assay>
                <assay>GSM645042</assay>
                <assay>GSM645041</assay>
            </assay_group>
            <assay_group id="g3" label="mutant-p53 knockout">
                <assay>GSM645046</assay>
                <assay>GSM645044</assay>
                <assay>GSM645045</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1">
                <name>'Pin1 knockout' vs 'control'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g2_g3">
                <name>'mutant-p53 knockout' vs 'control'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
