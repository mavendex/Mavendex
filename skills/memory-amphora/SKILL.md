---
name: memory-amphora
description: >-
  Preserve mid-task agent memory in a sealed amphora handoff. Use when context is about to compact, switch, or pause.
metadata:
  forge: mavendex
  kind: skill
---

# Memory Amphora

## When to use
- Context may compact or an agent switch is coming
- Long tasks with many discovered paths

## Instructions
1. Seal: goal, done, not-done, key paths, commands, landmines.
2. Keep ≤40 lines; prefer bullets.
3. Store in the PR body, handoff file, or chat summary—never with secrets.
4. On resume, drink the amphora before exploring anew.

