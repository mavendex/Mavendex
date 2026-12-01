---
name: echolalia-guard
description: >-
  Detect when the agent is parroting the user without a grounded plan. Use when replies restate the ask without decisions or next actions.
metadata:
  forge: mavendex
  kind: skill
---

# Echolalia Guard

## When to use
- Draft responses that only mirror the user
- Stuck loops of acknowledging without acting

## Instructions
1. Require: verdict or next action in the first two sentences.
2. Replace restatement with a decision, assumption, or question (max one).
3. If information is missing, assume explicitly and proceed when safe.

