---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-12513/E-GEOD-12513-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-12513/E-GEOD-12513-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-12513/E-GEOD-12513-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="; MiaPaCa2; AGR2 overexpressing vector">
                <assay>GSM314416</assay>
                <assay>GSM314414</assay>
                <assay>GSM314415</assay>
            </assay_group>
            <assay_group id="g2" label="; MiaPaCa2; empty vector">
                <assay>GSM314413</assay>
                <assay>GSM314411</assay>
                <assay>GSM314412</assay>
            </assay_group>
            <assay_group id="g3" label="transfected with AGR2 siRNA; FA6; ">
                <assay>GSM314407</assay>
                <assay>GSM314405</assay>
                <assay>GSM314406</assay>
            </assay_group>
            <assay_group id="g4" label="transfected with non-targeting siRNA; FA6; ">
                <assay>GSM314410</assay>
                <assay>GSM314409</assay>
                <assay>GSM314408</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1">
                <name>'MiaPaCa2; AGR2 overexpressing vector' vs 'MiaPaCa2; empty vector'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g3">
                <name>'transfected with AGR2 siRNA; FA6' vs 'transfected with non-targeting siRNA; FA6'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
