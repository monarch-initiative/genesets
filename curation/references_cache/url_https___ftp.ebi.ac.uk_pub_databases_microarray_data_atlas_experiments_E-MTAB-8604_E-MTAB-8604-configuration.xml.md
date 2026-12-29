---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8604/E-MTAB-8604-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8604/E-MTAB-8604-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8604/E-MTAB-8604-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="ALDH18A1 knockdown by shRNA">
                <assay>ERR3770454</assay>
                <assay>ERR3770455</assay>
                <assay>ERR3770458</assay>
                <assay>ERR3770457</assay>
                <assay>ERR3770456</assay>
            </assay_group>
            <assay_group id="g2" label="SQLE knockdown by shRNA">
                <assay>ERR3770466</assay>
                <assay>ERR3770465</assay>
                <assay>ERR3770467</assay>
                <assay>ERR3770464</assay>
                <assay>ERR3770468</assay>
            </assay_group>
            <assay_group id="g3" label="control shRNA">
                <assay>ERR3770462</assay>
                <assay>ERR3770460</assay>
                <assay>ERR3770459</assay>
                <assay>ERR3770463</assay>
                <assay>ERR3770461</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g1" cttv_primary="0">
                <name>'ALDH18A1 knockdown by shRNA' vs 'control shRNA'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g3_g2" cttv_primary="0">
                <name>'SQLE knockdown by shRNA' vs 'control shRNA'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
