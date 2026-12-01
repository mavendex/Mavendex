---
name: ley-bundle-skill
description: >-
  Batch related tool and file operations to cut N+1 thrash. Use when about to issue many tiny serial tool calls.
metadata:
  forge: mavendex
  kind: skill
  wave: 4
---

# Ley Bundle Skill

## When to use
- Many small reads/searches about to be issued serially
- Exploratory thrash across the same directory

## Instructions
1. Write a 3–7 item query plan.
2. Issue independent reads/searches in one parallel wave.
3. Synthesize once; only then deepen the winning path.
4. Note calls avoided in the handoff if material.

