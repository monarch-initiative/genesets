---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-56026/E-GEOD-56026-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-56026/E-GEOD-56026-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-56026/E-GEOD-56026-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="STAT1 siRNA; interferon gamma; 250 micromolar; ">
                <assay>GSM1350718</assay>
                <assay>GSM1350717</assay>
                <assay>GSM1350719</assay>
            </assay_group>
            <assay_group id="g2" label="STAT1 siRNA; none; ; ">
                <assay>GSM1350711</assay>
                <assay>GSM1350713</assay>
                <assay>GSM1350712</assay>
            </assay_group>
            <assay_group id="g3" label="control; interferon gamma; 250 micromolar; ">
                <assay>GSM1350714</assay>
                <assay>GSM1350715</assay>
                <assay>GSM1350716</assay>
            </assay_group>
            <assay_group id="g4" label="control; none; ; ">
                <assay>GSM1350708</assay>
                <assay>GSM1350710</assay>
                <assay>GSM1350709</assay>
            </assay_group>
            <assay_group id="g5" label="; ; ; endometrioid grade 1">
                <!-- This assay group is not involved in any contrasts -->
                <assay>GSM1350738</assay>
                <assay>GSM1350766</assay>
                <assay>GSM1350775</assay>
                <assay>GSM1350761</assay>
                <assay>GSM1350778</assay>
                <assay>GSM1350725</assay>
                <assay>GSM1350769</assay>
                <assay>GSM1350752</assay>
                <assay>GSM1350721</assay>
                <assay>GSM1350734</assay>
                <assay>GSM1350777</assay>
                <assay>GSM1350730</assay>
                <assay>GSM1350776</assay>
                <assay>GSM1350764</assay>
                <assay>GSM1350773</assay>
                <assay>GSM1350748</assay>
                <assay>GSM1350767</assay>
                <assay>GSM1350722</assay>
                <assay>GSM1350760</assay>
                <assay>GSM1350774</assay>
                <assay>GSM1350755</assay>
                <assay>GSM1350750</assay>
            </assay_group>
            <assay_group id="g6" label="; ; ; endometrioid grade 2">
                <!-- This assay group is not involved in any contrasts -->
                <assay>GSM1350735</assay>
                <assay>GSM1350768</assay>
                <assay>GSM1350744</assay>
                <assay>GSM1350749</assay>
                <assay>GSM1350733</assay>
                <assay>GSM1350782</assay>
                <assay>GSM1350771</assay>
                <assay>GSM1350754</assay>
                <assay>GSM1350753</assay>
                <assay>GSM1350780</assay>
                <assay>GSM1350745</assay>
                <assay>GSM1350723</assay>
                <assay>GSM1350746</assay>
                <assay>GSM1350720</assay>
                <assay>GSM1350758</assay>
                <assay>GSM1350737</assay>
                <assay>GSM1350740</assay>
                <assay>GSM1350765</assay>
            </assay_group>
            <assay_group id="g7" label="; ; ; endometrioid grade 3">
                <!-- This assay group is not involved in any contrasts -->
                <assay>GSM1350724</assay>
                <assay>GSM1350772</assay>
                <assay>GSM1350743</assay>
                <assay>GSM1350731</assay>
                <assay>GSM1350779</assay>
                <assay>GSM1350759</assay>
                <assay>GSM1350736</assay>
                <assay>GSM1350757</assay>
                <assay>GSM1350732</assay>
                <assay>GSM1350756</assay>
                <assay>GSM1350726</assay>
            </assay_group>
            <assay_group id="g8" label="; ; ; serous papillary endometrial cancer">
                <!-- This assay group is not involved in any contrasts -->
                <assay>GSM1350751</assay>
                <assay>GSM1350742</assay>
                <assay>GSM1350729</assay>
                <assay>GSM1350763</assay>
                <assay>GSM1350770</assay>
                <assay>GSM1350739</assay>
                <assay>GSM1350781</assay>
                <assay>GSM1350727</assay>
                <assay>GSM1350762</assay>
                <assay>GSM1350728</assay>
                <assay>GSM1350747</assay>
                <assay>GSM1350741</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1">
                <name>'STAT1 siRNA; interferon gamma; 250 micromolar' vs 'STAT1 siRNA; none; '</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g3_g1">
                <name>'STAT1 siRNA; interferon gamma; 250 micromolar' vs 'control; interferon gamma; 250 micromolar'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g2">
                <name>'STAT1 siRNA; none; ' vs 'control; none; '</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g4_g3">
                <name>'control; interferon gamma; 250 micromolar' vs 'control; none; '</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g4_g1">
                <name>'STAT1 siRNA; interferon gamma; 250 micromolar' vs 'control; none; '</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
