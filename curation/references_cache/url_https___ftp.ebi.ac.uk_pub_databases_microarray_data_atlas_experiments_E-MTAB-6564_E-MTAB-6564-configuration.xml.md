---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6564/E-MTAB-6564-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6564/E-MTAB-6564-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6564/E-MTAB-6564-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="RNPS1 knockdown">
                <assay>ERR2391652</assay>
                <assay>ERR2391650</assay>
                <assay>ERR2391651</assay>
            </assay_group>
            <assay_group id="g2" label="RNPS1 knockdown and rescue with RNPS1 loss of function mutant">
                <assay>ERR2391657</assay>
                <assay>ERR2391658</assay>
                <assay>ERR2391656</assay>
            </assay_group>
            <assay_group id="g3" label="RNPS1 knockdown and rescue with wild type RNPS1">
                <assay>ERR2391653</assay>
                <assay>ERR2391654</assay>
                <assay>ERR2391655</assay>
            </assay_group>
            <assay_group id="g4" label="wild type phenotype">
                <assay>ERR2391647</assay>
                <assay>ERR2391648</assay>
                <assay>ERR2391649</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g4_g1" cttv_primary="0">
                <name>'RNPS1 knockdown' vs 'wild type phenotype'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g2" cttv_primary="0">
                <name>'RNPS1 knockdown and rescue with RNPS1 loss of function mutant' vs 'wild type phenotype'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g4_g3" cttv_primary="0">
                <name>'RNPS1 knockdown and rescue with wild type RNPS1' vs 'wild type phenotype'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
