# Section structures

Move-by-move recipes. "Tool" = tool/method paper (*Nat Biotechnol*, *Nat Methods*, method
papers in *Nat Commun*); "discovery" = biology-first paper (*Nature*, *Nat Genet*, most
*Nat Commun*). Hybrids (a method introduced inside a discovery paper) follow the discovery
recipe and introduce the method in one Results paragraph, with benchmarking in
Extended Data / Supplementary.

## Title

- Discovery: a declarative finding, present tense.
  "Breast tumours maintain a reservoir of subclonal diversity during expansion";
  "High clonal diversity and spatial genetic admixture in early prostate cancer and
  surrounding normal tissue" (noun-phrase finding also works).
- Tool: "[Verb]ing X from Y" or "X is a [property] workflow for Y" or "… with TOOL".
  "COVseq is a cost-effective workflow for mass-scale SARS-CoV-2 genomic surveillance";
  "Long-read single-cell genome, transcriptome and open chromatin profiling links genotype
  to phenotypes".
- 8–15 words, no colon, no question, no pun.
- Offer 2–3 alternatives when asked for a title.

## Abstract / summary paragraph

150–200 words (Nature summary: ~200, unheaded; *Nat Commun*: ≤150–200; check the limit).
No references in *Nat Biotechnol*/*Nat Commun* abstracts; Nature allows 1–2 in the first
sentences. Moves:

1. **Context** (1 sentence): a broad, declarative field fact.
   "X are a pervasive trait of human cancers that…"
2. **Gap** (1 sentence): "…, but their prevalence and spatial distribution in … are poorly
   characterized." / "Most approaches however provide only limited insights into…"
   / "…remains understudied."
3. **Approach** (1 sentence): "Here, we present/perform/develop X, a … that…" or
   "To address this gap, we developed X (expansion), which…". Name and scale:
   cells, samples, patients, cancer types.
4. **Findings** (2–4 short sentences) with hard numbers. Past tense for what was done
   ("We applied X to…"), present for what was found or what X does; mixing is normal: "We identify…", "X reaches 95.4%
   concordance with…", "In contrast, …". Present tense is fine here.
5. **Conclusion** (1 sentence):
   - Discovery: "Together, our findings show that…" / "Our study reveals that … and suggests
     that…".
   - Tool: "We conclude that X is a versatile and scalable method that is immediately
     applicable to…" / "In conclusion, X enables…, offering…".

## Introduction

- Length: *Nature* 1–3 paragraphs (no heading or "Main"); *Nat Commun*/*Nat Biotechnol*
  3–5 paragraphs.
- Paragraph 1, context: open broad and declarative ("Aneuploidy is a salient feature of…",
  "Recent years have seen the emergence of…"), then narrow to the specific system.
  A citation on almost every factual sentence.
