---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8446/E-MTAB-8446-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8446/E-MTAB-8446-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8446/E-MTAB-8446-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="KLF5 knockdown by siRNA">
                <assay>ERR3597409</assay>
                <assay>ERR3597408</assay>
                <assay>ERR3597410</assay>
            </assay_group>
            <assay_group id="g2" label="scrambled siRNA">
                <assay>ERR3597413</assay>
                <assay>ERR3597411</assay>
                <assay>ERR3597412</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1" cttv_primary="0">
                <name>'KLF5 knockdown by siRNA' vs 'scrambled siRNA'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
