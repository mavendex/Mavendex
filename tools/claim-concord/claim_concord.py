#!/usr/bin/env python3
"""Claim Concord — hermetic check that PR-like claims map to proof lines."""

from __future__ import annotations

import argparse
import json
import re
import sys

CLAIM = re.compile(r"(?i)^\s*(-|\*|\d+\.)?\s*(added|fixed|implemented|shipped|validated|tested)\b.*")
PROOF = re.compile(r"(?i)(test|ci|pytest|unittest|validate|npm test|rake|spec|pytest|/pull/|\.py|\.md)")


def analyze(text: str) -> dict:
    claims = []
    for line in text.splitlines():
        if CLAIM.search(line):
            claims.append(
                {
                    "claim": line.strip(),
                    "has_proof_hint": bool(PROOF.search(line)),
                }
            )
    missing = [c for c in claims if not c["has_proof_hint"]]
    return {
        "claims": claims,
        "unproven": missing,
        "ok": len(missing) == 0,
        "practice": "As claimed in the PR, so proven in CI — map each claim to a check.",
    }


def main() -> int:
    p = argparse.ArgumentParser(description="Claim Concord")
    p.add_argument("text", nargs="?", help="claims text; else stdin")
    args = p.parse_args()
    text = args.text if args.text else sys.stdin.read()
    if not text.strip():
        print(json.dumps({"error": "empty"}))
        return 1
    result = analyze(text)
    print(json.dumps(result, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
