---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6937/E-MTAB-6937-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6937/E-MTAB-6937-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6937/E-MTAB-6937-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-141</array_design>
        <assay_groups>
            <assay_group id="g1" label="immature conventional dendritic cell; none">
                <!-- This assay group is not involved in any contrasts -->
                <assay>A2</assay>
                <assay>A4</assay>
                <assay>A1</assay>
                <assay>A3</assay>
                <assay>A5</assay>
            </assay_group>
            <assay_group id="g2" label="mature conventional dendritic cell; dexamethasone; 1 micromolar">
                <assay>C5</assay>
                <assay>C3</assay>
                <assay>C4</assay>
                <assay>C2</assay>
                <assay>C1</assay>
            </assay_group>
            <assay_group id="g3" label="mature conventional dendritic cell; none">
                <assay>B1</assay>
                <assay>B3</assay>
                <assay>B5</assay>
                <assay>B2</assay>
                <assay>B4</assay>
            </assay_group>
            <assay_group id="g4" label="mature conventional dendritic cell; rapamycin; 10 nanomolar">
                <assay>D1</assay>
                <assay>D3</assay>
                <assay>D4</assay>
                <assay>D2</assay>
                <assay>D5</assay>
            </assay_group>
            <assay_group id="g5" label="mature conventional dendritic cell; vitamin D; 1 nanomolar">
                <assay>E4</assay>
                <assay>E5</assay>
                <assay>E1</assay>
                <assay>E2</assay>
                <assay>E3</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g2" cttv_primary="0">
                <name>'dexamethasone; 1 micromolar' vs 'none' in 'mature conventional dendritic cell'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="5">
                            <assay>C5</assay>
                            <assay>B5</assay>
                        </batch>
                        <batch value="2">
                            <assay>B2</assay>
                            <assay>C2</assay>
                        </batch>
                        <batch value="3">
                            <assay>C3</assay>
                            <assay>B3</assay>
                        </batch>
                        <batch value="4">
                            <assay>C4</assay>
                            <assay>B4</assay>
                        </batch>
                        <batch value="1">
                            <assay>C1</assay>
                            <assay>B1</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g3_g4" cttv_primary="0">
                <name>'rapamycin; 10 nanomolar' vs 'none' in 'mature conventional dendritic cell'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="3">
                            <assay>D3</assay>
                            <assay>B3</assay>
                        </batch>
                        <batch value="4">
                            <assay>B4</assay>
                            <assay>D4</assay>
                        </batch>
                        <batch value="1">
                            <assay>B1</assay>
                            <assay>D1</assay>
                        </batch>
                        <batch value="5">
                            <assay>D5</assay>
                            <assay>B5</assay>
                        </batch>
                        <batch value="2">
                            <assay>B2</assay>
                            <assay>D2</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g3_g5" cttv_primary="0">
                <name>'vitamin D; 1 nanomolar' vs 'none' in 'mature conventional dendritic cell'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="5">
                            <assay>B5</assay>
                            <assay>E5</assay>
                        </batch>
                        <batch value="2">
                            <assay>B2</assay>
                            <assay>E2</assay>
                        </batch>
                        <batch value="3">
                            <assay>B3</assay>
                            <assay>E3</assay>
                        </batch>
                        <batch value="4">
                            <assay>B4</assay>
                            <assay>E4</assay>
                        </batch>
                        <batch value="1">
                            <assay>E1</assay>
                            <assay>B1</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
