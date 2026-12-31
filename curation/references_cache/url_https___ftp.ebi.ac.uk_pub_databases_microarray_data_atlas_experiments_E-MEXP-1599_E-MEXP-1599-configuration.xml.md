---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-1599/E-MEXP-1599-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-1599/E-MEXP-1599-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-1599/E-MEXP-1599-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="acrolein; 100 micromolar; 1 hour">
                <assay>Hybridization 1b</assay>
                <assay>Hybridization 1a</assay>
                <assay>Hybridization 1c</assay>
            </assay_group>
            <assay_group id="g2" label="acrolein; 100 micromolar; 2 hour">
                <assay>Hybridization 2c</assay>
                <assay>Hybridization 2b</assay>
                <assay>Hybridization 2a</assay>
            </assay_group>
            <assay_group id="g3" label="acrolein; 100 micromolar; 4 hour">
                <assay>Hybridization 4a</assay>
                <assay>Hybridization 4b</assay>
                <assay>Hybridization 4c</assay>
            </assay_group>
            <assay_group id="g4" label="none; 0 micromolar; 0 hour">
                <assay>Hybridization 0a</assay>
                <assay>Hybridization 0c</assay>
                <assay>Hybridization 0b</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g4_g1">
                <name>'acrolein; 100 micromolar; 1 hour' vs 'none; 0 hour'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g2">
                <name>'acrolein; 100 micromolar; 2 hour' vs 'none; 0 hour'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g4_g3">
                <name>'acrolein; 100 micromolar; 4 hour' vs 'none; 0 hour'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
