---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8802/E-MTAB-8802-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8802/E-MTAB-8802-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8802/E-MTAB-8802-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="DMEM/F12 with glutamax">
                <assay>ERR3932726</assay>
                <assay>ERR3932728</assay>
                <assay>ERR3932727</assay>
            </assay_group>
            <assay_group id="g2" label="Neurobasal medium">
                <assay>ERR3932731</assay>
                <assay>ERR3932729</assay>
                <assay>ERR3932730</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g2">
                <name>'Neurobasal medium' vs 'DMEM/F12 with glutamax'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
