---
name: golemic-scaffold
description: >-
  Spin up minimal runnable project golems. Use when bootstrapping apps, packages, plugins, or agent projects from nothing.
metadata:
  forge: mavendex
  kind: skill
---

# Golemic Scaffold

## When to use
- Empty repo or greenfield module
- Need a runnable skeleton today

## Instructions
1. Ask only what the brief left open; otherwise choose boring defaults.
2. Create: README, entrypoint, one test, one run command.
3. Wire forge plugin/skill structure if the artifact is agent-facing.
4. No secret materialization; use placeholders and `.env.example` only.
5. Verify the run command once before declaring the golem alive.

