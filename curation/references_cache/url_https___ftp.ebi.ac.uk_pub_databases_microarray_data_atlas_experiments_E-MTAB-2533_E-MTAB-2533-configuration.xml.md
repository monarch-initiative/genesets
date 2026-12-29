---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-2533/E-MTAB-2533-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-2533/E-MTAB-2533-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-2533/E-MTAB-2533-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>
<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-141</array_design>
        <assay_groups>
            <assay_group id="g1" label="none">
                <assay>assay 3</assay>
                <assay>assay 5</assay>
                <assay>assay 1</assay>
            </assay_group>
            <assay_group id="g2" label="1 millimolar; 6 hour; sodium butyrate">
                <assay>assay 4</assay>
                <assay>assay 6</assay>
                <assay>assay 2</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'1 millimolar sodium butyrate for 6 hours' vs 'none'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
