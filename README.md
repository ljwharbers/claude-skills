# claude-skills

Personal [Claude Code](https://claude.com/claude-code) skills, packaged as a plugin marketplace.

## Skills

| Skill | What it does |
|---|---|
| `pr-shepherd` | Take GitHub PRs to merged: mark ready, get the `claude[bot]` review (and re-trigger it), answer threads, separate CI flakes from real failures, self-review with a medium `/code-review` subagent when nobody reviewed the PR, merge with a merge commit when authorised. Ships `wait_checks.sh` (background CI wait, stale-head detection) and `pr_status.sh` (bot-review freshness, thread status). |
| `html-report-check` | Visually check HTML reports (Quarto/Rmd, plotly/htmlwidgets, MultiQC, pipeline reports) on a headless HPC: headless Chromium via Playwright, screenshot tiles + per-tab shots, console/JS errors, failed assets, empty-plot/NaN heuristics, interactive pass through the Playwright MCP, fix → re-check. Ships `snap_html.py` and `setup_playwright.sh` (micromamba env, browsers in `$VSC_DATA`, user-scope MCP; no docker/root). |
| `scientific-writing` | Write manuscript and grant prose (abstract, intro, results, discussion, methods, legends, availability statements, reviewer responses, aims) in the user's published voice and the register of Nature-family genomics papers. Section recipes, number/statistics/figure conventions, AI-style habits to avoid, and a self-check pass; never invents numbers or citations (placeholders instead). Not for slides, emails or docs. |
| `r-ggplot-style` | House style for ggplot2 figures in R: cowplot theme, ggsci/viridis colors, grounded bar plots, point-count-aware box/violin plots, patchwork panels, `save_and_plot()` export. |

## Commands

User-invoked skills (`disable-model-invocation: true`), so the bare name works.

| Command | What it does |
|---|---|
| `/maintain [task]` (or `/lharbers:maintain`) | Owner/long-term-maintainer mode: audit or take on a task, implement via subagents with model/effort chosen per agent, 2–3 at a time, PRs not main, one-line comments. |

## Install

```
/plugin marketplace add ljwharbers/claude-skills
/plugin install lharbers@ljwharbers
```

Skills then show up namespaced, e.g. `lharbers:r-ggplot-style`.

To pull in updates later:

```
/plugin marketplace update ljwharbers
```

## Adding a skill

1. Create `skills/<name>/SKILL.md` (plus any `scripts/` or reference files it uses) (add `disable-model-invocation: true` for a slash-command-only skill).
2. Bump `version` in both `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`, otherwise installed copies won't update.
3. Add a row to the table above, commit, and push.
