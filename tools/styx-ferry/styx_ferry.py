#!/usr/bin/env python3
"""Styx Ferry — redact secret-like patterns from text before export."""

from __future__ import annotations

import argparse
import json
import re
import sys

PATTERNS = [
    (re.compile(r"AKIA[0-9A-Z]{16}"), "[REDACTED_AWS_KEY]"),
    (re.compile(r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"][^'\"]+['\"]"), r"\1=[REDACTED]"),
    (re.compile(r"eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+"), "[REDACTED_JWT]"),
    (re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "[REDACTED_EMAIL]"),
]


def redact(text: str) -> tuple[str, int]:
    n = 0
    out = text
    for rx, repl in PATTERNS:
        out, c = rx.subn(repl, out)
        n += c
    return out, n


def main() -> int:
    p = argparse.ArgumentParser(description="Styx Ferry")
    p.add_argument("--text")
    p.add_argument("--in-file", type=argparse.FileType("r"))
    p.add_argument("--meta-only", action="store_true", help="print JSON meta, not cargo")
    args = p.parse_args()
    if args.in_file:
        text = args.in_file.read()
    elif args.text is not None:
        text = args.text
    else:
        text = sys.stdin.read()
    redacted, n = redact(text)
    meta = {
        "redactions": n,
        "ok": True,
        "practice": "Pay the redaction coin before the ferry leaves; prefer synthetic fixtures.",
    }
    if args.meta_only:
        print(json.dumps(meta, indent=2))
    else:
        print(json.dumps({**meta, "cargo": redacted}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
