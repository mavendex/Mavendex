#!/usr/bin/env python3
"""Janus Router — pick cheap-fast vs deep-careful route from task signals."""

from __future__ import annotations

import argparse
import json
import re


DEEP_HINTS = re.compile(
    r"(?i)\b(security|migrate|production|irreversible|distributed|race|ambiguous|unknown|refactor all|architecture)\b"
)
CHEAP_HINTS = re.compile(r"(?i)\b(typo|rename|lint|format|docstring|comment|changelog)\b")


def route(text: str) -> dict:
    deep = bool(DEEP_HINTS.search(text))
    cheap = bool(CHEAP_HINTS.search(text))
    if deep and not cheap:
        face = "deep"
    elif cheap and not deep:
        face = "cheap"
    elif deep and cheap:
        face = "deep"
    else:
        # default: cheap first, escalate later
        face = "cheap"
    return {
        "route": face,
        "faces": {
            "cheap": "minimal tools, smallest diff, one smoke",
            "deep": "wyrd graph, fixtures, aegis pass, parallel ley bundle",
        },
        "policy": "Default cheap; escalate on failed success signal.",
        "decision_line": f"janus:{face}",
        "input_digest": text.strip()[:160],
    }


def main() -> int:
    p = argparse.ArgumentParser(description="Janus Router")
    p.add_argument("brief", nargs="?", default="")
    p.add_argument("--file", type=argparse.FileType("r"))
    args = p.parse_args()
    text = args.file.read() if args.file else args.brief
    if not text.strip():
        print(json.dumps({"error": "empty"}))
        return 1
    print(json.dumps(route(text), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
