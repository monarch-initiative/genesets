---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-8597/E-GEOD-8597-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-8597/E-GEOD-8597-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-8597/E-GEOD-8597-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>
<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="17beta-estradiol; DMSO control">
                <assay>MCF7_E2_24h_rep3</assay>
                <assay>MCF7_E2_24h_rep1</assay>
                <assay>MCF7_E2_24h_rep4</assay>
                <assay>MCF7_E2_24h_rep2</assay>
            </assay_group>
            <assay_group id="g2" label="control (ethanol vehicle); DMSO control">
                <assay>MCF7_EtOH_24h_rep2</assay>
                <assay>MCF7_EtOH_24h_rep1</assay>
                <assay>MCF7_EtOH_24h_rep4</assay>
                <assay>MCF7_EtOH_24h_rep3</assay>
            </assay_group>
            <assay_group id="g3" label="17beta-estradiol; cycloheximide">
                <assay>MCF7_CHX_E2_24h_rep4</assay>
                <assay>MCF7_CHX_E2_24h_rep1</assay>
                <assay>MCF7_CHX_E2_24h_rep2</assay>
                <assay>MCF7_CHX_E2_24h_rep3</assay>
            </assay_group>
            <assay_group id="g4" label="control (ethanol vehicle); cycloheximide">
                <assay>MCF7_CHX_EtOH_24h_rep2</assay>
                <assay>MCF7_CHX_EtOH_24h_rep4</assay>
                <assay>MCF7_CHX_EtOH_24h_rep3</assay>
                <assay>MCF7_CHX_EtOH_24h_rep1</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1">
                <name>'DMSO control; 17beta-estradiol' vs 'DMSO control; control (ethanol vehicle)'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g1_g3">
                <name>'cycloheximide; 17beta-estradiol' vs 'DMSO control; 17beta-estradiol'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g2_g4">
                <name>'cycloheximide; control (ethanol vehicle)' vs 'DMSO control; control (ethanol vehicle)'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g4_g3">
                <name>'cycloheximide; 17beta-estradiol' vs 'cycloheximide; control (ethanol vehicle)'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
