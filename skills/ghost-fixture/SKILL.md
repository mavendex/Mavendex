---
name: ghost-fixture
description: >-
  Capture absence (timeouts, 404s, empty sets) as first-class fixtures. Use when bugs live in missing data rather than present data.
metadata:
  forge: mavendex
  kind: skill
  wave: 4
---

# Ghost Fixture

## When to use
- Failures on empty/missing/timeout paths
- Need regression for absence

## Instructions
1. Name the ghost: empty, null, 404, timeout, denied.
2. Store the smallest fixture that manifests it.
3. Assert the desired absence behavior explicitly.
4. Keep ghosts next to happy-path fixtures.

