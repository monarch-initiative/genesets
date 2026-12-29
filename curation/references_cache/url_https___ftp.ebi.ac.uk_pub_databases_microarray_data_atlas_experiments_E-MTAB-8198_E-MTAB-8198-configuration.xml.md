---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8198/E-MTAB-8198-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8198/E-MTAB-8198-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8198/E-MTAB-8198-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="PEO14; EPZ004777; 6.4 micromolar">
                <assay>ERR3456450</assay>
                <assay>ERR3456449</assay>
                <assay>ERR3456451</assay>
            </assay_group>
            <assay_group id="g2" label="PEO14; dimethyl sulfoxide; 1E-08 molar">
                <assay>ERR3456441</assay>
                <assay>ERR3456442</assay>
                <assay>ERR3456440</assay>
            </assay_group>
            <assay_group id="g3" label="PEO1; EPZ004777; 6.4 micromolar">
                <assay>ERR3456447</assay>
                <assay>ERR3456448</assay>
                <assay>ERR3456446</assay>
            </assay_group>
            <assay_group id="g4" label="PEO1; ICI 182,780; 1E-08 molar">
                <assay>ERR3456456</assay>
                <assay>ERR3456455</assay>
                <assay>ERR3456457</assay>
            </assay_group>
            <assay_group id="g5" label="PEO1; dimethyl sulfoxide; 1E-08 molar">
                <assay>ERR3456438</assay>
                <assay>ERR3456437</assay>
                <assay>ERR3456439</assay>
            </assay_group>
            <assay_group id="g6" label="PEO4; EPZ004777; 6.4 micromolar">
                <assay>ERR3456452</assay>
                <assay>ERR3456454</assay>
                <assay>ERR3456453</assay>
            </assay_group>
            <assay_group id="g7" label="PEO4; ICI 182,780; 1E-08 molar">
                <assay>ERR3456458</assay>
                <assay>ERR3456460</assay>
                <assay>ERR3456459</assay>
            </assay_group>
            <assay_group id="g8" label="PEO4; dimethyl sulfoxide; 1E-08 molar">
                <assay>ERR3456443</assay>
                <assay>ERR3456445</assay>
                <assay>ERR3456444</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g5_g4" cttv_primary="0">
                <name>'ICI 182,780; 1E-08 molar' vs 'dimethyl sulfoxide; 1E-08 molar' in 'PEO1'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g5_g3" cttv_primary="0">
                <name>'EPZ004777; 6.4 micromolar' vs 'dimethyl sulfoxide; 1E-08 molar' in 'PEO1'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g8_g6" cttv_primary="0">
                <name>'EPZ004777; 6.4 micromolar' vs 'dimethyl sulfoxide; 1E-08 molar' in 'PEO4'</name>
                <reference_assay_group>g8</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
            </contrast>
            <contrast id="g8_g7" cttv_primary="0">
                <name>'ICI 182,780; 1E-08 molar' vs 'dimethyl sulfoxide; 1E-08 molar' in 'PEO4'</name>
                <reference_assay_group>g8</reference_assay_group>
                <test_assay_group>g7</test_assay_group>
            </contrast>
            <contrast id="g2_g1" cttv_primary="0">
                <name>'EPZ004777; 6.4 micromolar' vs 'dimethyl sulfoxide; 1E-08 molar' in 'PEO14'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
