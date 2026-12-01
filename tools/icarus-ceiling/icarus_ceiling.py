#!/usr/bin/env python3
"""Icarus Ceiling — fail when file size (lines) exceeds wax budget."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def check(path: Path, max_lines: int) -> dict:
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as e:
        return {"path": str(path), "error": str(e), "melted": False}
    n = len(lines)
    return {
        "path": str(path),
        "lines": n,
        "ceiling": max_lines,
        "melted": n > max_lines,
        "over_by": max(0, n - max_lines),
    }


def main() -> int:
    p = argparse.ArgumentParser(description="Icarus Ceiling")
    p.add_argument("paths", nargs="+", type=Path)
    p.add_argument("--max-lines", type=int, default=400)
    args = p.parse_args()
    results = [check(path, args.max_lines) for path in args.paths]
    melted = [r for r in results if r.get("melted")]
    print(
        json.dumps(
            {
                "ok": not melted,
                "results": results,
                "melted_count": len(melted),
                "practice": "Split or extract when wings melt; avoid drive-by melts.",
            },
            indent=2,
        )
    )
    return 1 if melted else 0


if __name__ == "__main__":
    raise SystemExit(main())
