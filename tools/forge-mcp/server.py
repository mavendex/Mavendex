#!/usr/bin/env python3
"""Minimal stdio MCP-ish JSON-RPC tool server for Mavendex forge utilities.

Exposes forge tools over a simple line-delimited JSON protocol compatible with
basic MCP tool calling experiments. Prefer Cursor plugin mcp.json wiring.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOLS = {
    "catalog_validate": [sys.executable, str(ROOT / "tools/catalog-oracle/catalog_oracle.py"), "validate"],
    "catalog_list": [sys.executable, str(ROOT / "tools/catalog-oracle/catalog_oracle.py"), "list"],
    "sigil_forge": [sys.executable, str(ROOT / "tools/sigil-forge/sigil_forge.py")],
    "essence_still": [sys.executable, str(ROOT / "tools/essence-still/essence_still.py")],
    "aegis_scan_text": [sys.executable, str(ROOT / "tools/aegis-scan/aegis_scan.py"), "--text"],
    "wyrd_graph": [sys.executable, str(ROOT / "tools/wyrd-graph/wyrd_graph.py")],
    "world_tree": [sys.executable, str(ROOT / "tools/world-tree/world_tree.py")],
    "claim_concord": [sys.executable, str(ROOT / "tools/claim-concord/claim_concord.py")],
    "janus_route": [sys.executable, str(ROOT / "tools/janus-route/janus_route.py")],
    "dragon_ledger_status": [
        sys.executable,
        str(ROOT / "tools/dragon-ledger/dragon_ledger.py"),
        "status",
    ],
    "styx_ferry": [sys.executable, str(ROOT / "tools/styx-ferry/styx_ferry.py"), "--text"],
}


def run_tool(name: str, args: dict) -> dict:
    if name not in TOOLS:
        return {"error": f"unknown_tool:{name}", "available": list(TOOLS)}
    cmd = list(TOOLS[name])
    if name == "catalog_list" and args.get("kind"):
        cmd.extend(["--kind", args["kind"]])
    if name == "sigil_forge":
        if args.get("theme"):
            cmd.append(args["theme"])
        if args.get("n"):
            cmd.extend(["-n", str(args["n"])])
        if args.get("seed"):
            cmd.extend(["--seed", str(args["seed"])])
    if name == "essence_still":
        cmd.append(args.get("text", ""))
    if name == "aegis_scan_text":
        cmd.append(args.get("text", ""))
    if name == "wyrd_graph":
        cmd.append(args.get("text", ""))
    if name == "world_tree":
        if args.get("workspace"):
            cmd.append(args["workspace"])
        if args.get("depth") is not None:
            cmd.extend(["--depth", str(args["depth"])])
    if name == "claim_concord":
        cmd.append(args.get("text", ""))
    if name == "janus_route":
        cmd.append(args.get("text", ""))
    if name == "styx_ferry":
        cmd.append(args.get("text", ""))
    proc = subprocess.run(cmd, capture_output=True, text=True)
    try:
        payload = json.loads(proc.stdout or "{}")
    except json.JSONDecodeError:
        payload = {"raw": proc.stdout, "stderr": proc.stderr}
    return {"ok": proc.returncode == 0, "tool": name, "result": payload, "exit_code": proc.returncode}


def main() -> int:
    """Interactive REPL: one JSON object per line {\"tool\": name, \"args\": {...}}."""
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as e:
            print(json.dumps({"error": "invalid_json", "detail": str(e)}), flush=True)
            continue
        if req.get("cmd") == "list_tools":
            print(json.dumps({"tools": list(TOOLS)}), flush=True)
            continue
        name = req.get("tool")
        args = req.get("args") or {}
        print(json.dumps(run_tool(name, args)), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
