#!/usr/bin/env python3
"""Wave 4 — drain the reservoir and collide new spirits into the forge."""

from __future__ import annotations

import json
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(textwrap.dedent(content).lstrip("\n"), encoding="utf-8")


def upsert(man: dict, entry: dict) -> None:
    for i, a in enumerate(man["artifacts"]):
        if a["id"] == entry["id"]:
            man["artifacts"][i] = {**a, **entry}
            return
    man["artifacts"].append(entry)


CORES = [
    (
        "ley-bundle",
        "Ley Bundle",
        "Batched Attention Router",
        "Leyline × batch RPC",
        "Gather many small summons into one crossing of the leyline.",
        [
            "Batch related tool/file reads before acting.",
            "Prefer one parallel tool wave over serial thrash.",
            "Collapse duplicate searches into a single query plan.",
            "Record what the bundle saved (calls avoided).",
        ],
    ),
    (
        "delphi-binder",
        "Delphi Binder",
        "Coreference & Ambiguity Binder",
        "Oracle of Delphi × coreference resolution",
        "Bind every vague 'it/this/that' to a concrete symbol before coding.",
        [
            "Rewrite pronouns to paths, ids, or URLs.",
            "If binding is uncertain, state the assumption in one line.",
            "Refuse to edit two candidates when one referent is required.",
            "Update the binder when the user corrects the referent.",
        ],
    ),
    (
        "elder-crdt",
        "Elder CRDT",
        "Multi-Agent Consensus Lattice",
        "Council of Elders × CRDT consensus",
        "When many agents speak, merge without erasing the minority truth.",
        [
            "Treat conflicting edits as concurrent; prefer merge over clobber.",
            "Keep provenance: who decided what and why.",
            "Escalate irreconcilable elders to the human sphinx.",
            "Never silent-overwrite another agent's sealed amphora.",
        ],
    ),
    (
        "stone-image",
        "Stone Image",
        "Reproducible Environment Stone",
        "Philosopher's Stone × reproducible builds",
        "Transmute snowflake machines into repeatable images.",
        [
            "Prefer lockfiles and pinned toolchains.",
            "Document the one command that recreates the env.",
            "Separate install (snapshot) from start (runtime).",
            "Refuse 'works on my VM' without a recipe.",
        ],
    ),
    (
        "taint-salt",
        "Taint Salt",
        "Prompt/Input Taint Tracker",
        "Salt circle × taint tracking",
        "Untrusted words carry salt—never let them cast shell or eval spells.",
        [
            "Mark external text as tainted at entry.",
            "Do not interpolate tainted strings into shell/SQL/code exec.",
            "Sanitize before crossing trust boundaries.",
            "When unsure, fail closed and ask or dry-run.",
        ],
    ),
    (
        "yggdrasil-map",
        "Yggdrasil Map",
        "Multi-Repo World Tree",
        "Yggdrasil × multi-remote cartography",
        "See every root of the world-tree before cutting a branch.",
        [
            "List remotes/repos in scope at task start.",
            "Say which repo a change belongs to before editing.",
            "Prefer absolute paths when many checkouts exist.",
            "Do not assume one root owns all spirits.",
        ],
    ),
    (
        "iron-rose",
        "Iron Rose",
        "Beautiful Machine Errors",
        "Iron rose × structured API errors",
        "Errors must bloom as both poetry and parseable thorns.",
        [
            "Every error: stable code + human message + actionable hint.",
            "No stack traces as public API bodies.",
            "Preserve HTTP/status semantics; do not lie with 200.",
            "Fixture the error shape like any other contract.",
        ],
    ),
    (
        "palimpsest-patch",
        "Palimpsest Patch",
        "Intent-Preserving Diff Layers",
        "Palimpsest × reviewable layered diffs",
        "New ink without erasing why the old ink was there.",
        [
            "In PRs, restate prior intent when changing it.",
            "Prefer additive layers over silent rewrites of meaning.",
            "Link the amphora/ADR that the patch continues.",
            "Call out deleted intent explicitly.",
        ],
    ),
    (
        "candelabra-profiler",
        "Candelabra Profiler",
        "Hot-Path Illuminator",
        "Candelabra × sampling profilers",
        "Light the hottest candle—not the whole chandelier at once.",
        [
            "Measure before optimizing.",
            "Report top hotspots with units.",
            "Optimize the top candle first; remeasure.",
            "Avoid vanity dashboards with no decision.",
        ],
    ),
    (
        "hermetic-ci",
        "Hermetic CI",
        "PR-Claim ↔ Gate Concordance",
        "Hermetic tablet × CI gates",
        "As claimed in the PR, so proven in CI—or the build fails the lie.",
        [
            "Map each PR claim to a check or test.",
            "Do not claim coverage you did not run.",
            "Prefer deterministic gates over vibes.",
            "When CI is absent, say what you ran locally.",
        ],
    ),
]

