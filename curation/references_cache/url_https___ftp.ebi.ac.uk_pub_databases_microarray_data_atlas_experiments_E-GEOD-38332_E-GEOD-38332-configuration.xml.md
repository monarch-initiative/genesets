---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-38332/E-GEOD-38332-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-38332/E-GEOD-38332-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-38332/E-GEOD-38332-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="Nrf2 siRNA knockdown">
                <assay>GSM940251</assay>
                <assay>GSM940253</assay>
                <assay>GSM940252</assay>
            </assay_group>
            <assay_group id="g2" label="scrambled siRNA">
                <assay>GSM940250</assay>
                <assay>GSM940249</assay>
                <assay>GSM940248</assay>
            </assay_group>
            <assay_group id="g3" label="vehicle">
                <assay>GSM940246</assay>
                <assay>GSM940247</assay>
                <assay>GSM940245</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1">
                <name>'Nrf2 siRNA knockdown' vs 'scrambled siRNA'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g3_g1">
                <name>'Nrf2 siRNA knockdown' vs 'vehicle'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
