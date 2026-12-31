# Curate the day-ten osteogenic differentiation proteome of human valve interstitial cells

Supplementary 1 calls its DIA VIC worksheet “Comparison of differentiated VIC with control VIC.” The analysis script fits `vic_cont-vic_diff`. All 156 selected workbook logFC values match coefficient 3 in the authors’ results file. Negative source values therefore identify 55 proteins higher after differentiation and positive values identify 101 lower. The gene notes report log2 fold changes in the differentiated-versus-control direction. The DIA input matrix has five paired donors. Proteomics was measured at day 10, with calcium staining in parallel wells at day 21.

The membership cut is finite absolute logFC >1 and adjusted P <0.05. All 156 selected rows map to distinct approved genes. The linked study record assesses the omission of donor pairing from the limma model.

[Supplementary 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC11724719.1/giae110_supplemental_files.zip), SHA-256 `6f2762516d1e6ab9bafdff33fad42c621f082d55e7136cdf05441d64dd96d07f`. [Authors’ limma contrast](https://github.com/tniapp/Human-VICs-and-osteoblasts-osteogenic-differentiation/blob/0a3cf685a1019c323b381cb5cbb14efa27ef8803/DIA/dia_final.R#L153-L163), [signed output](https://github.com/tniapp/Human-VICs-and-osteoblasts-osteogenic-differentiation/blob/0a3cf685a1019c323b381cb5cbb14efa27ef8803/DIA/dia_vic_contVSvic_diff.csv), [input matrix](https://github.com/tniapp/Human-VICs-and-osteoblasts-osteogenic-differentiation/blob/0a3cf685a1019c323b381cb5cbb14efa27ef8803/DIA/dia_imp.csv).

Curated on 31 December 2026 with OpenAI Codex (`gpt-6.2-astra`, reasoning effort `xhigh`).
