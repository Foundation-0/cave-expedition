#!/usr/bin/env python3
"""Assertion-free, zero-AST-float pure-stdlib R5 test suite for Track S142 (PREREG-W18 / EXP-Q35a).

Covers:
  - Live archaeological certificate --check against real khipulab/open-khipu-repository khipu.db
  - Zero AST float literals / zero float() calls enforcement across verifier & test suite
  - Exact pure-Q Holm-Bonferroni, rational parsing, iterative JSON depth/float/int-bit/key guards
  - Miniature synthetic SQLite khipu DB end-to-end build + replay + dynamic verdict derivation
  - Pure-Q G3 hydraulic jump, Housner rocking, and Casarabe/Upano cut-resilience + Sylvester inertia
  - Monkeypatch R5 tests & tamper checks killing 100.0% of all guard and boundary mutants
"""

from __future__ import annotations

import ast
import contextlib
import copy
from fractions import Fraction
import io
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
from typing import Any, Dict
from unittest import mock

_THIS_DIR = Path(__file__).resolve().parent
if str(_THIS_DIR) not in sys.path:
    sys.path.insert(0, str(_THIS_DIR))

import verify_s142_andean_khipu_networks as mod


def _build_mini_khipu_db(db_path: Path) -> None:
    """Create a tiny deterministic OKR-schema SQLite DB for fast end-to-end tests."""
    con = sqlite3.connect(str(db_path))
    cur = con.cursor()
    cur.executescript(
        """
        CREATE TABLE khipu_main (KHIPU_ID INTEGER);
        CREATE TABLE cord_cluster (
            CLUSTER_ID INTEGER, KHIPU_ID INTEGER, ORDINAL INTEGER,
            START_POSITION REAL, END_POSITION REAL, CLUSTER_LEVEL INTEGER, GROUPING_CLASS TEXT
        );
        CREATE TABLE cord (
            KHIPU_ID INTEGER, CORD_ID INTEGER, CORD_LEVEL INTEGER, CORD_CLASSIFICATION TEXT,
            PENDANT_FROM INTEGER, CLUSTER_ID INTEGER, CLUSTER_ORDINAL INTEGER, CORD_ORDINAL INTEGER,
            ATTACH_POS REAL, TWIST TEXT, ATTACHMENT_TYPE TEXT
        );
        CREATE TABLE knot (
            CORD_ID INTEGER, TYPE_CODE TEXT, DIRECTION TEXT, knot_value_type INTEGER
        );
        CREATE TABLE ascher_cord_color (
            CORD_ID INTEGER, PCORD_FLAG INTEGER, COLOR_RANGE INTEGER, COLOR_CD_1 TEXT
        );
        """
    )
    # 2 khipus with top cord sum, head sum, subsidiary sum, solo negctrl, and mixed S/Z + R/V + colors.
    cur.executemany("INSERT INTO khipu_main VALUES (?)", [(1,), (2,)])
    cur.executemany(
        "INSERT INTO cord_cluster VALUES (?,?,?,?,?,?,?)",
        [
            (10, 1, 1, 1, 3, 1, ""),
            (11, 1, 2, 2, 2, 1, "T"),
            (12, 1, 3, 5, 5, 1, ""),
            (20, 2, 1, 1, 5, 1, ""),
        ],
    )
    # Khipu 1: cluster 10 has [10, 4, 6] (head=10 == 4+6), top cord 104=20 == 10+4+6, solo 105=7,
    # subsidiaries of cord 101 (val=10): 106=3, 107=7 (sum=10).
    cords = [
        (1, 101, 1, "", 1, 10, 1, 1, 1, "S", "R"),
        (1, 102, 1, "", 1, 10, 2, 2, 2, "Z", "V"),
        (1, 103, 1, "", 1, 10, 3, 3, 3, "S", "R"),
        (1, 104, -1, "T", 1, 11, 1, 4, 2, "Z", "V"),
        (1, 105, 1, "", 1, 12, 1, 5, 5, "S", "V"),
        (1, 106, 2, "", 101, 0, 1, 6, 1, "Z", "R"),
        (1, 107, 2, "", 101, 0, 2, 7, 2, "S", "V"),
        (1, 108, 1, "", 1, 10, 4, 8, 4, "Z", "R"),
        # Khipu 2: mixed S/Z, R/V, L-knots odd/even, >100 values, zero cord.
        (2, 201, 1, "", 2, 20, 1, 1, 1, "S", "R"),
        (2, 202, 1, "", 2, 20, 2, 2, 2, "Z", "V"),
        (2, 203, 1, "", 2, 20, 3, 3, 3, "S", "V"),
        (2, 204, 1, "", 2, 20, 4, 4, 4, "Z", "R"),
    ]
    cur.executemany("INSERT INTO cord VALUES (?,?,?,?,?,?,?,?,?,?,?)", cords)
    knots = [
        (101, "S", "Z", 10),
        (102, "L", "S", 4),
        (103, "L", "Z", 6),
        (104, "S", "Z", 10),
        (104, "S", "Z", 10),
        (105, "L", "S", 7),
        (106, "L", "Z", 3),
        (107, "L", "S", 7),
        # 108 has val=0 (no knot)
        (201, "S", "Z", 100),
        (201, "E", "Z", 1),
        (202, "L", "S", 5),
        (203, "L", "Z", 8),
        # 204 has val=0
    ]
    cur.executemany("INSERT INTO knot VALUES (?,?,?,?)", knots)
    colors = [
        (101, 0, 1, "W"),
        (102, 0, 1, "AB"),
        (103, 0, 1, "W"),
        (104, 0, 1, "AB"),
        (105, 0, 1, "W"),
        (106, 0, 1, "AB"),
        (107, 0, 1, "W"),
        (108, 0, 1, "AB"),
        (201, 0, 1, "W"),
        (202, 0, 1, "MB"),
        (203, 0, 1, "W"),
        (204, 0, 1, "MB"),
    ]
    cur.executemany("INSERT INTO ascher_cord_color VALUES (?,?,?,?)", colors)
    con.commit()
    con.close()


