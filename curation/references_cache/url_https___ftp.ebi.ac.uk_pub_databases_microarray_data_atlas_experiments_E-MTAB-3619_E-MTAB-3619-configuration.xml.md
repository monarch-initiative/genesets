---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-3619/E-MTAB-3619-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-3619/E-MTAB-3619-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-3619/E-MTAB-3619-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="(no brct expression) GFP control; UV">
                <assay>UV_ag_3</assay>
                <assay>UV_ax_2</assay>
                <assay>UV_ag_2</assay>
                <assay>UV_ax_1</assay>
            </assay_group>
            <assay_group id="g2" label="(no brct expression) GFP control; none">
                <assay>WT_aa_1</assay>
                <assay>WT_ga_3</assay>
                <assay>WT_ag_2</assay>
                <assay>WT_gx_2</assay>
            </assay_group>
            <assay_group id="g3" label="UV; brct expression">
                <assay>UV_b3_1</assay>
                <assay>UV_b3_2</assay>
                <assay>UV_b4_1</assay>
            </assay_group>
            <assay_group id="g4" label="brct expression; none">
                <assay>WT_b3_2</assay>
                <assay>WT_b1_1</assay>
                <assay>WT_b1_2</assay>
                <assay>WT_b4_1</assay>
                <assay>WT_b3_1</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1">
                <name>'UV' vs 'none' in '(no brct expression) GFP control'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g3">
                <name>'UV' vs 'none' in 'brct expression'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g1_g3">
                <name>'brct expression' vs '(no brct expression) GFP control' in 'UV'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g2_g4">
                <name>'brct expression' vs '(no brct expression) GFP control' in 'none'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
