#!/usr/bin/env bash
# Soft hint after edits — does not fail the edit; prints reminder for agents.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
if [[ -f "$ROOT/catalog/manifest.json" ]]; then
  echo "[mavendex-forge] Reminder: python3 tools/catalog-oracle/catalog_oracle.py validate"
fi
