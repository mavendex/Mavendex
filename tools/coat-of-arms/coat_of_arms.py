#!/usr/bin/env python3
"""Coat of Arms — check whether paths appear stewarded in CODEOWNERS."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def parse_owners(text: str) -> list[tuple[str, list[str]]]:
    rules = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) >= 2:
            rules.append((parts[0], parts[1:]))
    return rules


def match(path: str, pattern: str) -> bool:
    # very small subset: suffix, prefix *, exact
    if pattern.endswith("/*"):
        return path.startswith(pattern[:-1]) or f"/{pattern[:-1]}" in f"/{path}"
    if pattern.startswith("*"):
        return path.endswith(pattern[1:])
    return path == pattern or path.startswith(pattern.rstrip("/") + "/")


def main() -> int:
    p = argparse.ArgumentParser(description="Coat of Arms")
    p.add_argument("paths", nargs="+")
    p.add_argument("--codeowners", type=Path, default=Path("CODEOWNERS"))
    args = p.parse_args()
    if not args.codeowners.exists():
        print(
            json.dumps(
                {
                    "ok": False,
                    "error": "missing_codeowners",
                    "unstewarded": args.paths,
                    "practice": "Keep CODEOWNERS/steward maps current.",
                },
                indent=2,
            )
        )
        return 1
    rules = parse_owners(args.codeowners.read_text(encoding="utf-8"))
    report = []
    unstewarded = []
    for path in args.paths:
        owners = []
        for pattern, own in rules:
            if match(path, pattern):
                owners = own
        report.append({"path": path, "owners": owners})
        if not owners:
            unstewarded.append(path)
    print(
        json.dumps(
            {"ok": not unstewarded, "report": report, "unstewarded": unstewarded},
            indent=2,
        )
    )
    return 1 if unstewarded else 0


if __name__ == "__main__":
    raise SystemExit(main())