SKILLS = [
    (
        "ley-bundle-skill",
        "Batch related tool and file operations to cut N+1 thrash. Use when about to issue many tiny serial tool calls.",
        """# Ley Bundle Skill

## When to use
- Many small reads/searches about to be issued serially
- Exploratory thrash across the same directory

## Instructions
1. Write a 3–7 item query plan.
2. Issue independent reads/searches in one parallel wave.
3. Synthesize once; only then deepen the winning path.
4. Note calls avoided in the handoff if material.
""",
    ),
    (
        "delphi-binder-skill",
        "Resolve ambiguous pronouns and vague references to concrete symbols before editing. Use when tickets say 'fix it' or 'update that'.",
        """# Delphi Binder Skill

## When to use
- Vague referents: it/this/that/the bug/the file
- Multiple plausible targets

## Instructions
1. Bind each pronoun to a path, symbol, URL, or ticket id.
2. If ambiguous, list candidates and pick with an explicit assumption—or ask one question.
3. Proceed only with a bound referent.
""",
    ),
    (
        "scriptorium-ci",
        "Detect and repair docs drift from code with executable doc checks. Use when README/API docs disagree with behavior.",
        """# Scriptorium CI

## When to use
- README/quickstart/API docs may be stale
- Adding features that change user-facing commands

## Instructions
1. Diff claimed commands vs actual entrypoints.
2. Prefer doctest/scripted snippets that CI can run.
3. Update docs in the same PR as behavior changes.
4. Delete dead instructions; do not leave contradictory tablets.
""",
    ),
    (
        "flag-necropolis",
        "Archaeology for dead feature flags and stale toggles. Use when cleaning flags, experiments, or launch darkly-style switches.",
        """# Flag Necropolis

## When to use
- Flag cleanup, experiment retirement, config sprawl

## Instructions
1. Inventory flags and last-touch evidence.
2. Classify: live / suspected dead / unknown.
3. Remove only with characterization coverage or proven unused.
4. Leave a necropolis note (ADR) for retired flags.
""",
    ),
    (
        "hlc-sundial",
        "Reason about clock skew and ordering with hybrid-logical thinking. Use when debugging time, schedules, TTL, or distributed order bugs.",
        """# HLC Sundial

## When to use
- Timeouts, TTL, 'eventually' bugs, distributed ordering

## Instructions
1. Do not trust wall clocks across hosts without skew bounds.
2. Prefer monotonic/logical order for causality.
3. Fixture clock edges: past, future, leap, timezone.
4. Document the sundial assumption next to the code.
""",
    ),
    (
        "phoenix-migrate",
        "Ship schema/API migrations with expand/contract phoenix rites. Use when changing schemas, storage, or wire formats.",
        """# Phoenix Migrate

## When to use
- Schema, storage, or protocol migrations

## Instructions
1. Expand first (read old+new); then contract (drop old) in a later change.
2. Never big-bang destructive migrate without a rollback ash.
3. Dual-write/dual-read only with clear cutover criteria.
4. Fixture both old and new shapes during the phoenix window.
""",
    ),
    (
        "themis-gate",
        "Gate UI changes through accessibility and fairness checks. Use when shipping interactive UI or content that must remain usable.",
        """# Themis Gate

## When to use
- Interactive UI, forms, media, keyboard flows

## Instructions
1. Keyboard reachability and focus order are non-negotiable.
2. Contrast and labels over decorative cleverness.
3. Provide text alternatives for essential media.
4. Do not ship motion that ignores reduced-motion preferences.
""",
    ),
    (
        "twin-seal",
        "Defend against dependency confusion with lockfile and registry seals. Use when adding deps, mirrors, or private packages.",
        """# Twin Seal

## When to use
- Adding/upgrading dependencies
- Private package namespaces

## Instructions
1. Prefer lockfiles; commit them.
2. Scope private names clearly; avoid typosquat-prone names.
3. Review new deps for surprise postinstall scripts.
4. Pin critical tools; attest versions in README/CI.
""",
    ),
    (
        "world-tree-map",
        "Map multi-repo workspaces before editing. Use when the workspace has several checkouts or remotes.",
        """# World Tree Map

## When to use
- Multi-root workspaces, multiple remotes, sister apps

## Instructions
1. List repos and current branches.
2. Declare which root receives the change.
3. Use absolute paths in notes and tool calls.
4. Do not cross-commit unrelated roots in one silent sweep.
""",
    ),
    (
        "astral-diff",
        "Compare two approach lineages on the same task and keep the stronger. Use when stuck between strategies or reviewing alternate agent attempts.",
        """# Astral Diff

## When to use
- Two candidate approaches/patches for one goal
- Choosing between agent attempts

## Instructions
1. Score each lineage: correctness, scope, proof, risk.
2. Prefer the lineage with a runnable proof.
3. Merge only non-conflicting strengths; do not frankenstein blindly.
4. Record why the losing lineage was laid down.
""",
    ),
    (
        "moonphase-deploy",
        "Schedule risky deploys into safer change windows (metaphorical moonphases). Use when advising release timing or change freezes.",
        """# Moonphase Deploy

## When to use
- Release timing, freeze windows, high-risk rolls

## Instructions
1. Classify change risk: waxing (safe), full (visible), waning (freeze).
2. Prefer small reversible rolls in waxing windows.
3. Respect stated freezes; do not clever-around them.
4. Always name rollback before deploy.
""",
    ),
    (
        "riddle-tests",
        "Write tests as riddles the implementation must answer. Use when designing characterization or acceptance tests from vague requirements.",
        """# Riddle Tests

## When to use
- Turning fuzzy requirements into acceptance tests

## Instructions
1. Phrase each requirement as a riddle: Given/When/Then.
2. Implement the failing riddle first.
3. Keep riddles minimal; one mystery per test.
4. Name tests after the riddle, not the implementation whim.
""",
    ),
    (
        "mercurial-capstone",
        "Require final replies to include proof (commands, paths, PR/URLs) or mark incomplete. Use when closing a task or writing the user summary.",
        """# Mercurial Capstone

## When to use
- End of implementation turns
- Claiming done

## Instructions
1. Capstone must cite: what ran, what changed, where (paths/PR).
2. If proof is missing, say what remains—do not fake completeness.
3. Prefer links and commands over adjectives.
""",
    ),
    (
        "ghost-fixture",
        "Capture absence (timeouts, 404s, empty sets) as first-class fixtures. Use when bugs live in missing data rather than present data.",
        """# Ghost Fixture

## When to use
- Failures on empty/missing/timeout paths
- Need regression for absence

## Instructions
1. Name the ghost: empty, null, 404, timeout, denied.
2. Store the smallest fixture that manifests it.
3. Assert the desired absence behavior explicitly.
4. Keep ghosts next to happy-path fixtures.
""",
    ),
    (
        "iron-rose-skill",
        "Design machine-parseable, human-clear error surfaces. Use when defining API/CLI/MCP error contracts.",
        """# Iron Rose Skill

## When to use
- API/CLI/MCP error model design

## Instructions
1. Stable `code`, human `message`, optional `hint`.
2. Map to proper status/exit codes.
3. Fixture error JSON like success JSON.
4. Never return success shapes for failures.
""",
    ),
    (
        "magickqal-concierge",
        "Write Magickqal hall etiquette and UX voice for magical matchmaking spaces. Use when authoring Magickqal copy or flows.",
        """# Magickqal Concierge

## When to use
- Magickqal product copy, onboarding, hall UX

## Instructions
1. Swanky hall voice: candelabra, velvet, precise whimsy.
2. Invite, never pressure; consent and clarity first.
3. Pair with hall-dressing for visuals.
4. No celestial mush, no sleaze, no emoji clutter.
""",
    ),
    (
        "felon-luv-pulse",
        "Write Felon Luv live-match energy copy without sleaze. Use when authoring Felon Luv matchmaking UI or prompts.",
        """# Felon Luv Pulse

## When to use
- Felon Luv match CTAs, pulse states, live copy

## Instructions
1. Spark and glance energy; short lines; high clarity.
2. Phantom magenta for live signals—sparingly.
3. Uplifting chemistry, not crude heat.
4. Keep accessibility labels plain even when brand voice sings.
""",
    ),
    (
        "dressing-kit-lint",
        "Enforce Maven Dex dressing-kit tokens and pattern-book rules in CSS/HTML. Use when editing Magickqal/Felon Luv styles or dressing-kit files.",
        """# Dressing Kit Lint

## When to use
- CSS/HTML under dressing-kit or Magickqal/Felon Luv brand surfaces

## Instructions
1. Prefer existing CSS variables (obsidian, phantom, gold, ivory, mist).
2. Cormorant + Jost only for brand faces.
3. Motion: transform/opacity/shadow; honor reduced-motion.
4. Flag new hexes that bypass tokens without cause.
""",
    ),
    (
        "corp-herald",
        "Announce releases in Maven Dex Corps brand voice from conventional commits. Use when writing release notes or herald posts.",
        """# Corp Herald

## When to use
- Release notes, herald blurbs, changelog summaries

## Instructions
1. Group commits by user-facing spirit, not by file churn.
2. Lead with what mortals gain; bury chore noise.
3. Brand voice: precise whimsy; no emoji parade.
4. Link proof (tag, PR, smoke).
""",
    ),
    (
        "palimpsest-review",
        "Review diffs for erased intent and missing provenance. Use during PR review when history of decisions matters.",
        """# Palimpsest Review

## When to use
- Reviewing PRs that rewrite prior behavior/docs

## Instructions
1. Ask what prior intent was overwritten.
2. Require a one-line provenance if meaning changed.
3. Block silent deletion of safety rails.
4. Praise additive clarity.
""",
    ),
]

