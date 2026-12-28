---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-13909/E-GEOD-13909-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-13909/E-GEOD-13909-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-13909/E-GEOD-13909-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="immortalised T lymphocyte; Nijmegen breakage syndrome; control; peripheral blood">
                <assay>immortalised_lineS9_before_IL-2_deprivation_biol_rep3</assay>
                <assay>immortalised_lineS9_before_IL-2_deprivation_biol_rep1</assay>
                <assay>immortalised_lineS9_before_IL-2_deprivation_biol_rep2</assay>
            </assay_group>
            <assay_group id="g2" label="immortalised T lymphocyte; Nijmegen breakage syndrome; interleukin 2 deprivation; peripheral blood">
                <assay>immortalised_lineS9_8_hours_after_IL-2_deprivation_biol_rep1</assay>
                <assay>immortalised_lineS9_8_hours_after_IL-2_deprivation_biol_rep3</assay>
                <assay>immortalised_lineS9_8_hours_after_IL-2_deprivation_biol_rep2</assay>
            </assay_group>
            <assay_group id="g3" label="immortalised T lymphocyte; normal; control; spleen">
                <assay>immortalised_line5_before_IL-2_deprivation_biol_rep2</assay>
                <assay>immortalised_line5_before_IL-2_deprivation_biol_rep1</assay>
                <assay>immortalised_line5_before_IL-2_deprivation_biol_rep3</assay>
            </assay_group>
            <assay_group id="g4" label="immortalised T lymphocyte; normal; interleukin 2 deprivation; spleen">
                <assay>immortalised_line5_8_hours_after_IL-2_deprivation_biol_rep3</assay>
                <assay>immortalised_line5_8_hours_after_IL-2_deprivation_biol_rep2</assay>
                <assay>immortalised_line5_8_hours_after_IL-2_deprivation_biol_rep1</assay>
            </assay_group>
            <assay_group id="g5" label="primary T lymphocyte; normal; control; peripheral blood">
                <assay>healthy_donor_43_primary_T_lymphoblasts_before_IL-2_deprivation_biol_rep1</assay>
                <assay>healthy_donor_6_primary_T_lymphoblasts_before_IL-2_deprivation_biol_rep2</assay>
                <assay>healthy_donor_j_primary_T_lymphoblasts_before_IL-2_deprivation_biol_rep3</assay>
            </assay_group>
            <assay_group id="g6" label="primary T lymphocyte; normal; interleukin 2 deprivation; peripheral blood">
                <assay>healthy_donor_j_primary_T_lymphoblasts_8_hours_after_IL-2_deprivation_biol_rep3</assay>
                <assay>healthy_donor_6_primary_T_lymphoblasts_8_hours_after_IL-2_deprivation_biol_rep2</assay>
                <assay>healthy_donor_43_primary_T_lymphoblasts_8_hours_after_IL-2_deprivation_biol_rep1</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'Nijmegen breakage syndrome; interleukin 2 deprivation' vs 'Nijmegen breakage syndrome; control;' in 'immortalised T lymphocyte; peripheral blood'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g3_g4">
                <name>'immortalised T lymphocyte; interleukin 2 deprivation' vs 'immortalised T lymphocyte; control' in 'normal spleen'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g5_g6">
                <name>'primary T lymphocyte; interleukin 2 deprivation' vs 'primary T lymphocyte; control' in 'normal peripheral blood'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
                <batch_effects>
                    <batch_effect name="age">
                        <batch value="48 year">
                            <assay>healthy_donor_j_primary_T_lymphoblasts_before_IL-2_deprivation_biol_rep3</assay>
                            <assay>healthy_donor_j_primary_T_lymphoblasts_8_hours_after_IL-2_deprivation_biol_rep3</assay>
                        </batch>
                        <batch value="42 year">
                            <assay>healthy_donor_6_primary_T_lymphoblasts_before_IL-2_deprivation_biol_rep2</assay>
                            <assay>healthy_donor_6_primary_T_lymphoblasts_8_hours_after_IL-2_deprivation_biol_rep2</assay>
                        </batch>
                        <batch value="36 year">
                            <assay>healthy_donor_43_primary_T_lymphoblasts_before_IL-2_deprivation_biol_rep1</assay>
                            <assay>healthy_donor_43_primary_T_lymphoblasts_8_hours_after_IL-2_deprivation_biol_rep1</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
