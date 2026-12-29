---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-11306/E-MTAB-11306-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-11306/E-MTAB-11306-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-11306/E-MTAB-11306-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="rs2280381 region knockout">
                <assay>ERR7987172</assay>
                <assay>ERR7987174</assay>
                <assay>ERR7987173</assay>
            </assay_group>
            <assay_group id="g2" label="wild type genotype">
                <assay>ERR7987175</assay>
                <assay>ERR7987176</assay>
                <assay>ERR7987177</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1" cttv_primary="0">
                <name>'rs2280381 region knockout' vs 'wild type genotype'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
