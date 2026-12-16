#!/usr/bin/env bash
# Idempotent setup for html-report-check on a headless HPC (no root, no docker).
#   1. micromamba env `playwright` (nodejs + python + playwright CLI/python pkg + @playwright/mcp)
#   2. headless Chromium into $PLAYWRIGHT_BROWSERS_PATH (default $VSC_DATA/software/ms-playwright)
#   3. user-scope Claude Code MCP server `playwright` (headless, file:// allowed)
# Usage: bash setup_playwright.sh [--no-mcp]
set -euo pipefail

ENV_NAME=${PW_ENV_NAME:-playwright}
PW_VERSION=${PW_VERSION:-1.66.0}
DATA=${VSC_DATA:-$HOME}
export PLAYWRIGHT_BROWSERS_PATH=${PLAYWRIGHT_BROWSERS_PATH:-$DATA/software/ms-playwright}
OUT_DIR=${PW_MCP_OUTPUT_DIR:-${VSC_SCRATCH:-${TMPDIR:-/tmp}}/playwright-mcp}
export npm_config_cache=${npm_config_cache:-${TMPDIR:-/tmp}/npm-cache}   # keep npm cache off $HOME

MM=$(command -v micromamba || true)
[[ -z $MM && -n ${MAMBA_EXE:-} ]] && MM=$MAMBA_EXE
[[ -z $MM ]] && { echo "micromamba not found" >&2; exit 1; }
ROOT=${MAMBA_ROOT_PREFIX:-$("$MM" info --json | python3 -c 'import json,sys;print(json.load(sys.stdin)["base environment"])')}
PREFIX=$(readlink -f "$ROOT/envs/$ENV_NAME" 2>/dev/null || echo "$ROOT/envs/$ENV_NAME")

if [[ ! -x $PREFIX/bin/node ]]; then
  echo ">> creating env $ENV_NAME"
  "$MM" create -y -n "$ENV_NAME" -c conda-forge nodejs python=3.12 "playwright=$PW_VERSION"
  PREFIX=$(readlink -f "$ROOT/envs/$ENV_NAME")
fi
# conda-forge playwright-python lags far behind; pin the pip wheel to the CLI version
"$PREFIX/bin/python" -c "import playwright" 2>/dev/null \
  || "$PREFIX/bin/pip" install -q "playwright==$PW_VERSION"
[[ -f $PREFIX/lib/node_modules/@playwright/mcp/cli.js ]] \
  || PATH=$PREFIX/bin:$PATH "$PREFIX/bin/npm" install -g @playwright/mcp@latest

echo ">> browsers in $PLAYWRIGHT_BROWSERS_PATH"
# install for both the python package and the MCP's bundled playwright-core (usually the same revision)
"$PREFIX/bin/python" -m playwright install chromium
PATH=$PREFIX/bin:$PATH "$PREFIX/bin/node" "$PREFIX/lib/node_modules/@playwright/mcp/node_modules/playwright-core/cli.js" install chromium 2>/dev/null || true

"$PREFIX/bin/python" -I - <<'PY'
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.set_content("<p>ok</p>")
    print(">> chromium", b.version, "renders:", pg.inner_text("p")); b.close()
PY

if [[ ${1:-} != --no-mcp ]] && command -v claude >/dev/null; then
  mkdir -p "$OUT_DIR"
  claude mcp remove playwright -s user >/dev/null 2>&1 || true
  claude mcp add playwright -s user \
    -e PLAYWRIGHT_BROWSERS_PATH="$(readlink -f "$PLAYWRIGHT_BROWSERS_PATH")" -- \
    "$PREFIX/bin/node" "$PREFIX/lib/node_modules/@playwright/mcp/cli.js" \
    --headless --isolated --browser chromium --allow-unrestricted-file-access \
    --viewport-size 1440x900 --output-dir "$OUT_DIR"
  claude mcp get playwright | grep -E 'Status|Scope'
  echo ">> restart Claude Code to load the mcp__playwright__* tools"
fi

echo ">> snapshot script: $PREFIX/bin/python -I <skill>/scripts/snap_html.py report.html"
echo "   (export PLAYWRIGHT_BROWSERS_PATH=$PLAYWRIGHT_BROWSERS_PATH)"
