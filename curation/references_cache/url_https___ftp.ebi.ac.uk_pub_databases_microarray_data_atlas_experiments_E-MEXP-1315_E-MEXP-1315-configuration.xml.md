---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-1315/E-MEXP-1315-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-1315/E-MEXP-1315-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-1315/E-MEXP-1315-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>
<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="scrambled control">
                <assay>H_SAMPLECntlA1</assay>
                <assay>H_SAMPLECntlA2</assay>
                <assay>H_SAMPLECntlA3</assay>
            </assay_group>
            <assay_group id="g2" label="APE1 RNAi">
                <assay>H_SAMPLEAPE1B3</assay>
                <assay>H_SAMPLEAPE1B2</assay>
                <assay>H_SAMPLEAPE1B1</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'APE1 RNAi' vs 'scrambled control'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
