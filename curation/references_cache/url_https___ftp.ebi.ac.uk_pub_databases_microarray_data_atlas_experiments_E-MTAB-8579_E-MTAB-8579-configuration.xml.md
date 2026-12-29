---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8579/E-MTAB-8579-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8579/E-MTAB-8579-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8579/E-MTAB-8579-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="ERBB2 siRNA">
                <assay>ERR3727212</assay>
                <assay>ERR3727210</assay>
                <assay>ERR3727211</assay>
            </assay_group>
            <assay_group id="g2" label="scrambled siRNA">
                <assay>ERR3727213</assay>
                <assay>ERR3727215</assay>
                <assay>ERR3727214</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1" cttv_primary="0">
                <name>'ERBB2 siRNA' vs 'scrambled siRNA'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
