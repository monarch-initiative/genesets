---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-10317/E-MTAB-10317-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-10317/E-MTAB-10317-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-10317/E-MTAB-10317-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="PPARGC1A siRNA; lapatinib; 500 nanomolar">
                <assay>ERR5647016</assay>
                <assay>ERR5647018</assay>
                <assay>ERR5647017</assay>
            </assay_group>
            <assay_group id="g2" label="PPARGC1A siRNA; none">
                <assay>ERR5647014</assay>
                <assay>ERR5647015</assay>
                <assay>ERR5647013</assay>
            </assay_group>
            <assay_group id="g3" label="scrambled siRNA; lapatinib; 500 nanomolar">
                <assay>ERR5647010</assay>
                <assay>ERR5647012</assay>
                <assay>ERR5647011</assay>
            </assay_group>
            <assay_group id="g4" label="scrambled siRNA; none">
                <assay>ERR5647009</assay>
                <assay>ERR5647007</assay>
                <assay>ERR5647008</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1" cttv_primary="0">
                <name>'lapatinib; 500 nanomolar' vs 'none' in 'PPARGC1A siRNA'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g3_g1" cttv_primary="0">
                <name>'PPARGC1A siRNA' vs 'scrambled siRNA' in 'lapatinib; 500 nanomolar'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g2" cttv_primary="0">
                <name>'PPARGC1A siRNA' vs 'scrambled siRNA' in 'none'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g4_g3" cttv_primary="0">
                <name>'lapatinib; 500 nanomolar' vs 'none' in 'scrambled siRNA'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
