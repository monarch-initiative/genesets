---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-7835/E-GEOD-7835-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-7835/E-GEOD-7835-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-7835/E-GEOD-7835-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="control; none">
                <assay>No_DFO_control 2</assay>
                <assay>No_DFO_control 3</assay>
                <assay>No_DFO_control 1</assay>
            </assay_group>
            <assay_group id="g2" label="deferoxamine; 1 micromolar polyamide 1">
                <assay>Polyamide 3</assay>
                <assay>Polyamide 1</assay>
                <assay>Polyamide 2</assay>
            </assay_group>
            <assay_group id="g3" label="deferoxamine; 100 nanomolar echinomycin">
                <assay>Ech 3</assay>
                <assay>Ech 1</assay>
                <assay>Ech 2</assay>
            </assay_group>
            <assay_group id="g4" label="deferoxamine; HIF-1a siRNA">
                <assay>siRNA 1</assay>
                <assay>siRNA 3</assay>
                <assay>siRNA 2</assay>
            </assay_group>
            <assay_group id="g5" label="deferoxamine; none">
                <assay>Control 1</assay>
                <assay>Control 2</assay>
                <assay>Control 3</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g5">
                <name>'deferoxamine; none' vs 'control; none'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
            <contrast id="g5_g2">
                <name>'deferoxamine; 1 micromolar polyamide 1' vs 'deferoxamine; none'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g5_g3">
                <name>'deferoxamine; 100 nanomolar echinomycin' vs 'deferoxamine; none'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g5_g4">
                <name>'deferoxamine; HIF-1a siRNA' vs 'deferoxamine; none'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
