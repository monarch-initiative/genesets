---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-4883/E-GEOD-4883-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-4883/E-GEOD-4883-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-4883/E-GEOD-4883-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="control; ">
                <assay>Control 1, Simvastatin is anti-inflammatory in macrophages</assay>
                <assay>Control 3, Simvastatin is anti-inflammatory in macrophages</assay>
                <assay>Control 2, Simvastatin is anti-inflammatory in macrophages</assay>
            </assay_group>
            <assay_group id="g2" label="simvastatin; 12 hour">
                <assay>Simvastatin treated 12h, sample 2, Simvastatin is anti-inflammatory in macrophages</assay>
                <assay>Simvastatin treated 12h, sample 3, Simvastatin is anti-inflammatory in macrophages</assay>
                <assay>Simvastatin treated 12h, sample 1, Simvastatin is anti-inflammatory in macrophages</assay>
            </assay_group>
            <assay_group id="g3" label="simvastatin; 24 hour">
                <assay>Simvastatin treated 24h, sample 2, Simvastatin is anti-inflammatory in macrophages</assay>
                <assay>Simvastatin treated 24h, sample 3, Simvastatin is anti-inflammatory in macrophages</assay>
                <assay>Simvastatin treated 24h, sample 1, Simvastatin is anti-inflammatory in macrophages</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'simvastatin' at '12 hour' vs 'control'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g1_g3">
                <name>'simvastatin' at '24 hour' vs 'control'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
