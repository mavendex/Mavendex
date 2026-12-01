#!/usr/bin/env python3
"""Babel Graph — naive missing-key detector across JSON locale files."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def flatten(obj, prefix=""):
    out = set()
    if isinstance(obj, dict):
        for k, v in obj.items():
            key = f"{prefix}.{k}" if prefix else str(k)
            out |= flatten(v, key)
    else:
        out.add(prefix)
    return out


def main() -> int:
    p = argparse.ArgumentParser(description="Babel Graph")
    p.add_argument("locales_dir", type=Path, help="dir of locale JSON files")
    p.add_argument("--source", default="en", help="source locale stem")
    args = p.parse_args()
    files = sorted(args.locales_dir.glob("*.json"))
    if not files:
        print(json.dumps({"error": "no_json_locales"}))
        return 1
    tables = {f.stem: flatten(json.loads(f.read_text(encoding="utf-8"))) for f in files}
    source = tables.get(args.source) or next(iter(tables.values()))
    missing = {
        loc: sorted(source - keys)
        for loc, keys in tables.items()
        if loc != args.source and (source - keys)
    }
    print(
        json.dumps(
            {
                "source": args.source if args.source in tables else next(iter(tables)),
                "locales": list(tables),
                "missing": missing,
                "ok": not missing,
                "practice": "Fail on missing critical edges; document source locale of truth.",
            },
            indent=2,
        )
    )
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
