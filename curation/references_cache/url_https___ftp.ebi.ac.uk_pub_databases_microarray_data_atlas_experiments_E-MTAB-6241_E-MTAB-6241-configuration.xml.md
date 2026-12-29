---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6241/E-MTAB-6241-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6241/E-MTAB-6241-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6241/E-MTAB-6241-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="OCI-AML2; CRISPR/Cas9 mediated knockout of RBDA">
                <assay>ERR2204245</assay>
                <assay>ERR2204246</assay>
                <assay>ERR2204244</assay>
            </assay_group>
            <assay_group id="g2" label="OCI-AML2; CRISPR/Cas9 mediated knockout of RBDB">
                <assay>ERR2204247</assay>
                <assay>ERR2204249</assay>
                <assay>ERR2204248</assay>
            </assay_group>
            <assay_group id="g3" label="OCI-AML2; wild type phenotype">
                <assay>ERR2204241</assay>
                <assay>ERR2204243</assay>
                <assay>ERR2204242</assay>
            </assay_group>
            <assay_group id="g4" label="OCI-AML3; CRISPR/Cas9 mediated knockout of RBDA">
                <assay>ERR2204254</assay>
                <assay>ERR2204253</assay>
                <assay>ERR2204255</assay>
            </assay_group>
            <assay_group id="g5" label="OCI-AML3; CRISPR/Cas9 mediated knockout of RBDB">
                <assay>ERR2204258</assay>
                <assay>ERR2204257</assay>
                <assay>ERR2204256</assay>
            </assay_group>
            <assay_group id="g6" label="OCI-AML3; wild type phenotype">
                <assay>ERR2204251</assay>
                <assay>ERR2204252</assay>
                <assay>ERR2204250</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g1" cttv_primary="0">
                <name>'CRISPR/Cas9 mediated knockout of RBDA' vs 'wild type phenotype' in 'OCI-AML2'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g3_g2" cttv_primary="0">
                <name>'CRISPR/Cas9 mediated knockout of RBDB' vs 'wild type phenotype' in 'OCI-AML2'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g6_g4" cttv_primary="0">
                <name>'CRISPR/Cas9 mediated knockout of RBDA' vs 'wild type phenotype' in 'OCI-AML3'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g6_g5" cttv_primary="0">
                <name>'CRISPR/Cas9 mediated knockout of RBDB' vs 'wild type phenotype' in 'OCI-AML3'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
