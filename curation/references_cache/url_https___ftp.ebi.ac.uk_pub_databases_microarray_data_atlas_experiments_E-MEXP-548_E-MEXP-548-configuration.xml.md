---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-548/E-MEXP-548-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-548/E-MEXP-548-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-548/E-MEXP-548-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>
<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-33</array_design>
        <assay_groups>
            <assay_group id="g1" label="mock control">
                <assay>H_mock-transfected_b</assay>
                <assay>H_mock-transfected_a</assay>
                <assay>H_mock-transfected_c</assay>
            </assay_group>
            <assay_group id="g2" label="IMP(1,3)B siRNA">
                <assay>H_IMP_1-3_B_c</assay>
                <assay>H_IMP_1-3_B_a</assay>
                <assay>H_IMP_1-3_B_b</assay>
            </assay_group>
            <assay_group id="g3" label="IMP(1,3)A siRNA">
                <assay>H_IMP_1-3_A_c</assay>
                <assay>H_IMP_1-3_A_b</assay>
                <assay>H_IMP_1-3_A_a</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'IMP(1,3)B siRNA' vs 'mock control'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g1_g3">
                <name>'IMP(1,3)A siRNA' vs 'mock control'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
