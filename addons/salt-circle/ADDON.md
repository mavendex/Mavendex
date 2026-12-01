---
id: salt-circle
mythic: Salt Circle
plain: Trust-Boundary Enforcer
kind: addon
parent_cores: [aegis-lattice]
---

# Salt Circle (Trust-Boundary Enforcer)

> Draw a circle around untrusted input and never let it cast spells unsanitized.

## Parent cores

- `aegis-lattice`

## Hooks (apply after parent core)

- Mark every external input as untrusted at entry.
- Parse then validate; never eval or shell-interpolate raw input.
- Keep secrets outside the circle (env/secret stores).
