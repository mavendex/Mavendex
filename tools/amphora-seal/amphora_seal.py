#!/usr/bin/env python3
"""Amphora Seal — seal mid-task memory into a structured handoff vessel."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone


def seal(args: argparse.Namespace) -> dict:
    return {
        "vessel": "memory-amphora",
        "sealed_at": datetime.now(timezone.utc).isoformat(),
        "goal": args.goal,
        "done": [x for x in (args.done or [])],
        "not_done": [x for x in (args.not_done or [])],
        "key_paths": [x for x in (args.path or [])],
        "commands": [x for x in (args.command or [])],
        "landmines": [x for x in (args.landmine or [])],
        "next_action": args.next or "",
        "practice": "On resume, drink the amphora before exploring anew. No secrets in the seal.",
    }


def main() -> int:
    p = argparse.ArgumentParser(description="Amphora Seal")
    p.add_argument("--goal", required=True)
    p.add_argument("--done", action="append", default=[])
    p.add_argument("--not-done", action="append", default=[])
    p.add_argument("--path", action="append", default=[])
    p.add_argument("--command", action="append", default=[])
    p.add_argument("--landmine", action="append", default=[])
    p.add_argument("--next", default="")
    args = p.parse_args()
    print(json.dumps(seal(args), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
