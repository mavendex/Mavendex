#!/usr/bin/env python3
"""Wave 6 — clear the mist: Dragon Ledger, Janus, Glamour, Styx, Icarus, …"""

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
        "dragon-ledger",
        "Dragon Ledger",
        "Token/Cost Budget Controller",
        "Dragon hoard × budget controllers",
        "Count every coin of attention; stop when the hoard gate slams.",
        [
            "Set a budget before exploratory work.",
            "Track spend in calls/files/tokens as coarse units.",
            "Hard-stop and summarize when the gate hits.",
            "Never spend the hoard on vanity exploration.",
        ],
    ),
    (
        "janus-router",
        "Janus Router",
        "Model/Tool Path Policy",
        "Janus × router policies",
        "Two faces: cheap-fast and deep-careful—choose deliberately.",
        [
            "Classify task risk/ambiguity before routing.",
            "Default to the cheaper face; escalate on failure.",
            "Document the route decision in one line.",
            "Do not thrash faces mid-task without cause.",
        ],
    ),
    (
        "glamour-diff",
        "Glamour Diff",
        "Visual/DOM Regression Oracle",
        "Glamour × visual regression",
        "See through glamours: what mortals see must match the spell.",
        [
            "Capture before/after for brand surfaces when feasible.",
            "Prefer stable selectors over brittle absolute pixels alone.",
            "Pair with hall-dressing token checks.",
            "Treat unintended visual drift as a failed rite.",
        ],
    ),
    (
        "hearth-tour",
        "Hearth Tour",
        "Onboarding-as-Code",
        "Hestia × product tours",
        "Warm the cold start: tours that are executable, not folklore.",
        [
            "Encode first-run paths as runnable steps.",
            "Keep the hearth tour in CI or smoke.",
            "Update the tour when the entrypath changes.",
            "No secret ashes in the tour script.",
        ],
    ),
    (
        "mummy-archive",
        "Mummy Archive",
        "Pinned Eval Fixture Vault",
        "Mummy × dataset versioning",
        "Wrap eval fixtures so they cannot silently rot in the tomb.",
        [
            "Pin fixture versions/hashes.",
            "Fail when golden outputs drift without blessing.",
            "Document how to intentionally re-wrap a mummy.",
            "Never edit goldens casually in the same PR as the model change without note.",
        ],
    ),
    (
        "shadow-twin",
        "Shadow Twin",
        "Dark-Launch Comparator",
        "Doppelgänger × dark launch",
        "Run the twin in shadow; compare without harming the living.",
        [
            "Shadow traffic is observe-only unless explicitly gated.",
            "Compare outputs with structured diffs.",
            "Never write shadow side-effects to prod stores.",
            "Promote twin only after concordant proof.",
        ],
    ),
    (
        "babel-graph",
        "Babel Graph",
        "i18n Coverage Graph",
        "Babel × i18n graph",
        "Map every tongue; missing edges are silent exile.",
        [
            "Inventory keys vs locales.",
            "Fail on missing critical edges.",
            "Prefer shared keys over copy-paste dialects.",
            "Document the source locale of truth.",
        ],
    ),
    (
        "coat-of-arms",
        "Coat of Arms",
        "Living Ownership Map",
        "Heraldry × CODEOWNERS",
        "Every province needs a steward on its arms.",
        [
            "Keep CODEOWNERS/steward maps current.",
            "PRs touching unstewarded land must call it out.",
            "Prefer teams over vanished individuals when possible.",
            "Do not silently orphan modules.",
        ],
    ),
    (
        "scale-polish",
        "Scale Polish",
        "TLS/Config Hardening Polish",
        "Aegis scale × config lint",
        "Polish the scales: configs that shield, not glitter.",
        [
            "Prefer secure defaults; disable weak ciphers/protocols when you control them.",
            "Lint for plaintext secret materialization.",
            "Document required TLS/min versions.",
            "Refuse offensive TLS interception recipes.",
        ],
    ),
    (
        "lethe-policy",
        "Lethe Policy",
        "Retention/TTL as Code",
        "River Lethe × TTL policies",
        "What must be forgotten is scheduled to drink the Lethe.",
        [
            "Declare TTL/retention beside the data shape.",
            "Prefer explicit delete/expire jobs over hope.",
            "Log forgetfulness with reason codes, not payloads.",
            "Never retain secrets past need.",
        ],
    ),
    (
        "sibyl-rank",
        "Sibyl Rank",
        "Ranking Quality Oracle",
        "Sibyl × ranking evals",
        "Ask the Sibyl whether relevance improved—measure, don't vibe.",
        [
            "Pin a ranking eval set (mummy it).",
            "Change one ranking lever per loop.",
            "Report delta with units.",
            "Lock wins behind the eval.",
        ],
    ),
    (
        "twin-tokens",
        "Twin Tokens",
        "Cross-Surface Design Token Bridge",
        "Castor & Pollux × shared design tokens",
        "Mobile and web twins drink from one token spring.",
        [
            "Single source of token truth.",
            "Generate or sync rather than hand-fork.",
            "Lint divergences.",
            "Brand faces stay Cormorant+Jost on Magickqal/Felon surfaces.",
        ],
    ),
    (
        "styx-ferry",
        "Styx Ferry",
        "Safe Export/Redaction Boat",
        "Styx × cross-env data ferry",
        "Ferry data across environments only after the coin of redaction.",
        [
            "Redact before export; prefer synthetic fixtures.",
            "Name the source and destination realms.",
            "Log ferry events without cargo secrets.",
            "Refuse unredacted prod dumps into chat/PRs.",
        ],
    ),
    (
        "icarus-ceiling",
        "Icarus Ceiling",
        "Complexity Budget Ceiling",
        "Icarus × complexity budgets",
        "Fly under the ceiling; melted wings fail the build.",
        [
            "Set file/function complexity or size budgets.",
            "Fail or warn when ceilings burn.",
            "Prefer split over waxed-on complexity.",
            "Budgets are candles, not floodlights—few, meaningful gates.",
        ],
    ),
    (
        "ariadne-thread",
        "Ariadne Thread",
        "Runnable Escape Path",
        "Ariadne × strangler/escape hatches",
        "Always leave a thread out of the maze—a runnable path home.",
        [
            "Every experiment needs a revert/smoke path.",
            "Document the thread in the PR.",
            "Do not cut the thread until the new path is proven.",
            "Characterization tests hold the thread taut.",
        ],
    ),
    (
        "hydra-patch",
        "Hydra Patch",
        "Sibling-Regression Patch Discipline",
        "Hydra × related-bug assertion",
        "Cut one head; assert two sibling heads cannot regrow.",
        [
            "When fixing a bug, name sibling variants.",
            "Add tests for at least one sibling.",
            "Avoid copy-paste heads across modules.",
            "Share the neck (helper) when heads share a cause.",
        ],
    ),
    (
        "chimera-api",
        "Chimera API",
        "Composition-without-Monsters",
        "Chimera × API composition",
        "Compose APIs carefully—or birth a monster contract.",
        [
            "Composition needs a clear facade boundary.",
            "Do not leak three dialects through one mouth.",
            "Version the chimera; document each head's ownership.",
            "Prefer boring facades over clever chimeras.",
        ],
    ),
    (
        "pegasus-deploy",
        "Pegasus Deploy",
        "Ephemeral Preview Flight",
        "Pegasus × preview environments",
        "Preview environments that truly fly—and land without wreckage.",
        [
            "Every preview has a destroy/land path.",
            "No prod secrets on Pegasus.",
            "Smoke the flight before sharing the saddle.",
            "Land previews on merge/close.",
        ],
    ),
]

