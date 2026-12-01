---
name: palimpsest-review
description: >-
  Review diffs for erased intent and missing provenance. Use during PR review when history of decisions matters.
metadata:
  forge: mavendex
  kind: skill
  wave: 4
---

# Palimpsest Review

## When to use
- Reviewing PRs that rewrite prior behavior/docs

## Instructions
1. Ask what prior intent was overwritten.
2. Require a one-line provenance if meaning changed.
3. Block silent deletion of safety rails.
4. Praise additive clarity.

