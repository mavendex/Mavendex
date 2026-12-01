#!/usr/bin/env python3
"""Mirror Diff — structured expected vs actual delta."""

from __future__ import annotations

import argparse
import difflib
import json
from pathlib import Path


def read(s: str | None, path: str | None) -> str:
    if path:
        return Path(path).read_text(encoding="utf-8")
    return s or ""


def main() -> int:
    p = argparse.ArgumentParser(description="Mirror Diff")
    p.add_argument("--expected")
    p.add_argument("--actual")
    p.add_argument("--expected-file")
    p.add_argument("--actual-file")
    p.add_argument("--context", type=int, default=3)
    args = p.parse_args()
    exp = read(args.expected, args.expected_file)
    act = read(args.actual, args.actual_file)
    if exp == act:
        print(json.dumps({"equal": True, "delta_lines": 0}))
        return 0
    diff = list(
        difflib.unified_diff(
            exp.splitlines(),
            act.splitlines(),
            fromfile="expected",
            tofile="actual",
            lineterm="",
            n=args.context,
        )
    )
    print(
        json.dumps(
            {
                "equal": False,
                "delta_lines": sum(1 for l in diff if l.startswith(("+", "-")) and not l.startswith(("+++", "---"))),
                "unified_diff": diff,
                "hint": "Name the delta in plain language; ask if fixing it satisfies desire.",
            },
            indent=2,
        )
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