SKILLS = [
    (
        "dragon-ledger-skill",
        "Enforce attention/token budgets with hard stops. Use when exploration is sprawling or cost must be bounded.",
    ),
    (
        "janus-route",
        "Choose cheap-fast vs deep-careful routes deliberately. Use when deciding model/tool depth for a task.",
    ),
    (
        "glamour-check",
        "Check brand UI for visual/token drift against dressing-kit canon. Use when editing Magickqal/Felon Luv surfaces.",
    ),
    (
        "hearth-tour-skill",
        "Encode onboarding as runnable tour steps. Use when first-run paths change or cold starts confuse.",
    ),
    (
        "mummy-pin",
        "Pin eval/golden fixtures and document intentional unwraps. Use when changing evals, goldens, or snapshot tests.",
    ),
    (
        "shadow-compare",
        "Compare shadow/dark-launch outputs without prod side effects. Use when validating a twin implementation.",
    ),
    (
        "babel-edges",
        "Find missing i18n keys across locales. Use when adding strings or locales.",
    ),
    (
        "coat-steward",
        "Ensure touched paths have stewards/CODEOWNERS. Use when adding modules or reviewing ownership fog.",
    ),
    (
        "scale-polish-skill",
        "Harden TLS/config surfaces with secure defaults—defensive only. Use when reviewing server/TLS/config.",
    ),
    (
        "lethe-ttl",
        "Declare and enforce retention/TTL policies as code. Use when storing personal or secret-adjacent data.",
    ),
    (
        "sibyl-eval",
        "Hillclimb ranking/relevance with pinned eval sets. Use when changing search or recommendation ranking.",
    ),
    (
        "twin-token-sync",
        "Keep cross-platform design tokens synchronized. Use when mobile/web brand tokens diverge.",
    ),
    (
        "styx-ferry-skill",
        "Redact and ferry data across environments safely. Use when exporting samples or seeding non-prod.",
    ),
    (
        "icarus-budget",
        "Apply complexity/size ceilings and split when wings melt. Use when files/functions grow past budgets.",
    ),
    (
        "ariadne-escape",
        "Require a runnable escape/revert path for experiments. Use before risky refactors or migrations.",
    ),
    (
        "hydra-siblings",
        "Fix one bug and assert sibling variants cannot regrow. Use when patching recurring defect classes.",
    ),
    (
        "chimera-facade",
        "Compose APIs behind clear facades without monster contracts. Use when aggregating multiple backends.",
    ),
    (
        "pegasus-preview",
        "Stand up and tear down ephemeral previews cleanly. Use when sharing draft deploys.",
    ),
]

