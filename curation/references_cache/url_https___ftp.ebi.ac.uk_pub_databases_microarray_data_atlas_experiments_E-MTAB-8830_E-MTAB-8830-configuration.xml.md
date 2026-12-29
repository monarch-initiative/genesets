---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8830/E-MTAB-8830-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8830/E-MTAB-8830-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8830/E-MTAB-8830-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="arachidonic acid (50 micromolar); interleukin-6 (20 nanogram per milliliter)">
                <assay>ERR3957823</assay>
                <assay>ERR3957825</assay>
                <assay>ERR3957824</assay>
            </assay_group>
            <assay_group id="g2" label="arachidonic acid; 50 micromolar">
                <assay>ERR3957822</assay>
                <assay>ERR3957820</assay>
                <assay>ERR3957821</assay>
            </assay_group>
            <assay_group id="g3" label="interleukin-6 (human); 20 nanogram per milliliter">
                <assay>ERR3957826</assay>
                <assay>ERR3957828</assay>
                <assay>ERR3957827</assay>
            </assay_group>
            <assay_group id="g4" label="none">
                <assay>ERR3957817</assay>
                <assay>ERR3957819</assay>
                <assay>ERR3957818</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g4_g1" cttv_primary="0">
                <name>'arachidonic acid (50 micromolar); interleukin-6 (20 nanogram per milliliter)' vs 'none'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g2" cttv_primary="0">
                <name>'arachidonic acid; 50 micromolar' vs 'none'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g4_g3" cttv_primary="0">
                <name>'interleukin-6 (human); 20 nanogram per milliliter' vs 'none'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
