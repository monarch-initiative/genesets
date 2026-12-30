---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-73/E-MTAB-73-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-73/E-MTAB-73-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-73/E-MTAB-73-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>
<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="expression of FOXP3">
                <assay>FOXP3plus1</assay>
                <assay>FOXP3plus2</assay>
                <assay>FOXP3plus4</assay>
                <assay>FOXP3plus5</assay>
                <assay>FOXP3plus3</assay>
            </assay_group>
            <assay_group id="g2" label="doxycycline-mediated repression of FOXP3">
                <assay>FOXP3minus5</assay>
                <assay>FOXP3minus2</assay>
                <assay>FOXP3minus3</assay>
                <assay>FOXP3minus4</assay>
                <assay>FOXP3minus1</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'doxycycline-mediated repression of FOXP3' vs 'expression of FOXP3'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
