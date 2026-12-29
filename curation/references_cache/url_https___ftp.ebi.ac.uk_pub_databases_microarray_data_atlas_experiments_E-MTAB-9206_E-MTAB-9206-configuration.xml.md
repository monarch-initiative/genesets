---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-9206/E-MTAB-9206-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-9206/E-MTAB-9206-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-9206/E-MTAB-9206-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="ELP3 shRNA">
                <assay>ERR4231009</assay>
                <assay>ERR4231007</assay>
                <assay>ERR4231008</assay>
            </assay_group>
            <assay_group id="g2" label="scrambled shRNA">
                <assay>ERR4231005</assay>
                <assay>ERR4231006</assay>
                <assay>ERR4231004</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1" cttv_primary="0">
                <name>'ELP3 shRNA' vs 'scrambled shRNA'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
