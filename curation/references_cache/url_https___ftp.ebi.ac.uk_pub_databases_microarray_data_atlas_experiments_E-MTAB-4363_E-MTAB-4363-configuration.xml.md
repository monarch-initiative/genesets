---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-4363/E-MTAB-4363-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-4363/E-MTAB-4363-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-4363/E-MTAB-4363-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="expression of estrogen receptor alpha fused to C terminus tandem affinity purification tag">
                <assay>ERR1912900</assay>
                <assay>ERR1912902</assay>
                <assay>ERR1912901</assay>
            </assay_group>
            <assay_group id="g2" label="expression of estrogen receptor beta fused to C terminus tandem affinity purification tag">
                <assay>ERR1912905</assay>
                <assay>ERR1912904</assay>
                <assay>ERR1912903</assay>
            </assay_group>
            <assay_group id="g3" label="expression of estrogen receptor beta fused to N terminus tandem affinity purification tag">
                <assay>ERR1912906</assay>
                <assay>ERR1912907</assay>
                <assay>ERR1912908</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2" cttv_primary="0">
                <name>'expression of estrogen receptor beta fused to C terminus tandem affinity purification tag' vs 'expression of estrogen receptor alpha fused to C terminus tandem affinity purification tag'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g1_g3" cttv_primary="0">
                <name>'expression of estrogen receptor beta fused to N terminus tandem affinity purification tag' vs 'expression of estrogen receptor alpha fused to C terminus tandem affinity purification tag'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
