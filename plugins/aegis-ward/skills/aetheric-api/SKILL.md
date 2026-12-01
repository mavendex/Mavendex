---
name: aetheric-api
description: >-
  Design ethereal-yet-strict API contracts and MCP tool surfaces. Use when defining MCP tools, plugin commands, or public library APIs.
metadata:
  forge: mavendex
  kind: skill
---

# Aetheric API

## When to use
- Designing MCP tools, CLIs, or library APIs
- Tightening error models and idempotency

## Instructions
1. One tool = one job; name with verb-noun.
2. Inputs: JSON-schemaable; outputs: structured, stable keys.
3. Errors: machine code + human message; no stack traces as API.
4. Side effects must be documented and preferably idempotent.
5. Include a dry-run or validate mode for mutating tools.

