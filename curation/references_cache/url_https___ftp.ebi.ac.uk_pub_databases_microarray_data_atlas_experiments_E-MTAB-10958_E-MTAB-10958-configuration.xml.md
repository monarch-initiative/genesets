---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-10958/E-MTAB-10958-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-10958/E-MTAB-10958-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-10958/E-MTAB-10958-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="KLF17 overexpression; 0 day">
                <assay>ERR6800742</assay>
                <assay>ERR6800740</assay>
                <assay>ERR6800741</assay>
            </assay_group>
            <assay_group id="g2" label="KLF17 overexpression; 1 day">
                <assay>ERR6800745</assay>
                <assay>ERR6800743</assay>
                <assay>ERR6800744</assay>
            </assay_group>
            <assay_group id="g3" label="KLF17 overexpression; 2 day">
                <assay>ERR6800747</assay>
                <assay>ERR6800748</assay>
                <assay>ERR6800746</assay>
            </assay_group>
            <assay_group id="g4" label="KLF17 overexpression; 3 day">
                <assay>ERR6800750</assay>
                <assay>ERR6800751</assay>
                <assay>ERR6800749</assay>
            </assay_group>
            <assay_group id="g5" label="KLF17 overexpression; 4 day">
                <assay>ERR6800754</assay>
                <assay>ERR6800752</assay>
                <assay>ERR6800753</assay>
            </assay_group>
            <assay_group id="g6" label="KLF17 overexpression; 5 day">
                <assay>ERR6800757</assay>
                <assay>ERR6800756</assay>
                <assay>ERR6800755</assay>
            </assay_group>
            <assay_group id="g7" label="wild type phenotype; 0 day">
                <assay>ERR6800759</assay>
                <assay>ERR6800760</assay>
                <assay>ERR6800758</assay>
            </assay_group>
            <assay_group id="g8" label="wild type phenotype; 1 day">
                <assay>ERR6800763</assay>
                <assay>ERR6800762</assay>
                <assay>ERR6800761</assay>
            </assay_group>
            <assay_group id="g9" label="wild type phenotype; 2 day">
                <assay>ERR6800764</assay>
                <assay>ERR6800765</assay>
                <assay>ERR6800766</assay>
            </assay_group>
            <assay_group id="g10" label="wild type phenotype; 3 day">
                <assay>ERR6800769</assay>
                <assay>ERR6800767</assay>
                <assay>ERR6800768</assay>
            </assay_group>
            <assay_group id="g11" label="wild type phenotype; 4 day">
                <assay>ERR6800772</assay>
                <assay>ERR6800770</assay>
                <assay>ERR6800771</assay>
            </assay_group>
            <assay_group id="g12" label="wild type phenotype; 5 day">
                <assay>ERR6800775</assay>
                <assay>ERR6800777</assay>
                <assay>ERR6800776</assay>
                <assay>ERR6800778</assay>
                <assay>ERR6800774</assay>
                <assay>ERR6800773</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g7_g1" cttv_primary="0">
                <name>'KLF17 overexpression' vs 'wild type phenotype' at '0 day'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g8_g2" cttv_primary="0">
                <name>'KLF17 overexpression' vs 'wild type phenotype' at '1 day'</name>
                <reference_assay_group>g8</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
            </contrast>
            <contrast id="g9_g3" cttv_primary="0">
                <name>'KLF17 overexpression' vs 'wild type phenotype' at '2 day'</name>
                <reference_assay_group>g9</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g10_g4" cttv_primary="0">
                <name>'KLF17 overexpression' vs 'wild type phenotype' at '3 day'</name>
                <reference_assay_group>g10</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g11_g5" cttv_primary="0">
                <name>'KLF17 overexpression' vs 'wild type phenotype' at '4 day'</name>
                <reference_assay_group>g11</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
            <contrast id="g12_g6" cttv_primary="0">
                <name>'KLF17 overexpression' vs 'wild type phenotype' at '5 day'</name>
                <reference_assay_group>g12</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
