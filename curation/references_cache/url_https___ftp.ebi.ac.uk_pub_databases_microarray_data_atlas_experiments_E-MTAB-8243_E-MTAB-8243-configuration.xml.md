---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8243/E-MTAB-8243-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8243/E-MTAB-8243-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-8243/E-MTAB-8243-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="ICG-001 (2.5 micromolar)">
                <assay>ERR3477304</assay>
                <assay>ERR3477305</assay>
                <assay>ERR3477303</assay>
            </assay_group>
            <assay_group id="g2" label="JQ1 (250 micromolar)">
                <assay>ERR3477311</assay>
                <assay>ERR3477309</assay>
                <assay>ERR3477310</assay>
            </assay_group>
            <assay_group id="g3" label="JQ1 (250 micromolar); ICG-001 (2.5 micromolar)">
                <assay>ERR3477308</assay>
                <assay>ERR3477306</assay>
                <assay>ERR3477307</assay>
            </assay_group>
            <assay_group id="g4" label="dimethyl sulfoxide">
                <assay>ERR3477302</assay>
                <assay>ERR3477300</assay>
                <assay>ERR3477301</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g4_g1" cttv_primary="0">
                <name>'ICG-001 (2.5 micromolar)' vs 'dimethyl sulfoxide'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g2" cttv_primary="0">
                <name>'JQ1 (250 micromolar)' vs 'dimethyl sulfoxide'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g4_g3" cttv_primary="0">
                <name>'JQ1 (250 micromolar); ICG-001 (2.5 micromolar)' vs 'dimethyl sulfoxide'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
