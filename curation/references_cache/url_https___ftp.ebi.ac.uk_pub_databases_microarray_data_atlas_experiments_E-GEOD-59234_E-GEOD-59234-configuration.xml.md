---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-59234/E-GEOD-59234-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-59234/E-GEOD-59234-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-59234/E-GEOD-59234-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-141</array_design>
        <assay_groups>
            <assay_group id="g1" label="NTera-2; SOX2 siRNA">
                <assay>GSM1431076</assay>
                <assay>GSM1431077</assay>
                <assay>GSM1431075</assay>
            </assay_group>
            <assay_group id="g2" label="NTera-2; negative control">
                <assay>GSM1431072</assay>
                <assay>GSM1431074</assay>
                <assay>GSM1431073</assay>
            </assay_group>
            <assay_group id="g3" label="2102Ep; SOX2 siRNA">
                <assay>GSM1431069</assay>
                <assay>GSM1431070</assay>
                <assay>GSM1431071</assay>
            </assay_group>
            <assay_group id="g4" label="2102Ep; negative control">
                <assay>GSM1431066</assay>
                <assay>GSM1431067</assay>
                <assay>GSM1431068</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1">
                <name>'SOX2 siRNA' vs 'negative control' in 'NTera-2'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g3">
                <name>'SOX2 siRNA' vs 'negative control' in '2102Ep'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
