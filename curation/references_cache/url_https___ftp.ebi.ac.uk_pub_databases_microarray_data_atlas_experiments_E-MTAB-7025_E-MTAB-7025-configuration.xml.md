---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7025/E-MTAB-7025-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7025/E-MTAB-7025-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7025/E-MTAB-7025-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="JQ1 (1 micromolar)">
                <assay technical_replicate_id="t5">ERR2704955</assay>
                <assay technical_replicate_id="t5">ERR2704954</assay>
                <assay technical_replicate_id="t5">ERR2704956</assay>
                <assay technical_replicate_id="t5">ERR2704957</assay>
                <assay technical_replicate_id="t6">ERR2704960</assay>
                <assay technical_replicate_id="t6">ERR2704959</assay>
                <assay technical_replicate_id="t6">ERR2704961</assay>
                <assay technical_replicate_id="t6">ERR2704958</assay>
                <assay technical_replicate_id="t7">ERR2704964</assay>
                <assay technical_replicate_id="t7">ERR2704965</assay>
                <assay technical_replicate_id="t7">ERR2704963</assay>
                <assay technical_replicate_id="t7">ERR2704962</assay>
                <assay technical_replicate_id="t8">ERR2704968</assay>
                <assay technical_replicate_id="t8">ERR2704967</assay>
                <assay technical_replicate_id="t8">ERR2704969</assay>
                <assay technical_replicate_id="t8">ERR2704966</assay>
            </assay_group>
            <assay_group id="g2" label="JQ1 (1 micromolar) and THZ1 (35 nanomolar)">
                <assay technical_replicate_id="t1">ERR2704938</assay>
                <assay technical_replicate_id="t1">ERR2704939</assay>
                <assay technical_replicate_id="t1">ERR2704941</assay>
                <assay technical_replicate_id="t1">ERR2704940</assay>
                <assay technical_replicate_id="t2">ERR2704945</assay>
                <assay technical_replicate_id="t2">ERR2704942</assay>
                <assay technical_replicate_id="t2">ERR2704944</assay>
                <assay technical_replicate_id="t2">ERR2704943</assay>
                <assay technical_replicate_id="t3">ERR2704947</assay>
                <assay technical_replicate_id="t3">ERR2704949</assay>
                <assay technical_replicate_id="t3">ERR2704948</assay>
                <assay technical_replicate_id="t3">ERR2704946</assay>
                <assay technical_replicate_id="t4">ERR2704951</assay>
                <assay technical_replicate_id="t4">ERR2704952</assay>
                <assay technical_replicate_id="t4">ERR2704950</assay>
                <assay technical_replicate_id="t4">ERR2704953</assay>
            </assay_group>
            <assay_group id="g3" label="THZ1 (35 nanomolar)">
                <assay technical_replicate_id="t10">ERR2704975</assay>
                <assay technical_replicate_id="t10">ERR2704974</assay>
                <assay technical_replicate_id="t10">ERR2704976</assay>
                <assay technical_replicate_id="t10">ERR2704977</assay>
                <assay technical_replicate_id="t11">ERR2704981</assay>
                <assay technical_replicate_id="t11">ERR2704980</assay>
                <assay technical_replicate_id="t11">ERR2704979</assay>
                <assay technical_replicate_id="t11">ERR2704978</assay>
                <assay technical_replicate_id="t12">ERR2704984</assay>
                <assay technical_replicate_id="t12">ERR2704985</assay>
                <assay technical_replicate_id="t12">ERR2704982</assay>
                <assay technical_replicate_id="t12">ERR2704983</assay>
                <assay technical_replicate_id="t9">ERR2704972</assay>
                <assay technical_replicate_id="t9">ERR2704973</assay>
                <assay technical_replicate_id="t9">ERR2704971</assay>
                <assay technical_replicate_id="t9">ERR2704970</assay>
            </assay_group>
            <assay_group id="g4" label="none">
                <assay technical_replicate_id="t13">ERR2704988</assay>
                <assay technical_replicate_id="t13">ERR2704986</assay>
                <assay technical_replicate_id="t13">ERR2704987</assay>
                <assay technical_replicate_id="t13">ERR2704989</assay>
                <assay technical_replicate_id="t14">ERR2704993</assay>
                <assay technical_replicate_id="t14">ERR2704991</assay>
                <assay technical_replicate_id="t14">ERR2704992</assay>
                <assay technical_replicate_id="t14">ERR2704990</assay>
                <assay technical_replicate_id="t15">ERR2704997</assay>
                <assay technical_replicate_id="t15">ERR2704996</assay>
                <assay technical_replicate_id="t15">ERR2704994</assay>
                <assay technical_replicate_id="t15">ERR2704995</assay>
                <assay technical_replicate_id="t16">ERR2705001</assay>
                <assay technical_replicate_id="t16">ERR2705000</assay>
                <assay technical_replicate_id="t16">ERR2704998</assay>
                <assay technical_replicate_id="t16">ERR2704999</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g4_g1" cttv_primary="0">
                <name>'JQ1 (1 micromolar)' vs 'none'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g2" cttv_primary="0">
                <name>'JQ1 (1 micromolar) and THZ1 (35 nanomolar)' vs 'none'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g4_g3" cttv_primary="0">
                <name>'THZ1 (35 nanomolar)' vs 'none'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
