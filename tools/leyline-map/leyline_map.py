#!/usr/bin/env python3
"""Leyline Map — best-effort import/require sketch for a file or directory."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

IMPORT_RES = [
    re.compile(r"^\s*import\s+(?:.+\s+from\s+)?['\"]([^'\"]+)['\"]", re.M),
    re.compile(r"^\s*from\s+(\S+)\s+import\s+", re.M),
    re.compile(r"^\s*require\(['\"]([^'\"]+)['\"]\)", re.M),
    re.compile(r"^\s*use\s+([A-Za-z0-9_:]+)", re.M),
]


def scan_file(path: Path) -> list[str]:
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    found: list[str] = []
    for rx in IMPORT_RES:
        found.extend(rx.findall(text))
    return sorted(set(found))


def main() -> int:
    p = argparse.ArgumentParser(description="Leyline Map")
    p.add_argument("path", type=Path)
    p.add_argument("--limit", type=int, default=50)
    args = p.parse_args()
    target = args.path
    files: list[Path]
    if target.is_dir():
        files = [f for f in target.rglob("*") if f.suffix in {".py", ".js", ".ts", ".tsx", ".rb", ".go"}]
    else:
        files = [target]
    nodes = []
    for f in files[: args.limit]:
        edges = scan_file(f)
        if edges:
            nodes.append({"file": str(f), "imports": edges})
    print(
        json.dumps(
            {
                "root": str(target),
                "nodes": nodes,
                "practice": "Reuse existing helpers; cut new paths only when leylines cannot carry the load.",
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
