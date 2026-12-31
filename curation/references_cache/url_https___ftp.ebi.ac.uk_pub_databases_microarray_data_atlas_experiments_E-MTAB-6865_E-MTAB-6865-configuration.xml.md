---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6865/E-MTAB-6865-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6865/E-MTAB-6865-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6865/E-MTAB-6865-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="CD3/CD28 beads; none">
                <assay>ERR2618706</assay>
                <assay>ERR2618698</assay>
                <assay>ERR2618702</assay>
                <assay>ERR2618707</assay>
                <assay>ERR2618700</assay>
                <assay>ERR2618708</assay>
                <assay>ERR2618703</assay>
                <assay>ERR2618711</assay>
                <assay>ERR2618697</assay>
                <assay>ERR2618712</assay>
                <assay>ERR2618705</assay>
                <assay>ERR2618704</assay>
                <assay>ERR2618699</assay>
                <assay>ERR2618709</assay>
                <assay>ERR2618710</assay>
                <assay>ERR2618701</assay>
            </assay_group>
            <assay_group id="g2" label="none; injected in NSG mouse">
                <assay>ERR2618666</assay>
                <assay>ERR2618662</assay>
                <assay>ERR2618657</assay>
                <assay>ERR2618667</assay>
                <assay>ERR2618654</assay>
                <assay>ERR2618656</assay>
                <assay>ERR2618658</assay>
                <assay>ERR2618665</assay>
                <assay>ERR2618660</assay>
                <assay>ERR2618653</assay>
                <assay>ERR2618668</assay>
                <assay>ERR2618661</assay>
                <assay>ERR2618663</assay>
                <assay>ERR2618659</assay>
                <assay>ERR2618655</assay>
                <assay>ERR2618715</assay>
                <assay>ERR2618714</assay>
                <assay>ERR2618713</assay>
                <assay>ERR2618716</assay>
                <assay>ERR2618664</assay>
            </assay_group>
            <assay_group id="g3" label="none; injected in NSG-HLA-A2/HHD mouse">
                <assay>ERR2618679</assay>
                <assay>ERR2618671</assay>
                <assay>ERR2618684</assay>
                <assay>ERR2618682</assay>
                <assay>ERR2618674</assay>
                <assay>ERR2618676</assay>
                <assay>ERR2618678</assay>
                <assay>ERR2618672</assay>
                <assay>ERR2618680</assay>
                <assay>ERR2618675</assay>
                <assay>ERR2618673</assay>
                <assay>ERR2618677</assay>
                <assay>ERR2618681</assay>
                <assay>ERR2618669</assay>
                <assay>ERR2618670</assay>
                <assay>ERR2618683</assay>
            </assay_group>
            <assay_group id="g4" label="none; none">
                <assay>ERR2618685</assay>
                <assay>ERR2618651</assay>
                <assay>ERR2618693</assay>
                <assay>ERR2618652</assay>
                <assay>ERR2618686</assay>
                <assay>ERR2618688</assay>
                <assay>ERR2618687</assay>
                <assay>ERR2618649</assay>
                <assay>ERR2618694</assay>
                <assay>ERR2618695</assay>
                <assay>ERR2618650</assay>
                <assay>ERR2618696</assay>
                <assay>ERR2618689</assay>
                <assay>ERR2618692</assay>
                <assay>ERR2618690</assay>
                <assay>ERR2618691</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g4_g1" cttv_primary="0">
                <name>'CD3/CD28 beads' vs 'none' in 'none'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="Donor 3">
                            <assay>ERR2618689</assay>
                            <assay>ERR2618706</assay>
                            <assay>ERR2618705</assay>
                            <assay>ERR2618708</assay>
                            <assay>ERR2618691</assay>
                            <assay>ERR2618690</assay>
                            <assay>ERR2618707</assay>
                            <assay>ERR2618692</assay>
                        </batch>
                        <batch value="Donor 2">
                            <assay>ERR2618701</assay>
                            <assay>ERR2618704</assay>
                            <assay>ERR2618685</assay>
                            <assay>ERR2618686</assay>
                            <assay>ERR2618688</assay>
                            <assay>ERR2618687</assay>
                            <assay>ERR2618703</assay>
                            <assay>ERR2618702</assay>
                        </batch>
                        <batch value="Donor 4">
                            <assay>ERR2618694</assay>
                            <assay>ERR2618710</assay>
                            <assay>ERR2618712</assay>
                            <assay>ERR2618693</assay>
                            <assay>ERR2618696</assay>
                            <assay>ERR2618695</assay>
                            <assay>ERR2618711</assay>
                            <assay>ERR2618709</assay>
                        </batch>
                        <batch value="Donor 1">
                            <assay>ERR2618700</assay>
                            <assay>ERR2618697</assay>
                            <assay>ERR2618652</assay>
                            <assay>ERR2618649</assay>
                            <assay>ERR2618650</assay>
                            <assay>ERR2618698</assay>
                            <assay>ERR2618699</assay>
                            <assay>ERR2618651</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g4_g2" cttv_primary="0">
                <name>'injected in NSG mouse' vs 'none' in 'none'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="Donor 2">
                            <assay>ERR2618687</assay>
                            <assay>ERR2618688</assay>
                            <assay>ERR2618654</assay>
                            <assay>ERR2618655</assay>
                            <assay>ERR2618656</assay>
                            <assay>ERR2618686</assay>
                            <assay>ERR2618685</assay>
                            <assay>ERR2618653</assay>
                        </batch>
                        <batch value="Donor 3">
                            <assay>ERR2618663</assay>
                            <assay>ERR2618660</assay>
                            <assay>ERR2618658</assay>
                            <assay>ERR2618689</assay>
                            <assay>ERR2618657</assay>
                            <assay>ERR2618664</assay>
                            <assay>ERR2618659</assay>
                            <assay>ERR2618662</assay>
                            <assay>ERR2618690</assay>
                            <assay>ERR2618691</assay>
                            <assay>ERR2618692</assay>
                            <assay>ERR2618661</assay>
                        </batch>
                        <batch value="Donor 4">
                            <assay>ERR2618695</assay>
                            <assay>ERR2618666</assay>
                            <assay>ERR2618668</assay>
                            <assay>ERR2618665</assay>
                            <assay>ERR2618667</assay>
                            <assay>ERR2618694</assay>
                            <assay>ERR2618693</assay>
                            <assay>ERR2618696</assay>
                        </batch>
                        <batch value="Donor 1">
                            <assay>ERR2618650</assay>
                            <assay>ERR2618651</assay>
                            <assay>ERR2618715</assay>
                            <assay>ERR2618713</assay>
                            <assay>ERR2618716</assay>
                            <assay>ERR2618649</assay>
                            <assay>ERR2618714</assay>
                            <assay>ERR2618652</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g4_g3" cttv_primary="0">
                <name>'injected in NSG-HLA-A2/HHD mouse' vs 'none' in 'none'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
