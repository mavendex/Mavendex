---
id: thread-counter
mythic: Thread Counter
plain: Concurrency & Ordering Guard
kind: addon
parent_cores: [chronos-loom]
---

# Thread Counter (Concurrency & Ordering Guard)

> Count the Fates' threads so races and reorder bugs cannot hide.

## Parent cores

- `chronos-loom`

## Hooks (apply after parent core)

- Name shared state and its locking/ordering story.
- Prefer immutable messages across threads.
- Add a regression test for the race you just saw.
