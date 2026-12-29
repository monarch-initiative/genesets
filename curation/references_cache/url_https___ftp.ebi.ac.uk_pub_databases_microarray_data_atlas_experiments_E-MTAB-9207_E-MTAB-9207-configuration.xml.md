---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-9207/E-MTAB-9207-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-9207/E-MTAB-9207-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-9207/E-MTAB-9207-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="CFIm25 siRNA; KRAS-G13D expression">
                <assay>ERR4231025</assay>
                <assay>ERR4231024</assay>
                <assay>ERR4231026</assay>
            </assay_group>
            <assay_group id="g2" label="CFIm25 siRNA; wild type genotype">
                <assay>ERR4231028</assay>
                <assay>ERR4231029</assay>
                <assay>ERR4231027</assay>
            </assay_group>
            <assay_group id="g3" label="scrambled siRNA; KRAS-G13D expression">
                <assay>ERR4231030</assay>
                <assay>ERR4231031</assay>
                <assay>ERR4231032</assay>
            </assay_group>
            <assay_group id="g4" label="scrambled siRNA; wild type genotype">
                <assay>ERR4231035</assay>
                <assay>ERR4231034</assay>
                <assay>ERR4231033</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1" cttv_primary="0">
                <name>'KRAS-G13D expression' vs 'wild type genotype' in 'CFIm25 siRNA'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
                <batch_effects>
                    <batch_effect name="replicate">
                        <batch value="2">
                            <assay>ERR4231028</assay>
                            <assay>ERR4231025</assay>
                        </batch>
                        <batch value="3">
                            <assay>ERR4231029</assay>
                            <assay>ERR4231026</assay>
                        </batch>
                        <batch value="1">
                            <assay>ERR4231027</assay>
                            <assay>ERR4231024</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g4_g3" cttv_primary="0">
                <name>'KRAS-G13D expression' vs 'wild type genotype' in 'scrambled siRNA'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
                <batch_effects>
                    <batch_effect name="replicate">
                        <batch value="3">
                            <assay>ERR4231032</assay>
                            <assay>ERR4231035</assay>
                        </batch>
                        <batch value="2">
                            <assay>ERR4231031</assay>
                            <assay>ERR4231034</assay>
                        </batch>
                        <batch value="1">
                            <assay>ERR4231033</assay>
                            <assay>ERR4231030</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g3_g1" cttv_primary="0">
                <name>'CFIm25 siRNA' vs 'scrambled siRNA' in 'KRAS-G13D expression'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
                <batch_effects>
                    <batch_effect name="replicate">
                        <batch value="1">
                            <assay>ERR4231030</assay>
                            <assay>ERR4231024</assay>
                        </batch>
                        <batch value="2">
                            <assay>ERR4231031</assay>
                            <assay>ERR4231025</assay>
                        </batch>
                        <batch value="3">
                            <assay>ERR4231032</assay>
                            <assay>ERR4231026</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g4_g2" cttv_primary="0">
                <name>'CFIm25 siRNA' vs 'scrambled siRNA' in 'wild type genotype'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
                <batch_effects>
                    <batch_effect name="replicate">
                        <batch value="3">
                            <assay>ERR4231029</assay>
                            <assay>ERR4231035</assay>
                        </batch>
                        <batch value="2">
                            <assay>ERR4231028</assay>
                            <assay>ERR4231034</assay>
                        </batch>
                        <batch value="1">
                            <assay>ERR4231027</assay>
                            <assay>ERR4231033</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