- Paragraph 2–3, gap:
  - Discovery: what is unknown, ideally as competing models ("A long-standing model is…
    However, an alternative model is…") or as a missing map ("…remain poorly understood and a
    map of X in Y is missing.").
  - Tool: name existing methods and their specific failure mode ("Previous methods such as
    A and B have shown that… However, these methods were designed for… and are not suitable
    for…"). State the technical requirement the new method meets.
  - An explicit hypothesis sentence is welcome: "We hypothesized that…".
- Final paragraph, the "Here" paragraph: "To overcome these limitations, here we present…" /
  "In this work, to gain further insight into…, we perform…" / "We therefore developed X,
  which…". Then a preview run of 2–4 sentences: "We show… We demonstrate… We apply…
  Lastly, we…". Include scale (n samples, n cells).

## Results

- **Headings**: short claims in sentence case, present tense, method or biology as
  subject: "COVseq enables near-complete coverage of the SARS-CoV-2 genome",
  "Loss of tumour suppressors in highly localized pseudo-diploid clones". The first heading
  may be a topic label ("Study design and…", "Overview of X").
- **Paragraph architecture**: rationale ("To assess whether…") → approach ("we sequenced…/
  we applied X to…") → result with numbers and call-out → interpretation ("…, suggesting
  that…"). A concrete example, then the cohort-level generalisation, works well.
- **Subsection close**: one summary sentence per subsection, not per paragraph. "Taken
  together, …" is one option; stating the conclusion directly is another.
- **Transitions** chain the narrative: "Having demonstrated…, we sought to…",
  "Prompted by these findings…", "We next wondered whether…".
- **Tool-paper order**: overview/schematic (Fig. 1; its own short subsection of 1–2
  paragraphs ending with a bridge to the benchmark) → benchmark against ground truth
  (orthogonal DNA data, FISH, simulation, cell lines with known karyotype) →
  head-to-head with the state of the art → robustness (depth, cell number, tumour purity,
  parameters) → biological application that yields a finding.
- **Benchmarks**: numeric and honest; concede parity when it exists ("performance was
  similar to that of A on the two solid tumour panels and higher on…").
- Limitations noticed during an analysis may be noted in place: "We note, however, that…".

## Discussion

Nature: 1–3 paragraphs, ~500 words. *Nat Commun*/*Nat Biotechnol*: 4–6 paragraphs.

1. **Restate the contribution** (no new results): "We have developed X, a … method
   providing…" / "Leveraging X to perform…, we have uncovered…".
2. **Position against prior work**: "consistent with previous studies[REF]", "extends",
   "in contrast to A, X is compatible with…". For tools, what X enables that others cannot.
3. **Biological interpretation / implications**: hedged per voice.md; speculation flagged
   ("We speculate that…").
4. **Limitations** (one paragraph): "One inherent limitation of X is…" / "A notable
   limitation of our study is…", each followed by its mitigation or what would solve it.
   Enumerate if several ("First, … Second, …").
5. **Close** (1–2 sentences): applicability and outlook.
   "In conclusion, we envision that X will…", "we anticipate it can readily be implemented
   by a wide array of labs", "Future studies combining … will be key to…".

## Methods

- Short noun-phrase subsection headings in workflow order: sample collection and ethics →
  library preparation → sequencing → preprocessing → each analysis → statistics.
- First-person past tense: "We aligned the reads to GRCh38 using…".
- Every tool: name, version, citation, with parameters that differ from defaults in code
  style: "We aligned reads using minimap2 (v2.26)[REF] with `-ax map-ont`."
- Give the reason for each non-default choice ("to reduce correlation between neighbouring
  SNPs", "since X proved to be ineffective on this data").
- Point to the pipeline and its version: "We processed all samples using
  nf-core/scnanoseq (v1.0.0)[REF]; parameters are listed in Supplementary Table X." Give
  thresholds exactly ("log2 ratio above 0.32 as amplified").
- Explain a metric's meaning once: "An entropy close to 0 indicates…, whereas higher values
  indicate…".
- Step connectives: "Briefly,", "In short,", "Next,", "Following this,", "Finally,".
- End with **Statistics and reproducibility**: each test, sidedness, multiple-testing
  correction, what n refers to, and replication (state honestly what was not repeated).

## Figure legends

"**Fig. 1 | Title sentence stating the panel set's point.** **a**, Schematic of… **b**,
Copy number heatmap of n = 1,808 cells… **c–e**, …". Give n, what the error bars / box
plots show, the test and sidedness. Box plots: "Box plots show the median and the first
and third quartiles; whiskers extend to 1.5× the interquartile range."

## Data and code availability

Concrete and checkable, never "available upon request":
"Raw sequencing data have been deposited in the EGA under accession [ACCESSION] (controlled
access because of patient consent). Processed data are available at Zenodo
([DOI]). The pipeline is available at https://github.com/IntGenomicsLab/[repo] (release
[vX.Y.Z]; archived at Zenodo, [DOI])."

## Response to reviewers

Polite, direct, evidence-first. Restate the concern in one clause, say what was done, quote
the changed text with its location: "We thank the reviewer for this suggestion. We have now
… (new Supplementary Fig. X). The revised text reads: '…' (page X, lines Y–Z)." Concede
when the reviewer is right; when declining, give the reason and the evidence.

## Cover letter to the editor

One page, addressed to the editor by name if known. Paragraph 1: the title, article type
and journal. Paragraph 2: the question, the approach and the two or three main findings
with numbers, in plain declarative sentences. Paragraph 3: why it fits this journal's
readership and what it changes for the field, stated concretely. Paragraph 4: standard
declarations (not under consideration elsewhere, preprint DOI, suggested or excluded
reviewers if the user gives them). Confident, never superlative.

## Grant text (style only)

Same voice and conventions as papers, with these shifts:
- Future tense for the work: "we will", "Aim 1 will establish…". Present for the state of
  the art and preliminary data; past for what was already done.
- The gap is framed as an opportunity the team is uniquely placed to take, anchored in
  preliminary data with real numbers ("In preliminary work, we profiled [N] cells…").
- State an explicit, falsifiable central hypothesis: "We hypothesize that…".
- Aims and objectives as active, testable statements: "Determine whether…",
  "Map…", "Develop and benchmark…". Each with rationale → approach → expected outcome.
- Name risks and pair each with a mitigation: "Should X prove limiting, we will…".
- Less hedging in aims, more in interpretation; impact stated concretely, not as
  superlatives.
