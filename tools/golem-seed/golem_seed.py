#!/usr/bin/env python3
"""Golem Seed — scaffold a new forge artifact skeleton."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def kebab(s: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s.strip().lower())
    return re.sub(r"-+", "-", s).strip("-")


def seed_skill(aid: str, description: str) -> Path:
    path = ROOT / "skills" / aid / "SKILL.md"
    if path.exists():
        raise SystemExit(json.dumps({"error": "exists", "path": str(path)}))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"""---
name: {aid}
description: >-
  {description}
metadata:
  forge: mavendex
  kind: skill
---

# {aid.replace('-', ' ').title()}

## When to use

- TODO: triggers

## Instructions

1. TODO: step one
2. TODO: step two
3. Register in catalog/manifest.json via Catalog Oracle after filling.
""",
        encoding="utf-8",
    )
    return path


def seed_core(aid: str, mythic: str, plain: str) -> Path:
    path = ROOT / "cores" / aid / "CORE.md"
    if path.exists():
        raise SystemExit(json.dumps({"error": "exists", "path": str(path)}))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"""---
id: {aid}
mythic: {mythic}
plain: {plain}
kind: core
safety: defensive-friendly
---

# {mythic} ({plain})

> TODO: essence

**Lineage:** TODO

## Practices

1. TODO
2. TODO
3. TODO
4. TODO
""",
        encoding="utf-8",
    )
    return path


def seed_addon(aid: str, mythic: str, plain: str, parent: str) -> Path:
    path = ROOT / "addons" / aid / "ADDON.md"
    if path.exists():
        raise SystemExit(json.dumps({"error": "exists", "path": str(path)}))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"""---
id: {aid}
mythic: {mythic}
plain: {plain}
kind: addon
parent_cores: [{parent}]
---

# {mythic} ({plain})

> TODO: essence

## Parent cores

- `{parent}`

## Hooks (apply after parent core)

- TODO
""",
        encoding="utf-8",
    )
    return path


def main() -> int:
    p = argparse.ArgumentParser(description="Golem Seed")
    p.add_argument("kind", choices=["skill", "core", "addon"])
    p.add_argument("name")
    p.add_argument("--description", default="TODO: describe when an agent should use this.")
    p.add_argument("--mythic")
    p.add_argument("--plain")
    p.add_argument("--parent", default="hermetic-compiler")
    args = p.parse_args()
    aid = kebab(args.name)
    if args.kind == "skill":
        path = seed_skill(aid, args.description)
    elif args.kind == "core":
        path = seed_core(
            aid,
            args.mythic or aid.replace("-", " ").title(),
            args.plain or aid,
        )
    else:
        path = seed_addon(
            aid,
            args.mythic or aid.replace("-", " ").title(),
            args.plain or aid,
            args.parent,
        )
    print(json.dumps({"ok": True, "id": aid, "path": str(path.relative_to(ROOT))}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
