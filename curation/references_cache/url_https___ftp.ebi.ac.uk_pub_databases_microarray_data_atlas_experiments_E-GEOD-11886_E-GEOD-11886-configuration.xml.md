---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-11886/E-GEOD-11886-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-11886/E-GEOD-11886-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-11886/E-GEOD-11886-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="interferon gamma; ankylosing spondylitis">
                <assay>P2 Patient IFN</assay>
                <assay>P3 Patient IFN</assay>
                <assay>P6 Patient IFN</assay>
                <assay>P5 Patient IFN</assay>
                <assay>P7 Patient IFN</assay>
                <assay>P1 Patient IFN</assay>
                <assay>P4 Patient IFN</assay>
            </assay_group>
            <assay_group id="g2" label="interferon gamma; normal">
                <assay>C3 Control IFN</assay>
                <assay>C2 Control IFN</assay>
                <assay>C5 Control IFN</assay>
                <assay>C9 Control IFN</assay>
                <assay>C6 Control IFN</assay>
                <assay>C1 Control IFN</assay>
                <assay>C4 Control IFN</assay>
                <assay>C8 Control IFN</assay>
                <assay>C7 Control IFN</assay>
            </assay_group>
            <assay_group id="g3" label="none; ankylosing spondylitis">
                <assay>P6 Patient None</assay>
                <assay>P4 Patient None</assay>
                <assay>P5 Patient None</assay>
                <assay>P3 Patient None</assay>
                <assay>P8 Patient None</assay>
                <assay>P1 Patient None</assay>
                <assay>P7 Patient None</assay>
                <assay>P2 Patient None</assay>
            </assay_group>
            <assay_group id="g4" label="none; normal">
                <assay>C7 Control None</assay>
                <assay>C4 Control None</assay>
                <assay>C2 Control None</assay>
                <assay>C8 Control None</assay>
                <assay>C1 Control None</assay>
                <assay>C3 Control None</assay>
                <assay>C9 Control None</assay>
                <assay>C5 Control None</assay>
                <assay>C6 Control None</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1" cttv_primary="0">
                <name>'interferon gamma; ankylosing spondylitis' vs 'interferon gamma; normal'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g3_g1" cttv_primary="0">
                <name>'interferon gamma; ankylosing spondylitis' vs 'none; ankylosing spondylitis'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g2" cttv_primary="0">
                <name>'interferon gamma; normal' vs 'none; normal'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="control 1">
                            <assay>C1 Control None</assay>
                            <assay>C1 Control IFN</assay>
                        </batch>
                        <batch value="control 2">
                            <assay>C2 Control None</assay>
                            <assay>C2 Control IFN</assay>
                        </batch>
                        <batch value="control 3">
                            <assay>C3 Control IFN</assay>
                            <assay>C3 Control None</assay>
                        </batch>
                        <batch value="control 4">
                            <assay>C4 Control None</assay>
                            <assay>C4 Control IFN</assay>
                        </batch>
                        <batch value="control 5">
                            <assay>C5 Control None</assay>
                            <assay>C5 Control IFN</assay>
                        </batch>
                        <batch value="control 6">
                            <assay>C6 Control IFN</assay>
                            <assay>C6 Control None</assay>
                        </batch>
                        <batch value="control 7">
                            <assay>C7 Control None</assay>
                            <assay>C7 Control IFN</assay>
                        </batch>
                        <batch value="control 8">
                            <assay>C8 Control None</assay>
                            <assay>C8 Control IFN</assay>
                        </batch>
                        <batch value="control 9">
                            <assay>C9 Control IFN</assay>
                            <assay>C9 Control None</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g4_g3" cttv_primary="1">
                <name>'none; ankylosing spondylitis' vs 'none; normal'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
