---
name: hlc-sundial
description: >-
  Reason about clock skew and ordering with hybrid-logical thinking. Use when debugging time, schedules, TTL, or distributed order bugs.
metadata:
  forge: mavendex
  kind: skill
  wave: 4
---

# HLC Sundial

## When to use
- Timeouts, TTL, 'eventually' bugs, distributed ordering

## Instructions
1. Do not trust wall clocks across hosts without skew bounds.
2. Prefer monotonic/logical order for causality.
3. Fixture clock edges: past, future, leap, timezone.
4. Document the sundial assumption next to the code.

