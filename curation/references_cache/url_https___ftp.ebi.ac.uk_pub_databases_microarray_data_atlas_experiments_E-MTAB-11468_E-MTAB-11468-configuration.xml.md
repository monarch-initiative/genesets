---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-11468/E-MTAB-11468-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-11468/E-MTAB-11468-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-11468/E-MTAB-11468-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="astrocyte; co-culture; none">
                <assay>ERR8764973</assay>
                <assay>ERR8764975</assay>
                <assay>ERR8764974</assay>
            </assay_group>
            <assay_group id="g2" label="astrocyte; co-culture; tumor necrosis factor alpha">
                <assay>ERR8764979</assay>
                <assay>ERR8764983</assay>
                <assay>ERR8764984</assay>
            </assay_group>
            <assay_group id="g3" label="astrocyte; monoculture; none">
                <assay>ERR8764978</assay>
                <assay>ERR8764976</assay>
                <assay>ERR8764977</assay>
            </assay_group>
            <assay_group id="g4" label="astrocyte; monoculture; tumor necrosis factor alpha">
                <assay>ERR8764982</assay>
                <assay>ERR8764980</assay>
                <assay>ERR8764981</assay>
            </assay_group>
            <assay_group id="g5" label="brain microvascular endothelial cell; co-culture; none">
                <assay>ERR8764971</assay>
                <assay>ERR8764972</assay>
                <assay>ERR8764970</assay>
            </assay_group>
            <assay_group id="g6" label="brain microvascular endothelial cell; co-culture; tumor necrosis factor alpha">
                <assay>ERR8764990</assay>
                <assay>ERR8764986</assay>
                <assay>ERR8764989</assay>
            </assay_group>
            <assay_group id="g7" label="brain microvascular endothelial cell; monoculture; none">
                <assay>ERR8764967</assay>
                <assay>ERR8764968</assay>
                <assay>ERR8764969</assay>
            </assay_group>
            <assay_group id="g8" label="brain microvascular endothelial cell; monoculture; tumor necrosis factor alpha">
                <assay>ERR8764987</assay>
                <assay>ERR8764985</assay>
                <assay>ERR8764988</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2" cttv_primary="0">
                <name>'tumor necrosis factor alpha' vs 'none' in 'astrocyte; co-culture'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g3_g4" cttv_primary="0">
                <name>'tumor necrosis factor alpha' vs 'none' in 'astrocyte; monoculture'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g5_g6" cttv_primary="0">
                <name>'tumor necrosis factor alpha' vs 'none' in 'brain microvascular endothelial cell; co-culture'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
            </contrast>
            <contrast id="g7_g8" cttv_primary="0">
                <name>'tumor necrosis factor alpha' vs 'none' in 'brain microvascular endothelial cell; monoculture'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g8</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
