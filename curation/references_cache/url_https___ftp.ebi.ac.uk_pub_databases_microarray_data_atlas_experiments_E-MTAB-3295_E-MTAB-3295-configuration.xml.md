---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-3295/E-MTAB-3295-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-3295/E-MTAB-3295-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-3295/E-MTAB-3295-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-141</array_design>
        <assay_groups>
            <assay_group id="g1" label="Control siRNA">
                <assay>MC1_190712</assay>
                <assay>MC4_190712</assay>
                <assay>MC7_190712</assay>
            </assay_group>
            <assay_group id="g2" label="CtBP1 siRNA">
                <assay>MC2_190712</assay>
                <assay>MC8_190712</assay>
                <assay>MC5_190712</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2" cttv_primary="0">
                <name>'CtBP1 siRNA' vs 'Control siRNA'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
