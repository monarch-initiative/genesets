---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5243/E-MTAB-5243-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5243/E-MTAB-5243-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5243/E-MTAB-5243-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="ZEB1 knockout">
                <assay>ERR1735869</assay>
                <assay>ERR1735867</assay>
                <assay>ERR1735868</assay>
            </assay_group>
            <assay_group id="g2" label="wild type">
                <assay>ERR1735864</assay>
                <assay>ERR1735866</assay>
                <assay>ERR1735865</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1" cttv_primary="0">
                <name>'ZEB1 knockout' vs 'wild type'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