ADDONS = [
    (
        "batch-filament",
        "Batch Filament",
        "Parallel Tool Filament",
        ["ley-bundle", "leyline-router"],
        "Spin many filaments in one pull across the ley.",
        [
            "Group independent tool calls.",
            "Cap bundle size to keep cognition clear.",
            "Deepen only after the bundle returns.",
        ],
    ),
    (
        "pronoun-nail",
        "Pronoun Nail",
        "Referent Pin",
        ["delphi-binder", "hermetic-compiler"],
        "Nail every pronoun to a board before the hammer swings.",
        [
            "Rewrite the task with nails inserted.",
            "Keep the nail list in the amphora.",
            "Re-nail when the user corrects.",
        ],
    ),
    (
        "ash-rollback",
        "Ash Rollback",
        "Named Rollback Ash",
        ["phoenix-migrate", "prometheus-kernel"],
        "Every phoenix flight leaves named ash to fall back upon.",
        [
            "Name the rollback command before migrate/deploy.",
            "Store ash beside the forward rite.",
            "Test ash once in a safe realm.",
        ],
    ),
    (
        "taint-ribbon",
        "Taint Ribbon",
        "Untrusted Text Ribbon",
        ["taint-salt", "aegis-lattice"],
        "Tie a ribbon on tainted strings so they cannot hide in prompts.",
        [
            "Prefix mental notes: TAINTED: …",
            "Never pass ribbons into shell interpolation.",
            "Strip ribbons only after validation.",
        ],
    ),
    (
        "quorum-sip",
        "Quorum Sip",
        "Second Confirmation Sip",
        ["chalice-of-quorum", "sphinx-gate"],
        "Destructive cups need a second sip from another glass.",
        [
            "Dry-run first sip.",
            "Independent check second sip.",
            "Log both sips in the handoff.",
        ],
    ),
    (
        "world-root-tag",
        "World Root Tag",
        "Repo Root Tag in Notes",
        ["yggdrasil-map", "akashic-index"],
        "Tag every note with the world-root it belongs to.",
        [
            "Prefix paths with repo name when multi-root.",
            "One commit message → one root unless stacked intentionally.",
            "Refuse ambiguous 'the repo' language.",
        ],
    ),
    (
        "proof-petal",
        "Proof Petal",
        "Capstone Proof Petal",
        ["hermetic-ci", "mercurius-protocol"],
        "Every done-claim blooms a proof petal (command, path, or URL).",
        [
            "Attach petals to user summaries.",
            "Missing petal → incomplete.",
            "Prefer reproducible petals.",
        ],
    ),
    (
        "ghost-shelf",
        "Ghost Shelf",
        "Absence Fixture Shelf",
        ["void-cartographer", "null-seer"],
        "Keep a shelf for ghosts beside the living fixtures.",
        [
            "Directory or naming scheme for absence fixtures.",
            "Document expected ghost behavior.",
            "CI runs at least one ghost.",
        ],
    ),
]


