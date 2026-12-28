# AI-style habits to avoid

Habits that make prose read as machine-written. People use all of them too: what gives a text
away is density, so these are limits, not proof of anything. Fix the sentence rather than
swapping one word for a synonym; if a sentence says nothing once the habit is removed, delete it.

## Words

- **Inflated adjectives and nouns:** meticulous, multifaceted, vibrant, profound, valuable
  insights, realm, testament, advancements. "Comprehensive" only when literally true (all
  samples, all cancer types).
  "provides valuable insights into tumour evolution" → "shows that [finding]".
- **Dodging "is" and "has":** serves as, stands as, represents a, boasts.
  "X serves as a scalable method for…" → "X is a scalable method for…".

## Sentences

- **Empty "-ing" endings:** cut a closing clause that only praises the result.
  "…in [N] of [N] patients, highlighting the importance of clonal diversity." → stop at
  "patients". Keep "…, suggesting that…" when it adds a specific inference.
- **Noun-heavy phrasing:** use the verb.
  "We performed an assessment of the concordance between…" → "We assessed the concordance
  between…".
- **Contrast with a claim nobody made:** "not only X but also Y", "not just X, it's Y".
  "X not only detects SCNAs but also profiles transcripts" → "X detects SCNAs and profiles
  transcripts". Contrast only with a real alternative.
- **Reflexive triplets:** "a robust, scalable, and versatile method" → keep the properties the
  data show. A list of three is fine when each item is a distinct, supported fact.
- **Em-dashes:** at most one pair per document, to set off a method name. Elsewhere use commas,
  parentheses or a new sentence. En-dashes in ranges and compound names are unaffected.
- **Synonym swapping:** one term per entity, repeated as often as needed. "Cells", "nuclei" and
  "profiles" are different things, not stylistic variants.

## Claims

- **Inflated significance:** "marks a pivotal step", "paves the way for", "in the evolving
  landscape of". → State what can now be done or is now known.
- **Formulaic limitations and outlook:** "Despite these challenges, X holds great promise" →
  name the limitation and the data or experiment that would resolve it.
- **Overgeneralizing:** keep the scope of the data (cohort, tissue, assay).
  "Prostate cancers harbour…" → "In the [N] prostate tumours profiled here, we found…".
- **Vague attribution:** "studies have shown", "it is widely accepted" → name the finding and
  cite it, or add `[REF]`.

## Structure

- **Repetition:** do not end a paragraph by restating its opening.
- **Uniformity:** vary sentence length and paragraph shape. Not every paragraph needs a
  signpost, three supporting sentences and a wrap-up.
- **Chatbot residue:** no "Here is the revised paragraph" or comments to the user inside the
  text; every placeholder left in the text is listed in Open items.

## Caps on the user's own phrases

These come from the user's papers and stay in use. Too many of them read as AI style.

| Phrase | At most |
|---|---|
| "Taken together" / "Altogether" / "Collectively" | one per subsection, in its closing sentence |
| "…, suggesting that" / "…, indicating that" | one per paragraph |
| "Notably" / "Of note" / "Importantly" | one of these per paragraph |
| leverage, highlight, uncover, streamlined | each once per section |

When editing the user's own text, apply the caps too, but keep every fact, number and citation.

## Sources

- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- [Kobak et al.](https://arxiv.org/abs/2406.07016): excess vocabulary in PubMed abstracts
- [Reinhart et al.](https://arxiv.org/abs/2410.16107): participial clauses, nominalizations
- [Em-dashes in medRxiv preprints](https://pmc.ncbi.nlm.nih.gov/articles/PMC13895410)
- [Peters & Chin-Yee](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12042776/): overgeneralization
