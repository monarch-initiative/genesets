---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-61130/E-GEOD-61130-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-61130/E-GEOD-61130-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-61130/E-GEOD-61130-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g2" label="4-hydroxytamoxifen; wild type ZFP36L1; senescent cell">
                <assay>SRR1567489</assay>
                <assay>SRR1567497</assay>
                <assay>SRR1567493</assay>
            </assay_group>
            <assay_group id="g3" label="4-hydroxytamoxifen; wild type; senescent cell">
                <assay>SRR1567488</assay>
                <assay>SRR1567496</assay>
                <assay>SRR1567492</assay>
            </assay_group>
            <assay_group id="g4" label="wild type; non-senescent cell">
                <assay>SRR1567487</assay>
                <assay>SRR1567491</assay>
                <assay>SRR1567495</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g2" cttv_primary="0">
                <name>'wild type ZFP36L1' vs 'wild type' in '4-hydroxytamoxifen; senescent cell'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g4_g2" cttv_primary="0">
                <name>'wild type ZFP36L1; 4-hydroxytamoxifen; senescent cell' vs 'wild type non-senescent cell'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g4_g3" cttv_primary="0">
                <name>'wild type; 4-hydroxytamoxifen; senescent cell' vs 'wild type non-senescent cell'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
