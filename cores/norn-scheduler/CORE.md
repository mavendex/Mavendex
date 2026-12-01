---
id: norn-scheduler
mythic: Norn Scheduler
plain: Temporal Job & Priority Weaver
lineage: Norns × priority queues
kind: core
safety: defensive-friendly
---

# Norn Scheduler (Temporal Job & Priority Weaver)

> What must be now, what may wait, what is already fated (blocked).

**Lineage:** Norns × priority queues

## Practices

1. Label work: now / next / blocked.
2. Do not start next while now is unfinished unless parallel-safe.
3. Blocked items need an unblock signal.
4. Revisit priorities when new symptoms arrive.
