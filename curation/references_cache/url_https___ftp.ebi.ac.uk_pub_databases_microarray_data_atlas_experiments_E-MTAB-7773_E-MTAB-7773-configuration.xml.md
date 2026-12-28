---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7773/E-MTAB-7773-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7773/E-MTAB-7773-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7773/E-MTAB-7773-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="pcDNA-TGFB2-AS1; TGFb1">
                <assay>ERR3219187</assay>
                <assay>ERR3219188</assay>
                <assay>ERR3219189</assay>
            </assay_group>
            <assay_group id="g2" label="pcDNA-TGFB2-AS1; none">
                <assay>ERR3219196</assay>
                <assay>ERR3219198</assay>
                <assay>ERR3219197</assay>
            </assay_group>
            <assay_group id="g3" label="pcDNA3 empty vector; TGFb1">
                <assay>ERR3219195</assay>
                <assay>ERR3219194</assay>
                <assay>ERR3219193</assay>
            </assay_group>
            <assay_group id="g4" label="pcDNA3 empty vector; none">
                <assay>ERR3219191</assay>
                <assay>ERR3219190</assay>
                <assay>ERR3219192</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g1" cttv_primary="0">
                <name>'pcDNA-TGFB2-AS1' vs 'pcDNA3 empty vector' in 'TGFb1'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g2" cttv_primary="0">
                <name>'pcDNA-TGFB2-AS1' vs 'pcDNA3 empty vector' in 'none'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g2_g1" cttv_primary="0">
                <name>'TGFb1' vs 'none' in 'pcDNA-TGFB2-AS1'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g4_g3" cttv_primary="0">
                <name>'TGFb1' vs 'none' in 'pcDNA3 empty vector'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
