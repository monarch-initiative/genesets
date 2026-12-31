---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-1913/E-MEXP-1913-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-1913/E-MEXP-1913-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-1913/E-MEXP-1913-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-33</array_design>
        <assay_groups>
            <assay_group id="g1" label="control">
                <assay>H_A_mock 2-67_2. Negative control</assay>
                <assay>H_A_mock 2-67_3. Negative control</assay>
                <assay>H_A_mock 2-67_1. Negative control</assay>
            </assay_group>
            <assay_group id="g2" label="high Abeta42, low Abeta40 levels">
                <assay>H_A_C99I45F 4-13</assay>
                <assay>H_A_C99I45F 4-17</assay>
                <assay>H_A_C99I45F 4-25a</assay>
            </assay_group>
            <assay_group id="g3" label="low Abeta42, high Abeta40 levels">
                <assay>H_A_C99V50F 5-43</assay>
                <assay>H_A_C99V50F 4-52</assay>
                <assay>H_A_C99V50F 5-59a</assay>
            </assay_group>
            <assay_group id="g4" label="medium Abeta42 and Abeta40 levels">
                <assay>H_A_C99WT 4-2</assay>
                <assay>H_A_C99WT 5-12</assay>
                <assay>H_A_C99WT 5-23</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'high Abeta42, low Abeta40 levels' vs 'control' on 'Affymetrix HG-U133A array'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g1_g3">
                <name>'low Abeta42, high Abeta40 levels' vs 'control' on 'Affymetrix HG-U133A array'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g1_g4">
                <name>'medium Abeta42 and Abeta40 levels' vs 'control' on 'Affymetrix HG-U133A array'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
    <analytics>
        <array_design>A-AFFY-34</array_design>
        <assay_groups>
            <assay_group id="g5" label="control">
                <assay>H_B_mock 2-67_2. Negative control</assay>
                <assay>H_B_mock 2-67_1. Negative control</assay>
                <assay>H_B_mock 2-67_3. Negative control</assay>
            </assay_group>
            <assay_group id="g6" label="high Abeta42, low Abeta40 levels">
                <assay>H_B_C99I45F 4-25a</assay>
                <assay>H_B_C99I45F 4-13</assay>
                <assay>H_B_C99I45F 4-17</assay>
            </assay_group>
            <assay_group id="g7" label="low Abeta42, high Abeta40 levels">
                <assay>H_B_C99V50F 5-43</assay>
                <assay>H_B_C99V50F 4-52</assay>
                <assay>H_B_C99V50F 5-59a</assay>
            </assay_group>
            <assay_group id="g8" label="medium Abeta42 and Abeta40 levels">
                <assay>H_B_C99WT 4-2</assay>
                <assay>H_B_C99WT 5-12</assay>
                <assay>H_B_C99WT 5-23</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g5_g6">
                <name>'high Abeta42, low Abeta40 levels' vs 'control' on 'Affymetrix HG-U133B array'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
            </contrast>
            <contrast id="g5_g7">
                <name>'low Abeta42, high Abeta40 levels' vs 'control' on 'Affymetrix HG-U133B array'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g7</test_assay_group>
            </contrast>
            <contrast id="g5_g8">
                <name>'medium Abeta42 and Abeta40 levels' vs 'control' on 'Affymetrix HG-U133B array'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g8</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
