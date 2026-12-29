---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-3021/E-MTAB-3021-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-3021/E-MTAB-3021-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-3021/E-MTAB-3021-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="PRPF8">
                <assay>ERR657781</assay>
                <assay>ERR657782</assay>
                <assay>ERR657783</assay>
                <assay>ERR657784</assay>
            </assay_group>
            <assay_group id="g2" label="control">
                <assay>ERR657786</assay>
                <assay>ERR657785</assay>
                <assay>ERR657787</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1" cttv_primary="0">
                <name>'PRPF8' vs 'control'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
