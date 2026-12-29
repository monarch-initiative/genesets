---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-46493/E-GEOD-46493-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-46493/E-GEOD-46493-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-46493/E-GEOD-46493-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="0.1 percent; DMSO">
                <assay>GSM1131233</assay>
                <assay>GSM1131234</assay>
                <assay>GSM1131232</assay>
            </assay_group>
            <assay_group id="g2" label="0.6 microgram per milliliter; doxorubicin">
                <assay>GSM1131229</assay>
                <assay>GSM1131230</assay>
                <assay>GSM1131231</assay>
            </assay_group>
            <assay_group id="g3" label="10 micromolar; Nutlin-3">
                <assay>GSM1131237</assay>
                <assay>GSM1131236</assay>
                <assay>GSM1131235</assay>
            </assay_group>
            <assay_group id="g4" label="none">
                <assay>GSM1131226</assay>
                <assay>GSM1131228</assay>
                <assay>GSM1131227</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g4_g2">
                <name>'doxorubicin; 0.6 microgram per milliliter' vs 'none'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g1_g3">
                <name>'Nutlin-3; 10 micromolar' vs 'DMSO; 0.1 percent'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
