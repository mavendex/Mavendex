---
name: phoenix-migrate
description: >-
  Ship schema/API migrations with expand/contract phoenix rites. Use when changing schemas, storage, or wire formats.
metadata:
  forge: mavendex
  kind: skill
  wave: 4
---

# Phoenix Migrate

## When to use
- Schema, storage, or protocol migrations

## Instructions
1. Expand first (read old+new); then contract (drop old) in a later change.
2. Never big-bang destructive migrate without a rollback ash.
3. Dual-write/dual-read only with clear cutover criteria.
4. Fixture both old and new shapes during the phoenix window.

