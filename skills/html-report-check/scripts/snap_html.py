#!/usr/bin/env python3
"""Render an HTML report headlessly and collect what a reviewer needs to see.

Writes viewport-sized screenshot tiles (top to bottom), one screenshot per
tab-like control after clicking it, and summary.json with console errors,
page errors, failed requests and DOM heuristics (empty plots, broken images,
horizontal overflow, error text). Prints a short text summary.

Run with the `playwright` micromamba env and PLAYWRIGHT_BROWSERS_PATH set:
    micromamba run -n playwright python -I snap_html.py report.html [--out DIR]
"""

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

from playwright.sync_api import Error as PWError
from playwright.sync_api import sync_playwright

TAB_SELECTOR = ", ".join([
    "[role=tab]",
    ".nav-tabs a",
    ".nav-tabs button",
    ".nav-pills a",
    ".nav-pills button",
    ".tabset a",
])

# Runs in the page; returns heuristic findings.
DOM_CHECKS_JS = r"""
() => {
  const vis = el => {
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    return s.display !== 'none' && s.visibility !== 'hidden' && (r.width > 0 || r.height > 0);
  };
  const desc = el => {
    let d = el.tagName.toLowerCase();
    if (el.id) d += '#' + el.id;
    else if (el.className && typeof el.className === 'string')
      d += '.' + el.className.trim().split(/\s+/).slice(0, 2).join('.');
    return d;
  };
  const out = {plotly: 0, plotly_empty: [], widgets: 0, widgets_empty: [],
               images_broken: [], canvas_blank: [], tables: 0,
               h_overflow_px: 0, error_text: []};

  document.querySelectorAll('.js-plotly-plot').forEach(p => {
    out.plotly++;
    const n = (p.data || []).reduce((a, t) => {
      for (const k of ['x', 'y', 'z', 'values', 'lat', 'r'])
        if (t[k] && t[k].length) return a + t[k].length;
      return a;
    }, 0);
    if (!p.data || p.data.length === 0 || n === 0) out.plotly_empty.push(desc(p));
  });
  document.querySelectorAll('.html-widget').forEach(w => {
    out.widgets++;
    const r = w.getBoundingClientRect();
    if (vis(w) && (r.height < 5 || w.children.length === 0)) out.widgets_empty.push(desc(w));
  });
  document.querySelectorAll('img').forEach(i => {
    if (i.complete && i.naturalWidth === 0) out.images_broken.push(i.getAttribute('src') || desc(i));
  });
  document.querySelectorAll('canvas').forEach(c => {
    if (!vis(c) || c.width === 0 || c.height === 0) return;
    try {
      const ctx = c.getContext('2d');
      if (!ctx) return;  // webgl canvas: skip
      const d = ctx.getImageData(0, 0, c.width, c.height).data;
      let nz = false;
      for (let i = 3; i < d.length; i += 4 * 97) if (d[i] !== 0) { nz = true; break; }
      if (!nz) out.canvas_blank.push(desc(c));
    } catch (e) {}
  });
  out.tables = document.querySelectorAll('table').length;
  out.h_overflow_px = Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth);

  const txt = document.body ? document.body.innerText : '';
  const pats = [/\bNaN\b/g, /\bundefined\b/g, /\[object Object\]/g, /^\s*## Error/mg,
                /Error in [^\n]{0,80}/g, /Traceback \(most recent call last\)/g,
                /^\s*## Warning/mg, /\{\{[^}\n]{1,40}\}\}/g, /\bInfinity\b/g];
  for (const p of pats) {
    const m = txt.match(p);
    if (m) out.error_text.push({pattern: p.source, count: m.length, example: m[0].slice(0, 100)});
  }
  return out;
}
"""


def to_url(target):
    if re.match(r"^[a-z]+://", target):
        return target
    p = Path(target).expanduser().resolve()
    if not p.exists():
        sys.exit(f"not found: {p}")
    return p.as_uri()