def skill_doc(sid: str, desc: str, body: str) -> str:
    return f"""---
name: {sid}
description: >-
  {desc}
metadata:
  forge: mavendex
  kind: skill
  wave: 4
---

{body}
"""


def main() -> None:
    man = json.loads((ROOT / "catalog" / "manifest.json").read_text(encoding="utf-8"))
    for cid, mythic, plain, lineage, essence, practices in CORES:
        body = f"""---
id: {cid}
mythic: {mythic}
plain: {plain}
lineage: {lineage}
kind: core
safety: defensive-friendly
wave: 4
---

# {mythic} ({plain})

> {essence}

**Lineage:** {lineage}

## Practices

"""
        for i, p in enumerate(practices, 1):
            body += f"{i}. {p}\n"
        write(ROOT / "cores" / cid / "CORE.md", body)
        upsert(
            man,
            {
                "id": cid,
                "kind": "core",
                "mythic": mythic,
                "plain": plain,
                "path": f"cores/{cid}/CORE.md",
                "lineage": lineage,
                "essence": essence,
            },
        )

    for sid, desc, body in SKILLS:
        # skill folder name must match name frontmatter; some ids end with -skill
        write(ROOT / "skills" / sid / "SKILL.md", skill_doc(sid, desc, body))
        upsert(
            man,
            {
                "id": sid,
                "kind": "skill",
                "mythic": sid.replace("-", " ").title(),
                "plain": sid,
                "path": f"skills/{sid}/SKILL.md",
                "description": desc,
            },
        )

    for aid, mythic, plain, parents, essence, hooks in ADDONS:
        content = f"""---
id: {aid}
mythic: {mythic}
plain: {plain}
kind: addon
parent_cores: [{', '.join(parents)}]
wave: 4
---

# {mythic} ({plain})

> {essence}

## Parents

{chr(10).join(f'- `{p}`' for p in parents)}

## Hooks

{chr(10).join(f'- {h}' for h in hooks)}
"""
        write(ROOT / "addons" / aid / "ADDON.md", content)
        upsert(
            man,
            {
                "id": aid,
                "kind": "addon",
                "mythic": mythic,
                "plain": plain,
                "path": f"addons/{aid}/ADDON.md",
                "parent_cores": parents,
                "essence": essence,
            },
        )

    (ROOT / "catalog" / "manifest.json").write_text(
        json.dumps(man, indent=2) + "\n", encoding="utf-8"
    )
    print(f"wave4 complete; artifacts={len(man['artifacts'])}")


if __name__ == "__main__":
    main()
