#!/usr/bin/env python3
"""Sigil Forge — collide ancient + futuristic names for AI artifacts."""

from __future__ import annotations

import argparse
import json
import random
import re

ANCIENT = [
    "Hermetic", "Akashic", "Ouroboros", "Aegis", "Leyline", "Scrying",
    "Prometheus", "Sophia", "Mercurius", "Mnemosyne", "Phoenix", "Golem",
    "Oracle", "Rune", "Sigil", "Quintessence", "Trismegistus", "Chronos",
    "Void", "Salt", "Candle", "Echo", "Null", "Aether", "Daemon", "Seraph",
    "Labyrinth", "Obsidian", "Candelabra", "Phantom", "Velvet", "Astral",
    "Thoth", "Isis", "Baphomet", "Enochian", "Kabbalah", "Alchemy",
    "Yggdrasil", "Mimir", "Norns", "Bifrost", "Valkyrie", "Raven",
]

FUTURE = [
    "Compiler", "Index", "Router", "Kernel", "Lattice", "Protocol",
    "Synthesizer", "Cartographer", "Refiner", "Engine", "Mesh", "Graph",
    "Orchestrator", "Runtime", "Scheduler", "Evaluator", "Retriever",
    "Encoder", "Decoder", "Gateway", "Bus", "Cache", "Watcher", "Guardian",
    "Forge", "Loom", "Still", "Mirror", "Beacon", "Relay", "Fabric",
    "Hypervisor", "Autopilot", "Neural", "Quantum", "Holographic", "Plasma",
]

PLAIN_VERBS = [
    "validate", "distill", "route", "scaffold", "review", "trace",
    "diff", "index", "harden", "synthesize", "handoff", "lint",
]


def kebab(s: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s.strip())
    return re.sub(r"-+", "-", s).strip("-").lower()


def forge(seed: str | None, n: int) -> list[dict]:
    rng = random.Random(seed)
    out = []
    for i in range(n):
        a = rng.choice(ANCIENT)
        f = rng.choice(FUTURE)
        mythic = f"{a} {f}"
        plain = f"{rng.choice(PLAIN_VERBS).title()} {f}"
        collision = f"{a}-{f}"
        out.append(
            {
                "mythic": mythic,
                "plain": plain,
                "id": kebab(collision),
                "lineage": f"{a} × {f}",
                "candidates_rank": i + 1,
            }
        )
    return out


def main() -> int:
    p = argparse.ArgumentParser(description="Sigil Forge")
    p.add_argument("theme", nargs="?", default="", help="optional theme hint")
    p.add_argument("-n", type=int, default=5)
    p.add_argument("--seed")
    args = p.parse_args()
    seed = args.seed or (args.theme or None)
    results = forge(seed, args.n)
    if args.theme:
        for r in results:
            r["theme_hint"] = args.theme
    print(json.dumps({"sigils": results}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
