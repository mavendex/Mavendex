---
name: argus-otel
description: >-
  Instrument with many-eyed observability using boring telemetry patterns. Use when adding logs/metrics/traces to services agents operate.
metadata:
  forge: mavendex
  kind: skill
---

# Argus OTEL

## When to use
- Adding logging, metrics, or traces
- Debugging production-like failures

## Instructions
1. Correlate with a single request/trace id.
2. Log structure > prose; never log secrets.
3. Metrics need units and labels with low cardinality.
4. Prefer existing OTEL/logging stacks in-repo.

