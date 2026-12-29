---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-36082/E-GEOD-36082-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-36082/E-GEOD-36082-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-36082/E-GEOD-36082-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AGIL-28</array_design>
        <assay_groups>
            <assay_group id="g1" label="expressing LacZ">
                <assay>GSM880856</assay>
                <assay>GSM880854</assay>
                <assay>GSM880855</assay>
            </assay_group>
            <assay_group id="g2" label="expressing ATM shRNA">
                <assay>GSM880857</assay>
                <assay>GSM880858</assay>
                <assay>GSM880859</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'expressing ATM shRNA' vs 'expressing LacZ'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
