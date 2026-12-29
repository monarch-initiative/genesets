---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7453/E-MTAB-7453-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7453/E-MTAB-7453-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7453/E-MTAB-7453-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="PLX4720; 1 micromolar">
                <assay>ERR2950744</assay>
                <assay>ERR2950746</assay>
                <assay>ERR2950745</assay>
            </assay_group>
            <assay_group id="g2" label="none">
                <assay>ERR2950741</assay>
                <assay>ERR2950742</assay>
                <assay>ERR2950743</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1" cttv_primary="0">
                <name>'PLX4720; 1 micromolar' vs 'none'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
