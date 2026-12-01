#!/usr/bin/env python3
"""Dragon Ledger — coarse attention budget tracker with hard stop signal."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def load(path: Path) -> dict:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"budget": 0, "spent": 0, "entries": [], "stopped": False}


def save(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    p = argparse.ArgumentParser(description="Dragon Ledger")
    p.add_argument("--book", type=Path, default=Path(".forge/dragon-ledger.json"))
    sub = p.add_subparsers(dest="cmd", required=True)

    init = sub.add_parser("init")
    init.add_argument("--budget", type=int, required=True)

    spend = sub.add_parser("spend")
    spend.add_argument("--amount", type=int, default=1)
    spend.add_argument("--note", default="")

    sub.add_parser("status")

    args = p.parse_args()
    data = load(args.book)

    if args.cmd == "init":
        data = {"budget": args.budget, "spent": 0, "entries": [], "stopped": False}
        save(args.book, data)
        print(json.dumps({"ok": True, **data}, indent=2))
        return 0

    if args.cmd == "spend":
        if data.get("budget", 0) <= 0:
            print(json.dumps({"error": "ledger_uninitialized"}))
            return 1
        data["spent"] = int(data.get("spent", 0)) + args.amount
        data["entries"].append({"amount": args.amount, "note": args.note})
        data["stopped"] = data["spent"] >= data["budget"]
        save(args.book, data)
        print(
            json.dumps(
                {
                    "ok": not data["stopped"],
                    "spent": data["spent"],
                    "budget": data["budget"],
                    "remaining": max(0, data["budget"] - data["spent"]),
                    "stopped": data["stopped"],
                    "practice": "Hard-stop and summarize when the gate hits.",
                },
                indent=2,
            )
        )
        return 1 if data["stopped"] else 0

    # status
    print(json.dumps(data, indent=2))
    return 1 if data.get("stopped") else 0


if __name__ == "__main__":
    raise SystemExit(main())
