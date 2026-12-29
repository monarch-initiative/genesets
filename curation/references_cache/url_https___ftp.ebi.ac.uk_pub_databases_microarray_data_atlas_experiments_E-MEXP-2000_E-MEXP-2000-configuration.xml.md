---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-2000/E-MEXP-2000-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-2000/E-MEXP-2000-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-2000/E-MEXP-2000-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-33</array_design>
        <assay_groups>
            <assay_group id="g1" label="interferon alpha">
                <assay>HUG133A_IFNA_C</assay>
                <assay>HUG133A_IFNA_D</assay>
                <assay>HUG133A_IFNA_B</assay>
                <assay>HUG133A_IFNA_A</assay>
            </assay_group>
            <assay_group id="g2" label="interleukin-4 (Homo sapiens)">
                <assay>HUG133A_IL4_C</assay>
                <assay>HUG133A_IL4_D</assay>
                <assay>HUG133A_IL4_A</assay>
                <assay>HUG133A_IL4_B</assay>
            </assay_group>
            <assay_group id="g3" label="none">
                <assay>HUG133A_GMCSF_D</assay>
                <assay>HUG133A_GMCSF_A</assay>
                <assay>HUG133A_GMCSF_C</assay>
                <assay>HUG133A_GMCSF_B</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g1">
                <name>'interferon alpha' vs 'none'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g3_g2">
                <name>'interleukin-4' vs 'none'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
