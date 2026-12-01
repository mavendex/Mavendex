# Maven Dex Corps — AI Forge Canon

**As above, so below. As code, so cosmos.**

This repository is an **invention forge** for AI-utilizable instruments: cores, skills, tools, add-ons, and plugins. Every artifact is written so an agent can load it, follow it, and act.

## Taxonomy

| Layer | Path | What it is | AI use |
|-------|------|------------|--------|
| **Core** | `cores/<id>/CORE.md` | Foundational reasoning engine / worldview | Load before specialized work; shapes how the agent thinks |
| **Skill** | `skills/<id>/SKILL.md` | Cursor Agent Skill (YAML + playbook) | Auto-selected by description match, or `/skill-name` |
| **Tool** | `tools/<id>/` | Runnable CLI or MCP capability | Invoke from shell or MCP; returns structured JSON |
| **Add-on** | `addons/<id>/ADDON.md` | Enhancement that bolts onto one or more cores | Apply after the parent core is active |
| **Plugin** | `plugins/<id>/` | Distributable Cursor plugin bundle | Install as a unit: skills + rules + commands + MCP |
| **Command** | `commands/*.md` | Slash-invokable agent actions | Explicit user/agent invocation |
| **Agent** | `agents/*.md` | Named agent personas | Spawn specialized sub-personas |
| **Rule** | `rules/*.mdc` | Persistent guidance | Always-on or glob-scoped constraints |

## Invention law (collide ancient + future)

1. **Hermetic dual** — every system has a mirror (intent ↔ implementation, request ↔ desire, signal ↔ silence).
2. **Leyline first** — prefer routing energy (attention, tokens, I/O) along existing paths before forging new ones.
3. **Candle, not floodlight** — illuminate one decision surface at a time; avoid dashboard sprawl of options.
4. **No cursed knowledge** — never ship offensive exploit steps, unauthorized access recipes, or prohibited payloads. Defense, healing, and clarification only.
5. **Named spirits** — every invention gets a mythic name + a plain engineering name. Agents may use either.
6. **Runnable or readable** — if it is not a skill/core the agent can follow, it must be a tool the agent can run.
7. **Catalog or it does not exist** — every artifact registers in `catalog/manifest.json`.

## Voice

Wicked · wild · wonderful · whimsical — but precise. Obsidian violet for depth, phantom magenta for live energy, hall luster gold for polish. Uplifting, not celestial.

## How to invent more

1. Pick a friction an agent hits (ambiguity, amnesia, thrash, brittle tests, silent failure).
2. Name the ancient pattern (oracle, loom, aegis, ouroboros, leyline, scrying mirror…).
3. Name the futuristic twin (causal graph, retrieval kernel, self-heal loop, protocol mesh…).
4. Collide them into one CORE / SKILL / TOOL.
5. Register in the catalog. Wire into a plugin if it should travel as a pack.
