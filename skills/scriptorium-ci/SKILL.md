---
name: scriptorium-ci
description: >-
  Detect and repair docs drift from code with executable doc checks. Use when README/API docs disagree with behavior.
metadata:
  forge: mavendex
  kind: skill
  wave: 4
---

# Scriptorium CI

## When to use
- README/quickstart/API docs may be stale
- Adding features that change user-facing commands

## Instructions
1. Diff claimed commands vs actual entrypoints.
2. Prefer doctest/scripted snippets that CI can run.
3. Update docs in the same PR as behavior changes.
4. Delete dead instructions; do not leave contradictory tablets.

