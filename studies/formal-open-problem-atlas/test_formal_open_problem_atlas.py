"""Unit tests and must-fail controls for Formal Open-Problem Atlas.

The live Lean axiom-profile test requires `lake build` to have been run first
in `lean/` (the documented verification order).
"""

from __future__ import annotations

import contextlib
import io
import json
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from verify_atlas import (
    AXIOM_ALLOWLIST,
    EXPECTED_THEOREMS,
    check_lean_axioms,
    check_zero_floats,
    main,
    normalize_atlas_graph,
    propagate_retractions,
    resolve_alias_canonical,
    tarjan_biconnectivity,
)


class TestFormalOpenProblemAtlas(unittest.TestCase):
    def test_zero_floats(self) -> None:
        files = check_zero_floats()
        self.assertIn("verify_atlas.py", files)

    def test_alias_and_biconnectivity(self) -> None:
        alias = {"n1_old": "n1"}
        self.assertEqual(resolve_alias_canonical("n1_old", alias), "n1")
        norm = normalize_atlas_graph(
            ["n1", "n2", "n3"],
            [("n1_old", "n2"), ("n2", "n3"), ("n3", "n1")],
            alias,
        )
        self.assertEqual(norm["dedup_edge_count"], 3)
        topo = tarjan_biconnectivity(norm["nodes"], norm["edges"])  # type: ignore[arg-type]
        self.assertTrue(topo["is_biconnected"])
        self.assertEqual(topo["bridges"], [])
        self.assertEqual(topo["articulation_points"], [])

    def test_bridge_and_retraction(self) -> None:
        topo = tarjan_biconnectivity(
            ["a", "b", "c", "d"],
            [("a", "b"), ("b", "c"), ("c", "d"), ("b", "d")],
        )
        self.assertFalse(topo["is_biconnected"])
        self.assertEqual(topo["bridges"], [("a", "b")])
        self.assertEqual(topo["articulation_points"], ["b"])

        retr = propagate_retractions(
            {"r": "QUARANTINED", "m": "PROVED", "l": "PROVED", "ok": "OPEN"},
            {"r": [], "m": ["r"], "l": ["m"], "ok": []},
        )
        self.assertEqual(retr["effective_status"]["l"], "COMPROMISED")
        self.assertEqual(retr["effective_status"]["ok"], "OPEN")

    def test_must_fail_controls(self) -> None:
        with self.assertRaises(ValueError):
            resolve_alias_canonical("a", {"a": "b", "b": "a"})
        with self.assertRaises(ValueError):
            tarjan_biconnectivity([], [])
        with self.assertRaises(ValueError):
            propagate_retractions({"x": "INVALID"}, {"x": []})


def _fake_report(lines: list[str]) -> subprocess.CompletedProcess:
    return subprocess.CompletedProcess(args=[], returncode=0, stdout="\n".join(lines), stderr="")


def _clean_lines() -> list[str]:
    return [f"'{t}' depends on axioms: [propext, Quot.sound]" for t in EXPECTED_THEOREMS]


class TestLeanAxiomProfile(unittest.TestCase):
    def test_missing_lake_fails_closed(self) -> None:
        with mock.patch("verify_atlas.shutil.which", return_value=None):
            with self.assertRaises(RuntimeError):
                check_lean_axioms()
            with self.assertRaises(RuntimeError):
                main([])

    def test_missing_lake_static_only_opt_in(self) -> None:
        with mock.patch("verify_atlas.shutil.which", return_value=None):
            info = check_lean_axioms(allow_no_lean=True)
        self.assertFalse(info["lean_checked"])
        self.assertEqual(info["mode"], "static_only")

    def test_main_static_only_never_claims_pass(self) -> None:
        buf = io.StringIO()
        with mock.patch("verify_atlas.shutil.which", return_value=None):
            with contextlib.redirect_stdout(buf):
                rc = main(["--allow-no-lean"])
        self.assertEqual(rc, 0)
        summary = json.loads(buf.getvalue())
        self.assertEqual(summary["mode"], "static_only")
        self.assertFalse(summary["overall_pass"])
        self.assertFalse(summary["lean"]["lean_checked"])
        self.assertTrue(summary["static_checks_pass"])

    def test_clean_reports_pass_allowlist(self) -> None:
        lines = _clean_lines()
        lines[0] = f"'{EXPECTED_THEOREMS[0]}' does not depend on any axioms"
        with mock.patch("verify_atlas.shutil.which", return_value="lake"):
            with mock.patch("verify_atlas.subprocess.run", return_value=_fake_report(lines)):
                info = check_lean_axioms()
        self.assertTrue(info["lean_checked"])
        self.assertEqual(info["theorems_checked"], len(EXPECTED_THEOREMS))
        self.assertEqual(info["axiom_allowlist"], sorted(AXIOM_ALLOWLIST))

    def test_unknown_axiom_rejected(self) -> None:
        lines = _clean_lines()
        lines[0] = f"'{EXPECTED_THEOREMS[0]}' depends on axioms: [propext, badAxiom]"
        with mock.patch("verify_atlas.shutil.which", return_value="lake"):
            with mock.patch("verify_atlas.subprocess.run", return_value=_fake_report(lines)):
                with self.assertRaises(RuntimeError):
                    check_lean_axioms()

    def test_forbidden_axiom_rejected(self) -> None:
        lines = _clean_lines()
        lines[0] = f"'{EXPECTED_THEOREMS[0]}' depends on axioms: [propext, Classical.choice]"
        with mock.patch("verify_atlas.shutil.which", return_value="lake"):
            with mock.patch("verify_atlas.subprocess.run", return_value=_fake_report(lines)):
                with self.assertRaises(RuntimeError):
                    check_lean_axioms()

    def test_missing_theorem_report_rejected(self) -> None:
        with mock.patch("verify_atlas.shutil.which", return_value="lake"):
            with mock.patch("verify_atlas.subprocess.run", return_value=_fake_report(_clean_lines()[:-1])):
                with self.assertRaises(RuntimeError):
                    check_lean_axioms()

    def test_unexpected_theorem_report_rejected(self) -> None:
        lines = _clean_lines() + ["'FormalAtlas.AtlasGraph.extra' depends on axioms: [propext]"]
        with mock.patch("verify_atlas.shutil.which", return_value="lake"):
            with mock.patch("verify_atlas.subprocess.run", return_value=_fake_report(lines)):
                with self.assertRaises(RuntimeError):
                    check_lean_axioms()

    def test_live_lean_axiom_profile(self) -> None:
        info = check_lean_axioms()
        self.assertTrue(info["lean_checked"])
        self.assertEqual(info["mode"], "full")
        self.assertEqual(info["theorems_checked"], 17)
        self.assertEqual(info["classical_choice"], 0)
        self.assertEqual(info["sorry_ax"], 0)


if __name__ == "__main__":
    unittest.main()
