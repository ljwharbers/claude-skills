# The user's voice

Drawn from four papers, all of which count as the user's voice:
TCGA SCNA (*Front Oncol* 2021, first author), COVseq (*Nat Commun* 2021),
scCUTseq prostate (*Nat Commun* 2024) and SPLONGGET (bioRxiv 2025, co-supervisor,
co-wrote the original draft).

## Overall register

- Confident, concrete and method-minded. The method or the data is the hero of the
  sentence ("COVseq enables…", "SPLONGGET generates…").
- Active first-person plural throughout: "we performed", "we detected", "we reasoned".
  Never "I". Passive only for occasional Methods steps.
- Tense:
  - **Past** for what was done and observed: "we detected", "was highly correlated".
  - **Present** for general truths, for what a method can do, and for the figure:
    "SCNAs are a pervasive trait of human cancers", "COVseq enables…", "Fig. 2 shows…".
  - Abstract findings may be in the present ("We identify two distinct karyotypes…").
- Sentences of roughly 20–35 words. Split anything over ~40 words, but long participial
  summary sentences are fine as the opener of a Discussion.
- Results build a narrative: each paragraph is motivated by the previous finding.

## Signature moves

Several of these are capped in ai-style.md ("Caps on the user's own phrases").

**Paragraph openers (motivation first):**
- "To assess/test/explore whether…, we…"
- "To this end, we…"
- "We reasoned that, if…, this would…"
- "We (then/next) wondered whether/if…"
- "Having demonstrated X, we sought to…"
- "Prompted by these findings, we…" / "Motivated by…, we wondered if…"
- "To validate X, we performed several experiments. First, … Second, … Third, …"

**Signposting:** "First, … Second, … Third, …", "Next, …", "Lastly, …" / "Finally, …".

**Closing a subsection (one summary sentence):**
- "Taken together, these results show/indicate that…"
- "Altogether, these results…" / "Collectively, these results indicate that X is a
  sensitive, reproducible, scalable, and highly cost-effective method for…"
- "These results demonstrate that X can reproducibly identify…"
- A bridge to the next section: "Altogether, these results made us confident to apply X to…"

**Ending a result sentence with its meaning:** a participial clause
"…, suggesting that…" / "…, indicating that…".

**Connectives, by preference:** Notably, Of note, However, Next, As expected, Indeed,
Furthermore, In addition, Importantly. Sparingly: Interestingly, Moreover.

**Verbs the user reaches for:** leverage, enable, demonstrate, reveal, highlight, assess,
explore, sought, uncover, characterize, profile, streamline. Leverage, highlight, uncover and
streamlined are capped in ai-style.md.

**Lab vocabulary:** cost-effective, scalable, versatile, streamlined, high-quality,
off-the-shelf, easily implementable, backwards compatible, proof-of-concept,
(sub-)chromosomal, (epi)genetic.

## Hedging

Grade claims by evidence; do not stack hedges.

| Evidence | Wording |
|---|---|
| Direct observation / measurement | "we found", "we detected", "X was…", "revealed" |
| Strong support for an interpretation | "demonstrate", "indicate", "confirm", "show" |
| Inference | "suggesting", "likely", "most likely reflecting", "consistent with" |
| Possibility | "might", "may", "potentially", "putative" |
| Own speculation | "We speculate that…", "We propose that…" |
| Untested future question | "Future studies may shed more light onto whether…" |

A limitation is stated plainly and answered:
"One inherent limitation of X is… However, as we have shown in this study, …".
Inside Results: "We note, however, that smaller deletions present in only a few cells
might not have been detected…".

## Punctuation and typography

- Oxford comma: "genome, chromatin accessibility, and full-length transcriptomes".
- Unspaced em-dash around an inserted name or definition: "a streamlined workflow—COVseq—which".
  At most one pair per document, for the method name; otherwise commas or parentheses.
- En-dash for ranges: "5–56", "Fig. 2a–f".
- Inline enumerations: "(i) …, (ii) …, and (iii) …".
- "e.g.," and "i.e.," inside parentheses, with a comma after.
- Single quotes for a coined or loose term on first use: 'pseudo-diploid', 'regions'.
- Define every acronym once, in parentheses, then use it consistently. Sample and group codes
  (D0, Q1–Q3; TRRs, NORs) are defined once and used densely.
- Name the method early: give the acronym with its expansion in parentheses at first use
  ("we developed X (expansion), which…"), or set it off as "a streamlined workflow—COVseq—that…".

## Anchor sentences (verbatim, for calibration)

- "Somatic copy number alterations (SCNAs) are a pervasive trait of human cancers that
  contributes to tumorigenesis by affecting the dosage of multiple genes at the same time."
  (TCGA SCNA, abstract)
- "Here, we present a comprehensive analysis of 853,218 SCNAs across 10,729 tumor samples
  belonging to 32 cancer types using TCGA data." (TCGA SCNA, abstract)
- "However, existing commercial solutions are very costly and/or difficult to scale up
  largely because…" (COVseq, introduction)
- "Having demonstrated the feasibility and analytical validity of COVseq, we sought to
  assess…" (COVseq, results)
- "These results demonstrate that COVseq can reproducibly identify SARS-CoV-2 genomic
  variants, including emerging VOC." (COVseq, results)
- "In conclusion, we envision that COVseq will play an important role in the genomic
  surveillance of the ongoing and future pandemics." (COVseq, discussion)
- "…, suggesting that even cells with noisy copy number profiles are not necessarily an
  artefact of scCUTseq but rather reflect a specific biological state." (scCUTseq, results)
- "One inherent limitation of scCUTseq is…" (scCUTseq, discussion)
- "We reasoned that, if the full distribution of fragments could be maintained…, this would
  supplement sparse ATAC signal with whole-genome coverage." (SPLONGGET, results)
- "Since doublet detection with standard tools, such as Scrublet, proved to be ineffective on
  this data, we performed doublet detection manually…" (SPLONGGET, methods)

## Correct these rather than copy them

Habits in the source papers that reviewers or editors flag:

- "allowing to [verb]" / "allows to [verb]" → "allowing [us/users] to [verb]" or "enabling".
- "leveraging on" → "leveraging".
- "novel" → "new", "previously undescribed", or drop it (the user's earlier papers avoid it).
- Mixed "visualization"/"visualisation" in one document → pick one.
- Unevenly spaced dashes ("gain –suggesting isochromosome formation– only") → commas or parentheses.
- "analyzes" as a plural noun → "analyses".
- Emotive adverbs in a research paper ("tragically", "clearly shows") → state the fact.

## Avoid

See also ai-style.md for sentence, claim and structure habits.

delve, intricate, tapestry, underscore (as "highlight"), pivotal, crucial (overused),
landscape (as filler), paradigm (as praise), unprecedented, groundbreaking,
powerful (at most once, and only for a tool), "a plethora of", "it is worth noting that",
"in order to" (→ "to"), "a number of" (→ give the number), rhetorical questions,
first-person singular, bullet points in main text, exclamation marks.
