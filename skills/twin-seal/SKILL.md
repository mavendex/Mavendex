---
name: twin-seal
description: >-
  Defend against dependency confusion with lockfile and registry seals. Use when adding deps, mirrors, or private packages.
metadata:
  forge: mavendex
  kind: skill
  wave: 4
---

# Twin Seal

## When to use
- Adding/upgrading dependencies
- Private package namespaces

## Instructions
1. Prefer lockfiles; commit them.
2. Scope private names clearly; avoid typosquat-prone names.
3. Review new deps for surprise postinstall scripts.
4. Pin critical tools; attest versions in README/CI.

