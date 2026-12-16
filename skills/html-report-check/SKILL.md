---
name: html-report-check
description: Use to visually check an HTML report before calling it done — after writing, rendering or changing any self-contained or interactive HTML output (Quarto/R Markdown/knitr renders, plotly/htmlwidgets/DT pages, MultiQC or nf-core pipeline reports, lrsomatic-style sample reports, Jupyter HTML exports, dashboards), and whenever asked to "check the report", "look at the html", "does the report render", "screenshot the page", or to verify plots/tabs/tables in an HTML file. Renders the page in headless Chromium on the HPC (no display, no docker), reads screenshots, clicks tabs and widgets, and collects console/JS errors, failed assets and empty-plot/NaN heuristics, then fixes and re-checks. Reading the HTML source is not a substitute.
---

# HTML report check

Claude cannot see an HTML file by reading its source: broken JS, empty plots, overlapping
labels, unstyled tables and wrong numbers only show when rendered. On this HPC there is no
display and no docker, so the check uses headless Chromium from Playwright (installed in the
`playwright` micromamba env, browsers in `$VSC_DATA/software/ms-playwright`). Screenshots are
PNGs, which the `Read` tool shows as images.

Do this **before** saying a report is finished, and again after every fix.

## Tools

1. **Snapshot script** (always available, fastest first pass, non-interactive except tab clicks):
   ```bash
   export PLAYWRIGHT_BROWSERS_PATH=$VSC_DATA/software/ms-playwright
   $VSC_DATA/software/micromamba/envs/playwright/bin/python -I \
     <skill dir>/scripts/snap_html.py report.html \
     [--out DIR] [--max-tiles 30] [--selector '#cnv-plot'] [--width 1440] [--no-tabs]
   ```
   (`<skill dir>` is the base directory shown when this skill loads, normally
   `~/.claude/plugins/cache/ljwharbers/lharbers/<version>/skills/html-report-check`.)
   Output (default `$TMPDIR/html-check/<name>-<time>/`): `tile_NN.png` (viewport-height
   slices top to bottom; default max 12, the summary says how many the page needs),
   `tab_NN.png` (after clicking each tab-like control), `summary.json`, and a printed
   summary with `FLAG` / `PAGE ERROR` / `CONSOLE ERROR` lines.
2. **Playwright MCP** (`mcp__playwright__*`, user-scope server, headless, `file://` allowed) for
   the interactive pass: `browser_navigate` (`file:///abs/path.html`), `browser_take_screenshot`
   (viewport, `fullPage`, or one element via `ref`), `browser_click`, `browser_hover`
   (tooltips), `browser_select_option`, `browser_type`, `browser_press_key`,
   `browser_evaluate`, `browser_console_messages`, `browser_network_requests`,
   `browser_resize`, `browser_snapshot` (accessibility tree with element refs: can be large
   on big reports, prefer `browser_find` or screenshots first).
   Screenshots land in `$VSC_SCRATCH/playwright-mcp/`.

If neither works (`ModuleNotFoundError`, no `mcp__playwright__*` tools, browser missing), run
`bash <skill>/scripts/setup_playwright.sh` (idempotent and non-interactive; installs into `$VSC_DATA`,
registers the MCP) — but per CLAUDE.md, ask the user before installing on a new machine. MCP
tools appear only after Claude Code restarts; use the snapshot script meanwhile.

## Procedure

1. **Render first** if needed (quarto/rmarkdown/the pipeline step) and note the output path.
   Prefer self-contained output (`embed-resources: true`, `selfcontained = TRUE`): CDN assets
   need outbound internet from the node, and file:// pages can't `fetch()` sibling JSON.
2. **Snapshot pass**: run `snap_html.py`. Raise `--max-tiles` so every tile of the page is
   covered for a final check (or delegate reading 20+ tiles to a subagent and get back
   findings only). `Read` every PNG. Treat each `PAGE ERROR`, `CONSOLE ERROR`, failed request
   and `FLAG` as a finding until explained.
3. **Interactive pass** (MCP), for whatever the report lets a reader do: each tab / tabset,
   dropdowns and toggles (gene lists, sample selectors, dark mode), hover a few points for
   tooltips, sort/search a DataTable, expand `<details>`/accordions, follow in-page TOC links.
   Screenshot the result of each, check `browser_console_messages` after the interactions.
4. **Check against the data**, not just the look: pick 2–3 numbers shown in the report (a
   summary stat, a table row, an axis range) and confirm them against the source file or
   the code's output.
5. **Fix → re-render → re-check** the affected parts (and a final full snapshot pass).
6. **Report** what was checked: pages/tiles and tabs viewed, interactions tried, errors found
   and fixed, anything left unverified (e.g. "tiles 13–20 not viewed", "WebGL plot not checkable").

## What to look for

- Plots: empty or blank panels, a single point/flat line where data is expected, axes
  starting at odd values, clipped/overlapping labels, unreadable tick text, legends covering
  data, missing legend, colour scale that doesn't match the categories, wrong aspect.
- Tables: `NaN`, `NA`, `undefined`, `null`, `Infinity`, `[object Object]`, unformatted long
  floats, unrounded p-values, empty tables, columns cut off, pagination stuck at "0 entries".
- Text: raw markdown (`**`, `##`), unrendered template placeholders `{{ }}`, R/Python
  error or warning output (`## Error`, `Traceback`), stale sample names or dates, typos in
  headings.
- Layout: horizontal scroll (`h_overflow_px`), elements overlapping, sidebar TOC covering
  content, sections out of order, broken images, dark-mode contrast if there is a toggle.
- Behaviour: tabs that show nothing, widgets that render only after resize (htmlwidgets in
  hidden tabs — a known plotly/DT issue; fix with a resize trigger on tab show), console errors
  on interaction, tooltips showing internal column names.

## Notes

- Heuristics in `summary.json` (`plotly_empty`, `widgets_empty`, `canvas_blank`,
  `error_text`) are hints with false positives (e.g. "NaN" in prose). Screenshots decide.
- Large reports (tens of MB): load takes seconds; `browser_snapshot` text can be huge — use
  screenshots and `browser_evaluate` with a targeted selector instead.
- Headless Chromium runs fine on compute nodes; avoid long interactive sessions on login nodes.
- Default viewport 1440×900. Use `--width 390 --height 844` / `browser_resize` only if the
  report is meant for phones.
