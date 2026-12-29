---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-30531/E-GEOD-30531-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-30531/E-GEOD-30531-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-30531/E-GEOD-30531-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="DMSO; ; 1 hour">
                <assay>GSM757114</assay>
                <assay>GSM757115</assay>
                <assay>GSM757113</assay>
            </assay_group>
            <assay_group id="g2" label="DMSO; ; 2 hour">
                <assay>GSM757118</assay>
                <assay>GSM757117</assay>
                <assay>GSM757116</assay>
            </assay_group>
            <assay_group id="g3" label="DMSO; ; 24 hour">
                <assay>GSM757126</assay>
                <assay>GSM757125</assay>
                <assay>GSM757127</assay>
            </assay_group>
            <assay_group id="g4" label="DMSO; ; 4 hour">
                <assay>GSM757119</assay>
                <assay>GSM757120</assay>
                <assay>GSM757121</assay>
            </assay_group>
            <assay_group id="g5" label="DMSO; ; 8 hour">
                <assay>GSM757124</assay>
                <assay>GSM757123</assay>
                <assay>GSM757122</assay>
            </assay_group>
            <assay_group id="g6" label="MLN4924; 650 millimolar; 1 hour">
                <assay>GSM757128</assay>
                <assay>GSM757130</assay>
                <assay>GSM757129</assay>
            </assay_group>
            <assay_group id="g7" label="MLN4924; 650 millimolar; 2 hour">
                <assay>GSM757131</assay>
                <assay>GSM757132</assay>
                <assay>GSM757133</assay>
            </assay_group>
            <assay_group id="g8" label="MLN4924; 650 millimolar; 24 hour">
                <assay>GSM757141</assay>
                <assay>GSM757142</assay>
                <assay>GSM757140</assay>
            </assay_group>
            <assay_group id="g9" label="MLN4924; 650 millimolar; 4 hour">
                <assay>GSM757136</assay>
                <assay>GSM757135</assay>
                <assay>GSM757134</assay>
            </assay_group>
            <assay_group id="g10" label="MLN4924; 650 millimolar; 8 hour">
                <assay>GSM757137</assay>
                <assay>GSM757139</assay>
                <assay>GSM757138</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g6">
                <name>'MLN4924; 650 millimolar' at '1 hour' vs 'DMSO; ' at '1 hour'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
            </contrast>
            <contrast id="g2_g7">
                <name>'MLN4924; 650 millimolar' at '2 hour' vs 'DMSO; ' at '2 hour'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g7</test_assay_group>
            </contrast>
            <contrast id="g4_g9">
                <name>'MLN4924; 650 millimolar' at '4 hour' vs 'DMSO; ' at '4 hour'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g9</test_assay_group>
            </contrast>
            <contrast id="g5_g10">
                <name>'MLN4924; 650 millimolar' at '8 hour' vs 'DMSO; ' at '8 hour'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g10</test_assay_group>
            </contrast>
            <contrast id="g3_g8">
                <name>'MLN4924; 650 millimolar' at '24 hour' vs 'DMSO; ' at '24 hour'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g8</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
