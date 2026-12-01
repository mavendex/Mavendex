---
name: moonphase-deploy
description: >-
  Schedule risky deploys into safer change windows (metaphorical moonphases). Use when advising release timing or change freezes.
metadata:
  forge: mavendex
  kind: skill
  wave: 4
---

# Moonphase Deploy

## When to use
- Release timing, freeze windows, high-risk rolls

## Instructions
1. Classify change risk: waxing (safe), full (visible), waning (freeze).
2. Prefer small reversible rolls in waxing windows.
3. Respect stated freezes; do not clever-around them.
4. Always name rollback before deploy.

