---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-13309/E-GEOD-13309-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-13309/E-GEOD-13309-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-13309/E-GEOD-13309-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="A549; tobacco smoke condensate 1 microgram per milliliter">
                <assay>A549 TSC 0.001 Bio replicate 3</assay>
                <assay>A549 TSC 0.001 Bio replicate 1</assay>
                <assay>A549 TSC 0.001 Bio replicate 2</assay>
            </assay_group>
            <assay_group id="g2" label="Calu-6; tobacco smoke condensate 1 microgram per milliliter">
                <assay>Calu-6 TSC 0.001 Bio replicate 1</assay>
                <assay>Calu-6 TSC 0.001 Bio replicate 3</assay>
                <assay>Calu-6 TSC 0.001 Bio replicate 2</assay>
            </assay_group>
            <assay_group id="g3" label="A549; control">
                <assay>A549 0 Bio replicate 3</assay>
                <assay>A549 0 Bio replicate 1</assay>
                <assay>A549 0 Bio replicate 2</assay>
            </assay_group>
            <assay_group id="g4" label="Calu-6; tobacco smoke condensate 3 microgram per milliliter">
                <assay>Calu-6 TSC 0.003 Bio replicate 3</assay>
                <assay>Calu-6 TSC 0.003 Bio replicate 2</assay>
                <assay>Calu-6 TSC 0.003 Bio replicate 1</assay>
            </assay_group>
            <assay_group id="g5" label="A549; tobacco smoke condensate 3 microgram per milliliter">
                <assay>A549 TSC 0.003 Bio replicate 3</assay>
                <assay>A549 TSC 0.003 Bio replicate 1</assay>
                <assay>A549 TSC 0.003 Bio replicate 2</assay>
            </assay_group>
            <assay_group id="g6" label="Calu-6; tobacco smoke condensate 0.6 microgram per milliliter">
                <assay>Calu-6 TSC 0.0005 Bio replicate 3</assay>
                <assay>Calu-6 TSC 0.0005 Bio replicate 2</assay>
                <assay>Calu-6 TSC 0.0005 Bio replicate 1</assay>
            </assay_group>
            <assay_group id="g7" label="A549; tobacco smoke condensate 0.6 microgram per milliliter">
                <assay>A549 TSC 0.0005 Bio replicate 2</assay>
                <assay>A549 TSC 0.0005 Bio replicate 1</assay>
                <assay>A549 TSC 0.0005 Bio replicate 3</assay>
            </assay_group>
            <assay_group id="g8" label="Calu-6; control">
                <assay>Calu-6 0 Bio replicate 2</assay>
                <assay>Calu-6 0 Bio replicate 3</assay>
                <assay>Calu-6 0 Bio replicate 1</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g7">
                <name>'tobacco smoke condensate 0.6 microgram per milliliter' vs 'control' in 'A549'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g7</test_assay_group>
            </contrast>
            <contrast id="g8_g6">
                <name>'tobacco smoke condensate 0.6 microgram per milliliter' vs 'control' in 'Calu-6'</name>
                <reference_assay_group>g8</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
            </contrast>
            <contrast id="g3_g1">
                <name>'tobacco smoke condensate 1 microgram per milliliter' vs 'control' in 'A549'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g8_g2">
                <name>'tobacco smoke condensate 1 microgram per milliliter' vs 'control' in 'Calu-6'</name>
                <reference_assay_group>g8</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g3_g5">
                <name>'tobacco smoke condensate 3 microgram per milliliter' vs 'control' in 'A549'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
            <contrast id="g8_g4">
                <name>'tobacco smoke condensate 3 microgram per milliliter' vs 'control' in 'Calu-6'</name>
                <reference_assay_group>g8</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
