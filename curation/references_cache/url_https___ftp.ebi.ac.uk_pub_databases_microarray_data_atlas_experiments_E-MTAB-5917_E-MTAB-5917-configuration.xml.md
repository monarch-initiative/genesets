---
reference_id: url:https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5917/E-MTAB-5917-configuration.xml
extractor_version: 1
url_source_version: 2
title: "https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5917/E-MTAB-5917-configuration.xml"
content_type: url
---

# https://ftp.ebi.ac.uk/pub/databases/microarray/data/atlas/experiments/E-MTAB-5917/E-MTAB-5917-configuration.xml

## Content

<?xml version="1.0" encoding="UTF-8"?>

<configuration experimentType="microarray_1colour_mrna_differential" r_data="1">
    <analytics>
        <array_design>A-AFFY-44</array_design>
        <assay_groups>
            <assay_group id="g1" label="none; none; 0 day">
                <assay>NUID-0000-0171-1940</assay>
                <assay>NUID-0000-0171-1939</assay>
                <assay>NUID-0000-0171-1941</assay>
            </assay_group>
            <assay_group id="g2" label="phorbol 13-acetate 12-myristate; 100 nanomolar; interferon gamma; 1 day">
                <assay>NUID-0000-0171-1949</assay>
                <assay>NUID-0000-0171-1948</assay>
                <assay>NUID-0000-0171-1950</assay>
            </assay_group>
            <assay_group id="g3" label="phorbol 13-acetate 12-myristate; 100 nanomolar; interleukin-4 and interleukin-13; 2 day">
                <assay>NUID-0000-0171-1957</assay>
                <assay>NUID-0000-0171-1959</assay>
                <assay>NUID-0000-0171-1958</assay>
            </assay_group>
            <assay_group id="g4" label="phorbol 13-acetate 12-myristate; 100 nanomolar; interleukin-4; 2 day">
                <assay>NUID-0000-0171-1956</assay>
                <assay>NUID-0000-0171-1955</assay>
                <assay>NUID-0000-0171-1954</assay>
            </assay_group>
            <assay_group id="g5" label="phorbol 13-acetate 12-myristate; 100 nanomolar; lipopolysaccharide and interferon gamma; 1 day">
                <assay>NUID-0000-0171-1952</assay>
                <assay>NUID-0000-0171-1951</assay>
                <assay>NUID-0000-0171-1953</assay>
            </assay_group>
            <assay_group id="g6" label="phorbol 13-acetate 12-myristate; 100 nanomolar; lipopolysaccharide; 1 day">
                <assay>NUID-0000-0171-1946</assay>
                <assay>NUID-0000-0171-1947</assay>
                <assay>NUID-0000-0171-1945</assay>
            </assay_group>
            <assay_group id="g7" label="phorbol 13-acetate 12-myristate; 100 nanomolar; none; 3 day">
                <assay>NUID-0000-0171-1942</assay>
                <assay>NUID-0000-0171-1944</assay>
                <assay>NUID-0000-0171-1943</assay>
            </assay_group>
        </assay_groups>
        <contrasts>
            <contrast id="g1_g7" cttv_primary="0">
                <name>'phorbol 13-acetate 12-myristate; 100 nanomolar' at '3 day' vs 'none' at '0 day' in 'none'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g7</test_assay_group>
                <batch_effects>
                    <batch_effect name="replicate">
                        <batch value="2">
                            <assay>NUID-0000-0171-1943</assay>
                            <assay>NUID-0000-0171-1940</assay>
                        </batch>
                        <batch value="1">
                            <assay>NUID-0000-0171-1939</assay>
                            <assay>NUID-0000-0171-1942</assay>
                        </batch>
                        <batch value="3">
                            <assay>NUID-0000-0171-1944</assay>
                            <assay>NUID-0000-0171-1941</assay>
                        </batch>
                    </batch_effect>
                </batch_effects>
            </contrast>
            <contrast id="g7_g2" cttv_primary="0">
                <name>'interferon gamma; 1 day' vs 'none; 3 day' in 'phorbol 13-acetate 12-myristate; 100 nanomolar'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
	    </contrast>
            <contrast id="g7_g3" cttv_primary="0">
                <name>'interleukin-4 and interleukin-13; 2 day' vs 'none; 3 day' in 'phorbol 13-acetate 12-myristate; 100 nanomolar'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
	    </contrast>
            <contrast id="g7_g4" cttv_primary="0">
                <name>'interleukin-4; 2 day' vs 'none; 3 day' in 'phorbol 13-acetate 12-myristate; 100 nanomolar'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
	    </contrast>
            <contrast id="g7_g5" cttv_primary="0">
                <name>'lipopolysaccharide and interferon gamma; 1 day' vs 'none; 3 day' in 'phorbol 13-acetate 12-myristate; 100 nanomolar'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
	    </contrast>
            <contrast id="g7_g6" cttv_primary="0">
                <name>'lipopolysaccharide; 1 day' vs 'none; 3 day' in 'phorbol 13-acetate 12-myristate; 100 nanomolar'</name>
                <reference_assay_group>g7</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
	    </contrast>
            <contrast id="g1_g2" cttv_primary="0">
                <name>'phorbol 13-acetate 12-myristate; 100 nanomolar; interferon gamma; 1 day' vs 'none; 3 day' in 'none; none; 0 day'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g2</test_assay_group>
	    </contrast>
            <contrast id="g1_g3" cttv_primary="0">
                <name>'phorbol 13-acetate 12-myristate; 100 nanomolar; interleukin-4 and interleukin-13; 2 day' vs 'none; none; 0 day'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g3</test_assay_group>
	    </contrast>
            <contrast id="g1_g4" cttv_primary="0">
                <name>'phorbol 13-acetate 12-myristate; 100 nanomolar; interleukin-4; 2 day' vs 'none; 3 day' in 'none; none; 0 day'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g4</test_assay_group>
	    </contrast>
            <contrast id="g1_g5" cttv_primary="0">
                <name>'phorbol 13-acetate 12-myristate; 100 nanomolar; lipopolysaccharide and interferon gamma; 1 day' vs 'none; none; 0 day'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g5</test_assay_group>
	    </contrast>
            <contrast id="g1_g6" cttv_primary="0">
                <name>'phorbol 13-acetate 12-myristate; 100 nanomolar; lipopolysaccharide; 1 day' vs 'none; none; 0 day'</name>
                <reference_assay_group>g1</reference_assay_group>
                <test_assay_group>g6</test_assay_group>
	    </contrast>
        </contrasts>
    </analytics>
</configuration>
