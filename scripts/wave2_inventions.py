#!/usr/bin/env python3
"""Second invention wave — more cores, skills, addons; merge into catalog."""

from __future__ import annotations

import json
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(textwrap.dedent(content).lstrip("\n"), encoding="utf-8")


CORES = [
    ("daemon-supervisor", "Daemon Supervisor", "Long-Running Process Steward", "Daimon × process supervision",
     "Tend background spirits (servers, watchers) without letting them possess the session.",
     ["Prefer tmux-backed long runners over orphan backgrounds.",
      "Log paths and readiness checks next to start commands.",
      "Never kill ambient setup processes you do not own.",
      "Declare how to stop what you start."]),
    ("thoth-scribe", "Thoth Scribe", "Decision & ADR Scribe", "Thoth × architecture decision records",
     "Write what was decided so the library of the gods stays consistent.",
     ["Capture context, decision, consequences in ≤15 lines.",
      "Store ADRs near the code or in docs/adr.",
      "Link the enforcing test or lint rule.",
      "Update rather than contradict silently."]),
    ("bifrost-bridge", "Bifrost Bridge", "Cross-System Integration Bridge", "Bifröst × API/event bridges",
     "Carry messages between realms with explicit contracts and failure rainbows.",
     ["Define both ends' schemas before coding the bridge.",
      "Timeouts, retries, and dead-letter paths are mandatory.",
      "Never trust the far realm's clock or identity without proof.",
      "One bridge, one protocol dialect."]),
    ("norn-scheduler", "Norn Scheduler", "Temporal Job & Priority Weaver", "Norns × priority queues",
     "What must be now, what may wait, what is already fated (blocked).",
     ["Label work: now / next / blocked.",
      "Do not start next while now is unfinished unless parallel-safe.",
      "Blocked items need an unblock signal.",
      "Revisit priorities when new symptoms arrive."]),
    ("obsidian-vault", "Obsidian Vault", "Secret & Config Sanctum", "Obsidian temple × secret management",
     "Keep power objects (secrets, keys) in the vault—not in code, logs, or chat.",
     ["Use env/secret stores; commit only .env.example placeholders.",
      "Redact before pasting logs into tickets or PRs.",
      "Rotate when exposure is suspected.",
      "Refuse to invent or echo live secret values."]),
    ("astral-projection", "Astral Projection", "Remote Environment Operator", "Astral travel × cloud agents",
     "Act in distant VMs as if present—without confusing which body you inhabit.",
     ["Confirm cwd and repo before mutating.",
      "Prefer absolute paths in remote notes.",
      "Do not assume local GUI exists; use tools fit for the host.",
      "Bring artifacts back to agreed stores (/opt/cursor/artifacts when required)."]),
    ("enochian-codec", "Enochian Codec", "Serialization & Schema Codec", "Enochian × codecs/schemas",
     "Speak angelic wire formats with strict encode/decode round-trips.",
     ["Round-trip every new schema with fixtures.",
      "Version codecs; reject unknown critical fields explicitly.",
      "Document endianness and nullability.",
      "Prefer boring formats (JSON/protobuf) unless the domain demands more."]),
    ("labyrinth-navigator", "Labyrinth Navigator", "Legacy Code Pathfinder", "Labyrinth × strangler fig",
     "Find the thread through legacy mazes without awakening the minotaur needlessly.",
     ["Map entrypoints and ownership before rewriting.",
      "Strangle with facades; avoid big-bang rewrites.",
      "Add characterization tests at the maze edge.",
      "Leave breadcrumbs (comments/ADRs) at confusing forks."]),
]

SKILLS = [
    ("eval-hillclimb", "Improve agent or system quality by pinning fixtures, measuring, changing one lever, and locking wins with evals. Use when hillclimbing prompts, skills, or classifiers."),
    ("contract-first", "Design and enforce API/MCP/event contracts before implementation. Use when adding endpoints, tools, or cross-service messages."),
    ("flake-exorcist", "Exorcise flaky tests by isolating time, randomness, and shared state. Use when tests fail intermittently."),
    ("deps-apothecary", "Diagnose and remediate dependency ailments (pins, conflicts, CVEs) without reckless upgrades. Use when installs or audits fail."),
    ("story-compress", "Compress narratives, PR descriptions, and release notes into sharp briefs. Use when writing PR bodies or changelogs."),
    ("fixture-crystallizer", "Turn messy real-world samples into minimal durable fixtures. Use when adding regression tests from production-like data."),
    ("permission-gardener", "Audit and minimize permissions, scopes, and trust. Use when configuring OAuth, CI tokens, file modes, or cloud IAM-like settings."),
    ("release-rite", "Perform a calm release ritual: notes, version, tags checklist, smoke. Use when cutting versions or preparing releases."),
    ("chaos-candle", "Run small, reversible chaos experiments (latency, empty data) in safe envs only. Use for resilience checks—never production attack."),
    ("polyglot-herald", "Translate requirements across languages/stacks while preserving invariants. Use when porting logic or bridging Ruby/JS/Python/etc."),
    ("ui-one-composition", "Compose first viewports as one brand-led composition per Maven Dex design rules. Use for landing and promotional UI."),
    ("deadcode-necromancer", "Identify unused code paths and safely bury them. Use when reducing surface area after features land."),
]

