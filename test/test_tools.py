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


if __name__ == "__main__":
    unittest.main()
