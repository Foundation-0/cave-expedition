"""Unit tests and must-fail controls for Formal Open-Problem Atlas."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from verify_atlas import (
    check_zero_floats,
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


if __name__ == "__main__":
    unittest.main()
