---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-36547/E-GEOD-36547-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-36547/E-GEOD-36547-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-36547/E-GEOD-36547-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="DMSO; 1 hour ex vivo incubation at 4 degree Celsius">
                <assay>GSM896587</assay>
                <assay>GSM896619</assay>
                <assay>GSM896618</assay>
            </assay_group>
            <assay_group id="g2" label="DMSO; 2 hour ex vivo incubation at 37 degree Celsius">
                <assay>GSM896731</assay>
                <assay>GSM896734</assay>
                <assay>GSM896732</assay>
                <assay>GSM896735</assay>
                <assay>GSM896730</assay>
                <assay>GSM896729</assay>
                <assay>GSM896733</assay>
            </assay_group>
            <assay_group id="g3" label="prostaglandin; 1 hour ex vivo incubation at 4 degree Celsius">
                <assay>GSM896579</assay>
                <assay>GSM896530</assay>
                <assay>GSM896580</assay>
            </assay_group>
            <assay_group id="g4" label="prostaglandin; 2 hour ex vivo incubation at 37 degree Celsius">
                <assay>GSM896727</assay>
                <assay>GSM896726</assay>
                <assay>GSM896623</assay>
                <assay>GSM896620</assay>
                <assay>GSM896622</assay>
                <assay>GSM896621</assay>
                <assay>GSM896728</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g3">
                <name>'prostaglandin' vs 'DMSO' at '1 hour ex vivo incubation at 4 degree Celsius'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g2_g4">
                <name>'prostaglandin' vs 'DMSO' at '2 hour ex vivo incubation at 37 degree Celsius'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
