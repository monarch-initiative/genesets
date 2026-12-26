---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-57896/E-GEOD-57896-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-57896/E-GEOD-57896-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-57896/E-GEOD-57896-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="brown adipose tissue cell; DMSO; 24 hour">
                <!-- This assay group is not involved in any contrasts -->
                <assay>SRR1296131</assay>
                <assay>SRR1296132</assay>
                <assay>SRR1296130</assay>
            </assay_group>
            <assay_group id="g2" label="brown adipose tissue cell; DMSO; 7 day">
                <!-- This assay group is not involved in any contrasts -->
                <assay>SRR1296145</assay>
                <assay>SRR1296147</assay>
                <assay>SRR1296146</assay>
            </assay_group>
            <assay_group id="g3" label="mesenchymal progenitor cell; DMSO; 24 hour">
                <!-- This assay group is not involved in any contrasts -->
                <assay>SRR1296129</assay>
                <assay>SRR1296128</assay>
                <assay>SRR1296127</assay>
            </assay_group>
            <assay_group id="g4" label="mesenchymal progenitor cell; DMSO; 7 day">
                <!-- This assay group is not involved in any contrasts -->
                <assay>SRR1296144</assay>
                <assay>SRR1296143</assay>
                <assay>SRR1296142</assay>
            </assay_group>
            <assay_group id="g5" label="white adipose tissue cell; DMSO; 24 hour">
                <assay>SRR1296118</assay>
                <assay>SRR1296119</assay>
                <assay>SRR1296120</assay>
            </assay_group>
            <assay_group id="g6" label="white adipose tissue cell; DMSO; 7 day">
                <assay>SRR1296135</assay>
                <assay>SRR1296134</assay>
                <assay>SRR1296133</assay>
            </assay_group>
            <assay_group id="g7" label="white adipose tissue cell; janus kinase 3 inhibitor; 24 hour">
                <assay>SRR1296123</assay>
                <assay>SRR1296122</assay>
                <assay>SRR1296121</assay>
            </assay_group>
            <assay_group id="g8" label="white adipose tissue cell; janus kinase 3 inhibitor; 7 day">
                <assay>SRR1296137</assay>
                <assay>SRR1296138</assay>
                <assay>SRR1296136</assay>
            </assay_group>
            <assay_group id="g9" label="white adipose tissue cell; spleen tyrosine kinase inhibitor; 24 hour">
                <assay>SRR1296125</assay>
                <assay>SRR1296124</assay>
                <assay>SRR1296126</assay>
            </assay_group>
            <assay_group id="g10" label="white adipose tissue cell; spleen tyrosine kinase inhibitor; 7 day">
                <assay>SRR1296141</assay>
                <assay>SRR1296139</assay>
                <assay>SRR1296140</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g6_g8" cttv_primary="0">
                <name>'janus kinase 3 inhibitor' vs 'DMSO' in 'white adipose tissue cell' at '7 day'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g8</test_assay_group>
            </contrast>
            <contrast id="g6_g10" cttv_primary="0">
                <name>'spleen tyrosine kinase inhibitor' vs 'DMSO' in 'white adipose tissue cell' at '7 day'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g10</test_assay_group>
            </contrast>
            <contrast id="g5_g7" cttv_primary="0">
                <name>'janus kinase 3 inhibitor' vs 'DMSO' in 'white adipose tissue cell' at '24 hour'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g7</test_assay_group>
            </contrast>
            <contrast id="g5_g9" cttv_primary="0">
                <name>'spleen tyrosine kinase inhibitor' vs 'DMSO' in 'white adipose tissue cell' at '24 hour'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g9</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
