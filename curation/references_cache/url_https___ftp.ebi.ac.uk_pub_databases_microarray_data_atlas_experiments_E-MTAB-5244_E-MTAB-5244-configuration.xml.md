---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5244/E-MTAB-5244-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5244/E-MTAB-5244-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5244/E-MTAB-5244-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="Snai1 knockout">
                <assay>ERR1736469</assay>
                <assay>ERR1736468</assay>
                <assay>ERR1736470</assay>
            </assay_group>
            <assay_group id="g2" label="wild type">
                <assay>ERR1736466</assay>
                <assay>ERR1736465</assay>
                <assay>ERR1736467</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1" cttv_primary="0">
                <name>'Snai1 knockout' vs 'wild type'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
