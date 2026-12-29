---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-41405/E-GEOD-41405-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-41405/E-GEOD-41405-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-41405/E-GEOD-41405-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-141</array_design>
        <assay_groups>
            <assay_group id="g1" label="EtOH">
                <assay>GSM1016474</assay>
                <assay>GSM1016476</assay>
                <assay>GSM1016475</assay>
            </assay_group>
            <assay_group id="g2" label="EtOH+GDNF">
                <assay>GSM1016479</assay>
                <assay>GSM1016478</assay>
                <assay>GSM1016477</assay>
            </assay_group>
            <assay_group id="g3" label="androstenedione">
                <assay>GSM1016481</assay>
                <assay>GSM1016480</assay>
                <assay>GSM1016482</assay>
            </assay_group>
            <assay_group id="g4" label="androstenedione+Fulvestrant">
                <assay>GSM1016494</assay>
                <assay>GSM1016493</assay>
                <assay>GSM1016492</assay>
            </assay_group>
            <assay_group id="g5" label="androstenedione+Fulvestrant+GDNF">
                <assay>GSM1016495</assay>
                <assay>GSM1016496</assay>
                <assay>GSM1016497</assay>
            </assay_group>
            <assay_group id="g6" label="androstenedione+GDNF">
                <assay>GSM1016483</assay>
                <assay>GSM1016484</assay>
                <assay>GSM1016485</assay>
            </assay_group>
            <assay_group id="g7" label="androstenedione+Letrozole">
                <assay>GSM1016486</assay>
                <assay>GSM1016488</assay>
                <assay>GSM1016487</assay>
            </assay_group>
            <assay_group id="g8" label="androstenedione+Letrozole+GDNF">
                <assay>GSM1016491</assay>
                <assay>GSM1016490</assay>
                <assay>GSM1016489</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'EtOH+GDNF' vs 'EtOH'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g1_g3">
                <name>'androstenedione' vs 'EtOH'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g1_g4">
                <name>'androstenedione+Fulvestrant' vs 'EtOH'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g1_g5">
                <name>'androstenedione+Fulvestrant+GDNF' vs 'EtOH'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
            <contrast id="g1_g6">
                <name>'androstenedione+GDNF' vs 'EtOH'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
            </contrast>
            <contrast id="g1_g7">
                <name>'androstenedione+Letrozole' vs 'EtOH'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g7</test_assay_group>
            </contrast>
            <contrast id="g1_g8">
                <name>'androstenedione+Letrozole+GDNF' vs 'EtOH'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g8</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
