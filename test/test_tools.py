#!/usr/bin/env python3
"""Smoke tests for forge tools."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable


def run(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, capture_output=True, text=True, cwd=ROOT)


class ForgeToolsTest(unittest.TestCase):
    def test_catalog_validate(self) -> None:
        p = run([PY, "tools/catalog-oracle/catalog_oracle.py", "validate"])
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        data = json.loads(p.stdout)
        self.assertTrue(data["ok"])
        self.assertGreaterEqual(data["count"], 50)

    def test_sigil_forge(self) -> None:
        p = run([PY, "tools/sigil-forge/sigil_forge.py", "test", "-n", "2", "--seed", "1"])
        self.assertEqual(p.returncode, 0, p.stderr)
        data = json.loads(p.stdout)
        self.assertEqual(len(data["sigils"]), 2)

    def test_essence_still(self) -> None:
        p = run([PY, "tools/essence-still/essence_still.py", "Need a forge. Do not add exploits. Done when tests pass."])
        self.assertEqual(p.returncode, 0)
        data = json.loads(p.stdout)
        self.assertTrue(data["goal"])

    def test_mirror_diff_equal(self) -> None:
        p = run([PY, "tools/mirror-diff/mirror_diff.py", "--expected", "a", "--actual", "a"])
        self.assertEqual(p.returncode, 0)
        self.assertTrue(json.loads(p.stdout)["equal"])

    def test_aegis_clean(self) -> None:
        p = run([PY, "tools/aegis-scan/aegis_scan.py", "--text", "hello hall"])
        self.assertEqual(p.returncode, 0)

    def test_wyrd_graph(self) -> None:
        p = run([PY, "tools/wyrd-graph/wyrd_graph.py", "- missing auth\n- empty input\n- clock skew"])
        self.assertEqual(p.returncode, 0, p.stderr)
        data = json.loads(p.stdout)
        self.assertGreaterEqual(len(data["nodes"]), 3)

    def test_amphora_seal(self) -> None:
        p = run(
            [
                PY,
                "tools/amphora-seal/amphora_seal.py",
                "--goal",
                "forge wave",
                "--done",
                "catalog",
                "--next",
                "push",
            ]
        )
        self.assertEqual(p.returncode, 0)
        self.assertEqual(json.loads(p.stdout)["goal"], "forge wave")

    def test_world_tree(self) -> None:
        p = run([PY, "tools/world-tree/world_tree.py", str(ROOT), "--depth", "0"])
        self.assertEqual(p.returncode, 0)
        self.assertIn("roots", json.loads(p.stdout))

    def test_claim_concord_unproven(self) -> None:
        p = run([PY, "tools/claim-concord/claim_concord.py", "Implemented a forge"])
        self.assertEqual(p.returncode, 1)
        self.assertFalse(json.loads(p.stdout)["ok"])

    def test_janus_route(self) -> None:
        p = run([PY, "tools/janus-route/janus_route.py", "fix a typo in README"])
        self.assertEqual(p.returncode, 0)
        self.assertEqual(json.loads(p.stdout)["route"], "cheap")

    def test_dragon_ledger(self) -> None:
        book = ROOT / ".forge" / "test-ledger.json"
        if book.exists():
            book.unlink()
        p = run(
            [PY, "tools/dragon-ledger/dragon_ledger.py", "--book", str(book), "init", "--budget", "2"]
        )
        self.assertEqual(p.returncode, 0)
        p = run(
            [
                PY,
                "tools/dragon-ledger/dragon_ledger.py",
                "--book",
                str(book),
                "spend",
                "--amount",
                "2",
                "--note",
                "test",
            ]
        )
        self.assertEqual(p.returncode, 1)
        self.assertTrue(json.loads(p.stdout)["stopped"])

    def test_styx_ferry(self) -> None:
        p = run(
            [
                PY,
                "tools/styx-ferry/styx_ferry.py",
                "--text",
                "api_key='supersecretvalue123'",
                "--meta-only",
            ]
        )
        self.assertEqual(p.returncode, 0)
        self.assertGreaterEqual(json.loads(p.stdout)["redactions"], 1)

    def test_icarus_ceiling_ok(self) -> None:
        p = run(
            [
                PY,
                "tools/icarus-ceiling/icarus_ceiling.py",
                str(ROOT / "LICENSE"),
                "--max-lines",
                "500",
            ]
        )
        self.assertEqual(p.returncode, 0)


if __name__ == "__main__":
    unittest.main()
