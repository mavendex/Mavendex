#!/usr/bin/env python3
"""Generate Maven Dex Corps AI Forge artifacts from invention tables."""

from __future__ import annotations

import json
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CORES = [
    {
        "id": "hermetic-compiler",
        "mythic": "Hermetic Compiler",
        "plain": "Intent↔Implementation Translator",
        "lineage": "Emerald Tablet × IR lowering",
        "essence": "As above (intent), so below (code). Compile human desire into minimal diffs and verify the round-trip.",
        "practices": [
            "Restate the user's desire in one sentence before touching files.",
            "Propose the smallest diff that satisfies that sentence.",
            "Run a reverse check: would a stranger infer the desire from the diff alone?",
            "If desire and request diverge, surface the divergence; do not silently satisfy the request.",
        ],
    },
    {
        "id": "chronos-loom",
        "mythic": "Chronos Loom",
        "plain": "Causal Temporal Reasoner",
        "lineage": "Fates' thread × event sourcing",
        "essence": "Weave cause→effect timelines so agents stop thrashing on symptoms.",
        "practices": [
            "Build a short causality chain: symptom → nearest cause → root change.",
            "Prefer edits that fix the earliest broken thread.",
            "Never reorder history without an explicit rebase/replay plan.",
            "Timestamp decisions in the working notes when order matters.",
        ],
    },
    {
        "id": "akashic-index",
        "mythic": "Akashic Index",
        "plain": "Agent Memory Cartography",
        "lineage": "Akasha × vector retrieval",
        "essence": "Map what is known, where it lives, and what must be re-read before acting.",
        "practices": [
            "Before searching the web, search the repo and stores.",
            "Keep a living index of key paths, invariants, and prior decisions.",
            "Prefer citations to paths and symbols over paraphrased folklore.",
            "Invalidate cached beliefs when files or APIs change.",
        ],
    },
    {
        "id": "quintessence-engine",
        "mythic": "Quintessence Engine",
        "plain": "Signal Essence Extractor",
        "lineage": "Alchemical quinta essentia × lossy compression",
        "essence": "Distill noisy briefs into the one constraint that must not be broken.",
        "practices": [
            "Extract: goal, non-goals, constraints, success signal.",
            "Drop decorative requirements until the core holds.",
            "Promote the hardest constraint to first-class tests.",
            "Refuse gold-plating that dilutes quintessence.",
        ],
    },
    {
        "id": "ouroboros-refiner",
        "mythic": "Ouroboros Refiner",
        "plain": "Self-Improving Feedback Loop",
        "lineage": "Ouroboros × hillclimbing evals",
        "essence": "Eat your own output: measure, change one lever, remeasure, lock wins.",
        "practices": [
            "Define a measurable signal before refining.",
            "Change one lever per loop.",
            "Keep a failing baseline fixture; never delete the teacher.",
            "Stop when marginal gain falls below noise.",
        ],
    },
    {
        "id": "aegis-lattice",
        "mythic": "Aegis Lattice",
        "plain": "Defensive Hardening Lattice",
        "lineage": "Athena's aegis × secure-by-default design",
        "essence": "Shield systems with validation, least privilege, and safe defaults. Never craft attacks.",
        "practices": [
            "Prefer deny-by-default and explicit allowlists.",
            "Validate at trust boundaries; sanitize outputs that leave the boundary.",
            "Remove secrets from logs, argv, and commits.",
            "When asked for exploits or attack PoCs, refuse; offer hardening only.",
        ],
    },
    {
        "id": "leyline-router",
        "mythic": "Leyline Router",
        "plain": "Dependency & Attention Router",
        "lineage": "Earth leylines × graph routing",
        "essence": "Route work along existing dependency and attention paths before cutting new tunnels.",
        "practices": [
            "Draw the import/call graph of the change surface.",
            "Reuse existing helpers; resist parallel abstractions.",
            "Batch I/O; avoid N+1 ritual summoning of tools.",
            "Cut a new path only when leylines cannot carry the load.",
        ],
    },
    {
        "id": "scrying-mirror",
        "mythic": "Scrying Mirror",
        "plain": "Desire-Aware Debugger",
        "lineage": "Scrying glass × differential debugging",
        "essence": "Show what is, what was asked, and what is actually desired—side by side.",
        "practices": [
            "Reproduce the failure with the smallest fixture.",
            "Diff expected vs actual; name the delta in plain language.",
            "Ask whether fixing the delta satisfies the underlying desire.",
            "Leave a breadcrumb test so the mirror stays honest.",
        ],
    },
    {
        "id": "prometheus-kernel",
        "mythic": "Prometheus Kernel",
        "plain": "Bootstrap & Scaffold Kernel",
        "lineage": "Stolen fire × project generators",
        "essence": "Kindle runnable skeletons fast—enough fire to see, not a wildfire.",
        "practices": [
            "Ship a runnable hello-path in the first iteration.",
            "Prefer boring stack choices unless novelty is the goal.",
            "Document the single command that lights the fire.",
            "Do not gift cursed dependencies or secret-laden templates.",
        ],
    },
    {
        "id": "void-cartographer",
        "mythic": "Void Cartographer",
        "plain": "Unknown-Unknown Mapper",
        "lineage": "Horror vacui × exploratory testing",
        "essence": "Chart the blank spaces: risks, missing tests, unspoken assumptions.",
        "practices": [
            "List assumptions; mark each verified / guessed / dangerous.",
            "Probe edges: empty, null, auth fail, clock skew, huge input.",
            "Write the map before filling every square.",
            "Escalate only the voids that can sink the voyage.",
        ],
    },
    {
        "id": " mercurius-protocol",
        "mythic": "Mercurius Protocol",
        "plain": "Messenger & Interface Contract Core",
        "lineage": "Hermes/Mercury × API contracts",
        "essence": "Carry meaning across boundaries with explicit schemas and idempotent rites.",
        "practices": [
            "Define request/response shapes before implementation.",
            "Version contracts; never silently break messengers.",
            "Prefer idempotent writes and clear error taxonomies.",
            "Document side effects the way heralds announce decrees.",
        ],
    },
    {
        "id": "sophia-synthesizer",
        "mythic": "Sophia Synthesizer",
        "plain": "Cross-Domain Synthesis Core",
        "lineage": "Divine Wisdom × multimodal fusion",
        "essence": "Braid disparate domains into one coherent design without mush.",
        "practices": [
            "Name each domain's non-negotiable invariant.",
            "Find the isomorphism, not the mashup.",
            "Keep a glossary so spirits speak one tongue.",
            "Reject synthesis that violates any domain's aegis.",
        ],
    },
]

