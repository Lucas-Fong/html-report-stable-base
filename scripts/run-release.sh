#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -P -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
NAME="$(basename -- "$ROOT")"
DEV="$HOME/.codex/skills/$NAME"
RUNTIME="${REPORT_SKILL_RUNTIME_DIR:-$HOME/.local/share/report-skill-runtime/$NAME}"
PYTHON="${REPORT_SKILL_PYTHON:-}"
MODULES="${REPORT_SKILL_NODE_MODULES:-}"
for candidate in "$RUNTIME/.venv/bin/python" "$DEV/.venv/bin/python"; do
  if [[ -z "$PYTHON" && -x "$candidate" ]]; then PYTHON="$candidate"; fi
done
for candidate in "$RUNTIME/node_modules" "$DEV/node_modules"; do
  if [[ -z "$MODULES" && -d "$candidate" ]]; then MODULES="$candidate"; fi
done
if [[ -n "$MODULES" ]]; then export NODE_PATH="$MODULES${NODE_PATH:+:$NODE_PATH}"; fi
if [[ -n "$PYTHON" ]]; then export PATH="$(dirname "$PYTHON"):$PATH"; fi
export PYTHONDONTWRITEBYTECODE=1 GEO_RENDER_USE_SYSTEM_PYTHON=1 GEO_RENDER_NO_AUTO_INSTALL=1
if [[ "$#" -lt 2 ]]; then echo 'Usage: run-release.sh python|node path/in/skill [args...]' >&2; exit 2; fi
kind="$1"; file="$2"; shift 2
case "$file" in /*|../*|*/../*|*/..) exit 2;; esac
case "$kind" in
  python) exec "${PYTHON:-python3}" "$ROOT/$file" "$@";;
  node) exec "${REPORT_SKILL_NODE:-node}" "$ROOT/$file" "$@";;
  *) exit 2;;
esac
