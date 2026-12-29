---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-36287/E-GEOD-36287-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-36287/E-GEOD-36287-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-36287/E-GEOD-36287-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="IFNa-treated">
                <assay>GSM886425</assay>
                <assay>GSM886424</assay>
                <assay>GSM886426</assay>
            </assay_group>
            <assay_group id="g2" label="IFNg-treated">
                <assay>GSM886428</assay>
                <assay>GSM886427</assay>
                <assay>GSM886429</assay>
            </assay_group>
            <assay_group id="g3" label="IL13-treated">
                <assay>GSM886432</assay>
                <assay>GSM886431</assay>
                <assay>GSM886430</assay>
            </assay_group>
            <assay_group id="g4" label="IL17A-treated">
                <assay>GSM886438</assay>
                <assay>GSM886436</assay>
                <assay>GSM886437</assay>
            </assay_group>
            <assay_group id="g5" label="IL4-treated">
                <assay>GSM886439</assay>
                <assay>GSM886441</assay>
                <assay>GSM886440</assay>
            </assay_group>
            <assay_group id="g6" label="TNF-treated">
                <assay>GSM886443</assay>
                <assay>GSM886442</assay>
                <assay>GSM886444</assay>
            </assay_group>
            <assay_group id="g7" label="untreated">
                <assay>GSM886434</assay>
                <assay>GSM886435</assay>
                <assay>GSM886433</assay>
            </assay_group>
            <assay_group id="g8" label="untreated">
                <assay>GSM886421</assay>
                <assay>GSM886422</assay>
                <assay>GSM886423</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g8_g1">
                <name>'IFNa-treated' vs 'untreated'</name>
                <reference_assay_group>g8</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g8_g2">
                <name>'IFNg-treated' vs 'untreated'</name>
                <reference_assay_group>g8</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g8_g3">
                <name>'IL13-treated' vs 'untreated'</name>
                <reference_assay_group>g8</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g7_g4">
                <name>'IL17A-treated' vs 'untreated'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g7_g5">
                <name>'IL4-treated' vs 'untreated'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
            <contrast id="g7_g6">
                <name>'TNF-treated' vs 'untreated'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
