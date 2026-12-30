---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-8286/E-GEOD-8286-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-8286/E-GEOD-8286-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-8286/E-GEOD-8286-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-33</array_design>
        <assay_groups>
            <assay_group id="g1" label="16 hour">
                <assay>Mono16h3-31, Monocytes 16h-sample 1</assay>
                <assay>Mono16h4-14, Monocytes 16h-sample 2</assay>
                <assay>Mono16h4-21, Monocytes 16h-sample 3</assay>
            </assay_group>
            <assay_group id="g2" label="168 hour">
                <assay>MO7-9, Macropage sample 1</assay>
                <assay>MOA10-22, Macrophage sample 2</assay>
                <assay>MOB11-4, Macrophage sample 3</assay>
            </assay_group>
            <assay_group id="g3" label="0 hour">
                <assay>MONOB10-22, Monocytes 0h-sample 2</assay>
                <assay>MONO7-9, Monocytes 0h-sample 1</assay>
                <assay>MONOB11-4, Monocytes 0h-sample 3</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g1">
                <name>'differentiating monocyte' at '16 hour' vs '0 hour'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g3_g2">
                <name>'differentiated macrophage' at '168 hour' vs '0 hour'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
