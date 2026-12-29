---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-2645/E-MEXP-2645-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-2645/E-MEXP-2645-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-2645/E-MEXP-2645-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="Emdogain; 200 microgram per milliliter; 24 hour">
                <assay>EMD 24h_3</assay>
                <assay>EMD 24h_1</assay>
                <assay>EMD 24h_2</assay>
            </assay_group>
            <assay_group id="g2" label="Emdogain; 200 microgram per milliliter; 6 hour">
                <assay>EMD 6h_1</assay>
                <assay>EMD 6h_2</assay>
                <assay>EMD 6h_3</assay>
            </assay_group>
            <assay_group id="g3" label="TGF-beta1; 0.01 microgram per milliliter; 24 hour">
                <assay>TGF-B 24h_2</assay>
                <assay>TGF-B 24h_1</assay>
                <assay>TGF-B 24h_3</assay>
            </assay_group>
            <assay_group id="g4" label="TGF-beta1; 0.01 microgram per milliliter; 6 hour">
                <assay>TGF-B 6h_2</assay>
                <assay>TGF-B 6h_1</assay>
                <assay>TGF-B 6h_3</assay>
            </assay_group>
            <assay_group id="g5" label="none; ; 24 hour">
                <assay>control_3</assay>
                <assay>control_2</assay>
                <assay>Control_1</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g5_g1">
                <name>'Emdogain; 200 microgram per milliliter' at '24 hour' vs 'none; ' at '24 hour'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g5_g3">
                <name>'TGF-beta1; 0.01 microgram per milliliter' at '24 hour' vs 'none; ' at '24 hour'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g5_g2">
                <name>'Emdogain; 200 microgram per milliliter' at '6 hour' vs 'none; ' at '24 hour'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g5_g4">
                <name>'TGF-beta1; 0.01 microgram per milliliter' at '6 hour' vs 'none; ' at '24 hour'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
