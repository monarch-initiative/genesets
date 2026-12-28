---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-51627/E-GEOD-51627-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-51627/E-GEOD-51627-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-51627/E-GEOD-51627-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-37</array_design>
        <assay_groups>
            <assay_group id="g1" label="1000 micromolar; zebularine">
                <assay>GSM1249688</assay>
                <assay>GSM1249686</assay>
                <assay>GSM1249684</assay>
            </assay_group>
            <assay_group id="g2" label="none">
                <assay>GSM1249685</assay>
                <assay>GSM1249683</assay>
                <assay>GSM1249687</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1">
                <name>'zebularine; 1000 micromolar' vs 'none'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