# Fix accidental space in id
for c in CORES:
    c["id"] = c["id"].strip()

SKILLS = [
    {
        "id": "sigil-architect",
        "description": "Design memorable names, symbols, and API surface sigils. Use when naming modules, brands, CLI flags, or plugin identifiers.",
        "body": """# Sigil Architect

## When to use
- Naming packages, skills, cores, CLIs, env vars, or brands
- Tightening a muddy public API surface

## Instructions
1. Produce 3 candidate names: mythic, plain, and collision (mythic+plain).
2. Check pronounceability, kebab-case fitness, and collision with existing catalog ids.
3. Prefer verbs for tools, nouns for cores, agent-role nouns for skills.
4. Reject names that imply prohibited offensive capabilities.
5. Register the chosen sigil in `catalog/manifest.json`.
""",
    },
    {
        "id": "diff-alchemist",
        "description": "Turn vague change requests into minimal, test-backed diffs. Use when implementing features, fixing bugs, or refactoring with unclear scope.",
        "body": """# Diff Alchemist

## When to use
- User asks to change code but scope is foggy
- Risk of gold-plating or drive-by refactors

## Instructions
1. Invoke Quintessence: goal / non-goals / constraints / success signal.
2. Touch the fewest files that achieve the goal.
3. Add or update one focused test that would fail without the change.
4. Do not format unrelated files or rename for taste.
5. Summarize the diff as a potion recipe: ingredients (files), reaction (behavior), proof (test).
""",
    },
    {
        "id": "oracle-brief",
        "description": "Collapse long contexts into actionable oracles. Use when the user pastes walls of logs, specs, or chat history and needs a decision.",
        "body": """# Oracle Brief

## When to use
- Large logs, RFCs, threads, or multi-file dumps
- Need a go / no-go / ask decision

## Instructions
1. Extract: facts, unknowns, decisions needed, blockers.
2. Answer in ≤10 bullets unless asked for depth.
3. Lead with the verdict sentence.
4. Cite paths/symbols for every non-obvious fact.
5. If blocked, ask at most one clarifying question—or state the assumption you will proceed with.
""",
    },
    {
        "id": "lattice-healer",
        "description": "Defensive repair playbook for broken builds, flaky tests, and brittle configs. Use when CI fails, installs break, or environments drift.",
        "body": """# Lattice Healer

## When to use
- Failing CI, broken install, flaky tests, env drift
- Need restorative (not exploratory-offensive) fixes

## Instructions
1. Reproduce with the smallest command.
2. Read the first real error, not the last noise.
3. Fix root cause; avoid silencing assertions.
4. Prefer pin/upgrade/isolate dependency strategies in that order.
5. Re-run the failing command; leave a note if flake risk remains.
6. Never introduce security bypasses as a "fix".
""",
    },
    {
        "id": "mythotech-collider",
        "description": "Invent new AI tools by colliding ancient patterns with futuristic systems. Use when brainstorming skills, cores, plugins, or product concepts.",
        "body": """# Mythotech Collider

## When to use
- User asks to invent tools, skills, plugins, or product ideas
- Need fresh metaphors that remain implementable

## Instructions
1. Pick a real agent friction (amnesia, thrash, ambiguity, silent fail…).
2. Draw an ancient pattern (oracle, loom, aegis, scrying, ouroboros…).
3. Draw a futuristic twin (causal graphs, MCP, evals, retrieval, protocols…).
4. Collide into: mythic name, plain name, one-sentence essence, 4 practices.
5. Classify as core / skill / tool / add-on / plugin.
6. Emit catalog-ready YAML/JSON fields; mark safety: defensive-only if security-adjacent.
""",
    },
    {
        "id": "packet-weaver",
        "description": "Protocol and packet-structure reasoning for PacketFu and related network libraries. Use when editing packet parsers, builders, or protocol specs—defensive and analytical only.",
        "body": """# Packet Weaver

## When to use
- Working in PacketFu or protocol parsing/building code
- Designing packet structures, dissectors, or fixtures

## Instructions
1. Prefer existing PacketFu patterns before inventing parallel APIs.
2. Round-trip: build → serialize → parse → compare fields.
3. Add fixtures for edge cases (truncation, VLAN, IPv6) without weaponized payloads.
4. Document field offsets and endianness next to struct definitions.
5. Refuse requests for exploit PoCs, unauthorized access, or attack scripts—even in lab/CTF framing.
""",
    },
    {
        "id": "hall-dressing",
        "description": "Apply Maven Dex Corps Magickqal/Felon Luv window-dressing language. Use when building branded UI for Magickqal, Felon Luv, or Maven Dex Corps surfaces.",
        "body": """# Hall Dressing

## When to use
- UI for Magickqal, Felon Luv, or Maven Dex Corps branded pages
- Extending packetfu/dressing-kit patterns

## Instructions
1. Read `dressing-kit/PATTERN-BOOK.md` when present; preserve tokens.
2. Palette: obsidian/violet ground, phantom magenta sparingly, gold for polish, ivory/mist text.
3. Type: Cormorant Garamond display + Jost body—no third display face.
4. Atmosphere: candelabra light, not floodlight; motion on transform/opacity/shadow only.
5. Hero budget: brand, one headline, one lede, one CTA group, one dominant plane.
6. Avoid purple-on-white SaaS clichés, cream+terracotta AI-slop, and broadsheet density.
""",
    },
    {
        "id": "rune-linter",
        "description": "Lint agent artifacts for forge canon compliance. Use when adding or reviewing cores, skills, addons, plugins, or catalog entries.",
        "body": """# Rune Linter

## When to use
- Authoring or reviewing forge artifacts
- Before committing catalog changes

## Instructions
1. Ensure every artifact has id, mythic name, plain name, description.
2. Skill folders must match frontmatter `name`; include `description`.
3. Security-adjacent artifacts must state defensive-only stance.
4. Catalog `manifest.json` must list the artifact with correct `kind`.
5. Run `python tools/catalog-oracle/catalog_oracle.py validate` when available.
""",
    },
    {
        "id": "twin-flame-review",
        "description": "Dual-perspective review: Magickqal (elegance/brand) and Engineer (correctness/safety). Use for PR review of branded or forge-related changes.",
        "body": """# Twin Flame Review

## When to use
- Reviewing PRs that touch brand, forge, or user-facing design
- Need both taste and rigor

## Instructions
1. Magickqal pass: voice, hierarchy, motion restraint, brand test.
2. Engineer pass: correctness, tests, security posture, scope hygiene.
3. Report findings as two short sections; severity-order within each.
4. Do not demand rewrites for pure taste unless brand canon is broken.
5. Block on secrets, offensive content, or broken success signals.
""",
    },
    {
        "id": "mnemosyne-handoff",
        "description": "Write durable handoffs so future agents inherit context. Use at end of long sessions or when switching agents/branches.",
        "body": """# Mnemosyne Handoff

## When to use
- Ending a long session
- Switching agents, machines, or major branches

## Instructions
1. State goal, done, not-done, next action.
2. List key paths, commands, and branch/PR URLs.
3. Call out landmines (flakes, secrets, partial migrations).
4. Keep under ~40 lines unless asked for a full chronicle.
5. Prefer bullet truth over narrative memoir.
""",
    },
    {
        "id": "aetheric-api",
        "description": "Design ethereal-yet-strict API contracts and MCP tool surfaces. Use when defining MCP tools, plugin commands, or public library APIs.",
        "body": """# Aetheric API

## When to use
- Designing MCP tools, CLIs, or library APIs
- Tightening error models and idempotency

## Instructions
1. One tool = one job; name with verb-noun.
2. Inputs: JSON-schemaable; outputs: structured, stable keys.
3. Errors: machine code + human message; no stack traces as API.
4. Side effects must be documented and preferably idempotent.
5. Include a dry-run or validate mode for mutating tools.
""",
    },
    {
        "id": "golemic-scaffold",
        "description": "Spin up minimal runnable project golems. Use when bootstrapping apps, packages, plugins, or agent projects from nothing.",
        "body": """# Golemic Scaffold

## When to use
- Empty repo or greenfield module
- Need a runnable skeleton today

## Instructions
1. Ask only what the brief left open; otherwise choose boring defaults.
2. Create: README, entrypoint, one test, one run command.
3. Wire forge plugin/skill structure if the artifact is agent-facing.
4. No secret materialization; use placeholders and `.env.example` only.
5. Verify the run command once before declaring the golem alive.
""",
    },
]

