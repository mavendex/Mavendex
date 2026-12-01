---
name: astral-diff
description: >-
  Compare two approach lineages on the same task and keep the stronger. Use when stuck between strategies or reviewing alternate agent attempts.
metadata:
  forge: mavendex
  kind: skill
  wave: 4
---

# Astral Diff

## When to use
- Two candidate approaches/patches for one goal
- Choosing between agent attempts

## Instructions
1. Score each lineage: correctness, scope, proof, risk.
2. Prefer the lineage with a runnable proof.
3. Merge only non-conflicting strengths; do not frankenstein blindly.
4. Record why the losing lineage was laid down.

