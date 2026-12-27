---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-9848/E-MTAB-9848-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-9848/E-MTAB-9848-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-9848/E-MTAB-9848-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="ZNF84 siRNA; doxorubicin; 100 nanomolar">
                <assay>ERR4904500</assay>
                <assay>ERR4904499</assay>
                <assay>ERR4904501</assay>
            </assay_group>
            <assay_group id="g2" label="ZNF84 siRNA; none">
                <assay>ERR4904502</assay>
                <assay>ERR4904505</assay>
                <assay>ERR4904504</assay>
                <assay>ERR4904503</assay>
            </assay_group>
            <assay_group id="g3" label="scrambled siRNA; doxorubicin; 100 nanomolar">
                <assay>ERR4904493</assay>
                <assay>ERR4904492</assay>
                <assay>ERR4904494</assay>
            </assay_group>
            <assay_group id="g4" label="scrambled siRNA; none">
                <assay>ERR4904495</assay>
                <assay>ERR4904496</assay>
                <assay>ERR4904498</assay>
                <assay>ERR4904497</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g4_g2" cttv_primary="0">
                <name>'ZNF84 siRNA' vs 'scrambled siRNA' in 'none'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g3_g1" cttv_primary="0">
                <name>'ZNF84 siRNA' vs 'scrambled siRNA' in 'doxorubicin; 100 nanomolar'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g3" cttv_primary="0">
                <name>'doxorubicin; 100 nanomolar' vs 'none' in 'scrambled siRNA'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g2_g1" cttv_primary="0">
                <name>'doxorubicin; 100 nanomolar' vs 'none' in 'ZNF84 siRNA'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
