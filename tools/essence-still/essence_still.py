#!/usr/bin/env python3
"""Essence Still — distill free text into quintessence JSON."""

from __future__ import annotations

import argparse
import json
import re
import sys


GOAL_HINTS = re.compile(r"\b(want|need|goal|should|must|please|build|fix|create|add)\b", re.I)
NONGOAL_HINTS = re.compile(r"\b(don't|do not|not|avoid|except|without|non-goal|out of scope)\b", re.I)
CONSTRAINT_HINTS = re.compile(r"\b(must|cannot|can't|only|within|before|after|never|always|constraint)\b", re.I)
SUCCESS_HINTS = re.compile(r"\b(done when|success|pass|verify|test|prove|accept)\b", re.I)


def sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+|\n+", text.strip())
    return [p.strip(" -•\t") for p in parts if p.strip()]


def bucket(text: str) -> dict:
    sents = sentences(text)
    goals, non_goals, constraints, success = [], [], [], []
    other = []
    for s in sents:
        if NONGOAL_HINTS.search(s) and not SUCCESS_HINTS.search(s):
            non_goals.append(s)
        elif SUCCESS_HINTS.search(s):
            success.append(s)
        elif CONSTRAINT_HINTS.search(s):
            constraints.append(s)
        elif GOAL_HINTS.search(s):
            goals.append(s)
        else:
            other.append(s)
    if not goals and sents:
        goals = [sents[0]]
    return {
        "goal": goals[:3],
        "non_goals": non_goals[:5],
        "constraints": constraints[:5],
        "success_signal": success[:3] or ["Runnable proof or passing focused test"],
        "residue": other[:5],
        "quintessence": goals[0] if goals else "",
    }


def main() -> int:
    p = argparse.ArgumentParser(description="Essence Still")
    p.add_argument("text", nargs="?", help="brief text; else read stdin")
    args = p.parse_args()
    text = args.text if args.text else sys.stdin.read()
    if not text.strip():
        print(json.dumps({"error": "empty_input"}))
        return 1
    print(json.dumps(bucket(text), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
