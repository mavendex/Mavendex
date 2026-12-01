---
name: sphinx-gate
description: >-
  Risk-tier prompts before destructive actions. Use before drop/delete/force-push/production mutations.
metadata:
  forge: mavendex
  kind: skill
---

# Sphinx Gate

## When to use
- Destructive or irreversible operations

## Instructions
1. Riddle: What is destroyed? What is the rollback? Who approved?
2. Low risk: proceed with logging. High risk: require explicit user assent.
3. Never force-push shared defaults without clear instruction.

