---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7372/E-MTAB-7372-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7372/E-MTAB-7372-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7372/E-MTAB-7372-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="TCF4 knockdown by siRNA">
                <assay>ERR2983230</assay>
                <assay>ERR2983232</assay>
                <assay>ERR2983231</assay>
            </assay_group>
            <assay_group id="g2" label="scrambled siRNA">
                <assay>ERR2983226</assay>
                <assay>ERR2983225</assay>
                <assay>ERR2983224</assay>
            </assay_group>
            <assay_group id="g3" label="wild type genotype">
                <assay>ERR2983229</assay>
                <assay>ERR2983227</assay>
                <assay>ERR2983228</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1" cttv_primary="0">
                <name>'TCF4 knockdown by siRNA' vs 'scrambled siRNA'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g3_g1" cttv_primary="0">
                <name>'TCF4 knockdown by siRNA' vs 'wild type genotype'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
