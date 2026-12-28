---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-56788/E-GEOD-56788-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-56788/E-GEOD-56788-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-GEOD-56788/E-GEOD-56788-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="rnaseq_mrna_differential" r_data="1">
    <analytics>
        <assay_groups>
            <assay_group id="g1" label="CCNK knock-down">
                <assay>SRR1238038</assay>
                <assay>SRR1238023</assay>
                <assay>SRR1238008</assay>
            </assay_group>
            <assay_group id="g2" label="mock">
                <assay>SRR1238021</assay>
                <assay>SRR1238006</assay>
                <assay>SRR1238036</assay>
            </assay_group>
            <assay_group id="g3" label="DPPA5 knock-down">
                <assay>SRR1238010</assay>
                <assay>SRR1238025</assay>
                <assay>SRR1238040</assay>
            </assay_group>
            <assay_group id="g4" label="PSMD13 knock-down">
                <assay>SRR1238046</assay>
                <assay>SRR1238016</assay>
                <assay>SRR1238031</assay>
            </assay_group>
            <assay_group id="g5" label="SAP130 knock-down">
                <assay>SRR1238033</assay>
                <assay>SRR1238048</assay>
                <assay>SRR1238018</assay>
            </assay_group>
            <assay_group id="g6" label="TOX4 knock-down">
                <assay>SRR1238035</assay>
                <assay>SRR1238020</assay>
                <assay>SRR1238050</assay>
            </assay_group>
            <assay_group id="g7" label="RGS18 knock-down">
                <assay>SRR1238047</assay>
                <assay>SRR1238032</assay>
                <assay>SRR1238017</assay>
            </assay_group>
            <assay_group id="g8" label="NFYA knock-down">
                <assay>SRR1238044</assay>
                <assay>SRR1238029</assay>
                <assay>SRR1238014</assay>
            </assay_group>
            <assay_group id="g9" label="GLI1 knock-down">
                <assay>SRR1238012</assay>
                <assay>SRR1238042</assay>
                <assay>SRR1238027</assay>
            </assay_group>
            <assay_group id="g10" label="CDK10 knock-down">
                <assay>SRR1238009</assay>
                <assay>SRR1238024</assay>
                <assay>SRR1238039</assay>
            </assay_group>
            <assay_group id="g11" label="POLR2D knock-down">
                <assay>SRR1238015</assay>
                <assay>SRR1238030</assay>
                <assay>SRR1238045</assay>
            </assay_group>
            <assay_group id="g12" label="BEGAIN knock-down">
                <assay>SRR1238007</assay>
                <assay>SRR1238022</assay>
                <assay>SRR1238037</assay>
            </assay_group>
            <assay_group id="g13" label="TGM5 knock-down">
                <assay>SRR1238034</assay>
                <assay>SRR1238019</assay>
                <assay>SRR1238049</assay>
            </assay_group>
            <assay_group id="g14" label="JAK2 knock-down">
                <assay>SRR1238043</assay>
                <assay>SRR1238013</assay>
                <assay>SRR1238028</assay>
            </assay_group>
            <assay_group id="g15" label="EIF3L knock-down">
                <assay>SRR1238026</assay>
                <assay>SRR1238011</assay>
                <assay>SRR1238041</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g2_g1">
                <name>'CCNK knock-down' vs 'mock'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g1</test_assay_group>
            </contrast>
            <contrast id="g2_g3">
                <name>'DPPA5 knock-down' vs 'mock'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
            </contrast>
            <contrast id="g2_g4">
                <name>'PSMD13 knock-down' vs 'mock'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
            </contrast>
            <contrast id="g2_g5">
                <name>'SAP130 knock-down' vs 'mock'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
            </contrast>
            <contrast id="g2_g6">
                <name>'TOX4 knock-down' vs 'mock'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
            </contrast>
            <contrast id="g2_g7">
                <name>'RGS18 knock-down' vs 'mock'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g7</test_assay_group>
            </contrast>
            <contrast id="g2_g8">
                <name>'NFYA knock-down' vs 'mock'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g8</test_assay_group>
            </contrast>
            <contrast id="g2_g9">
                <name>'GLI1 knock-down' vs 'mock'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g9</test_assay_group>
            </contrast>
            <contrast id="g2_g10">
                <name>'CDK10 knock-down' vs 'mock'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g10</test_assay_group>
            </contrast>
            <contrast id="g2_g11">
                <name>'POLR2D knock-down' vs 'mock'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g11</test_assay_group>
            </contrast>
            <contrast id="g2_g12">
                <name>'BEGAIN knock-down' vs 'mock'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g12</test_assay_group>
            </contrast>
            <contrast id="g2_g13">
                <name>'TGM5 knock-down' vs 'mock'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g13</test_assay_group>
            </contrast>
            <contrast id="g2_g14">
                <name>'JAK2 knock-down' vs 'mock'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g14</test_assay_group>
            </contrast>
            <contrast id="g2_g15">
                <name>'EIF3L knock-down' vs 'mock'</name>
                <reference_assay_group>g2</reference_assay_group>
                <test_assay_group>g15</test_assay_group>
            </contrast>
        </contrasts>
    </analytics>
</configuration>
