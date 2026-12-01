#!/usr/bin/env python3
"""Register tools, plugins, commands, agents, rules into catalog/manifest.json."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAN = ROOT / "catalog" / "manifest.json"

TOOLS = [
    ("catalog-oracle", "Catalog Oracle", "Forge Manifest Validator", "tools/catalog-oracle/catalog_oracle.py"),
    ("sigil-forge", "Sigil Forge", "Name Collision Generator", "tools/sigil-forge/sigil_forge.py"),
    ("essence-still", "Essence Still", "Brief Distiller", "tools/essence-still/essence_still.py"),
    ("leyline-map", "Leyline Map", "Import Graph Sketch", "tools/leyline-map/leyline_map.py"),
    ("aegis-scan", "Aegis Scan", "Defensive Secret & Danger Lint", "tools/aegis-scan/aegis_scan.py"),
    ("chrono-trace", "Chrono Trace", "Causal Note Builder", "tools/chrono-trace/chrono_trace.py"),
    ("mirror-diff", "Mirror Diff", "Expectation Delta Reporter", "tools/mirror-diff/mirror_diff.py"),
    ("golem-seed", "Golem Seed", "Minimal Artifact Seeder", "tools/golem-seed/golem_seed.py"),
    ("forge-mcp", "Forge MCP Relay", "Stdio Tool Relay Server", "tools/forge-mcp/server.py"),
    ("wyrd-graph", "Wyrd Graph", "Pre-mortem Failure Graph", "tools/wyrd-graph/wyrd_graph.py"),
    ("amphora-seal", "Amphora Seal", "Memory Amphora Sealer", "tools/amphora-seal/amphora_seal.py"),
    ("world-tree", "World Tree", "Multi-Repo Root Mapper", "tools/world-tree/world_tree.py"),
    ("token-lint", "Token Lint", "Dressing-Kit Hex Linter", "tools/token-lint/token_lint.py"),
    ("claim-concord", "Claim Concord", "PR Claim↔Proof Checker", "tools/claim-concord/claim_concord.py"),
    ("dragon-ledger", "Dragon Ledger", "Token/Cost Budget Tracker", "tools/dragon-ledger/dragon_ledger.py"),
    ("janus-route", "Janus Route", "Cheap vs Deep Router", "tools/janus-route/janus_route.py"),
    ("icarus-ceiling", "Icarus Ceiling", "File Complexity Ceiling", "tools/icarus-ceiling/icarus_ceiling.py"),
    ("babel-graph", "Babel Graph", "i18n Missing-Key Graph", "tools/babel-graph/babel_graph.py"),
    ("coat-of-arms", "Coat of Arms", "CODEOWNERS Steward Check", "tools/coat-of-arms/coat_of_arms.py"),
    ("styx-ferry", "Styx Ferry", "Redaction Export Ferry", "tools/styx-ferry/styx_ferry.py"),
]

PLUGINS = [
    ("mavendex-forge", "plugins/mavendex-forge", "Full forge plugin pack"),
    ("aegis-ward", "plugins/aegis-ward", "Defensive-only warden pack"),
    ("mythotech-lab", "plugins/mythotech-lab", "Invention lab pack"),
    ("brand-hall", "plugins/brand-hall", "Magickqal × Felon Luv brand hall pack"),
    ("ops-oracle", "plugins/ops-oracle", "Budget/route/complexity/redaction ops pack"),
]


def upsert(man: dict, entry: dict) -> None:
    """Upsert by id. Ids must be unique across all kinds (plugin≠agent)."""
    arts = man["artifacts"]
    for i, a in enumerate(arts):
        if a.get("id") == entry["id"]:
            arts[i] = {**a, **entry}
            return
    arts.append(entry)



def main() -> None:
    man = json.loads(MAN.read_text(encoding="utf-8"))
    for tid, mythic, plain, path in TOOLS:
        upsert(
            man,
            {
                "id": tid,
                "kind": "tool",
                "mythic": mythic,
                "plain": plain,
                "path": path,
            },
        )
    for pid, path, desc in PLUGINS:
        upsert(
            man,
            {
                "id": pid,
                "kind": "plugin",
                "mythic": pid.replace("-", " ").title(),
                "plain": desc,
                "path": path,
            },
        )
    for cmd in (ROOT / "commands").glob("*.md"):
        upsert(
            man,
            {
                "id": cmd.stem,
                "kind": "command",
                "mythic": cmd.stem.replace("-", " ").title(),
                "plain": cmd.stem,
                "path": f"commands/{cmd.name}",
            },
        )
    for ag in (ROOT / "agents").glob("*.md"):
        upsert(
            man,
            {
                "id": ag.stem,
                "kind": "agent",
                "mythic": ag.stem.replace("-", " ").title(),
                "plain": ag.stem,
                "path": f"agents/{ag.name}",
            },
        )
    for rule in (ROOT / "rules").glob("*.mdc"):
        upsert(
            man,
            {
                "id": rule.stem,
                "kind": "rule",
                "mythic": rule.stem.replace("-", " ").title(),
                "plain": rule.stem,
                "path": f"rules/{rule.name}",
            },
        )
    MAN.write_text(json.dumps(man, indent=2) + "\n", encoding="utf-8")
    print(f"catalog artifacts={len(man['artifacts'])}")


if __name__ == "__main__":
    main()
