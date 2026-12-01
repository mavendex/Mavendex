#!/usr/bin/env python3
"""Chrono Trace — build symptom→cause→fix chains from notes."""

from __future__ import annotations

import argparse
import json
import sys


def parse_bullets(text: str) -> list[str]:
    lines = []
    for raw in text.splitlines():
        s = raw.strip().lstrip("-*•").strip()
        if s:
            lines.append(s)
    return lines


def chain(bullets: list[str]) -> dict:
    symptom = bullets[0] if bullets else ""
    cause = bullets[1] if len(bullets) > 1 else "unknown — probe nearest failing assertion"
    fix = bullets[2] if len(bullets) > 2 else "define smallest reversible change at earliest broken thread"
    evidence = bullets[3:] 
    return {
        "chain": [
            {"role": "symptom", "text": symptom},
            {"role": "cause", "text": cause},
            {"role": "fix", "text": fix},
        ],
        "evidence": evidence,
        "practice": "Prefer edits that fix the earliest broken thread (Chronos Loom).",
    }


def main() -> int:
    p = argparse.ArgumentParser(description="Chrono Trace")
    p.add_argument("notes", nargs="?", help="bullet notes; else stdin")
    args = p.parse_args()
    text = args.notes if args.notes else sys.stdin.read()
    bullets = parse_bullets(text)
    if not bullets:
        print(json.dumps({"error": "empty"}))
        return 1
    print(json.dumps(chain(bullets), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
