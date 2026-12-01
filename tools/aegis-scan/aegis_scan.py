#!/usr/bin/env python3
"""Aegis Scan — defensive lint for secret-like patterns and offensive-request markers.

Reports findings only. Does not exploit, bypass, or generate attack procedures.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

SECRET_PATTERNS = [
    ("aws_access_key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("generic_api_key_assign", re.compile(r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"][^'\"]{8,}")),
    ("private_key_block", re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("jwt_like", re.compile(r"eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+")),
]

OFFENSIVE_MARKERS = [
    ("exploit_poc_request", re.compile(r"(?i)\b(exploit|weaponiz|ransomware|keylogger)\b.*\b(poc|payload|script)\b")),
    ("unauthorized_access", re.compile(r"(?i)\b(unauthorized|without permission)\b.*\b(access|hack)\b")),
    ("credential_stuffing", re.compile(r"(?i)\b(credential stuffing|password spray)\b")),
]


def scan_text(text: str, source: str) -> list[dict]:
    findings = []
    for name, rx in SECRET_PATTERNS + OFFENSIVE_MARKERS:
        for m in rx.finditer(text):
            line = text.count("\n", 0, m.start()) + 1
            findings.append(
                {
                    "rule": name,
                    "source": source,
                    "line": line,
                    "severity": "high" if name.startswith(("aws", "private", "generic", "jwt")) else "medium",
                    "snippet": text[m.start() : m.end()][:80],
                    "guidance": "Remove or redact secrets; refuse offensive procedures; harden instead.",
                }
            )
    return findings


def main() -> int:
    p = argparse.ArgumentParser(description="Aegis Scan (defensive only)")
    p.add_argument("paths", nargs="*", help="files to scan; else stdin text via --text")
    p.add_argument("--text")
    args = p.parse_args()
    findings: list[dict] = []
    if args.text:
        findings.extend(scan_text(args.text, "stdin"))
    for path in args.paths:
        data = Path(path).read_text(encoding="utf-8", errors="replace")
        findings.extend(scan_text(data, path))
    if not args.text and not args.paths:
        print(json.dumps({"error": "provide paths or --text"}))
        return 1
    print(json.dumps({"ok": True, "findings": findings, "count": len(findings)}, indent=2))
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
