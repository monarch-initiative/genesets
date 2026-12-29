---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-13987/E-GEOD-13987-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-13987/E-GEOD-13987-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-13987/E-GEOD-13987-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="B cell; control; normal">
                <assay>B cell donor 2, control</assay>
                <assay>B cell donor 1, control</assay>
                <assay>B cell donor 4, control</assay>
                <assay>B cell donor 3, control</assay>
            </assay_group>
            <assay_group id="g2" label="B cell; rolipram; normal">
                <assay>B cell donor 3, rolipram</assay>
                <assay>B cell donor 4, rolipram</assay>
                <assay>B cell donor 1, rolipram</assay>
                <assay>B cell donor 2, rolipram</assay>
            </assay_group>
            <assay_group id="g3" label="T cell; control; normal">
                <assay>T cell donor 4, control</assay>
                <assay>T cell donor 3, control</assay>
                <assay>T cell donor 1, control</assay>
                <assay>T cell donor 2, control</assay>
            </assay_group>
            <assay_group id="g4" label="T cell; rolipram; normal">
                <assay>T cell donor 2, rolipram</assay>
                <assay>T cell donor 3, rolipram</assay>
                <assay>T cell donor 1, rolipram</assay>
                <assay>T cell donor 4, rolipram</assay>
            </assay_group>
            <assay_group id="g5" label="mononuclear cell; control; B cell chronic lymphocytic leukemia">
                <assay>CLL donor 1, control</assay>
                <assay>CLL donor 2, control</assay>
                <assay>CLL donor 3, control</assay>
                <assay>CLL donor 4, control</assay>
            </assay_group>
            <assay_group id="g6" label="mononuclear cell; rolipram; B cell chronic lymphocytic leukemia">
                <assay>CLL donor 3, rolipram treated</assay>
                <assay>CLL donor 1, rolipram treated</assay>
                <assay>CLL donor 4, rolipram treated</assay>
                <assay>CLL donor 2, rolipram treated</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'rolipram' vs 'control' in 'B cell; normal'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="donor3">
                            <assay>B cell donor 3, control</assay>
                            <assay>B cell donor 3, rolipram</assay>
                        </batch>
                        <batch value="donor1">
                            <assay>B cell donor 1, control</assay>
                            <assay>B cell donor 1, rolipram</assay>
                        </batch>
                        <batch value="donor4">
                            <assay>B cell donor 4, control</assay>
                            <assay>B cell donor 4, rolipram</assay>
                        </batch>
                        <batch value="donor2">
                            <assay>B cell donor 2, control</assay>
                            <assay>B cell donor 2, rolipram</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g3_g4">
                <name>'rolipram' vs 'control' in 'T cell; normal'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="donor1">
                            <assay>T cell donor 1, rolipram</assay>
                            <assay>T cell donor 1, control</assay>
                        </batch>
                        <batch value="donor3">
                            <assay>T cell donor 3, control</assay>
                            <assay>T cell donor 3, rolipram</assay>
                        </batch>
                        <batch value="donor4">
                            <assay>T cell donor 4, rolipram</assay>
                            <assay>T cell donor 4, control</assay>
                        </batch>
                        <batch value="donor2">
                            <assay>T cell donor 2, control</assay>
                            <assay>T cell donor 2, rolipram</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g5_g6">
                <name>'rolipram' vs 'control' in 'mononuclear cell; B cell chronic lymphocytic leukemia'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="donor3">
                            <assay>CLL donor 3, rolipram treated</assay>
                            <assay>CLL donor 3, control</assay>
                        </batch>
                        <batch value="donor1">
                            <assay>CLL donor 1, control</assay>
                            <assay>CLL donor 1, rolipram treated</assay>
                        </batch>
                        <batch value="donor2">
                            <assay>CLL donor 2, rolipram treated</assay>
                            <assay>CLL donor 2, control</assay>
                        </batch>
                        <batch value="donor4">
                            <assay>CLL donor 4, rolipram treated</assay>
                            <assay>CLL donor 4, control</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
