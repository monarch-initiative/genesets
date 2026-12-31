---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5752/E-MTAB-5752-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5752/E-MTAB-5752-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5752/E-MTAB-5752-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="colony stimulating factor 1 and QVD [Q-Val-Asp(non-omethylated)-OPh]; 3 day">
                <assay>ERR1989785</assay>
                <assay>ERR1989787</assay>
                <assay>ERR1989786</assay>
            </assay_group>
            <assay_group id="g2" label="colony stimulating factor 1; 3 day">
                <assay>ERR1989781</assay>
                <assay>ERR1989782</assay>
                <assay>ERR1989783</assay>
                <assay>ERR1989784</assay>
            </assay_group>
            <assay_group id="g3" label="granulocyte macrophage colony-stimulating factor; 3 day">
                <assay>ERR1989788</assay>
                <assay>ERR1989790</assay>
                <assay>ERR1989789</assay>
            </assay_group>
            <assay_group id="g4" label="none; 0 day">
                <assay>ERR1989780</assay>
                <assay>ERR1989778</assay>
                <assay>ERR1989777</assay>
                <assay>ERR1989776</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g4_g1" cttv_primary="0">
                <name>'colony stimulating factor 1 and QVD [Q-Val-Asp(non-omethylated)-OPh]' at '3 day' vs 'none' at '0 day'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="A">
                            <assay>ERR1989776</assay>
                            <assay>ERR1989777</assay>
                            <assay>ERR1989785</assay>
                        </batch>
                        <batch value="B">
                            <assay>ERR1989786</assay>
                            <assay>ERR1989778</assay>
                        </batch>
                        <batch value="C">
                            <assay>ERR1989780</assay>
                            <assay>ERR1989787</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g4_g2" cttv_primary="0">
                <name>'colony stimulating factor 1' at '3 day' vs 'none' at '0 day'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="A">
                            <assay>ERR1989776</assay>
                            <assay>ERR1989777</assay>
                            <assay>ERR1989781</assay>
                        </batch>
                        <batch value="B">
                            <assay>ERR1989778</assay>
                            <assay>ERR1989782</assay>
                        </batch>
                        <batch value="C">
                            <assay>ERR1989784</assay>
                            <assay>ERR1989780</assay>
                            <assay>ERR1989783</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g4_g3" cttv_primary="0">
                <name>'granulocyte macrophage colony-stimulating factor' at '3 day' vs 'none' at '0 day'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="A">
                            <assay>ERR1989776</assay>
                            <assay>ERR1989777</assay>
                            <assay>ERR1989788</assay>
                        </batch>
                        <batch value="B">
                            <assay>ERR1989778</assay>
                            <assay>ERR1989789</assay>
                        </batch>
                        <batch value="C">
                            <assay>ERR1989780</assay>
                            <assay>ERR1989790</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
