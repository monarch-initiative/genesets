---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-10503/E-MTAB-10503-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-10503/E-MTAB-10503-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-10503/E-MTAB-10503-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="Mia3/TANGO1 L+/S- 1">
                <assay>ERR5983878</assay>
                <assay>ERR5983879</assay>
                <assay>ERR5983876</assay>
                <assay>ERR5983877</assay>
                <assay>ERR5983868</assay>
                <assay>ERR5983871</assay>
                <assay>ERR5983870</assay>
                <assay>ERR5983869</assay>
                <assay>ERR5983872</assay>
                <assay>ERR5983874</assay>
                <assay>ERR5983875</assay>
                <assay>ERR5983873</assay>
            </assay_group>
            <assay_group id="g2" label="Mia3/TANGO1 L+/S- 2">
                <assay>ERR5983889</assay>
                <assay>ERR5983888</assay>
                <assay>ERR5983890</assay>
                <assay>ERR5983891</assay>
                <assay>ERR5983882</assay>
                <assay>ERR5983881</assay>
                <assay>ERR5983880</assay>
                <assay>ERR5983883</assay>
                <assay>ERR5983886</assay>
                <assay>ERR5983887</assay>
                <assay>ERR5983884</assay>
                <assay>ERR5983885</assay>
            </assay_group>
            <assay_group id="g3" label="Mia3/TANGO1 L-/S- 1">
                <assay>ERR5983854</assay>
                <assay>ERR5983853</assay>
                <assay>ERR5983852</assay>
                <assay>ERR5983855</assay>
                <assay>ERR5983846</assay>
                <assay>ERR5983847</assay>
                <assay>ERR5983845</assay>
                <assay>ERR5983844</assay>
                <assay>ERR5983851</assay>
                <assay>ERR5983848</assay>
                <assay>ERR5983850</assay>
                <assay>ERR5983849</assay>
            </assay_group>
            <assay_group id="g4" label="Mia3/TANGO1 L-/S- 2">
                <assay>ERR5983867</assay>
                <assay>ERR5983866</assay>
                <assay>ERR5983864</assay>
                <assay>ERR5983865</assay>
                <assay>ERR5983857</assay>
                <assay>ERR5983856</assay>
                <assay>ERR5983858</assay>
                <assay>ERR5983859</assay>
                <assay>ERR5983862</assay>
                <assay>ERR5983860</assay>
                <assay>ERR5983863</assay>
                <assay>ERR5983861</assay>
            </assay_group>
            <assay_group id="g5" label="Mia3/TANGO1 Ldelta/S- 1">
                <assay>ERR5983895</assay>
                <assay>ERR5983892</assay>
                <assay>ERR5983893</assay>
                <assay>ERR5983894</assay>
                <assay>ERR5983903</assay>
                <assay>ERR5983901</assay>
                <assay>ERR5983900</assay>
                <assay>ERR5983902</assay>
                <assay>ERR5983898</assay>
                <assay>ERR5983899</assay>
                <assay>ERR5983896</assay>
                <assay>ERR5983897</assay>
            </assay_group>
            <assay_group id="g6" label="Mia3/TANGO1 Ldelta/S- 2">
                <assay>ERR5983914</assay>
                <assay>ERR5983915</assay>
                <assay>ERR5983913</assay>
                <assay>ERR5983912</assay>
                <assay>ERR5983904</assay>
                <assay>ERR5983905</assay>
                <assay>ERR5983907</assay>
                <assay>ERR5983906</assay>
                <assay>ERR5983910</assay>
                <assay>ERR5983911</assay>
                <assay>ERR5983909</assay>
                <assay>ERR5983908</assay>
            </assay_group>
            <assay_group id="g7" label="none">
                <assay>ERR5983919</assay>
                <assay>ERR5983917</assay>
                <assay>ERR5983918</assay>
                <assay>ERR5983916</assay>
                <assay>ERR5983925</assay>
                <assay>ERR5983926</assay>
                <assay>ERR5983924</assay>
                <assay>ERR5983927</assay>
                <assay>ERR5983922</assay>
                <assay>ERR5983923</assay>
                <assay>ERR5983921</assay>
                <assay>ERR5983920</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g7_g1" cttv_primary="0">
                <name>'Mia3/TANGO1 L+/S- 1' vs 'none'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g7_g2" cttv_primary="0">
                <name>'Mia3/TANGO1 L+/S- 2' vs 'none'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g7_g3" cttv_primary="0">
                <name>'Mia3/TANGO1 L-/S- 1' vs 'none'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g7_g4" cttv_primary="0">
                <name>'Mia3/TANGO1 L-/S- 2' vs 'none'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g7_g5" cttv_primary="0">
                <name>'Mia3/TANGO1 Ldelta/S- 1' vs 'none'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
            <contrast id="g7_g6" cttv_primary="0">
                <name>'Mia3/TANGO1 Ldelta/S- 2' vs 'none'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
