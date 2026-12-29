---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-63252/E-GEOD-63252-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-63252/E-GEOD-63252-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-63252/E-GEOD-63252-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g2" label="DICERER5/EX5; control">
                <assay>GSM1544492</assay>
                <assay>GSM1544494</assay>
                <assay>GSM1544493</assay>
            </assay_group>
            <assay_group id="g5" label="p53KO; control">
                <assay>GSM1544484</assay>
                <assay>GSM1544483</assay>
                <assay>GSM1544485</assay>
            </assay_group>
            <assay_group id="g3" label="DICERER5/EX5; tunicamycin">
                <assay>GSM1544496</assay>
                <assay>GSM1544495</assay>
                <assay>GSM1544497</assay>
            </assay_group>
            <assay_group id="g4" label="p53KO; BREFELDIN A">
                <assay>GSM1544491</assay>
                <assay>GSM1544490</assay>
                <assay>GSM1544489</assay>
            </assay_group>
            <assay_group id="g6" label="p53KO; tunicamycin">
                <assay>GSM1544487</assay>
                <assay>GSM1544488</assay>
                <assay>GSM1544486</assay>
            </assay_group>
            <assay_group id="g7" label="wild type; BREFELDIN A">
                <assay>GSM1544480</assay>
                <assay>GSM1544481</assay>
                <assay>GSM1544482</assay>
            </assay_group>
            <assay_group id="g8" label="wild type; control">
                <assay>GSM1544476</assay>
                <assay>GSM1544474</assay>
                <assay>GSM1544475</assay>
            </assay_group>
            <assay_group id="g9" label="wild type; tunicamycin">
                <assay>GSM1544478</assay>
                <assay>GSM1544479</assay>
                <assay>GSM1544477</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g3">
                <name>'DICERER5/EX5; tunicamycin' vs 'DICERER5/EX5; control'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g8_g2">
                <name>'DICERER5/EX5; control' vs 'wild type; control'</name>
                <reference_assay_group>g8</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g9_g3">
                <name>'DICERER5/EX5; tunicamycin' vs 'wild type; tunicamycin'</name>
                <reference_assay_group>g9</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g5_g4">
                <name>'p53KO; BREFELDIN A' vs 'p53KO; control'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g7_g4">
                <name>'p53KO; BREFELDIN A' vs 'wild type; BREFELDIN A'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g5_g6">
                <name>'p53KO; tunicamycin' vs 'p53KO; control'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
            </contrast>
            <contrast id="g8_g5">
                <name>'p53KO; control' vs 'wild type; control'</name>
                <reference_assay_group>g8</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
            <contrast id="g9_g6">
                <name>'p53KO; tunicamycin' vs 'wild type; tunicamycin'</name>
                <reference_assay_group>g9</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
            </contrast>
            <contrast id="g8_g7">
                <name>'wild type; BREFELDIN A' vs 'wild type; control'</name>
                <reference_assay_group>g8</reference_assay_group>
                <test_assay_group>g7</test_assay_group>
            </contrast>
            <contrast id="g8_g9">
                <name>'wild type; tunicamycin' vs 'wild type; control'</name>
                <reference_assay_group>g8</reference_assay_group>
                <test_assay_group>g9</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
