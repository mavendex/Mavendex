#!/usr/bin/env python3
"""Token Lint — flag raw hex colors that bypass CSS variables (dressing-kit aid)."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

HEX = re.compile(r"#[0-9A-Fa-f]{3,8}\b")
VAR = re.compile(r"var\(\s*--[a-zA-Z0-9_-]+")
ALLOWED_HINTS = ("obsidian", "phantom", "gold", "ivory", "mist", "violet")


def scan(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="replace")
    findings = []
    for i, line in enumerate(text.splitlines(), 1):
        if "var(--" in line:
            continue
        for m in HEX.finditer(line):
            findings.append(
                {
                    "file": str(path),
                    "line": i,
                    "hex": m.group(0),
                    "guidance": "Prefer dressing-kit CSS variables when on Magickqal/Felon Luv surfaces.",
                }
            )
    return findings


def main() -> int:
    p = argparse.ArgumentParser(description="Token Lint")
    p.add_argument("paths", nargs="+", type=Path)
    args = p.parse_args()
    findings: list[dict] = []
    for path in args.paths:
        if path.is_dir():
            for f in path.rglob("*"):
                if f.suffix.lower() in {".css", ".html", ".scss"}:
                    findings.extend(scan(f))
        elif path.is_file():
            findings.extend(scan(path))
    print(json.dumps({"count": len(findings), "findings": findings[:200]}, indent=2))
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
