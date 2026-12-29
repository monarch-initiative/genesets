---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-16179/E-GEOD-16179-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-16179/E-GEOD-16179-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-16179/E-GEOD-16179-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="DMSO; acquired resistant to lapatinib">
                <assay>GSM799176</assay>
                <assay>GSM799175</assay>
                <assay>GSM799174</assay>
            </assay_group>
            <assay_group id="g2" label="DMSO; sensitive to lapatinib">
                <assay>GSM799169</assay>
                <assay>GSM799170</assay>
                <assay>GSM799168</assay>
            </assay_group>
            <assay_group id="g3" label="foretinib; acquired resistant to lapatinib">
                <assay>GSM799179</assay>
                <assay>GSM799177</assay>
                <assay>GSM799178</assay>
            </assay_group>
            <assay_group id="g4" label="lapatinib and foretinib; acquired resistant to lapatinib">
                <assay>GSM799184</assay>
                <assay>GSM799183</assay>
                <assay>GSM799185</assay>
            </assay_group>
            <assay_group id="g5" label="lapatinib; acquired resistant to lapatinib">
                <assay>GSM799180</assay>
                <assay>GSM799181</assay>
                <assay>GSM799182</assay>
            </assay_group>
            <assay_group id="g6" label="lapatinib; sensitive to lapatinib">
                <assay>GSM799173</assay>
                <assay>GSM799171</assay>
                <assay>GSM799172</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g5">
                <name>'lapatinib' vs 'DMSO' in 'acquired resistant to lapatinib'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
            <contrast id="g1_g3">
                <name>'foretinib' vs 'DMSO' in 'acquired resistant to lapatinib'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g1_g4">
                <name>'lapatinib and foretinib' vs 'DMSO' in 'acquired resistant to lapatinib'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g2_g6">
                <name>'lapatinib' vs 'DMSO' in 'sensitive to lapatinib'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
