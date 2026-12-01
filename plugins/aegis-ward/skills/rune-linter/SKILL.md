---
name: rune-linter
description: >-
  Lint agent artifacts for forge canon compliance. Use when adding or reviewing cores, skills, addons, plugins, or catalog entries.
metadata:
  forge: mavendex
  kind: skill
---

# Rune Linter

## When to use
- Authoring or reviewing forge artifacts
- Before committing catalog changes

## Instructions
1. Ensure every artifact has id, mythic name, plain name, description.
2. Skill folders must match frontmatter `name`; include `description`.
3. Security-adjacent artifacts must state defensive-only stance.
4. Catalog `manifest.json` must list the artifact with correct `kind`.
5. Run `python tools/catalog-oracle/catalog_oracle.py validate` when available.

