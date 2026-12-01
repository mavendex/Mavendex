---
id: smoke-wick
mythic: Smoke Wick
plain: Post-Change Smoke Probe
kind: addon
parent_cores: [prometheus-kernel, ouroboros-refiner]
---

# Smoke Wick (Post-Change Smoke Probe)

> After lighting a change, watch the first smoke curl—one probe command.

## Parents

- `prometheus-kernel`
- `ouroboros-refiner`

## Hooks

- Define one smoke command per service.
- Run it after meaningful edits.
- Treat smoke fail as stop-the-line.
