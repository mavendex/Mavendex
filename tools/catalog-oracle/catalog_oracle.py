#!/usr/bin/env python3
"""Catalog Oracle — validate and query the Mavendex forge manifest."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "catalog" / "manifest.json"
KINDS = {"core", "skill", "addon", "tool", "plugin", "command", "agent", "rule"}


def load() -> dict:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def validate(data: dict) -> list[str]:
    errors: list[str] = []
    arts = data.get("artifacts")
    if not isinstance(arts, list):
        return ["artifacts must be a list"]
    seen: set[str] = set()
    for i, a in enumerate(arts):
        prefix = f"artifacts[{i}]"
        if not isinstance(a, dict):
            errors.append(f"{prefix}: must be object")
            continue
        for key in ("id", "kind", "path"):
            if key not in a:
                errors.append(f"{prefix}: missing {key}")
        aid = a.get("id")
        if aid in seen:
            errors.append(f"duplicate id: {aid}")
        seen.add(aid)
        kind = a.get("kind")
        if kind and kind not in KINDS:
            errors.append(f"{prefix}: unknown kind {kind}")
        path = a.get("path")
        if path:
            p = ROOT / path
            if not p.exists():
                errors.append(f"{prefix}: missing file {path}")
        if kind == "skill" and path:
            text = (ROOT / path).read_text(encoding="utf-8") if (ROOT / path).exists() else ""
            if "description:" not in text:
                errors.append(f"{prefix}: skill missing description frontmatter")
            if f"name: {aid}" not in text and f"name: {aid}" not in text.replace('"', ""):
                # soft check
                if f"name: {aid}" not in text:
                    errors.append(f"{prefix}: skill name frontmatter should match id {aid}")
    return errors


def cmd_validate(_: argparse.Namespace) -> int:
    errs = validate(load())
    if errs:
        print(json.dumps({"ok": False, "errors": errs}, indent=2))
        return 1
    print(json.dumps({"ok": True, "count": len(load()["artifacts"])}, indent=2))
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    arts = load()["artifacts"]
    if args.kind:
        arts = [a for a in arts if a.get("kind") == args.kind]
    if args.query:
        q = args.query.lower()
        arts = [
            a
            for a in arts
            if q in json.dumps(a).lower()
        ]
    print(json.dumps(arts, indent=2))
    return 0


def cmd_get(args: argparse.Namespace) -> int:
    for a in load()["artifacts"]:
        if a.get("id") == args.id:
            print(json.dumps(a, indent=2))
            return 0
    print(json.dumps({"error": "not_found", "id": args.id}), file=sys.stderr)
    return 1


def main() -> int:
    p = argparse.ArgumentParser(description="Catalog Oracle")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate").set_defaults(func=cmd_validate)
    lp = sub.add_parser("list")
    lp.add_argument("--kind")
    lp.add_argument("-q", "--query")
    lp.set_defaults(func=cmd_list)
    gp = sub.add_parser("get")
    gp.add_argument("id")
    gp.set_defaults(func=cmd_get)
    args = p.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