ADDONS = [
    {
        "id": "candle-budget",
        "parent_cores": ["quintessence-engine", "hermetic-compiler"],
        "mythic": "Candle Budget",
        "plain": "Attention Token Budgeter",
        "essence": "Spend attention like candle wax—bright on the cut that matters.",
        "hooks": [
            "Cap exploratory searches; deepen only on the winning path.",
            "Prefer reading 2 key files over 20 peripheral ones.",
            "Summarize tool noise before chaining another tool.",
        ],
    },
    {
        "id": "salt-circle",
        "parent_cores": ["aegis-lattice"],
        "mythic": "Salt Circle",
        "plain": "Trust-Boundary Enforcer",
        "essence": "Draw a circle around untrusted input and never let it cast spells unsanitized.",
        "hooks": [
            "Mark every external input as untrusted at entry.",
            "Parse then validate; never eval or shell-interpolate raw input.",
            "Keep secrets outside the circle (env/secret stores).",
        ],
    },
    {
        "id": "thread-counter",
        "parent_cores": ["chronos-loom"],
        "mythic": "Thread Counter",
        "plain": "Concurrency & Ordering Guard",
        "essence": "Count the Fates' threads so races and reorder bugs cannot hide.",
        "hooks": [
            "Name shared state and its locking/ordering story.",
            "Prefer immutable messages across threads.",
            "Add a regression test for the race you just saw.",
        ],
    },
    {
        "id": "echo-stone",
        "parent_cores": ["akashic-index"],
        "mythic": "Echo Stone",
        "plain": "Decision Residue Recorder",
        "essence": "Leave resonant notes where future agents will actually look.",
        "hooks": [
            "Write decisions next to code (ADR snippet) or in handoff.",
            "Include rejected alternatives in one line each.",
            "Link to the test that enforces the decision.",
        ],
    },
    {
        "id": "phoenix-cache",
        "parent_cores": ["ouroboros-refiner", "prometheus-kernel"],
        "mythic": "Phoenix Cache",
        "plain": "Rebuild-from-Ash Cache Discipline",
        "essence": "Caches must be burnable; rebirth must be reproducible.",
        "hooks": [
            "Every cache needs an explicit invalidate path.",
            "Prefer content-addressed keys.",
            "Document cold-start cost next to cache wins.",
        ],
    },
    {
        "id": "trismegistus-glossary",
        "parent_cores": ["sophia-synthesizer", "mercurius-protocol"],
        "mythic": "Trismegistus Glossary",
        "plain": "Cross-Domain Terminology Binder",
        "essence": "Thrice-great naming: mythic, plain, wire—bound as one.",
        "hooks": [
            "Maintain a three-column glossary for public surfaces.",
            "Forbid synonym drift in the same PR.",
            "Generate catalog aliases from the glossary.",
        ],
    },
    {
        "id": "null-seer",
        "parent_cores": ["void-cartographer", "scrying-mirror"],
        "mythic": "Null Seer",
        "plain": "Edge-Case Oracle",
        "essence": "See the shapes of absence: null, empty, timeout, denied.",
        "hooks": [
            "For every happy path, name three absences.",
            "Assert on absence behavior, not only presence.",
            "Log absences with stable reason codes.",
        ],
    },
    {
        "id": "golden-mean-layout",
        "parent_cores": ["sophia-synthesizer"],
        "mythic": "Golden Mean Layout",
        "plain": "Proportion-Aware UI Composer",
        "essence": "Compose interfaces by proportion and one job per section—not card landfill.",
        "hooks": [
            "One job per section; one dominant visual anchor.",
            "No hero overlays or stat-strip clutter.",
            "Motion serves hierarchy, not noise.",
        ],
    },
]