ADDONS = [
    (
        "hoard-gate",
        "Hoard Gate",
        "Hard Budget Gate",
        ["dragon-ledger", "candle-budget"],
        "Slam the gate when the dragon's coins are spent.",
        ["Define units (calls/files).", "Stop with a partial oracle brief.", "Do not pick the lock."],
    ),
    (
        "janus-coin",
        "Janus Coin",
        "Route Decision Coin",
        ["janus-router", "quintessence-engine"],
        "Flip the coin with policy, not impulse—then stick the face.",
        ["Write route: cheap|deep.", "Escalate only on failed success signal.", "One flip per major phase."],
    ),
    (
        "glamour-veil",
        "Glamour Veil",
        "Brand Surface Veil Check",
        ["glamour-diff", "twin-tokens"],
        "Lift the veil: tokens and hierarchy still match the hall.",
        ["Run token-lint on touched CSS.", "Recheck hero budget rules.", "No floodlight dashboards."],
    ),
    (
        "mummy-wrap",
        "Mummy Wrap",
        "Fixture Hash Wrap",
        ["mummy-archive", "ouroboros-refiner"],
        "Wrap goldens with hashes so rot cannot hide.",
        ["Record hash beside fixture.", "Diff intentional unwraps in PR.", "Keep teacher fixtures."],
    ),
    (
        "shadow-glass",
        "Shadow Glass",
        "Observe-Only Twin Glass",
        ["shadow-twin", "scrying-mirror"],
        "Watch the twin through glass; do not let it touch the living stores.",
        ["Read-only shadow path.", "Structured compare.", "No prod writes."],
    ),
    (
        "ferry-coin",
        "Ferry Coin",
        "Redaction Coin for Styx",
        ["styx-ferry", "obsidian-vault"],
        "Pay the redaction coin before the ferry leaves the shore.",
        ["Redact first.", "Prefer synthetic cargo.", "Log ferry without secrets."],
    ),
    (
        "wax-budget",
        "Wax Budget",
        "Icarus Size/Complexity Wax",
        ["icarus-ceiling", "quintessence-engine"],
        "Measure wax (size/complexity); split before the sun.",
        ["Set numeric ceiling.", "Split or extract on breach.", "Avoid drive-by melts elsewhere."],
    ),
    (
        "thread-spool",
        "Thread Spool",
        "Escape-Path Spool",
        ["ariadne-thread", "prometheus-kernel"],
        "Spool the escape thread beside every maze experiment.",
        ["Name revert/smoke.", "Keep thread until proof.", "Characterization at the edge."],
    ),
]


def skill_body(sid: str, desc: str) -> str:
    when = desc.split("Use when")[-1].strip() if "Use when" in desc else "See description."
    return f"""---
name: {sid}
description: >-
  {desc}
metadata:
  forge: mavendex
  kind: skill
  wave: 6
---

# {sid.replace("-", " ").title()}

## When to use

- {when}

## Instructions

1. Restate the success signal in one sentence.
2. Apply the parent core's practices (see cores/ for mythic twin).
3. Prefer smallest reversible change; leave proof petals.
4. Respect Aegis Lattice — defensive and clarifying only.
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
wave: 6
---

# {mythic} ({plain})

> {essence}

**Lineage:** {lineage}

## Practices

"""
        body += "\n".join(f"{i}. {p}" for i, p in enumerate(practices, 1)) + "\n"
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

    for sid, desc in SKILLS:
        write(ROOT / "skills" / sid / "SKILL.md", skill_body(sid, desc))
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
wave: 6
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

    (ROOT / "catalog" / "manifest.json").write_text(json.dumps(man, indent=2) + "\n", encoding="utf-8")
    print(f"wave6 artifacts={len(man['artifacts'])}")


if __name__ == "__main__":
    main()
