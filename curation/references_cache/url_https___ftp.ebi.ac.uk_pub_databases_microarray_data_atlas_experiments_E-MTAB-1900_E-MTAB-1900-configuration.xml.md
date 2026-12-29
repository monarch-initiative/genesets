---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-1900/E-MTAB-1900-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-1900/E-MTAB-1900-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-1900/E-MTAB-1900-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-141</array_design>
        <assay_groups>
            <assay_group id="g3" label="50 micromolar; MCF-7; antofine N-oxide">
                <assay>assay 16</assay>
                <assay>assay 18</assay>
                <assay>assay 17</assay>
            </assay_group>
            <assay_group id="g4" label="50 micromolar; U251; antofine N-oxide">
                <assay>assay 23</assay>
                <assay>assay 24</assay>
                <assay>assay 22</assay>
            </assay_group>
            <assay_group id="g1" label="50 micromolar; A549; antofine N-oxide">
                <!-- This assay group is not involved in any contrasts -->
                <assay>assay 6</assay>
                <assay>assay 5</assay>
                <assay>assay 4</assay>
            </assay_group>
            <assay_group id="g2" label="50 micromolar; Jurkat; antofine N-oxide">
                <assay>assay 12</assay>
                <assay>assay 7</assay>
                <assay>assay 8</assay>
            </assay_group>
            <assay_group id="g6" label="Jurkat; none">
                <assay>assay 9</assay>
                <assay>assay 10</assay>
                <assay>assay 11</assay>
            </assay_group>
            <assay_group id="g8" label="U251; none">
                <assay>assay 21</assay>
                <assay>assay 20</assay>
                <assay>assay 19</assay>
            </assay_group>
            <assay_group id="g7" label="MCF-7; none">
                <assay>assay 14</assay>
                <assay>assay 15</assay>
                <assay>assay 13</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g6_g2">
                <name>'antofine N-oxide; 50 micromolar' vs 'none' in 'Jurkat'</name>
                <reference_assay_group>g6</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g7_g3">
                <name>'antofine N-oxide; 50 micromolar' vs 'none' in 'MCF-7'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g8_g4">
                <name>'antofine N-oxide; 50 micromolar' vs 'none' in 'U251'</name>
                <reference_assay_group>g8</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
