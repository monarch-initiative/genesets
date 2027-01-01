---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6298/E-MTAB-6298-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6298/E-MTAB-6298-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6298/E-MTAB-6298-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="free; 24 hours with hMSC Adipogenic Differentiation Bullet Kit">
                <assay>ERR2217968</assay>
                <assay>ERR2217964</assay>
                <assay>ERR2217972</assay>
            </assay_group>
            <assay_group id="g2" label="free; 24 hours with hMSC Osteogenic Bullet Kit">
                <assay>ERR2217988</assay>
                <assay>ERR2217996</assay>
                <assay>ERR2217992</assay>
            </assay_group>
            <assay_group id="g3" label="free; none">
                <assay>ERR2217984</assay>
                <assay>ERR2217980</assay>
                <assay>ERR2217976</assay>
            </assay_group>
            <assay_group id="g4" label="monosome; 24 hours with hMSC Adipogenic Differentiation Bullet Kit">
                <assay>ERR2217965</assay>
                <assay>ERR2217969</assay>
                <assay>ERR2217973</assay>
            </assay_group>
            <assay_group id="g5" label="monosome; 24 hours with hMSC Osteogenic Bullet Kit">
                <assay>ERR2217989</assay>
                <assay>ERR2217997</assay>
                <assay>ERR2217993</assay>
            </assay_group>
            <assay_group id="g6" label="monosome; none">
                <assay>ERR2217977</assay>
                <assay>ERR2217985</assay>
                <assay>ERR2217981</assay>
            </assay_group>
            <assay_group id="g7" label="polysome; 24 hours with hMSC Adipogenic Differentiation Bullet Kit">
                <assay>ERR2217970</assay>
                <assay>ERR2217974</assay>
                <assay>ERR2217966</assay>
            </assay_group>
            <assay_group id="g8" label="polysome; 24 hours with hMSC Osteogenic Bullet Kit">
                <assay>ERR2217990</assay>
                <assay>ERR2217994</assay>
                <assay>ERR2217998</assay>
            </assay_group>
            <assay_group id="g9" label="polysome; none">
                <assay>ERR2217982</assay>
                <assay>ERR2217978</assay>
                <assay>ERR2217986</assay>
            </assay_group>
            <assay_group id="g10" label="total; 24 hours with hMSC Adipogenic Differentiation Bullet Kit">
                <assay>ERR2217975</assay>
                <assay>ERR2217971</assay>
                <assay>ERR2217967</assay>
            </assay_group>
            <assay_group id="g11" label="total; 24 hours with hMSC Osteogenic Bullet Kit">
                <assay>ERR2217999</assay>
                <assay>ERR2217995</assay>
                <assay>ERR2217991</assay>
            </assay_group>
            <assay_group id="g12" label="total; none">
                <assay>ERR2217979</assay>
                <assay>ERR2217983</assay>
                <assay>ERR2217987</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g1" cttv_primary="0">
                <name>'24 hours with hMSC Adipogenic Differentiation Bullet Kit' vs 'none' in 'free'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="TL10">
                            <assay>ERR2217984</assay>
                            <assay>ERR2217972</assay>
                        </batch>
                        <batch value="TL01">
                            <assay>ERR2217976</assay>
                            <assay>ERR2217964</assay>
                        </batch>
                        <batch value="TL02">
                            <assay>ERR2217980</assay>
                            <assay>ERR2217968</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g3_g2" cttv_primary="0">
                <name>'24 hours with hMSC Osteogenic Bullet Kit' vs 'none' in 'free'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="TL01">
                            <assay>ERR2217988</assay>
                            <assay>ERR2217976</assay>
                        </batch>
                        <batch value="TL10">
                            <assay>ERR2217996</assay>
                            <assay>ERR2217984</assay>
                        </batch>
                        <batch value="TL02">
                            <assay>ERR2217992</assay>
                            <assay>ERR2217980</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g6_g4" cttv_primary="0">
                <name>'24 hours with hMSC Adipogenic Differentiation Bullet Kit' vs 'none' in 'monosome'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="TL02">
                            <assay>ERR2217981</assay>
                            <assay>ERR2217969</assay>
                        </batch>
                        <batch value="TL10">
                            <assay>ERR2217985</assay>
                            <assay>ERR2217973</assay>
                        </batch>
                        <batch value="TL01">
                            <assay>ERR2217965</assay>
                            <assay>ERR2217977</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g6_g5" cttv_primary="0">
                <name>'24 hours with hMSC Osteogenic Bullet Kit' vs 'none' in 'monosome'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="TL02">
                            <assay>ERR2217981</assay>
                            <assay>ERR2217993</assay>
                        </batch>
                        <batch value="TL10">
                            <assay>ERR2217997</assay>
                            <assay>ERR2217985</assay>
                        </batch>
                        <batch value="TL01">
                            <assay>ERR2217989</assay>
                            <assay>ERR2217977</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g9_g7" cttv_primary="0">
                <name>'24 hours with hMSC Adipogenic Differentiation Bullet Kit' vs 'none' in 'polysome'</name>
                <reference_assay_group>g9</reference_assay_group>
                <test_assay_group>g7</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="TL10">
                            <assay>ERR2217986</assay>
                            <assay>ERR2217974</assay>
                        </batch>
                        <batch value="TL01">
                            <assay>ERR2217966</assay>
                            <assay>ERR2217978</assay>
                        </batch>
                        <batch value="TL02">
                            <assay>ERR2217982</assay>
                            <assay>ERR2217970</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g9_g8" cttv_primary="0">
                <name>'24 hours with hMSC Osteogenic Bullet Kit' vs 'none' in 'polysome'</name>
                <reference_assay_group>g9</reference_assay_group>
                <test_assay_group>g8</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="TL02">
                            <assay>ERR2217982</assay>
                            <assay>ERR2217994</assay>
                        </batch>
                        <batch value="TL01">
                            <assay>ERR2217990</assay>
                            <assay>ERR2217978</assay>
                        </batch>
                        <batch value="TL10">
                            <assay>ERR2217986</assay>
                            <assay>ERR2217998</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g12_g10" cttv_primary="0">
                <name>'24 hours with hMSC Adipogenic Differentiation Bullet Kit' vs 'none' in 'total'</name>
                <reference_assay_group>g12</reference_assay_group>
                <test_assay_group>g10</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="TL10">
                            <assay>ERR2217987</assay>
                            <assay>ERR2217975</assay>
                        </batch>
                        <batch value="TL01">
                            <assay>ERR2217967</assay>
                            <assay>ERR2217979</assay>
                        </batch>
                        <batch value="TL02">
                            <assay>ERR2217971</assay>
                            <assay>ERR2217983</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g12_g11" cttv_primary="0">
                <name>'24 hours with hMSC Osteogenic Bullet Kit' vs 'none' in 'total'</name>
                <reference_assay_group>g12</reference_assay_group>
                <test_assay_group>g11</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="TL10">
                            <assay>ERR2217999</assay>
                            <assay>ERR2217987</assay>
                        </batch>
                        <batch value="TL01">
                            <assay>ERR2217991</assay>
                            <assay>ERR2217979</assay>
                        </batch>
                        <batch value="TL02">
                            <assay>ERR2217983</assay>
                            <assay>ERR2217995</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
