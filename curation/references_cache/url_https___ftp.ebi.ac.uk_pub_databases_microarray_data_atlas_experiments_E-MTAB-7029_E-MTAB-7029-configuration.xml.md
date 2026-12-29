---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7029/E-MTAB-7029-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7029/E-MTAB-7029-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7029/E-MTAB-7029-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="CHIR 99021; 10 micromolar; Tcf/Lef knockout of all four isoforms">
                <assay>ERR2708148</assay>
                <assay>ERR2708150</assay>
                <assay>ERR2708149</assay>
            </assay_group>
            <assay_group id="g2" label="CHIR 99021; 10 micromolar; beta-catenin knockout">
                <assay>ERR2708152</assay>
                <assay>ERR2708153</assay>
                <assay>ERR2708151</assay>
            </assay_group>
            <assay_group id="g3" label="CHIR 99021; 10 micromolar; wild type genotype">
                <assay>ERR2708154</assay>
                <assay>ERR2708155</assay>
                <assay>ERR2708156</assay>
            </assay_group>
            <assay_group id="g4" label="none; Tcf/Lef knockout of all four isoforms">
                <assay>ERR2708158</assay>
                <assay>ERR2708159</assay>
                <assay>ERR2708157</assay>
            </assay_group>
            <assay_group id="g5" label="none; beta-catenin knockout">
                <assay>ERR2708160</assay>
                <assay>ERR2708162</assay>
                <assay>ERR2708161</assay>
            </assay_group>
            <assay_group id="g6" label="none; wild type genotype">
                <assay>ERR2708163</assay>
                <assay>ERR2708165</assay>
                <assay>ERR2708164</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g6_g3" cttv_primary="0">
                <name>'CHIR 99021; 10 micromolar' vs 'none' in 'wild type genotype'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g4_g1" cttv_primary="0">
                <name>'CHIR 99021; 10 micromolar' vs 'none' in 'Tcf/Lef knockout of all four isoforms'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g5_g2" cttv_primary="0">
                <name>'CHIR 99021; 10 micromolar' vs 'none' in 'beta-catenin knockout'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g6_g4" cttv_primary="0">
                <name>'Tcf/Lef knockout of all four isoforms' vs 'wild type genotype' in 'none'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g3_g1" cttv_primary="0">
                <name>'Tcf/Lef knockout of all four isoforms' vs 'wild type genotype' in 'CHIR 99021; 10 micromolar'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g6_g5" cttv_primary="0">
                <name>'beta-catenin knockout' vs 'wild type genotype' in 'none'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
            <contrast id="g3_g2" cttv_primary="0">
                <name>'beta-catenin knockout' vs 'wild type genotype' in 'CHIR 99021; 10 micromolar'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
