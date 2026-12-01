---
id: daemon-supervisor
mythic: Daemon Supervisor
plain: Long-Running Process Steward
lineage: Daimon × process supervision
kind: core
safety: defensive-friendly
---

# Daemon Supervisor (Long-Running Process Steward)

> Tend background spirits (servers, watchers) without letting them possess the session.

**Lineage:** Daimon × process supervision

## Practices

1. Prefer tmux-backed long runners over orphan backgrounds.
2. Log paths and readiness checks next to start commands.
3. Never kill ambient setup processes you do not own.
4. Declare how to stop what you start.
