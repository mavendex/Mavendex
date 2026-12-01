---
name: diff-alchemist
description: >-
  Turn vague change requests into minimal, test-backed diffs. Use when implementing features, fixing bugs, or refactoring with unclear scope.
metadata:
  forge: mavendex
  kind: skill
---

# Diff Alchemist

## When to use
- User asks to change code but scope is foggy
- Risk of gold-plating or drive-by refactors

## Instructions
1. Invoke Quintessence: goal / non-goals / constraints / success signal.
2. Touch the fewest files that achieve the goal.
3. Add or update one focused test that would fail without the change.
4. Do not format unrelated files or rename for taste.
5. Summarize the diff as a potion recipe: ingredients (files), reaction (behavior), proof (test).

