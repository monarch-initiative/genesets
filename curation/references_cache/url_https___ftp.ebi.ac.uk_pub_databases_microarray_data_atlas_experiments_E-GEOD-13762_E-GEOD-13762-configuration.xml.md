---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-13762/E-GEOD-13762-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-13762/E-GEOD-13762-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-13762/E-GEOD-13762-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="CD14-positive monocyte; none; 0 hour">
                <!-- This assay group is not involved in any contrasts -->
                <assay>Mo1</assay>
                <assay>Mo3</assay>
                <assay>Mo2</assay>
            </assay_group>
            <assay_group id="g2" label="differentiating dendritic cell; 1,25-dihydroxyvitamin D3; 10 nanomolar; 12 hour">
                <assay>DC1 12h 1,25-vitD</assay>
                <assay>DC3 12h 1,25-vitD</assay>
                <assay>DC2 12h 1,25-vitD</assay>
            </assay_group>
            <assay_group id="g3" label="differentiating dendritic cell; vehicle; ; 12 hour">
                <assay>DC1 12h veh</assay>
                <assay>DC3 12h veh</assay>
                <assay>DC2 12h veh</assay>
            </assay_group>
            <assay_group id="g4" label="immature dendritic cell; 1,25-dihydroxyvitamin D3; 10 nanomolar; 5 day">
                <assay>DC3 5d 1,25-vitD</assay>
                <assay>DC1 5d 1,25-vitD</assay>
                <assay>DC2 5d 1,25-vitD</assay>
            </assay_group>
            <assay_group id="g5" label="immature dendritic cell; vehicle; ; 5 day">
                <assay>DC2 5d veh</assay>
                <assay>DC3 5d veh</assay>
                <assay>DC1 5d veh</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g5_g4">
                <name>'1,25-dihydroxyvitamin D3; 10 nanomolar' vs 'vehicle' in 'immature dentritic cell' at '5 day'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="donor #130">
                            <assay>DC2 5d 1,25-vitD</assay>
                            <assay>DC2 5d veh</assay>
                        </batch>
                        <batch value="donor #136">
                            <assay>DC3 5d veh</assay>
                            <assay>DC3 5d 1,25-vitD</assay>
                        </batch>
                        <batch value="donor #129">
                            <assay>DC1 5d veh</assay>
                            <assay>DC1 5d 1,25-vitD</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g3_g2">
                <name>'1,25-dihydroxyvitamin D3; 10 nanomolar' vs 'vehicle' in 'differentiating dendritic cell' at '12 hour'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="donor #129">
                            <assay>DC1 12h veh</assay>
                            <assay>DC1 12h 1,25-vitD</assay>
                        </batch>
                        <batch value="donor #130">
                            <assay>DC2 12h 1,25-vitD</assay>
                            <assay>DC2 12h veh</assay>
                        </batch>
                        <batch value="donor #136">
                            <assay>DC3 12h veh</assay>
                            <assay>DC3 12h 1,25-vitD</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
