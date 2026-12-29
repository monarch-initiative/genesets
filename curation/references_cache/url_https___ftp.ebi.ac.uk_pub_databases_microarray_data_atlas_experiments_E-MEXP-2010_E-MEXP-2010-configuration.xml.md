---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-2010/E-MEXP-2010-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-2010/E-MEXP-2010-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-2010/E-MEXP-2010-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="docosahexaenoic acid; 70 micromolar; 1 hour">
                <assay>DHA 1-2</assay>
                <assay>DHA 1-1</assay>
                <assay>DHA 1-3</assay>
            </assay_group>
            <assay_group id="g2" label="docosahexaenoic acid; 70 micromolar; 3 hour">
                <assay>DHA 3-1</assay>
                <assay>DHA 3-2</assay>
                <assay>DHA 3-3</assay>
            </assay_group>
            <assay_group id="g3" label="docosahexaenoic acid; 70 micromolar; 6 hour">
                <assay>DHA 6-1</assay>
                <assay>DHA 6-2</assay>
                <assay>DHA 6-3</assay>
            </assay_group>
            <assay_group id="g4" label="none; ; 0.5 hour">
                <assay>C 0.5-1</assay>
                <assay>C 0.5-3</assay>
                <assay>C 0.5-2</assay>
            </assay_group>
            <assay_group id="g5" label="none; ; 3 hour">
                <assay>C 3-3</assay>
                <assay>C 3-2</assay>
                <assay>C 3-1</assay>
            </assay_group>
            <assay_group id="g6" label="none; ; 6 hour">
                <assay>C 6-3</assay>
                <assay>C 6-2</assay>
                <assay>C 6-1</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g5_g2">
                <name>'docosahexaenoic acid; 70 micromolar' at '3 hour' vs 'none; ' at '3 hour'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g6_g3">
                <name>'docosahexaenoic acid; 70 micromolar' at '6 hour' vs 'none; ' at '6 hour'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
