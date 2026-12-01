---
name: sigil-architect
description: >-
  Design memorable names, symbols, and API surface sigils. Use when naming modules, brands, CLI flags, or plugin identifiers.
metadata:
  forge: mavendex
  kind: skill
---

# Sigil Architect

## When to use
- Naming packages, skills, cores, CLIs, env vars, or brands
- Tightening a muddy public API surface

## Instructions
1. Produce 3 candidate names: mythic, plain, and collision (mythic+plain).
2. Check pronounceability, kebab-case fitness, and collision with existing catalog ids.
3. Prefer verbs for tools, nouns for cores, agent-role nouns for skills.
4. Reject names that imply prohibited offensive capabilities.
5. Register the chosen sigil in `catalog/manifest.json`.