def settle(page, wait_ms):
    try:
        page.wait_for_load_state("networkidle", timeout=15000)
    except PWError:
        pass
    page.wait_for_timeout(wait_ms)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("target", help="HTML file path or URL")
    ap.add_argument("--out", help="output dir (default $TMPDIR/html-check/<name>-<time>)")
    ap.add_argument("--width", type=int, default=1440)
    ap.add_argument("--height", type=int, default=900)
    ap.add_argument("--max-tiles", type=int, default=12,
                    help="max viewport tiles top-to-bottom (default 12)")
    ap.add_argument("--max-tabs", type=int, default=30, help="max tab controls to click (default 30)")
    ap.add_argument("--no-tabs", action="store_true", help="don't click tab-like controls")
    ap.add_argument("--wait", type=int, default=1500, help="extra ms after load / clicks for widgets")
    ap.add_argument("--selector", action="append", default=[],
                    help="also screenshot this CSS selector's first match (repeatable)")
    ap.add_argument("--full-page", action="store_true", help="also save one full-page PNG")
    a = ap.parse_args()

    url = to_url(a.target)
    name = re.sub(r"[^\w.-]+", "_", Path(a.target).stem or "page")[:60]
    base = os.environ.get("TMPDIR", "/tmp")
    out = Path(a.out or f"{base}/html-check/{name}-{time.strftime('%Y%m%d-%H%M%S')}")
    out.mkdir(parents=True, exist_ok=True)

    console, page_errors, failed = [], [], []
    summary = {"url": url, "out_dir": str(out), "screenshots": []}

    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": a.width, "height": a.height})
        page = ctx.new_page()
        page.on("console", lambda m: console.append(
            {"type": m.type, "text": m.text[:500], "location": m.location.get("url", "")})
            if m.type in ("error", "warning") else None)
        page.on("pageerror", lambda e: page_errors.append(str(e)[:1000]))
        page.on("requestfailed", lambda r: failed.append(
            {"url": r.url[:300], "error": (r.failure or "")[:200]}))
        page.on("response", lambda r: failed.append(
            {"url": r.url[:300], "error": f"HTTP {r.status}"}) if r.status >= 400 else None)

        t0 = time.time()
        page.goto(url, wait_until="load", timeout=120000)
        settle(page, a.wait)
        summary["load_seconds"] = round(time.time() - t0, 1)
        summary["title"] = page.title()

        dims = page.evaluate("() => [document.documentElement.scrollHeight, document.documentElement.scrollWidth]")
        summary["page_height_px"], summary["page_width_px"] = dims
        n_tiles = min(a.max_tiles, max(1, -(-dims[0] // a.height)))
        summary["tiles_total_needed"] = -(-dims[0] // a.height)
        for i in range(n_tiles):
            page.evaluate(f"window.scrollTo(0, {i * a.height})")
            page.wait_for_timeout(250)
            f = out / f"tile_{i + 1:02d}.png"
            page.screenshot(path=str(f))
            summary["screenshots"].append(str(f))
        page.evaluate("window.scrollTo(0, 0)")

        if a.full_page:
            f = out / "full_page.png"
            page.screenshot(path=str(f), full_page=True)
            summary["screenshots"].append(str(f))

        summary["dom_checks"] = page.evaluate(DOM_CHECKS_JS)

        for k, sel in enumerate(a.selector):
            loc = page.locator(sel).first
            try:
                loc.scroll_into_view_if_needed(timeout=5000)
                f = out / f"selector_{k + 1:02d}.png"
                loc.screenshot(path=str(f), timeout=10000)
                summary["screenshots"].append(str(f))
            except PWError as e:
                summary.setdefault("selector_errors", []).append({"selector": sel, "error": str(e)[:200]})

        tabs_info = []
        if not a.no_tabs:
            tabs = page.locator(TAB_SELECTOR)
            n = tabs.count()
            seen = set()
            for i in range(n):
                if len(tabs_info) >= a.max_tabs:
                    break
                t = tabs.nth(i)
                try:
                    if not t.is_visible():
                        continue
                    label = (t.inner_text(timeout=2000) or "").strip().replace("\n", " ")[:60]
                    key = (label, t.get_attribute("href") or t.get_attribute("aria-controls"))
                    if key in seen:
                        continue
                    seen.add(key)
                    n_err = len(page_errors) + len(console)
                    t.scroll_into_view_if_needed(timeout=3000)
                    t.click(timeout=5000)
                    page.wait_for_timeout(min(a.wait, 1000))
                    f = out / f"tab_{len(tabs_info) + 1:02d}.png"
                    page.screenshot(path=str(f))
                    summary["screenshots"].append(str(f))
                    tabs_info.append({"label": label, "screenshot": str(f),
                                      "new_errors": len(page_errors) + len(console) - n_err})
                except PWError as e:
                    tabs_info.append({"label": f"#{i}", "error": str(e).splitlines()[0][:200]})
            summary["tab_controls_found"] = n
            summary["dom_checks_after_tabs"] = page.evaluate(DOM_CHECKS_JS)
        summary["tabs"] = tabs_info
        browser.close()

    summary["console"] = console
    summary["page_errors"] = page_errors
    summary["failed_requests"] = failed
    (out / "summary.json").write_text(json.dumps(summary, indent=2))

    d = summary["dom_checks"]
    errs = [c for c in console if c["type"] == "error"]
    print(f"title: {summary['title']!r}  load: {summary['load_seconds']}s  "
          f"page: {summary['page_width_px']}x{summary['page_height_px']}px")
    print(f"tiles: {n_tiles}/{summary['tiles_total_needed']}  tabs clicked: {len(tabs_info)}  "
          f"plotly: {d['plotly']}  widgets: {d['widgets']}  tables: {d['tables']}")
    print(f"page errors: {len(page_errors)}  console errors: {len(errs)}  "
          f"warnings: {len(console) - len(errs)}  failed requests: {len(failed)}")
    for when, dc in (("load", d), ("after tabs", summary.get("dom_checks_after_tabs"))):
        if not dc:
            continue
        flags = {k: v for k, v in dc.items()
                 if k in ("plotly_empty", "widgets_empty", "images_broken", "canvas_blank", "error_text") and v}
        if dc["h_overflow_px"]:
            flags["h_overflow_px"] = dc["h_overflow_px"]
        for k, v in flags.items():
            print(f"FLAG [{when}] {k}: {json.dumps(v)[:300]}")
    for e in page_errors[:5]:
        print(f"PAGE ERROR: {e.splitlines()[0][:200]}")
    for c in errs[:5]:
        print(f"CONSOLE ERROR: {c['text'][:200]}")
    print(f"out: {out}  (summary.json + PNGs; Read the PNGs)")


if __name__ == "__main__":
    main()
