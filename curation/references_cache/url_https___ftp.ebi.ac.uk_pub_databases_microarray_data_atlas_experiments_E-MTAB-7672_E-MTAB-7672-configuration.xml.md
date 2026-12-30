---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7672/E-MTAB-7672-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7672/E-MTAB-7672-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7672/E-MTAB-7672-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-141</array_design>
        <assay_groups>
            <assay_group id="g1" label="CD8 H-Ras V12">
                <assay>13.CD8_H-Ras_V12_1_HuGene-1_0-st-v1</assay>
                <assay>14.CD8_H-Ras_V12_2_HuGene-1_0-st-v1</assay>
                <assay>15.CD8_H-Ras_V12_3_HuGene-1_0-st-v1</assay>
            </assay_group>
            <assay_group id="g2" label="H-RAS V12">
                <assay>4.H-Ras_V12_1_HuGene-1_0-st-v1</assay>
                <assay>5.H-Ras_V12_2_HuGene-1_0-st-v1</assay>
                <assay>6.H-Ras_V12_3_HuGene-1_0-st-v1</assay>
            </assay_group>
            <assay_group id="g3" label="KDEL H-Ras V12">
                <assay>16.KDEL_H-Ras_V12_1_HuGene-1_0-st-v1</assay>
                <assay>18.KDEL_H-Ras_V12_3_HuGene-1_0-st-v1</assay>
                <assay>17.KDEL_H-Ras_V12_2_HuGene-1_0-st-v1</assay>
            </assay_group>
            <assay_group id="g4" label="LCK H-Ras V12">
                <assay>11.LCK_H-Ras_V12_2_HuGene-1_0-st-v1</assay>
                <assay>10.LCK_H-Ras_V12_1_HuGene-1_0-st-v1</assay>
                <assay>12.LCK_H-Ras_V12_3_HuGene-1_0-st-v1</assay>
            </assay_group>
            <assay_group id="g5" label="M1 H-Ras V12">
                <assay>8.M1_H-Ras_V12_2_HuGene-1_0-st-v1</assay>
                <assay>9.M1_H-Ras_V12_3_HuGene-1_0-st-v1</assay>
                <assay>7.M1_H-Ras_V12_1_HuGene-1_0-st-v1</assay>
            </assay_group>
            <assay_group id="g6" label="pCEFL empty vector">
                <assay>3.pCEFL3_HuGene-1_0-st-v1</assay>
                <assay>1.pCEFL1_HuGene-1_0-st-v1</assay>
                <assay>2.pCEFL2_HuGene-1_0-st-v1</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g6_g1" cttv_primary="0">
                <name>'CD8 H-Ras V12' vs 'pCEFL empty vector'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g6_g2" cttv_primary="0">
                <name>'H-RAS V12' vs 'pCEFL empty vector'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g6_g3" cttv_primary="0">
                <name>'KDEL H-Ras V12' vs 'pCEFL empty vector'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g6_g4" cttv_primary="0">
                <name>'LCK H-Ras V12' vs 'pCEFL empty vector'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g6_g5" cttv_primary="0">
                <name>'M1 H-Ras V12' vs 'pCEFL empty vector'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
