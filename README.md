# Mavendex — AI Forge

**Maven Dex Corps** invention forge for AI-utilizable **cores**, **skills**, **tools**, **add-ons**, and **plugins**.

Ancient pattern × futuristic system → instruments agents can load and run.

## Quickstart (agents)

```bash
python3 tools/catalog-oracle/catalog_oracle.py validate
python3 tools/catalog-oracle/catalog_oracle.py list --kind skill
python3 tools/sigil-forge/sigil_forge.py "your friction" -n 5
python3 tools/essence-still/essence_still.py "Build X. Do not Y. Done when Z."
```

Invent more:

```bash
python3 tools/golem-seed/golem_seed.py skill my-new-skill --description "..."
# edit the skill → register in catalog/manifest.json → validate
```

## Taxonomy

| Layer | Path | Role |
|-------|------|------|
| Cores | `cores/*/CORE.md` | Foundational worldviews |
| Skills | `skills/*/SKILL.md` | Cursor Agent Skills |
| Tools | `tools/*/` | Runnable CLIs (+ forge MCP relay) |
| Add-ons | `addons/*/ADDON.md` | Bolts onto cores |
| Plugins | `.cursor-plugin/`, `plugins/*/` | Distributable packs |
| Commands | `commands/` | Slash actions |
| Agents | `agents/` | Named personas |
| Rules | `rules/` | Persistent guidance |
| Catalog | `catalog/manifest.json` | Source of truth |
| Reservoir | `IDEAS.md` | Unbuilt collisions |

Canon: [`FORGE.md`](FORGE.md)

## Install as Cursor plugin

This repo is a Cursor plugin (`mavendex-forge`) with a marketplace that also lists:

- **aegis-ward** — defensive hardening pack
- **mythotech-lab** — invention lab pack

Root `mcp.json` wires the forge tool relay (`tools/forge-mcp/server.py`).

## Safety

**Aegis Lattice is on.** Defensive hardening and clarification only. No exploit PoCs, attack scripts, or unauthorized-access recipes—metaphor does not override that law.

## Counts

Wave 6 forge size is on the order of **200+** catalogued artifacts. Exact counts:

```bash
python3 tools/catalog-oracle/catalog_oracle.py validate
python3 tools/catalog-oracle/catalog_oracle.py list | python3 -c "import sys,json; from collections import Counter; print(Counter(a['kind'] for a in json.load(sys.stdin)))"
```

Marketplace packs: `mavendex-forge`, `aegis-ward`, `mythotech-lab`, `brand-hall`, `ops-oracle`.
