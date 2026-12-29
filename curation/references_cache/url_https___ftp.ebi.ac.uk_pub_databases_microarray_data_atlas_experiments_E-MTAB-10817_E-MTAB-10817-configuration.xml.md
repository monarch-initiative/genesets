---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-10817/E-MTAB-10817-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-10817/E-MTAB-10817-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-10817/E-MTAB-10817-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="SIN1; 50 micromolar">
                <assay>ERR6449733</assay>
                <assay>ERR6449734</assay>
                <assay>ERR6449735</assay>
            </assay_group>
            <assay_group id="g2" label="ladostigil; 5.4 micromolar and SIN1; 50 micromolar">
                <assay>ERR6449738</assay>
                <assay>ERR6449737</assay>
                <assay>ERR6449736</assay>
            </assay_group>
            <assay_group id="g3" label="none">
                <assay>ERR6449732</assay>
                <assay>ERR6449731</assay>
                <assay>ERR6449730</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g1" cttv_primary="0">
                <name>'SIN1; 50 micromolar' vs 'none'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g3_g2" cttv_primary="0">
                <name>'ladostigil; 5.4 micromolar and SIN1; 50 micromolar' vs 'none'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
