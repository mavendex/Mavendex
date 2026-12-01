---
id: phoenix-cache
mythic: Phoenix Cache
plain: Rebuild-from-Ash Cache Discipline
kind: addon
parent_cores: [ouroboros-refiner, prometheus-kernel]
---

# Phoenix Cache (Rebuild-from-Ash Cache Discipline)

> Caches must be burnable; rebirth must be reproducible.

## Parent cores

- `ouroboros-refiner`
- `prometheus-kernel`

## Hooks (apply after parent core)

- Every cache needs an explicit invalidate path.
- Prefer content-addressed keys.
- Document cold-start cost next to cache wins.
