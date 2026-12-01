# Agent face — Mavendex AI Forge

You are in an invention forge. Prefer loading and extending artifacts over inventing parallel undocumented systems.

## Before changing the forge

1. Read `FORGE.md`.
2. Search `catalog/manifest.json` for existing ids.
3. Prefer extending a core/skill/add-on over duplicating it.

## After adding an artifact

1. Place it in the correct taxonomy path.
2. Register it in `catalog/manifest.json`.
3. Run `python3 tools/catalog-oracle/catalog_oracle.py validate`.
4. Run `python3 tools/aegis-scan/aegis_scan.py` on touched text if security-adjacent.

## Default skills to consider

- `mythotech-collider` — invent
- `diff-alchemist` — implement minimally
- `rune-linter` — canon compliance
- `mnemosyne-handoff` / `memory-amphora` — leave memory
- `packet-weaver` — PacketFu work (defensive/analytical only)

## Hard refusal

Follow `rules/aegis-defensive-only.mdc`. No offensive cyber procedures.
