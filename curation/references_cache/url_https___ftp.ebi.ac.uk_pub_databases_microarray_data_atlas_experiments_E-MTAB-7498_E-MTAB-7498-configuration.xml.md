---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7498/E-MTAB-7498-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7498/E-MTAB-7498-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7498/E-MTAB-7498-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="CRISPR/Cas9 mediated PHF3 knockout">
                <assay>ERR2985147</assay>
                <assay>ERR2985148</assay>
                <assay>ERR2985149</assay>
            </assay_group>
            <assay_group id="g2" label="CRISPR/Cas9 mediated PHF3ΔSPOC mutation">
                <assay>ERR2985146</assay>
                <assay>ERR2985144</assay>
                <assay>ERR2985145</assay>
            </assay_group>
            <assay_group id="g3" label="wild type genotype">
                <assay>ERR2985150</assay>
                <assay>ERR2985152</assay>
                <assay>ERR2985151</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g1" cttv_primary="0">
                <name>'CRISPR/Cas9 mediated PHF3 knockout' vs 'wild type genotype'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g3_g2" cttv_primary="0">
                <name>'CRISPR/Cas9 mediated PHF3ΔSPOC mutation' vs 'wild type genotype'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
