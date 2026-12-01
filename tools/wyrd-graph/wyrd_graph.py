#!/usr/bin/env python3
"""Wyrd Graph — build a pre-mortem failure graph from bullet risks."""

from __future__ import annotations

import argparse
import json
import sys


def parse(text: str) -> list[str]:
    out = []
    for line in text.splitlines():
        s = line.strip().lstrip("-*•0123456789.").strip()
        if s:
            out.append(s)
    return out


def graph(risks: list[str]) -> dict:
    nodes = []
    for i, r in enumerate(risks):
        severity = "high" if i < 2 else ("medium" if i < 5 else "low")
        nodes.append(
            {
                "id": f"fate-{i+1}",
                "risk": r,
                "severity": severity,
                "detectability": "unknown — add probe",
                "guard": "add test or validation at boundary",
            }
        )
    edges = [
        {"from": nodes[i]["id"], "to": nodes[i + 1]["id"], "relation": "may_precede"}
        for i in range(max(0, len(nodes) - 1))
    ]
    return {
        "practice": "Mark detectability and blast radius; guard the top two fates.",
        "nodes": nodes,
        "edges": edges,
        "top_guards": [n["id"] for n in nodes[:2]],
    }


def main() -> int:
    p = argparse.ArgumentParser(description="Wyrd Graph")
    p.add_argument("risks", nargs="?", help="newline/bullet risks; else stdin")
    args = p.parse_args()
    text = args.risks if args.risks else sys.stdin.read()
    risks = parse(text)
    if not risks:
        print(json.dumps({"error": "empty"}))
        return 1
    print(json.dumps(graph(risks), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
