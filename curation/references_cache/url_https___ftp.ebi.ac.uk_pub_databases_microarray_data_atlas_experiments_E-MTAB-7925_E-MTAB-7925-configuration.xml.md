---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7925/E-MTAB-7925-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7925/E-MTAB-7925-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-7925/E-MTAB-7925-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="cyclic tensile strain; 0 hour">
                <assay>ERR3301318</assay>
                <assay>ERR3301334</assay>
                <assay>ERR3301326</assay>
                <assay>ERR3301330</assay>
                <assay>ERR3301314</assay>
                <assay>ERR3301322</assay>
            </assay_group>
            <assay_group id="g2" label="cyclic tensile strain; 24 hour">
                <assay>ERR3301319</assay>
                <assay>ERR3301315</assay>
                <assay>ERR3301327</assay>
                <assay>ERR3301335</assay>
                <assay>ERR3301323</assay>
                <assay>ERR3301331</assay>
            </assay_group>
            <assay_group id="g3" label="none; 0 hour">
                <assay>ERR3301332</assay>
                <assay>ERR3301316</assay>
                <assay>ERR3301328</assay>
                <assay>ERR3301324</assay>
                <assay>ERR3301320</assay>
                <assay>ERR3301312</assay>
            </assay_group>
            <assay_group id="g4" label="none; 24 hour">
                <assay>ERR3301321</assay>
                <assay>ERR3301325</assay>
                <assay>ERR3301329</assay>
                <assay>ERR3301333</assay>
                <assay>ERR3301317</assay>
                <assay>ERR3301313</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g3_g1" cttv_primary="0">
                <name>'cyclic tensile strain' vs 'none' at '0 hour'</name>
                <reference_assay_group>g3</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="54">
                            <assay>ERR3301328</assay>
                            <assay>ERR3301330</assay>
                        </batch>
                        <batch value="14">
                            <assay>ERR3301318</assay>
                            <assay>ERR3301316</assay>
                        </batch>
                        <batch value="34">
                            <assay>ERR3301322</assay>
                            <assay>ERR3301320</assay>
                        </batch>
                        <batch value="7">
                            <assay>ERR3301312</assay>
                            <assay>ERR3301314</assay>
                        </batch>
                        <batch value="45">
                            <assay>ERR3301324</assay>
                            <assay>ERR3301326</assay>
                        </batch>
                        <batch value="74">
                            <assay>ERR3301334</assay>
                            <assay>ERR3301332</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g4_g2" cttv_primary="0">
                <name>'cyclic tensile strain' vs 'none' at '24 hour'</name>
                <reference_assay_group>g4</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
                <batch_effects>
                    <batch_effect name="individual">
                        <batch value="34">
                            <assay>ERR3301323</assay>
                            <assay>ERR3301321</assay>
                        </batch>
                        <batch value="7">
                            <assay>ERR3301315</assay>
                            <assay>ERR3301313</assay>
                        </batch>
                        <batch value="14">
                            <assay>ERR3301317</assay>
                            <assay>ERR3301319</assay>
                        </batch>
                        <batch value="45">
                            <assay>ERR3301325</assay>
                            <assay>ERR3301327</assay>
                        </batch>
                        <batch value="74">
                            <assay>ERR3301335</assay>
                            <assay>ERR3301333</assay>
                        </batch>
                        <batch value="54">
                            <assay>ERR3301331</assay>
                            <assay>ERR3301329</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
