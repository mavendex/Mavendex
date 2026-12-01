---
name: lattice-healer
description: >-
  Defensive repair playbook for broken builds, flaky tests, and brittle configs. Use when CI fails, installs break, or environments drift.
metadata:
  forge: mavendex
  kind: skill
---

# Lattice Healer

## When to use
- Failing CI, broken install, flaky tests, env drift
- Need restorative (not exploratory-offensive) fixes

## Instructions
1. Reproduce with the smallest command.
2. Read the first real error, not the last noise.
3. Fix root cause; avoid silencing assertions.
4. Prefer pin/upgrade/isolate dependency strategies in that order.
5. Re-run the failing command; leave a note if flake risk remains.
6. Never introduce security bypasses as a "fix".

