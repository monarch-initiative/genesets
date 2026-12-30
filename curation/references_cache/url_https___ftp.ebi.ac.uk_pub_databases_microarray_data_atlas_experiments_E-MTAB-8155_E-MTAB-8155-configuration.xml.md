---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8155/E-MTAB-8155-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8155/E-MTAB-8155-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8155/E-MTAB-8155-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="NTV; 20 day">
                <assay>NTV20d_03</assay>
                <assay>NTV20d_01</assay>
                <assay>NTV20d_02</assay>
            </assay_group>
            <assay_group id="g2" label="NTV; 40 day">
                <assay>NTV40d_02</assay>
                <assay>NTV40d_03</assay>
                <assay>NTV40d_01</assay>
            </assay_group>
            <assay_group id="g3" label="cigarette smoke; 20 day">
                <assay>3R4F20d_02</assay>
                <assay>3R4F20d_03</assay>
                <assay>3R4F20d_01</assay>
            </assay_group>
            <assay_group id="g4" label="cigarette smoke; 30 day">
                <assay>3R4F30d_01</assay>
                <assay>3R4F30d_03</assay>
                <assay>3R4F30d_02</assay>
            </assay_group>
            <assay_group id="g5" label="cigarette smoke; 40 day">
                <assay>3R4F40d_03</assay>
                <assay>3R4F40d_01</assay>
                <assay>3R4F40d_02</assay>
            </assay_group>
            <assay_group id="g6" label="cigarette smoke_NTV switch; 30 day">
                <assay>3R4F20d_NTV10d_02</assay>
                <assay>3R4F20d_NTV10d_03</assay>
                <assay>3R4F20d_NTV10d_01</assay>
            </assay_group>
            <assay_group id="g7" label="cigarette smoke_NTV switch; 40 day">
                <assay>3R4F20d_NTV20d_03</assay>
                <assay>3R4F20d_NTV20d_02</assay>
                <assay>3R4F20d_NTV20d_01</assay>
            </assay_group>
            <assay_group id="g8" label="cigarette smoke_stop exposure; 30 day">
                <assay>3R4F20d_SS10d_01</assay>
                <assay>3R4F20d_SS10d_03</assay>
                <assay>3R4F20d_SS10d_02</assay>
            </assay_group>
            <assay_group id="g9" label="cigarette smoke_stop exposure; 40 day">
                <assay>3R4F20d_SS20d_01</assay>
                <assay>3R4F20d_SS20d_02</assay>
                <assay>3R4F20d_SS20d_03</assay>
            </assay_group>
            <assay_group id="g10" label="control; 1 day">
                <assay>NTV1d_02</assay>
                <assay>NT1d_01</assay>
                <assay>3R4F1d_02</assay>
                <assay>NTV1d_01</assay>
                <assay>3R4F1d_01</assay>
                <assay>NTV1d_03</assay>
                <assay>3R4F1d_03</assay>
                <assay>NT1d_03</assay>
                <assay>NT1d_02</assay>
            </assay_group>
            <assay_group id="g11" label="control; 20 day">
                <assay>NT20d_02</assay>
                <assay>NT20d_03</assay>
                <assay>NT20d_01</assay>
            </assay_group>
            <assay_group id="g12" label="control; 30 day">
                <assay>NT30d_02</assay>
                <assay>NT30d_01</assay>
                <assay>NT30d_03</assay>
            </assay_group>
            <assay_group id="g13" label="control; 40 day">
                <assay>NT40d_03</assay>
                <assay>NT40d_02</assay>
                <assay>NT40d_01</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g11_g1">
                <name>'NTV' vs 'control' at '20 day'</name>
                <reference_assay_group>g11</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g13_g2">
                <name>'NTV' vs 'control' at '40 day'</name>
                <reference_assay_group>g13</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g11_g3">
                <name>'cigarette smoke' vs 'control' at '20 day'</name>
                <reference_assay_group>g11</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g12_g4">
                <name>'cigarette smoke' vs 'control' at '30 day'</name>
                <reference_assay_group>g12</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g13_g5">
                <name>'cigarette smoke' vs 'control' at '40 day'</name>
                <reference_assay_group>g13</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
            <contrast id="g12_g6">
                <name>'cigarette smoke_NTV switch' vs 'control' at '30 day'</name>
                <reference_assay_group>g12</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
            </contrast>
            <contrast id="g13_g7">
                <name>'cigarette smoke_NTV switch' vs 'control' at '40 day'</name>
                <reference_assay_group>g13</reference_assay_group>
                <test_assay_group>g7</test_assay_group>
            </contrast>
            <contrast id="g12_g8">
                <name>'cigarette smoke_stop exposure' vs 'control' at '30 day'</name>
                <reference_assay_group>g12</reference_assay_group>
                <test_assay_group>g8</test_assay_group>
            </contrast>
            <contrast id="g13_g9">
                <name>'cigarette smoke_stop exposure' vs 'control' at '40 day'</name>
                <reference_assay_group>g13</reference_assay_group>
                <test_assay_group>g9</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
