#!/usr/bin/env python3
"""World Tree Map — sketch multi-repo roots under a workspace."""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path


def git_info(root: Path) -> dict | None:
    if not (root / ".git").exists():
        return None
    def run(cmd: list[str]) -> str:
        try:
            return subprocess.check_output(cmd, cwd=root, text=True, stderr=subprocess.DEVNULL).strip()
        except subprocess.CalledProcessError:
            return ""
    return {
        "path": str(root.resolve()),
        "branch": run(["git", "rev-parse", "--abbrev-ref", "HEAD"]),
        "remote": run(["git", "config", "--get", "remote.origin.url"]),
        "dirty": bool(run(["git", "status", "--porcelain"])),
    }


def main() -> int:
    p = argparse.ArgumentParser(description="World Tree Map")
    p.add_argument("workspace", type=Path, nargs="?", default=Path("."))
    p.add_argument("--depth", type=int, default=2)
    args = p.parse_args()
    ws = args.workspace.resolve()
    roots = []
    # self
    info = git_info(ws)
    if info:
        roots.append(info)
    # children
    if args.depth >= 1:
        for child in sorted(ws.iterdir()):
            if child.is_dir() and not child.name.startswith("."):
                info = git_info(child)
                if info:
                    roots.append(info)
                if args.depth >= 2:
                    for grand in sorted(child.iterdir()):
                        if grand.is_dir() and not grand.name.startswith("."):
                            info = git_info(grand)
                            if info:
                                roots.append(info)
    # dedupe by path
    seen = set()
    uniq = []
    for r in roots:
        if r["path"] not in seen:
            seen.add(r["path"])
            uniq.append(r)
    print(
        json.dumps(
            {
                "workspace": str(ws),
                "roots": uniq,
                "practice": "Declare which root receives the change before editing.",
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
