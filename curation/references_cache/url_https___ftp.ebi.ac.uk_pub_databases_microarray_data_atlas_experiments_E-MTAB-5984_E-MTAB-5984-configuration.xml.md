---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5984/E-MTAB-5984-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5984/E-MTAB-5984-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5984/E-MTAB-5984-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="none; 0; 1 day">
                <assay>ERR2097733</assay>
                <assay>ERR2097732</assay>
                <assay>ERR2097730</assay>
                <assay>ERR2097735</assay>
                <assay>ERR2097734</assay>
            </assay_group>
            <assay_group id="g2" label="none; 0; 2 day">
                <assay>ERR2097742</assay>
                <assay>ERR2097743</assay>
                <assay>ERR2097745</assay>
                <assay>ERR2097744</assay>
                <assay>ERR2097747</assay>
                <assay>ERR2097746</assay>
            </assay_group>
            <assay_group id="g3" label="none; 0; 3 day">
                <assay>ERR2097756</assay>
                <assay>ERR2097757</assay>
                <assay>ERR2097758</assay>
                <assay>ERR2097759</assay>
                <assay>ERR2097755</assay>
                <assay>ERR2097754</assay>
            </assay_group>
            <assay_group id="g4" label="none; 0; 6 day">
                <assay>ERR2097770</assay>
                <assay>ERR2097771</assay>
                <assay>ERR2097766</assay>
                <assay>ERR2097767</assay>
                <assay>ERR2097769</assay>
                <assay>ERR2097768</assay>
            </assay_group>
            <assay_group id="g5" label="valproic acid; 15 millimolar; 1 day">
                <assay>ERR2097738</assay>
                <assay>ERR2097739</assay>
                <assay>ERR2097740</assay>
                <assay>ERR2097741</assay>
                <assay>ERR2097737</assay>
                <assay>ERR2097736</assay>
            </assay_group>
            <assay_group id="g6" label="valproic acid; 15 millimolar; 2 day">
                <assay>ERR2097748</assay>
                <assay>ERR2097749</assay>
                <assay>ERR2097750</assay>
                <assay>ERR2097751</assay>
                <assay>ERR2097752</assay>
                <assay>ERR2097753</assay>
            </assay_group>
            <assay_group id="g7" label="valproic acid; 15 millimolar; 3 day">
                <assay>ERR2097763</assay>
                <assay>ERR2097762</assay>
                <assay>ERR2097760</assay>
                <assay>ERR2097761</assay>
                <assay>ERR2097765</assay>
                <assay>ERR2097764</assay>
            </assay_group>
            <assay_group id="g8" label="valproic acid; 15 millimolar; 6 day">
                <assay>ERR2097776</assay>
                <assay>ERR2097777</assay>
                <assay>ERR2097772</assay>
                <assay>ERR2097773</assay>
                <assay>ERR2097775</assay>
                <assay>ERR2097774</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g5" cttv_primary="0">
                <name>'valproic acid; 15 millimolar' vs 'control' at '1 day'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
            <contrast id="g2_g6" cttv_primary="0">
                <name>'valproic acid; 15 millimolar' vs 'control' at '2 day'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
            </contrast>
            <contrast id="g3_g7" cttv_primary="0">
                <name>'valproic acid; 15 millimolar' vs 'control' at '3 day'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g7</test_assay_group>
            </contrast>
            <contrast id="g4_g8" cttv_primary="0">
                <name>'valproic acid; 15 millimolar' vs 'control' at '6 day'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g8</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
