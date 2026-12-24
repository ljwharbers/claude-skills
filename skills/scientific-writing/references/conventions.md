# Conventions: numbers, statistics, figures, software

Nature-family typeset style, matched to the user's papers. If the target journal's guide
says otherwise, follow the journal.

## Numbers

- Thousands separator: comma ("10,106 cells", "853,218 SCNAs"). Be consistent.
- Approximate: "~95%" (no space). Fold change: "1.9-fold". Depth: "10×", "≥5×".
- Proportions: "205 out of 217 SNVs (95.4%)", "28 out of 32 (87.5%) tumour types".
- Totals with breakdowns: "10,106 high-quality cells (D0: 1,808; Q1: 3,897; Q2: 2,051)".
- Ranges: "(range: 98–362)", en-dash, no spaces.
- Mean and dispersion: "3.83 ± 7.89 Mb (mean ± s.d.)"; median with IQR when skewed.
- Units with a space: "0.5 Mb", "220 kb", "15 USD per sample". Genome builds: "GRCh38", "hg19".
- Numbers below 10 in words in prose ("three patients") unless with a unit or in a series
  with larger numbers.

## Statistics in text

- Effect first, then the test in the same parentheses:
  "(P = 0.0031, two-sided Wilcoxon rank-sum test)",
  "1.9-fold higher median variance (P = 9 × 10⁻⁴, two-sided Mann–Whitney U-test; n = 650 cells)".
- Capital italic *P*; spaces around "=" and "<"; scientific notation as "3 × 10⁻⁵".
  Report exact P values unless below 10⁻¹⁶ ("P < 1 × 10⁻¹⁶").
- Adjusted values: "q < 0.05" or "adjusted P (Benjamini–Hochberg) = …".
- Correlations: name and abbreviation at first use, then the abbreviation:
  "(Pearson's correlation coefficient, PCC: 0.87)", later "PCC > 0.98".
- If the user gives a bare "correlation", write the coefficient as a placeholder
  ("[Pearson/Spearman?] correlation: 0.96") and ask what was correlated in Open items.
- Classification: "(area under the curve, AUC: 0.993)", accuracy as a percentage.
- Always say what n counts (cells, nuclei, samples, patients, regions).

## Figure and table call-outs

- In parentheses at the end of the clause they support:
  "(Fig. 1e,f and Supplementary Fig. 2a)", "(Fig. 2a–f and Methods)".
- *Nature*/*Nat Genet*/*Nat Biotechnol*: "Extended Data Fig. 3", "Supplementary Table 1".
  *Nat Commun*: "Supplementary Fig. 3", "Supplementary Data 4" (no Extended Data).
- Panels lower case, no space: "Fig. 1a,b", "Fig. 1b–e". "Fig." abbreviated in parentheses
  and mid-sentence; "Figure" only at the start of a sentence.
- "Methods" and "Supplementary Note 1" may be cited like figures.

## Software and data

- Tool, version, citation: "bwa-mem (v0.7.17)[REF]", "samtools (v1.10)[REF]",
  "R (v4.3.1)", "Seurat (v5.0.1)[REF]". One format throughout the document.
- Pipelines: "nf-core/scnanoseq (v1.0.0)[REF]", "a Nextflow (v24.04.2)[REF] pipeline".
  Link the release in Methods or Code availability.
- Functions and parameters in code style: `wilcox.test()`, `ntree = 500`, `min_dist = 0`.
- Accessions: EGA (controlled human data), SRA/ENA, GEO; Zenodo DOI for processed data and
  code releases.

## Abbreviations commonly used in this field

Define at first use in the main text (and again in the abstract if used there). When
drafting a fragment (one subsection), define at first use in that fragment unless the user
says an earlier section already did, and note it in Open items:
SCNA (somatic copy number alteration), CNA, CNV, LOH, WGS, scDNA-seq, scRNA-seq,
scATAC-seq, ONT (Oxford Nanopore Technologies), PacBio, SNV, SV, VAF, CCF, PCC, AUC,
UMAP. Do not define universal ones: DNA, RNA, PCR.