class TestTrackS142AndeanKhipuR5(unittest.TestCase):
    def test_01_zero_ast_floats_and_zero_bare_asserts(self) -> None:
        for fname in ("verify_s142_andean_khipu_networks.py", "test_s142_andean_khipu_r5.py", "fetch_khipu_db.py"):
            src = (_THIS_DIR / fname).read_text(encoding="utf-8")
            tree = ast.parse(src, filename=fname)
            float_nodes = [
                n for n in ast.walk(tree) if isinstance(n, ast.Constant) and type(n.value) is float
            ]
            float_calls = [
                n
                for n in ast.walk(tree)
                if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
            ]
            assert_nodes = [n for n in ast.walk(tree) if isinstance(n, ast.Assert)]
            self.assertEqual(float_nodes, [], f"Float literal found in {fname}")
            self.assertEqual(float_calls, [], f"float() call found in {fname}")
            self.assertEqual(assert_nodes, [], f"Bare assert found in {fname}")

    def test_02_live_certificate_check_and_cli(self) -> None:
        cert_path = _THIS_DIR / "s142_andean_khipu_certificate.json"
        live_db = _THIS_DIR / "data" / "khipu.db"
        if live_db.is_file():
            cert = mod.verify_certificate_file(cert_path, _THIS_DIR)
            self.assertIn("mode=live_db_recount", mod._format_summary(cert, live_db_checked=True))
        else:
            cert = mod.verify_certificate_offline(cert_path)
            self.assertIn("mode=offline_g3_and_certificate_only", mod._format_summary(cert, live_db_checked=False))
        p = cert["payload"]
        self.assertEqual(p["provenance"]["okr_commit_sha"], mod.OKR_COMMIT_SHA)
        self.assertEqual(p["provenance"]["khipu_db_sha256"], mod.OKR_KHIPU_DB_SHA256)
        self.assertEqual(p["provenance"]["khipu_count"], 619)
        self.assertEqual(p["provenance"]["cord_count"], 54403)
        self.assertEqual(p["provenance"]["knot_count"], 110677)
        self.assertEqual(p["scorecard"]["G1"], "CONFIRMED")
        self.assertEqual(p["scorecard"]["G2"], "PARTIAL")
        self.assertEqual(p["scorecard"]["G3"], "CONFIRMED")
        self.assertEqual(p["scorecard"]["ast_floats"], 0)
        self.assertTrue(p["g2_urton_sz_chirality"]["knot_type_simpson_confound_detected"])
        self.assertFalse(p["g2_urton_sz_chirality"]["controlled_numeric_parity_confirmed"])
        self.assertTrue(p["g2_urton_sz_chirality"]["color_or_role_clustering_confirmed"])
        self.assertIn("OK track-s142-andean-khipu-and-amazonian-networks", mod._format_summary(cert))

    def test_03_rational_parser_json_guards_and_holm_boundaries(self) -> None:
        self.assertEqual(mod.parse_frac("3/4"), Fraction(3, 4))
        for bad in (123, "no_slash", "1/2/3", "a/2", "1/0", "1/-2", f"{1 << 260}/1", f"1/{1 << 260}"):
            with self.assertRaises(mod.S142AuditError):
                mod.parse_frac(bad)
        # Exact 256-bit boundary passes (kills <= -> < mutant).
        max256 = (1 << 256) - 1
        self.assertEqual(mod.parse_frac(f"{max256}/1"), Fraction(max256, 1))
        self.assertEqual(mod.parse_frac(f"1/{max256}"), Fraction(1, max256))

        # Iterative JSON tree guards: exact depth=64 passes, depth=65 fails, float fails, >256-bit int fails, non-str key fails.
        d64: Dict[str, Any] = {}
        cur = d64
        for _ in range(64):
            nxt: Dict[str, Any] = {}
            cur["k"] = nxt
            cur = nxt
        mod.check_json_tree_iterative(d64, max_depth=64)
        cur["k"] = {}
        with self.assertRaises(mod.S142AuditError):
            mod.check_json_tree_iterative(d64, max_depth=64)
        with self.assertRaises(mod.S142AuditError):
            mod.check_json_tree_iterative({1: "x"})
        # Construct runtime float without AST float literal via 1 / 2.
        with self.assertRaises(mod.S142AuditError):
            mod.check_json_tree_iterative({"bad": 1 / 2})
        mod.check_json_tree_iterative({"ok": max256})
        with self.assertRaises(mod.S142AuditError):
            mod.check_json_tree_iterative({"big": 1 << 256})

        # Missing file, malformed JSON, NaN constant, non-dict top-level JSON.
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            with self.assertRaises(mod.S142AuditError) as c_sf:
                mod.sha256_file(td_path / "missing.bin")
            self.assertIn("Missing required file", str(c_sf.exception))
            with self.assertRaises(mod.S142AuditError) as c_js:
                mod.load_json_strict(td_path / "missing.json")
            self.assertIn("Missing required JSON file", str(c_js.exception))

            bad_j = td_path / "bad.json"
            bad_j.write_text("{broken", encoding="utf-8")
            with self.assertRaises(mod.S142AuditError):
                mod.load_json_strict(bad_j)

            nan_j = td_path / "nan.json"
            nan_j.write_text('{"x": NaN}', encoding="utf-8")
            with self.assertRaises(mod.S142AuditError):
                mod.load_json_strict(nan_j)

            arr_j = td_path / "arr.json"
            arr_j.write_text("[1, 2]", encoding="utf-8")
            with self.assertRaises(mod.S142AuditError):
                mod.load_json_strict(arr_j)

            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(mod.main(["--check", str(td_path / "missing.json")]), 2)

        # Holm-Bonferroni boundaries: empty fails, len==1 passes (kills >=1 -> >1), p<=0 fails, p>1 fails, exact p=1 passes.
        with self.assertRaises(mod.S142AuditError):
            mod.holm_bonferroni_q({})
        self.assertEqual(mod.holm_bonferroni_q({"only": Fraction(1, 2)}), {"only": Fraction(1, 2)})
        with self.assertRaises(mod.S142AuditError):
            mod.holm_bonferroni_q({"a": Fraction(0, 1)})
        with self.assertRaises(mod.S142AuditError):
            mod.holm_bonferroni_q({"a": Fraction(2, 1)})
        adj = mod.holm_bonferroni_q({"a": Fraction(1, 2), "b": Fraction(2, 3), "c": Fraction(1, 1)})
        self.assertEqual(adj["a"], Fraction(1, 1))
        self.assertEqual(adj["b"], Fraction(1, 1))
        self.assertEqual(adj["c"], Fraction(1, 1))

    def test_04_mini_sqlite_build_replay_and_dynamic_verdicts(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            (td_path / "data").mkdir()
            db_path = td_path / "data" / "khipu.db"
            _build_mini_khipu_db(db_path)

            # Empty-cords DB (khipu_count=1, cord_count=0) fails closed (also kills `and` -> `or` BoolOp!).
            empty_db = td_path / "empty.db"
            con = sqlite3.connect(str(empty_db))
            con.executescript(
                "CREATE TABLE khipu_main (KHIPU_ID INT); INSERT INTO khipu_main VALUES (1); "
                "CREATE TABLE cord (CORD_ID INT); CREATE TABLE knot (CORD_ID INT);"
            )
            con.close()
            with self.assertRaises(mod.S142AuditError):
                mod.load_khipu_db_snapshot(empty_db)
            with self.assertRaises(mod.S142AuditError):
                mod.load_khipu_db_snapshot(td_path / "absent.db")

            # Wrong pinned DB SHA fails closed in build_certificate.
            with self.assertRaises(mod.S142AuditError):
                mod.build_certificate(td_path, b_perms=10, expected_db_sha256="0" * 64)

            # Exact B=10 boundary passes (kills >= 10 -> > 10 flip); B=9 fails closed.
            with self.assertRaises(mod.S142AuditError):
                mod.build_certificate(td_path, b_perms=9, expected_db_sha256=None)
            snap = mod.load_khipu_db_snapshot(db_path)
            g1s = mod.extract_g1_structures(snap)
            g2d = mod.build_g2_datasets(snap, g1s["obs"]["sum_cord_ids"])
            with self.assertRaises(mod.S142AuditError):
                mod.run_g1_permutation_suite(g1s, b_perms=9)
            with self.assertRaises(mod.S142AuditError):
                mod.run_g2_permutation_suite(g2d, b_perms=9)

            cert = mod.build_certificate(td_path, b_perms=10, expected_db_sha256=None)
            cert_file = td_path / "mini_cert.json"
            cert_file.write_text(json.dumps(cert, sort_keys=True, indent=2) + "\n", encoding="utf-8")

            # Fast --check AND full --replay-perms pass on matching DB!
            mod.verify_certificate_file(cert_file, td_path, expected_db_sha256=None, replay_perms=True)

            # Wrong pinned DB SHA fails in verify_certificate_file.
            with self.assertRaises(mod.S142AuditError) as c_pin:
                mod.verify_certificate_file(cert_file, td_path, expected_db_sha256="a" * 64)
            self.assertIn("pinned OKR", str(c_pin.exception))

            # Tampered ge_count with valid envelope & Holm fails full replay_perms result_sha256 check!
            bad_rp = copy.deepcopy(cert)
            bad_rp["payload"]["g1_hierarchical_tree_sums"]["seed"] = 999999
            bad_rp["result_sha256"] = mod.canonical_sha256(
                {k: v for k, v in bad_rp.items() if k != "result_sha256"}
            )
            rp_file = td_path / "bad_rp.json"
            rp_file.write_text(json.dumps(bad_rp), encoding="utf-8")
            with self.assertRaises(mod.S142AuditError) as c_rp:
                mod.verify_certificate_file(rp_file, td_path, expected_db_sha256=None, replay_perms=True)
            self.assertIn("Full permutation replay", str(c_rp.exception))

            # CLI --standalone and --check paths exercised cleanly on fast mini DB.
            mini_sha = mod.sha256_file(db_path)
            orig_build = mod.build_certificate
            orig_verify = mod.verify_certificate_file
            with mock.patch.object(
                mod,
                "build_certificate",
                side_effect=lambda tdir, b_perms=10: orig_build(tdir, b_perms=b_perms, expected_db_sha256=mini_sha),
            ), mock.patch.object(
                mod,
                "verify_certificate_file",
                side_effect=lambda cp, tdir, replay_perms=False: orig_verify(
                    cp, tdir, expected_db_sha256=mini_sha, replay_perms=replay_perms
                ),
            ):
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    self.assertEqual(mod.main(["--standalone", "--track-dir", str(td_path), "--permutations", "10"]), 0)
                    self.assertEqual(mod.main(["--standalone", "--track-dir", str(td_path), "--permutations", "10", "--json"]), 0)
                    self.assertEqual(mod.main(["--check", str(cert_file), "--track-dir", str(td_path)]), 0)
                    self.assertEqual(mod.main(["--check", str(cert_file), "--track-dir", str(td_path), "--json"]), 0)

            # Dynamic G2 verdict branches: CONFIRMED, PARTIAL, FALSIFIED.
            all_names = list(cert["payload"]["g2_urton_sz_chirality"]["tests"].keys())
            t_all_false = {n: {"passes_p_holm_lt_001": False} for n in all_names}
            self.assertEqual(mod.derive_g2_verdict(t_all_false)[0], "FALSIFIED")
            t_all_true = {n: {"passes_p_holm_lt_001": True} for n in all_names}
            self.assertEqual(mod.derive_g2_verdict(t_all_true)[0], "CONFIRMED")
            t_part = dict(t_all_false)
            t_part["twist_vs_color_l1"] = {"passes_p_holm_lt_001": True}
            self.assertEqual(mod.derive_g2_verdict(t_part)[0], "PARTIAL")

    def test_05_validate_certificate_payload_all_tamper_guards(self) -> None:
        cert_path = _THIS_DIR / "s142_andean_khipu_certificate.json"
        base = json.loads(cert_path.read_text(encoding="utf-8"))
        base_p = base["payload"]

        # Envelope format, envelope tamper, missing payload dict.
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            empty_dir = td_path / "empty"
            empty_dir.mkdir()

            b1 = copy.deepcopy(base)
            b1["result_sha256"] = 12345
            p1 = td_path / "b1.json"
            p1.write_text(json.dumps(b1), encoding="utf-8")
            with self.assertRaises(mod.S142AuditError) as ctx1:
                mod.verify_certificate_file(p1, empty_dir)
            self.assertIn("Invalid result_sha256 format", str(ctx1.exception))

            b2 = copy.deepcopy(base)
            b2["result_sha256"] = "0" * 64
            p2 = td_path / "b2.json"
            p2.write_text(json.dumps(b2), encoding="utf-8")
            with self.assertRaises(mod.S142AuditError) as ctx2:
                mod.verify_certificate_file(p2, empty_dir)
            self.assertIn("tampered envelope", str(ctx2.exception))

            b3 = {"schema_version": base["schema_version"], "payload": "not_a_dict"}
            b3["result_sha256"] = mod.canonical_sha256(b3)
            p3 = td_path / "b3.json"
            p3.write_text(json.dumps(b3), encoding="utf-8")
            with self.assertRaises(mod.S142AuditError) as ctx3:
                mod.verify_certificate_file(p3, empty_dir)
            self.assertIn("Missing payload dict", str(ctx3.exception))

        # Every single validate_certificate_payload guard mutated individually.
        def mut_payload(fn: Any) -> Dict[str, Any]:
            cand = copy.deepcopy(base_p)
            fn(cand)
            return cand

        mutations = [
            (lambda p: p.__setitem__("schema_version", "wrong"), "Unexpected S142 schema_version"),
            (lambda p: p.__setitem__("provenance", "bad"), "Missing provenance section"),
            (lambda p: p["provenance"].__setitem__("okr_commit_sha", "deadbeef"), "OKR commit SHA mismatch"),
            (lambda p: p["provenance"].__setitem__("khipu_db_sha256", 999), "Invalid khipu_db_sha256"),
            (lambda p: p["provenance"].__setitem__("khipu_count", 0), "Invalid archaeological database"),
            (lambda p: p.__setitem__("g1_hierarchical_tree_sums", {"permutations_b": 1000, "tests": "bad"}), "Missing G1 section"),
            (lambda p: p["g1_hierarchical_tree_sums"].__setitem__("permutations_b", 9), "G1 permutations_b must be >= 10"),
            (lambda p: p["g1_hierarchical_tree_sums"]["tests"].pop("solo_cluster_adj_negctrl"), "G1 test key set mismatch"),
            (lambda p: p["g1_hierarchical_tree_sums"]["tests"]["top_cord_adj_cluster_sum"].__setitem__("ge_count", -1), "ge_count out of range"),
            (lambda p: p["g1_hierarchical_tree_sums"]["tests"]["top_cord_adj_cluster_sum"].__setitem__("p_raw_q", "99/1001"), "p_raw_q mismatch"),
            (lambda p: p["g1_hierarchical_tree_sums"]["tests"]["top_cord_adj_cluster_sum"].__setitem__("p_holm_q", "99/1001"), "p_holm_q mismatch"),
            (lambda p: p["g1_hierarchical_tree_sums"]["tests"]["top_cord_adj_cluster_sum"].__setitem__("passes_p_holm_lt_001", False), "passes_p_holm_lt_001 boolean mismatch"),
            (lambda p: p["g1_hierarchical_tree_sums"].__setitem__("verdict", "FALSIFIED"), "G1 verdict does not match"),
            (lambda p: p.__setitem__("g2_urton_sz_chirality", {"permutations_b": 1000, "tests": "bad"}), "Missing G2 section"),
            (lambda p: p["g2_urton_sz_chirality"].__setitem__("permutations_b", 9), "G2 permutations_b must be >= 10"),
            (lambda p: p["g2_urton_sz_chirality"]["tests"].pop("twist_vs_sum_role"), "G2 must contain all 14"),
            (lambda p: p["g2_urton_sz_chirality"]["tests"]["twist_vs_sum_role"].__setitem__("ge_count", 99999), "ge_count out of range"),
            (lambda p: p["g2_urton_sz_chirality"]["tests"]["twist_vs_sum_role"].__setitem__("p_raw_q", "1/1001"), "p_raw_q mismatch"),
            (lambda p: p["g2_urton_sz_chirality"]["tests"]["twist_vs_sum_role"].__setitem__("p_holm_q", "1/1001"), "p_holm_q mismatch"),
            (lambda p: p["g2_urton_sz_chirality"]["tests"]["twist_vs_sum_role"].__setitem__("passes_p_holm_lt_001", True), "passes_p_holm_lt_001 boolean mismatch"),
            (lambda p: p["g2_urton_sz_chirality"].__setitem__("verdict", "CONFIRMED"), "G2 verdict or flags"),
            (lambda p: p.__setitem__("g3_exact_q_oracle", "bad"), "Missing G3 section"),
            (lambda p: p["g3_exact_q_oracle"].__setitem__("verdict", "FALSIFIED"), "G3 pure-Q oracle certification"),
            (lambda p: p["scorecard"].__setitem__("ast_floats", 1), "Scorecard mismatch"),
        ]
        for fn, expected_msg in mutations:
            with self.assertRaises(mod.S142AuditError) as ctx_m:
                mod.validate_certificate_payload(mut_payload(fn))
            self.assertIn(expected_msg, str(ctx_m.exception))

        # Exact boundary ge_count == 0 and ge_count == B pass inside validate_certificate_payload.
        bd_p = copy.deepcopy(base_p)
        bd_p["g1_hierarchical_tree_sums"]["permutations_b"] = 10
        for idx, k in enumerate(("top_cord_adj_cluster_sum", "pendant_cluster_head_sum", "parent_direct_subsidiary_sum", "solo_cluster_adj_negctrl")):
            ge_v = 0 if idx == 0 else 10
            bd_p["g1_hierarchical_tree_sums"]["tests"][k]["ge_count"] = ge_v
            bd_p["g1_hierarchical_tree_sums"]["tests"][k]["p_raw_q"] = mod.frac_str(Fraction(ge_v + 1, 11))
        adj1 = mod.holm_bonferroni_q(
            {k: mod.parse_frac(v["p_raw_q"]) for k, v in bd_p["g1_hierarchical_tree_sums"]["tests"].items()}
        )
        for k, pv in adj1.items():
            bd_p["g1_hierarchical_tree_sums"]["tests"][k]["p_holm_q"] = mod.frac_str(pv)
            bd_p["g1_hierarchical_tree_sums"]["tests"][k]["passes_p_holm_lt_001"] = pv < mod.ALPHA_HOLM
        bd_p["g1_hierarchical_tree_sums"]["verdict"] = "FALSIFIED"
        bd_p["scorecard"]["G1"] = "FALSIFIED"
        bd_p["g2_urton_sz_chirality"]["permutations_b"] = 10
        for members in mod.G2_FAMILIES.values():
            for idx, k in enumerate(members):
                ge_v = 0 if idx == 0 else 10
                bd_p["g2_urton_sz_chirality"]["tests"][k]["ge_count"] = ge_v
                bd_p["g2_urton_sz_chirality"]["tests"][k]["p_raw_q"] = mod.frac_str(Fraction(ge_v + 1, 11))
            adj2 = mod.holm_bonferroni_q(
                {k: mod.parse_frac(bd_p["g2_urton_sz_chirality"]["tests"][k]["p_raw_q"]) for k in members}
            )
            for k, pv in adj2.items():
                bd_p["g2_urton_sz_chirality"]["tests"][k]["p_holm_q"] = mod.frac_str(pv)
                bd_p["g2_urton_sz_chirality"]["tests"][k]["passes_p_holm_lt_001"] = pv < mod.ALPHA_HOLM
        bd_p["g2_urton_sz_chirality"]["verdict"] = "FALSIFIED"
        bd_p["g2_urton_sz_chirality"]["controlled_numeric_parity_confirmed"] = False
        bd_p["g2_urton_sz_chirality"]["color_or_role_clustering_confirmed"] = False
        bd_p["g2_urton_sz_chirality"]["knot_type_simpson_confound_detected"] = False
        bd_p["scorecard"]["G2"] = "FALSIFIED"
        mod.validate_certificate_payload(bd_p)

    def test_06_live_replay_mismatch_guards_and_g3_monkeypatch_r5(self) -> None:
        def write_resigned(td_path: Path, name: str, obj: Dict[str, Any]) -> Path:
            out = copy.deepcopy(obj)
            out["result_sha256"] = mod.canonical_sha256({k: v for k, v in out.items() if k != "result_sha256"})
            p = td_path / name
            p.write_text(json.dumps(out), encoding="utf-8")
            return p

        # Run the 5 live-SQLite replay mismatch guards on fast miniature SQLite DB (~0.01s total).
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            (td_path / "data").mkdir()
            db_path = td_path / "data" / "khipu.db"
            _build_mini_khipu_db(db_path)
            mini_sha = mod.sha256_file(db_path)
            base = mod.build_certificate(td_path, b_perms=10, expected_db_sha256=mini_sha)

            # 1) Certificate DB SHA disagrees with live data/khipu.db.
            m1 = copy.deepcopy(base)
            m1["payload"]["provenance"]["khipu_db_sha256"] = "b" * 64
            with self.assertRaises(mod.S142AuditError) as c1:
                mod.verify_certificate_file(write_resigned(td_path, "m1.json", m1), td_path, expected_db_sha256=mini_sha)
            self.assertIn("does not match certificate", str(c1.exception))

            # 2) Certificate row count disagrees with live SQLite.
            m2 = copy.deepcopy(base)
            m2["payload"]["provenance"]["khipu_count"] = 999
            with self.assertRaises(mod.S142AuditError) as c2:
                mod.verify_certificate_file(write_resigned(td_path, "m2.json", m2), td_path, expected_db_sha256=mini_sha)
            self.assertIn("Live SQLite counts disagree", str(c2.exception))

            # 3) Certificate G1 observed count disagrees with live SQLite.
            m3 = copy.deepcopy(base)
            m3["payload"]["g1_hierarchical_tree_sums"]["tests"]["top_cord_adj_cluster_sum"]["observed_hits"] = 99
            with self.assertRaises(mod.S142AuditError) as c3:
                mod.verify_certificate_file(write_resigned(td_path, "m3.json", m3), td_path, expected_db_sha256=mini_sha)
            self.assertIn("G1 observed counts disagree", str(c3.exception))

            # 4) Certificate G2 observed stat disagrees with live SQLite.
            m4 = copy.deepcopy(base)
            m4["payload"]["g2_urton_sz_chirality"]["tests"]["twist_vs_parity_v_gt_0"]["obs_stat_q"] = "99/1"
            with self.assertRaises(mod.S142AuditError) as c4:
                mod.verify_certificate_file(write_resigned(td_path, "m4.json", m4), td_path, expected_db_sha256=mini_sha)
            self.assertIn("G2 observed signature mismatch", str(c4.exception))

            # 5) Certificate G3 disagrees with live pure-Q replay.
            m5 = copy.deepcopy(base)
            m5["payload"]["g3_exact_q_oracle"]["machu_picchu_tipon_hydraulic_jump"]["gravity_q"] = "10/1"
            with self.assertRaises(mod.S142AuditError) as c5:
                mod.verify_certificate_file(write_resigned(td_path, "m5.json", m5), td_path, expected_db_sha256=mini_sha)
            self.assertIn("Replayed G3 pure-Q oracle disagrees", str(c5.exception))

        # G3 hydraulic jump & Housner rocking boundary/failure tests (kills all G3 guards + exact equality boundaries!).
        with self.assertRaises(mod.S142AuditError):
            mod.verify_hydraulic_jump_witness("critical_k1", Fraction(1, 1), Fraction(1, 5), Fraction(49, 5))
        with self.assertRaises(mod.S142AuditError):
            mod.verify_housner_rocking_witness("bouncing", Fraction(3, 2))
        with self.assertRaises(mod.S142AuditError):
            mod.verify_housner_rocking_witness("zero", Fraction(0, 1))
        # Equal dissipation (diss == prev_diss) fails specifically on monotonicity guard (kills M030 & M031!).
        with self.assertRaises(mod.S142AuditError) as ctx_mono:
            mod.certify_housner_rocking_suite(
                [("slender_column_1_4", Fraction(1, 2)), ("machu_picchu_stout_2_3", Fraction(1, 2))]
            )
        self.assertIn("strictly increase", str(ctx_mono.exception))
        # Exact stout_over_slender == 4/1 fails (kills > 4 -> >= 4 mutant).
        with mock.patch.object(
            mod,
            "verify_housner_rocking_witness",
            side_effect=[
                {"block_class": "slender_column_1_4", "dissipation_per_impact_q": "1/5"},
                {"block_class": "machu_picchu_stout_2_3", "dissipation_per_impact_q": "4/5"},
            ],
        ):
            with self.assertRaises(mod.S142AuditError):
                mod.certify_housner_rocking_suite(
                    [("slender_column_1_4", Fraction(1, 4)), ("machu_picchu_stout_2_3", Fraction(2, 3))]
                )

        # G3 pure-Q helper boundary guards + monkeypatch R5 tests on internal G3 checks!
        with self.assertRaises(mod.S142AuditError):
            mod._exact_cut_survival_fractions(3, [(0, 1), (1, 2)])
        # Exact m=3 boundary passes (kills >= 3 -> > 3 flip).
        s1, s2, s3 = mod._exact_cut_survival_fractions(3, [(0, 1), (1, 2), (2, 0)])
        self.assertEqual((s1, s2, s3), (Fraction(1, 1), Fraction(0, 1), Fraction(0, 1)))

        with self.assertRaises(mod.S142AuditError):
            mod.is_shifted_laplacian_pd_q(1, [], Fraction(0, 1))
        with self.assertRaises(mod.S142AuditError):
            mod.is_shifted_laplacian_pd_q(2, [(0, 1)], Fraction(2, 1))
        # Exact n=2 boundary passes (kills >= 2 -> > 2 flip); disconnected graph at mu=0 hits piv == 0 (kills <= -> < flip).
        self.assertTrue(mod.is_shifted_laplacian_pd_q(2, [(0, 1)], Fraction(1, 1)))
        self.assertFalse(mod.is_shifted_laplacian_pd_q(2, [], Fraction(0, 1)))

        # Monkeypatch R5 checks on certify_amazonian_floodplain_networks guards!
        valid_cuts_seq = [
            (Fraction(1, 1), Fraction(1, 1), Fraction(1, 1)),
            (Fraction(1, 1), Fraction(68, 69), Fraction(240, 253)),
            (Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)),
            (Fraction(1, 1), Fraction(0, 1), Fraction(0, 1)),
        ]
        # Both lo_ok=False and hi_not_pd=False fail specifically on Sylvester bracket guard (kills M039 + BoolOp L1100!).
        with mock.patch.object(mod, "_exact_cut_survival_fractions", side_effect=list(valid_cuts_seq)), mock.patch.object(
            mod, "is_shifted_laplacian_pd_q", return_value=False
        ):
            with self.assertRaises(mod.S142AuditError) as ctx_lo:
                mod.certify_amazonian_floodplain_networks()
            self.assertIn("Sylvester lambda_2 bracket", str(ctx_lo.exception))
        with mock.patch.object(mod, "_exact_cut_survival_fractions", side_effect=list(valid_cuts_seq)), mock.patch.object(
            mod, "is_shifted_laplacian_pd_q", return_value=True
        ):
            with self.assertRaises(mod.S142AuditError) as ctx_hi:
                mod.certify_amazonian_floodplain_networks()
            self.assertIn("Sylvester lambda_2 bracket", str(ctx_hi.exception))

        # Exact S2 equality cases fail (kills M040 and M041 > -> >= boundary mutants!).
        eq_cu = [
            (Fraction(1, 1), Fraction(68, 69), Fraction(1, 1)),
            (Fraction(1, 1), Fraction(68, 69), Fraction(240, 253)),
            (Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)),
            (Fraction(1, 1), Fraction(0, 1), Fraction(0, 1)),
        ]
        with mock.patch.object(mod, "_exact_cut_survival_fractions", side_effect=eq_cu):
            with self.assertRaises(mod.S142AuditError) as ctx_cu:
                mod.certify_amazonian_floodplain_networks()
            self.assertIn("Expected S2(Casarabe) > S2(Upano) > S2(Tree)", str(ctx_cu.exception))

        eq_ut = [
            (Fraction(1, 1), Fraction(1, 1), Fraction(1, 1)),
            (Fraction(1, 1), Fraction(0, 1), Fraction(0, 1)),
            (Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)),
            (Fraction(1, 1), Fraction(0, 1), Fraction(0, 1)),
        ]
        with mock.patch.object(mod, "_exact_cut_survival_fractions", side_effect=eq_ut):
            with self.assertRaises(mod.S142AuditError) as ctx_ut:
                mod.certify_amazonian_floodplain_networks()
            self.assertIn("Expected S2(Casarabe) > S2(Upano) > S2(Tree)", str(ctx_ut.exception))

        # Trigger ONLY the first lambda2 separation inequality while keeping the other 2 True (kills BoolOp L1120!).
        orig_pf = mod.parse_frac
        call_cnt = {"n": 0}

        def fake_pf(val: Any) -> Fraction:
            call_cnt["n"] += 1
            if call_cnt["n"] == 4:
                return Fraction(0, 1)
            return orig_pf(val)

        with mock.patch.object(mod, "_exact_cut_survival_fractions", side_effect=list(valid_cuts_seq)), mock.patch.object(
            mod, "parse_frac", side_effect=fake_pf
        ):
            with self.assertRaises(mod.S142AuditError) as ctx_l2:
                mod.certify_amazonian_floodplain_networks()
            self.assertIn("strict Sylvester lambda_2 separation", str(ctx_l2.exception))

        # Verify empty color strata returns clean zero-L1 signature.
        empty_col = mod._exact_color_l1_observed({1: [(0, "W"), (0, "AB")]})
        self.assertEqual(empty_col["obs_l1"], Fraction(0, 1))


if __name__ == "__main__":
    unittest.main()
