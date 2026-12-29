---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6235/E-MTAB-6235-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6235/E-MTAB-6235-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-6235/E-MTAB-6235-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="DDX3 siRNA 6">
                <assay>ERR2200163</assay>
                <assay>ERR2200164</assay>
                <assay>ERR2200162</assay>
            </assay_group>
            <assay_group id="g2" label="DDX3 siRNA 8">
                <assay>ERR2200166</assay>
                <assay>ERR2200165</assay>
                <assay>ERR2200167</assay>
            </assay_group>
            <assay_group id="g3" label="DDX54 siRNA 12">
                <assay>ERR2200170</assay>
                <assay>ERR2200169</assay>
                <assay>ERR2200168</assay>
            </assay_group>
            <assay_group id="g4" label="DDX54 siRNA 9">
                <assay>ERR2200173</assay>
                <assay>ERR2200171</assay>
                <assay>ERR2200172</assay>
            </assay_group>
            <assay_group id="g5" label="scrambled siRNA">
                <assay>ERR2200174</assay>
                <assay>ERR2200176</assay>
                <assay>ERR2200175</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g5_g1" cttv_primary="0">
                <name>'DDX3 siRNA 6' vs 'scrambled siRNA'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g5_g2" cttv_primary="0">
                <name>'DDX3 siRNA 8' vs 'scrambled siRNA'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g5_g3" cttv_primary="0">
                <name>'DDX54 siRNA 12' vs 'scrambled siRNA'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g5_g4" cttv_primary="0">
                <name>'DDX54 siRNA 9' vs 'scrambled siRNA'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
