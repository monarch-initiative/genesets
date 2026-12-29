---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6008/E-MTAB-6008-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6008/E-MTAB-6008-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6008/E-MTAB-6008-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-MEXP-2320</array_design>
        <assay_groups>
            <assay_group id="g1" label="TRPS1 siRNA 1; B42 subclone 11">
                <assay>US11073879_257236317075_S01_GE1_1100_Jul11_1_1</assay>
                <assay>US11073879_257236317074_S01_GE1_1100_Jul11_2_2</assay>
                <assay>US11073879_257236317076_S01_GE1_1100_Jul11_1_1</assay>
            </assay_group>
            <assay_group id="g2" label="TRPS1 siRNA 1; B42 subclone 16">
                <assay>US11073879_257236317076_S01_GE1_1100_Jul11_2_4</assay>
                <assay>US11073879_257236317075_S01_GE1_1100_Jul11_1_2</assay>
                <assay>US11073879_257236317074_S01_GE1_1100_Jul11_1_3</assay>
            </assay_group>
            <assay_group id="g3" label="TRPS1 siRNA 2; B42 subclone 11">
                <assay>US11073879_257236317076_S01_GE1_1100_Jul11_1_4</assay>
                <assay>US11073879_257236317074_S01_GE1_1100_Jul11_2_4</assay>
                <assay>US11073879_257236317075_S01_GE1_1100_Jul11_2_4</assay>
            </assay_group>
            <assay_group id="g4" label="TRPS1 siRNA 2; B42 subclone 16">
                <assay>US11073879_257236317074_S01_GE1_1100_Jul11_2_1</assay>
                <assay>US11073879_257236317075_S01_GE1_1100_Jul11_2_3</assay>
                <assay>US11073879_257236317076_S01_GE1_1100_Jul11_1_3</assay>
            </assay_group>
            <assay_group id="g5" label="none; B42 subclone 11">
                <assay>US11073879_257236317076_S01_GE1_1100_Jul11_1_2</assay>
                <assay>US11073879_257236317075_S01_GE1_1100_Jul11_1_3</assay>
                <assay>US11073879_257236317074_S01_GE1_1100_Jul11_1_1</assay>
            </assay_group>
            <assay_group id="g6" label="none; B42 subclone 16">
                <assay>US11073879_257236317076_S01_GE1_1100_Jul11_2_1</assay>
                <assay>US11073879_257236317074_S01_GE1_1100_Jul11_1_2</assay>
                <assay>US11073879_257236317075_S01_GE1_1100_Jul11_1_4</assay>
            </assay_group>
            <assay_group id="g7" label="scrambled control siRNA; B42 subclone 11">
                <assay>US11073879_257236317074_S01_GE1_1100_Jul11_1_4</assay>
                <assay>US11073879_257236317075_S01_GE1_1100_Jul11_2_2</assay>
                <assay>US11073879_257236317076_S01_GE1_1100_Jul11_2_2</assay>
            </assay_group>
            <assay_group id="g8" label="scrambled control siRNA; B42 subclone 16">
                <assay>US11073879_257236317076_S01_GE1_1100_Jul11_2_3</assay>
                <assay>US11073879_257236317075_S01_GE1_1100_Jul11_2_1</assay>
                <assay>US11073879_257236317074_S01_GE1_1100_Jul11_2_3</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g5_g1" cttv_primary="0">
                <name>'TRPS1 siRNA 1' vs 'none' in 'B42 subclone 11'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g6_g2" cttv_primary="0">
                <name>'TRPS1 siRNA 1' vs 'none' in 'B42 subclone 16'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g7_g1" cttv_primary="0">
                <name>'TRPS1 siRNA 1' vs 'scrambled control siRNA' in 'B42 subclone 11'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g8_g2" cttv_primary="0">
                <name>'TRPS1 siRNA 1' vs 'scrambled control siRNA' in 'B42 subclone 16'</name>
                <reference_assay_group>g8</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g5_g3" cttv_primary="0">
                <name>'TRPS1 siRNA 2' vs 'none' in 'B42 subclone 11'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g6_g4" cttv_primary="0">
                <name>'TRPS1 siRNA 2' vs 'none' in 'B42 subclone 16'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g7_g3" cttv_primary="0">
                <name>'TRPS1 siRNA 2' vs 'scrambled control siRNA' in 'B42 subclone 11'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g8_g4" cttv_primary="0">
                <name>'TRPS1 siRNA 2' vs 'scrambled control siRNA' in 'B42 subclone 16'</name>
                <reference_assay_group>g8</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g5_g7" cttv_primary="0">
                <name>'scrambled control siRNA' vs 'none' in 'B42 subclone 11'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g7</test_assay_group>
            </contrast>
            <contrast id="g6_g8" cttv_primary="0">
                <name>'scrambled control siRNA' vs 'none' in 'B42 subclone 16'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g8</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
