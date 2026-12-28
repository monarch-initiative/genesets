---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-2758/E-MTAB-2758-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-2758/E-MTAB-2758-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-2758/E-MTAB-2758-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="control; 0 hour">
            <!--This assay group is not involved in any contrasts-->
                <assay>ERR1413441</assay>
                <assay>ERR1413440</assay>
                <assay>ERR1413445</assay>
                <assay>ERR1413443</assay>
                <assay>ERR1413442</assay>
                <assay>ERR1413444</assay>
            </assay_group>
            <assay_group id="g2" label="control; 12 hour">
                <assay>ERR1413454</assay>
                <assay>ERR1413453</assay>
                <assay>ERR1413452</assay>
            </assay_group>
            <assay_group id="g3" label="control; 24 hour">
                <assay>ERR1413458</assay>
                <assay>ERR1413459</assay>
                <assay>ERR1413460</assay>
            </assay_group>
            <assay_group id="g4" label="control; 4 hour">
                <assay>ERR1413446</assay>
                <assay>ERR1413448</assay>
                <assay>ERR1413447</assay>
            </assay_group>
            <assay_group id="g5" label="control; 48 hour">
                <assay>ERR1413464</assay>
                <assay>ERR1413466</assay>
                <assay>ERR1413465</assay>
            </assay_group>
            <assay_group id="g6" label="osmium-based compound; 12 hour">
                <assay>ERR1413455</assay>
                <assay>ERR1413457</assay>
                <assay>ERR1413456</assay>
            </assay_group>
            <assay_group id="g7" label="osmium-based compound; 24 hour">
                <assay>ERR1413461</assay>
                <assay>ERR1413463</assay>
                <assay>ERR1413462</assay>
            </assay_group>
            <assay_group id="g8" label="osmium-based compound; 4 hour">
                <assay>ERR1413449</assay>
                <assay>ERR1413451</assay>
                <assay>ERR1413450</assay>
            </assay_group>
            <assay_group id="g9" label="osmium-based compound; 48 hour">
                <assay>ERR1413469</assay>
                <assay>ERR1413468</assay>
                <assay>ERR1413467</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g4_g8" cttv_primary="0">
                <name>'osmium-based compound' vs 'control' at '4 hour'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g8</test_assay_group>
            </contrast>
            <contrast id="g2_g6" cttv_primary="0">
                <name>'osmium-based compound' vs 'control' at '12 hour'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
            </contrast>
            <contrast id="g3_g7" cttv_primary="0">
                <name>'osmium-based compound' vs 'control' at '24 hour'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g7</test_assay_group>
            </contrast>
            <contrast id="g5_g9" cttv_primary="0">
                <name>'osmium-based compound' vs 'control' at '48 hour'</name>
                <reference_assay_group>g5</reference_assay_group>
                <test_assay_group>g9</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