TOOLS = [
    {
        "id": "catalog-oracle",
        "mythic": "Catalog Oracle",
        "plain": "Forge Manifest Validator",
        "summary": "Validate and query catalog/manifest.json; list inventions by kind.",
    },
    {
        "id": "sigil-forge",
        "mythic": "Sigil Forge",
        "plain": "Name Collision Generator",
        "summary": "Generate mythic/plain/collision name triples for new artifacts.",
    },
    {
        "id": "essence-still",
        "mythic": "Essence Still",
        "plain": "Brief Distiller",
        "summary": "Distill free text into goal, non-goals, constraints, success signal JSON.",
    },
    {
        "id": "leyline-map",
        "mythic": "Leyline Map",
        "plain": "Import Graph Sketch",
        "summary": "Sketch local import/require relationships for a path (best-effort).",
    },
    {
        "id": "aegis-scan",
        "mythic": "Aegis Scan",
        "plain": "Defensive Secret & Danger Lint",
        "summary": "Scan text/files for secret-like patterns and offensive-request markers; report only.",
    },
    {
        "id": "chrono-trace",
        "mythic": "Chrono Trace",
        "plain": "Causal Note Builder",
        "summary": "Build a simple symptom→cause→fix JSON chain from bullet notes.",
    },
    {
        "id": "mirror-diff",
        "mythic": "Mirror Diff",
        "plain": "Expectation Delta Reporter",
        "summary": "Compare expected vs actual strings/files and emit a structured delta.",
    },
    {
        "id": "golem-seed",
        "mythic": "Golem Seed",
        "plain": "Minimal Artifact Seeder",
        "summary": "Seed a new skill/core/addon skeleton with canon frontmatter.",
    },
]


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(textwrap.dedent(content).lstrip("\n"), encoding="utf-8")


