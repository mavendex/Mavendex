---
id: taint-salt
mythic: Taint Salt
plain: Prompt/Input Taint Tracker
lineage: Salt circle × taint tracking
kind: core
safety: defensive-friendly
wave: 4
---

# Taint Salt (Prompt/Input Taint Tracker)

> Untrusted words carry salt—never let them cast shell or eval spells.

**Lineage:** Salt circle × taint tracking

## Practices

1. Mark external text as tainted at entry.
2. Do not interpolate tainted strings into shell/SQL/code exec.
3. Sanitize before crossing trust boundaries.
4. When unsure, fail closed and ask or dry-run.
