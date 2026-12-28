---
name: scientific-writing
description: Use when drafting, rewriting, shortening or polishing prose for a scientific manuscript or a grant proposal (primarily genomics / computational biology, but any life-science paper) — a title, abstract, introduction, results subsection, discussion, methods (including methods describing a pipeline), figure legend, data/code availability statement, response to reviewers, or cover letter to a journal editor; or grant text (ERC, FWO, NIH, …) such as aims, hypothesis, state of the art, research plan, work-package text or a B1/B2 extended synopsis. Triggers include "write this up for the paper", "turn these results into a paragraph", "make this sound like a Nature paper", "rewrite this section of my grant". Writes in the user's own published voice (TCGA SCNA, COVseq, scCUTseq prostate, SPLONGGET) and the register of Nature-family genomics papers, then self-checks the draft. Do NOT use for slides or posters, emails and other correspondence, lay summaries, press releases or website text, READMEs, pipeline usage docs, code comments or docstrings, blog or Slack posts, or summaries and critiques of other people's papers (reading tasks, not drafting).
---

# Scientific writing (manuscripts and grants)

Write publication and grant text the way this user writes it: their own voice from four
papers (TCGA SCNA analysis, *Front Oncol* 2021; COVseq, *Nat Commun* 2021; scCUTseq
prostate, *Nat Commun* 2024; SPLONGGET, bioRxiv 2025) in the register of Nature-family
computational genomics papers (*Nature*, *Nat Genet*, *Nat Biotechnol*, *Nat Methods*,
*Nat Commun*). Grants use the same voice; this skill covers style, not funder templates.

## Workflow

1. **Pin down the job** from the request and any files it points to:
   - Which section (title, abstract, intro, results subsection, discussion, methods, legend,
     availability, reviewer response, editor cover letter, grant aims/plan).
   - Target journal or funder, if known (default: Nature-family). It sets length, spelling and
     figure call-out style.
   - Paper type: **tool/method**, **discovery**, or **hybrid** (method introduced inside a
     discovery paper). It changes the introduction and results order.
   - The material: results, numbers, figure panels, references, word limit. Read figures,
     tables or notes the user points to. Ask only for material that is missing *and* that the
     section cannot be drafted without; otherwise draft with placeholders.
2. **Read the references** before writing:
   - `references/voice.md`: always.
   - `references/ai-style.md`: always.
   - `references/sections.md`: the part for this section.
   - `references/conventions.md`: whenever numbers, statistics, figures or software appear.
3. **Draft** the text.
4. **Self-check** against `references/checklist.md`, item by item, and fix what fails. Then
   reread the draft once only for the AI-style habits in `references/ai-style.md`. Do not show
   the checklist unless asked; show the corrected text.
5. **Return** the text, then a short **Open items** list: every placeholder, every claim that
   needs a citation or number from the user, and any choice you made that they may want to
   change (spelling variant, paper type, length).

## Hard rules

- **Never invent** numbers, P values, sample sizes, citations, accession codes, tool versions
  or results. Use placeholders and list them in Open items:
  `[REF]`, `[N]`, `[X%]`, `[P = ?]`, `[Fig. Xa]`, `[vX.Y.Z]`, `[ACCESSION]`.
- **Background vs inference.** General field knowledge may be written as background with
  `[REF]`. Anything you inferred about the user's own work (a pipeline step, a mechanism, a
  panel layout) goes in Open items for confirmation; prefer a placeholder such as
  `[aligner (vX.Y.Z)]` over guessing a tool name.
- **Comparisons need evidence.** If the user says their method beats another without a
  head-to-head result, frame the limitation of existing methods as cited background, not as
  a measured advantage, and ask for the comparison in Open items.
- **Claims stay within the evidence.** Observations are stated plainly; interpretation is
  hedged in proportion to the support (see voice.md, "Hedging").
- **Editing the user's text:** keep every fact, number and citation; change style, structure
  and wording only. If a sentence is factually doubtful, flag it in Open items, do not
  silently change it.
- **Spelling:** keep one variant throughout a document.
  - Editing existing text, or the co-authors' draft: match it.
  - Target journal with a fixed house style: follow it.
  - Otherwise default to Oxford British (tumour, colour, ageing, paediatric, but
    characterize, optimize, -ization), as in the user's most recent paper, and say so in
    Open items. The user's earlier papers used American spelling (tumor, analyzed); both are
    their own.
- **Length:** respect any stated word or character limit; report the final count when a limit
  was given.
- Prose only in main text: no bullet lists, no bold, no rhetorical questions. Bullets are fine
  in Methods filter criteria and in grant work-plan elements if the user's draft uses them.