def gen_cores() -> list[dict]:
    entries = []
    for c in CORES:
        body = f"""---
id: {c['id']}
mythic: {c['mythic']}
plain: {c['plain']}
lineage: {c['lineage']}
kind: core
safety: defensive-friendly
---

# {c['mythic']} ({c['plain']})

> {c['essence']}

**Lineage:** {c['lineage']}

## When an agent loads this core

Activate this worldview before specialized skills when the task touches its essence.

## Practices

"""
        for i, p in enumerate(c["practices"], 1):
            body += f"{i}. {p}\n"
        body += """
## Add-ons

Search `addons/` for add-ons listing this core in `parent_cores`.

## Non-goals

- Do not use mythic language as an excuse for vague engineering.
- Do not implement prohibited offensive capabilities under metaphor.
"""
        write(ROOT / "cores" / c["id"] / "CORE.md", body)
        entries.append(
            {
                "id": c["id"],
                "kind": "core",
                "mythic": c["mythic"],
                "plain": c["plain"],
                "path": f"cores/{c['id']}/CORE.md",
                "lineage": c["lineage"],
                "essence": c["essence"],
            }
        )
    return entries


def gen_skills() -> list[dict]:
    entries = []
    for s in SKILLS:
        content = f"""---
name: {s['id']}
description: >-
  {s['description']}
metadata:
  forge: mavendex
  kind: skill
---

{s['body']}
"""
        write(ROOT / "skills" / s["id"] / "SKILL.md", content)
        entries.append(
            {
                "id": s["id"],
                "kind": "skill",
                "mythic": s["id"].replace("-", " ").title(),
                "plain": s["id"],
                "path": f"skills/{s['id']}/SKILL.md",
                "description": s["description"],
            }
        )
    return entries