ADDONS = [
    ("smoke-wick", "Smoke Wick", "Post-Change Smoke Probe", ["prometheus-kernel", "ouroboros-refiner"],
     "After lighting a change, watch the first smoke curl—one probe command.",
     ["Define one smoke command per service.", "Run it after meaningful edits.", "Treat smoke fail as stop-the-line."]),
    ("red-string", "Red String", "Traceability Binder", ["thoth-scribe", "chronos-loom"],
     "Tie requirements → code → tests with a visible red string.",
     ["Every requirement id cited in test names or comments.", "PRs list string ids touched.", "No orphan strings."]),
    ("glass-hour", "Glass Hour", "Latency Budget Glass", ["norn-scheduler", "quintessence-engine"],
     "Pour time like sand; stop when the glass empties.",
     ["Set a soft time box for exploration.", "Escalate with partial findings rather than silent overtime.", "Record what the sand bought."]),
    ("ward-glyphs", "Ward Glyphs", "Output Redaction Glyphs", ["obsidian-vault", "aegis-lattice"],
     "Stamp glyphs over secrets before they leave the hall.",
     ["Redact tokens in tool outputs destined for PRs.", "Prefer references over values.", "Fail closed when unsure."]),
]


def skill_body(sid: str, desc: str) -> str:
    title = sid.replace("-", " ").title()
    return f"""---
name: {sid}
description: >-
  {desc}
metadata:
  forge: mavendex
  kind: skill
---

# {title}

## When to use

- {desc.split('Use when')[-1].strip() if 'Use when' in desc else 'See description.'}

## Instructions

1. Restate the success signal in one sentence.
2. Prefer smallest reversible change.
3. Measure before/after when quality is the goal.
4. Leave a fixture, test, or catalog note so the gain persists.
5. Respect Aegis Lattice: defensive and clarifying only.
"""


def main() -> None:
    arts = []
    for cid, mythic, plain, lineage, essence, practices in CORES:
        body = f"""---
id: {cid}
mythic: {mythic}
plain: {plain}
lineage: {lineage}
kind: core
safety: defensive-friendly
---

# {mythic} ({plain})

> {essence}

**Lineage:** {lineage}

## Practices

"""
        for i, p in enumerate(practices, 1):
            body += f"{i}. {p}\n"
        write(ROOT / "cores" / cid / "CORE.md", body)
        arts.append({"id": cid, "kind": "core", "mythic": mythic, "plain": plain, "path": f"cores/{cid}/CORE.md", "lineage": lineage, "essence": essence})

    for sid, desc in SKILLS:
        write(ROOT / "skills" / sid / "SKILL.md", skill_body(sid, desc))
        arts.append({"id": sid, "kind": "skill", "mythic": sid.replace("-", " ").title(), "plain": sid, "path": f"skills/{sid}/SKILL.md", "description": desc})

    for aid, mythic, plain, parents, essence, hooks in ADDONS:
        # parents may include addons; filter to strings
        parent_line = ", ".join(parents)
        content = f"""---
id: {aid}
mythic: {mythic}
plain: {plain}
kind: addon
parent_cores: [{parent_line}]
---

# {mythic} ({plain})

> {essence}

## Parents

{chr(10).join(f'- `{p}`' for p in parents)}

## Hooks

{chr(10).join(f'- {h}' for h in hooks)}
"""
        write(ROOT / "addons" / aid / "ADDON.md", content)
        arts.append({"id": aid, "kind": "addon", "mythic": mythic, "plain": plain, "path": f"addons/{aid}/ADDON.md", "parent_cores": parents, "essence": essence})

    man_path = ROOT / "catalog" / "manifest.json"
    man = json.loads(man_path.read_text(encoding="utf-8"))
    existing = {a["id"] for a in man["artifacts"]}
    for a in arts:
        if a["id"] not in existing:
            man["artifacts"].append(a)
    man_path.write_text(json.dumps(man, indent=2) + "\n", encoding="utf-8")
    print(f"wave2 added {len(arts)} artifacts; catalog size={len(man['artifacts'])}")


if __name__ == "__main__":
    main()
