---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-61966/E-GEOD-61966-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-61966/E-GEOD-61966-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-61966/E-GEOD-61966-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="501Mel; control">
                <assay>SRR1594533</assay>
                <assay>SRR1594532</assay>
                <assay>SRR1594531</assay>
            </assay_group>
            <assay_group id="g2" label="501Mel; shBRG1 knockdown">
                <assay>SRR1594536</assay>
                <assay>SRR1594535</assay>
                <assay>SRR1594534</assay>
            </assay_group>
            <assay_group id="g3" label="Hermes 3A; control">
                <assay>SRR1594541</assay>
                <assay>SRR1594542</assay>
                <assay>SRR1594543</assay>
            </assay_group>
            <assay_group id="g4" label="Hermes 3A; shBRG1 knockdown">
                <assay>SRR1594547</assay>
                <assay>SRR1594549</assay>
                <assay>SRR1594548</assay>
            </assay_group>
            <assay_group id="g5" label="Hermes 3A; shMITF knockdown">
                <assay>SRR1594545</assay>
                <assay>SRR1594544</assay>
                <assay>SRR1594546</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'501Mel; shBRG1 knockdown' vs '501Mel; control'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g3_g4">
                <name>'Hermes 3A; shBRG1 knockdown' vs 'Hermes 3A; control'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g3_g5">
                <name>'Hermes 3A; shMITF knockdown' vs 'Hermes 3A; control'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