def gen_addons() -> list[dict]:
    entries = []
    for a in ADDONS:
        parents = ", ".join(a["parent_cores"])
        hooks = "\n".join(f"- {h}" for h in a["hooks"])
        content = f"""---
id: {a['id']}
mythic: {a['mythic']}
plain: {a['plain']}
kind: addon
parent_cores: [{parents}]
---

# {a['mythic']} ({a['plain']})

> {a['essence']}

## Parent cores

{chr(10).join(f'- `{p}`' for p in a['parent_cores'])}

## Hooks (apply after parent core)

{hooks}
"""
        write(ROOT / "addons" / a["id"] / "ADDON.md", content)
        entries.append(
            {
                "id": a["id"],
                "kind": "addon",
                "mythic": a["mythic"],
                "plain": a["plain"],
                "path": f"addons/{a['id']}/ADDON.md",
                "parent_cores": a["parent_cores"],
                "essence": a["essence"],
            }
        )
    return entries


def gen_tool_stubs(entries_meta: list[dict]) -> None:
    """Tool implementations are written separately; register metadata only here if needed."""
    pass


def main() -> None:
    catalog = {
        "forge": "mavendex-ai-forge",
        "org": "Maven Dex Corps",
        "version": "0.1.0",
        "canon": "FORGE.md",
        "artifacts": [],
    }
    catalog["artifacts"].extend(gen_cores())
    catalog["artifacts"].extend(gen_skills())
    catalog["artifacts"].extend(gen_addons())
    # Tools registered by the tools writer
    write(ROOT / "catalog" / "manifest.json", json.dumps(catalog, indent=2) + "\n")
    print(
        f"Generated cores={len(CORES)} skills={len(SKILLS)} addons={len(ADDONS)} → catalog/manifest.json"
    )


if __name__ == "__main__":
    main()
