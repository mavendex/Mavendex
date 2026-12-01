---
name: iron-rose-skill
description: >-
  Design machine-parseable, human-clear error surfaces. Use when defining API/CLI/MCP error contracts.
metadata:
  forge: mavendex
  kind: skill
  wave: 4
---

# Iron Rose Skill

## When to use
- API/CLI/MCP error model design

## Instructions
1. Stable `code`, human `message`, optional `hint`.
2. Map to proper status/exit codes.
3. Fixture error JSON like success JSON.
4. Never return success shapes for failures.

