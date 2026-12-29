---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-56084/E-GEOD-56084-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-56084/E-GEOD-56084-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-56084/E-GEOD-56084-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="shATAD3A for ATAD3A knockdown">
                <assay>GSM1354786</assay>
                <assay>GSM1354787</assay>
                <assay>GSM1354788</assay>
            </assay_group>
            <assay_group id="g2" label="control">
                <assay>GSM1354784</assay>
                <assay>GSM1354785</assay>
                <assay>GSM1354783</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1">
                <name>'shATAD3A for ATAD3A knockdown' vs 'control'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
