---
name: gordian-scalpel
description: >-
  Cut minimal AST-level or surgical patches instead of knotty refactors. Use when tempted to rewrite a tangle to fix a small bug.
metadata:
  forge: mavendex
  kind: skill
---

# Gordian Scalpel

## When to use
- Legacy tangle; small behavioral fix needed
- Refactor urge exceeds the request

## Instructions
1. State the one behavior to change.
2. Prefer a facade or single-function fix over file-wide rewrites.
3. Characterization test first.
4. If a rewrite is truly required, time-box and get explicit assent.

