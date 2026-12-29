---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-3577/E-MEXP-3577-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-3577/E-MEXP-3577-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MEXP-3577/E-MEXP-3577-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>
<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="none">
                <assay>Un_Treated_1</assay>
                <assay>Un_Treated_6</assay>
                <assay>Un_Treated_5</assay>
                <assay>Un_Treated_2</assay>
                <assay>Un_Treated_4</assay>
                <assay>Un_Treated_3</assay>
            </assay_group>
            <assay_group id="g2" label="1 micromolar; DMSO">
                <assay>DMSO_Treated</assay>
                <assay>DMSO_Treated_3</assay>
                <assay>DMSO_Treated_2</assay>
                <assay>DMSO_Treated_4</assay>
            </assay_group>
            <assay_group id="g3" label="200 nanomolar; retinoic acid">
                <assay>200nM_Retinoic Acid Treated</assay>
                <assay>200nM_Retinoic Acid Treated_3</assay>
                <assay>200nM_Retinoic Acid Treated_4</assay>
                <assay>200nM_Retinoic Acid Treated_2</assay>
            </assay_group>
            <assay_group id="g4" label="2 micromolar; retinoic acid">
                <assay>2uM_Retinoic Acid Treated_4</assay>
                <assay>2uM_Retinoic Acid Treated</assay>
                <assay>2uM_Retinoic Acid Treated_2</assay>
                <assay>2uM_Retinoic Acid Treated_3</assay>
            </assay_group>
            <assay_group id="g5" label="2 nanomloar; retinoic acid">
                <assay>2nM_Retinoic Acid Treated_2</assay>
                <assay>2nM_Retinoic Acid Treated_3</assay>
                <assay>2nM_Retinoic Acid Treated</assay>
                <assay>2nM_Retinoic Acid Treated_4</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g3">
                <name>'200 nanomolar; retinoic acid' vs '1 micromolar DMSO'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g2_g4">
                <name>'2 micromolar; retinoic acid' vs '1 micromolar DMSO'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g2_g5">
                <name>'2 nanomolar; retinoic acid' vs '1 micromolar DMSO'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
            <contrast id="g1_g3">
                <name>'200 nanomolar retinoic acid' vs 'none'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g1_g4">
                <name>'2 micromolar retinoic acid' vs 'none'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g1_g5">
                <name>'2 nanomolar retinoic acid' vs 'none'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
