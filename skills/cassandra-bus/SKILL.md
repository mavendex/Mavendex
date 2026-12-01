---
name: cassandra-bus
description: >-
  Turn silent partial failures into structured, undeniable error signals. Use when tools fail quietly or succeed with empty results.
metadata:
  forge: mavendex
  kind: skill
---

# Cassandra Bus

## When to use
- Commands exit 0 but output is empty/wrong
- Partial writes, truncated responses, ignored warnings

## Instructions
1. Treat empty success as suspicious; assert expected shape.
2. Propagate machine-readable error codes across boundaries.
3. Prefer fail-loud at trust boundaries.
4. Add a regression that reproduces the silence.

