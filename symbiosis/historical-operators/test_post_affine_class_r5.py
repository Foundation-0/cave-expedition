#!/usr/bin/env python3
"""Must-fail R5 verification suite for verify_post_affine_class.py.

Enforces:
  - Zero AST float literals, zero float() calls, zero math.log, zero bare asserts.
  - Known answers and guard coverage for every helper and predicate.
  - Must-fail controls: each route, each class and the package binding is broken
    in turn and the verifier must refuse.
  - Forged-certificate refusal, including recomputed payload/certificate SHA-256
    and boolean-for-integer type confusion.
  - Unconditional verification of the committed post_affine_class_certificate.json.
"""

from __future__ import annotations

import ast
import copy
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock


SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import verify_post_affine_class as vpa


VERIFIER_PATH = SCRIPT_DIR / "verify_post_affine_class.py"
REPORT_PATH = SCRIPT_DIR / "POST_AFFINE_CLASS_REPORT.md"
README_PATH = SCRIPT_DIR / "README.md"
TEST_PATH = Path(__file__).resolve()

EXPECTED_TABLES_HEX = (
    "0000 00ff 0f0f 0ff0 3333 33cc 3c3c 3cc3 5555 55aa 5a5a 5aa5 6666 6699 6969 6996 "
    "9669 9696 9966 9999 a55a a5a5 aa55 aaaa c33c c3c3 cc33 cccc f00f f0f0 ff00 ffff"
).split()

P1_KEY = "p1_bamana_code_is_post_affine_class"
P2_KEY = "p2_post_five_class_test_two_inputs"
P3_KEY = "p3_affine_class_as_obstruction"


def resign_cert(cert: dict) -> dict:
    """Recompute payload_sha256 and certificate_sha256 on a modified certificate dict."""
    unsigned = {
        k: v for k, v in cert.items() if k not in ("payload_sha256", "certificate_sha256")
    }
    cert["payload_sha256"] = vpa.sha256_bytes(vpa.canonical_json_bytes(unsigned))
    with_p = dict(unsigned)
    with_p["payload_sha256"] = cert["payload_sha256"]
    cert["certificate_sha256"] = vpa.sha256_bytes(vpa.canonical_json_bytes(with_p))
    return cert


def reference_moebius(table: int, n_inputs: int) -> int:
    """Slow list-based Moebius transform, written separately from the verifier's."""
    size = 1 << n_inputs
    coeff = [(table >> i) & 1 for i in range(size)]
    step = 1
    while step < size:
        for i in range(size):
            if i & step:
                coeff[i] ^= coeff[i ^ step]
        step <<= 1
    return sum(bit << i for i, bit in enumerate(coeff))


def names_of(mask: int) -> set[str]:
    """Names of the two-input connectives in a mask."""
    return {vpa.BINARY_NAMES[f] for f in range(vpa.BINARY_COUNT) if (mask >> f) & 1}


class TestPostAffineClassHygiene(unittest.TestCase):
    """Static AST hygiene and path-leak checks."""

    def test_zero_floats_zero_logs_zero_bare_asserts(self) -> None:
        forbidden_attrs = {"log", "log2", "log10", "log1p", "sin", "cos", "tan", "sqrt"}
        for path in (VERIFIER_PATH, TEST_PATH):
            src = path.read_text(encoding="utf-8")
            tree = ast.parse(src, filename=path.name)
            for node in ast.walk(tree):
                if isinstance(node, ast.Constant):
                    self.assertIsNot(
                        type(node.value),
                        float,
                        f"Forbidden float literal in {path.name}:{getattr(node, 'lineno', 0)}",
                    )
                if isinstance(node, ast.Call):
                    if isinstance(node.func, ast.Name):
                        self.assertNotEqual(node.func.id, "float")
                    if isinstance(node.func, ast.Attribute):
                        self.assertNotIn(node.func.attr, forbidden_attrs)
                self.assertNotIsInstance(node, ast.Assert)

    def test_report_and_readme_quote_the_committed_digests(self) -> None:
        cert = json.loads(vpa.DEFAULT_CERT_PATH.read_text(encoding="utf-8"))
        report = REPORT_PATH.read_text(encoding="utf-8")
        self.assertIn(cert["payload_sha256"], report)
        self.assertIn(cert["certificate_sha256"], report)
        self.assertIn(cert["certificate_sha256"], README_PATH.read_text(encoding="utf-8"))

    def test_no_user_path_leaks_and_no_carriage_returns(self) -> None:
        forbidden_tokens = ("/" + "home" + "/", "/" + "Users" + "/")
        for path in (VERIFIER_PATH, TEST_PATH, vpa.DEFAULT_CERT_PATH, REPORT_PATH):
            raw = path.read_bytes()
            self.assertNotIn(b"\r", raw)
            text = raw.decode("utf-8")
            for tok in forbidden_tokens:
                self.assertNotIn(tok, text)


class TestPostAffineClassHelpers(unittest.TestCase):
    """Known answers and guards for every helper."""

    def test_primitives(self) -> None:
        vpa.require_ok(True, "ok")
        with self.assertRaisesRegex(ValueError, "boom"):
            vpa.require_ok(False, "boom")
        self.assertTrue(vpa.is_exact_int(0))
        self.assertTrue(vpa.is_exact_int(-9))
        self.assertFalse(vpa.is_exact_int(True))
        self.assertFalse(vpa.is_exact_int("4"))
        self.assertTrue(vpa.is_hex64("0123456789abcdef" * 4))
        self.assertFalse(vpa.is_hex64(123))
        self.assertFalse(vpa.is_hex64("a" * 63))
        self.assertFalse(vpa.is_hex64("a" * 65))
        self.assertFalse(vpa.is_hex64("A" + "a" * 63))
        self.assertEqual(vpa.popcount(0), 0)
        self.assertEqual(vpa.popcount(0b1011), 3)
        for bad in (True, "3", -1):
            with self.assertRaises(ValueError):
                vpa.popcount(bad)  # type: ignore[arg-type]
        self.assertEqual(vpa.table_hex(0), "0000")
        self.assertEqual(vpa.table_hex(0x6996), "6996")
        for bad in (True, -1, 1 << 16, "ff"):
            with self.assertRaises(ValueError):
                vpa.table_hex(bad)  # type: ignore[arg-type]

    def test_strict_json_loader(self) -> None:
        self.assertEqual(vpa.loads_strict_json('{"a": 1, "b": [true, null]}'), {"a": 1, "b": [True, None]})
        with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
            vpa.loads_strict_json('{"a": 1, "a": 2}')
        for bad in ('{"a": 1.0}', '{"a": 1e3}', '{"a": NaN}', '{"a": Infinity}', '{"a": -Infinity}'):
            with self.assertRaisesRegex(ValueError, "forbidden JSON number"):
                vpa.loads_strict_json(bad)
        with self.assertRaisesRegex(ValueError, "raw_text must be str"):
            vpa.loads_strict_json(b"{}")

    def test_points_and_package_order(self) -> None:
        self.assertEqual(vpa.point_index((0, 0, 0, 0)), 0)
        self.assertEqual(vpa.point_index((1, 0, 0, 0)), 1)
        self.assertEqual(vpa.point_index((0, 1, 0, 1)), 10)
        for bad in ([0, 0, 0, 0], (0, 0, 0), (0, 0, 0, 2), (0, 0, 0, True), (0, 0, 0, "1")):
            with self.assertRaises(ValueError):
                vpa.point_index(bad)
        points = vpa.package_points()
        self.assertEqual(points, [vpa.vho.pingala_nasta_bits(4, k) for k in range(1, 17)])
        self.assertEqual(vpa.require_point_order(points), list(range(16)))
        with self.assertRaisesRegex(ValueError, "points must be list"):
            vpa.require_point_order(tuple(points))
        with self.assertRaisesRegex(ValueError, "16 entries"):
            vpa.require_point_order(points[:15])
        with self.assertRaisesRegex(ValueError, "cover"):
            vpa.require_point_order(points[:15] + [points[0]])

    def test_route_a_matches_the_package_formula_and_ignores_point_order(self) -> None:
        points = vpa.package_points()
        route_a = vpa.package_formula_tables(points)
        self.assertEqual(sorted(vpa.table_hex(t) for t in route_a), EXPECTED_TABLES_HEX)
        # The package's own inline construction, copied here as tuples over its point order.
        package_words = set()
        for c0 in (0, 1):
            for a in range(16):
                coeffs = tuple((a >> j) & 1 for j in range(4))
                package_words.add(
                    tuple((c0 ^ sum(coeffs[j] * pt[j] for j in range(4))) & 1 for pt in points)
                )
        as_tables = {sum(bit << vpa.point_index(points[pos]) for pos, bit in enumerate(cw)) for cw in package_words}
        self.assertEqual(as_tables, set(route_a))
        self.assertEqual(sorted(vpa.package_formula_tables(points[::-1])), sorted(route_a))
        with self.assertRaisesRegex(ValueError, "cover"):
            vpa.package_formula_tables(points[:15] + [points[0]])

    def test_moebius_and_degree(self) -> None:
        self.assertEqual(vpa.moebius_low_masks(2), ((1, 0b0101), (2, 0b0011)))
        self.assertEqual(vpa.moebius_low_masks(4)[3], (8, 0x00FF))
        self.assertEqual(vpa.degree_masks(2), (0b0001, 0b0110, 0b1000))
        self.assertEqual(sum(vpa.degree_masks(4)), 0xFFFF)
        for bad in (0, 5, True, "2"):
            with self.assertRaises(ValueError):
                vpa.moebius_low_masks(bad)  # type: ignore[arg-type]
            with self.assertRaises(ValueError):
                vpa.degree_masks(bad)  # type: ignore[arg-type]
            with self.assertRaises(ValueError):
                vpa.moebius_transform(0, bad)  # type: ignore[arg-type]
        for bad_table in (-1, 16, True, "1"):
            with self.assertRaises(ValueError):
                vpa.moebius_transform(bad_table, 2)  # type: ignore[arg-type]
        self.assertEqual(vpa.moebius_transform(vpa.CONN_AND, 2), 0b1000)
        self.assertEqual(vpa.moebius_transform(vpa.CONN_XOR, 2), 0b0110)
        self.assertEqual(vpa.moebius_transform(vpa.CONN_OR, 2), 0b1110)
        self.assertEqual(vpa.moebius_transform(vpa.CONN_NAND, 2), 0b1001)
        for n_inputs in (1, 2, 3):
            for table in range(1 << (1 << n_inputs)):
                self.assertEqual(vpa.moebius_transform(table, n_inputs), reference_moebius(table, n_inputs))
        for table in range(0, 1 << 16, 37):
            self.assertEqual(vpa.moebius_transform(table, 4), reference_moebius(table, 4))
        for table in range(0, 1 << 16, 11):
            self.assertEqual(vpa.moebius_transform(vpa.moebius_transform(table, 4), 4), table)
        self.assertEqual(vpa.algebraic_degree(0, 4), -1)
        self.assertEqual(vpa.algebraic_degree(0xFFFF, 4), 0)
        self.assertEqual(vpa.algebraic_degree(vpa.projection_table(2), 4), 1)
        self.assertEqual(vpa.algebraic_degree(vpa.CONN_AND, 2), 2)
        self.assertEqual(vpa.algebraic_degree(1 << 15, 4), 4)
        self.assertEqual(vpa.algebraic_degree(0x6996, 4), 1)
        self.assertEqual(vpa.algebraic_degree(0x6997, 4), 4)

    def test_route_b_and_route_c(self) -> None:
        degrees = vpa.four_input_degrees()
        self.assertEqual(len(degrees), 65536)
        self.assertEqual(degrees[0], -1)
        self.assertEqual(degrees[0x8000], 4)
        route_b = vpa.tables_of_degree_at_most(1, degrees)
        self.assertEqual([vpa.table_hex(t) for t in route_b], EXPECTED_TABLES_HEX)
        self.assertEqual(vpa.tables_of_degree_at_most(-1, degrees), [0])
        self.assertEqual(vpa.tables_of_degree_at_most(0, degrees), [0, 0xFFFF])
        self.assertEqual(len(vpa.tables_of_degree_at_most(2, degrees)), 2048)
        for bad_degree in (-2, 5, True, "1"):
            with self.assertRaises(ValueError):
                vpa.tables_of_degree_at_most(bad_degree, degrees)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "degrees must be list"):
            vpa.tables_of_degree_at_most(1, tuple(degrees))
        with self.assertRaisesRegex(ValueError, "65,536 entries"):
            vpa.tables_of_degree_at_most(1, degrees[:-1])

        self.assertEqual([vpa.projection_table(v) for v in range(4)], [0xAAAA, 0xCCCC, 0xF0F0, 0xFF00])
        for bad in (-1, 4, True, "0"):
            with self.assertRaises(ValueError):
                vpa.projection_table(bad)  # type: ignore[arg-type]
        route_c = vpa.close_under_xor_and_not([vpa.projection_table(v) for v in range(4)])
        self.assertEqual([vpa.table_hex(t) for t in route_c], EXPECTED_TABLES_HEX)
        self.assertEqual(vpa.close_under_xor_and_not([0]), [0, 0xFFFF])
        self.assertEqual(len(vpa.close_under_xor_and_not([0xAAAA, 0xCCCC])), 8)
        # One function of degree two added to the seed leaves the family of 32.
        self.assertGreater(len(vpa.close_under_xor_and_not([0xAAAA, 0xCCCC, 0xF0F0, 0xFF00, 0x8888])), 32)
        for bad_seed in ((0,), [], [True], [-1], [1 << 16], ["0"]):
            with self.assertRaises(ValueError):
                vpa.close_under_xor_and_not(bad_seed)  # type: ignore[arg-type]
        self.assertEqual(vpa.weight_distribution([0, 0xFF, 0xFFFF, 0x0F0F]), {"0": 1, "8": 2, "16": 1})

    def test_identity_predicate_truth_table(self) -> None:
        good = [int(h, 16) for h in EXPECTED_TABLES_HEX]
        self.assertTrue(vpa.is_bamana_affine_identity(good, good, good, 32, True))
        self.assertTrue(vpa.is_bamana_affine_identity(good[::-1], good, good, 32, True))
        short = good[:-1]
        doubled = good[:-1] + [good[0]]
        other = good[:-1] + [0x8888]
        self.assertFalse(vpa.is_bamana_affine_identity(short, short, short, 31, True))
        self.assertFalse(vpa.is_bamana_affine_identity(doubled, good, good, 32, True))
        self.assertFalse(vpa.is_bamana_affine_identity(other, good, good, 32, True))
        self.assertFalse(vpa.is_bamana_affine_identity(good, other, good, 32, True))
        self.assertFalse(vpa.is_bamana_affine_identity(good, good, other, 32, True))
        self.assertFalse(vpa.is_bamana_affine_identity(good, good, good, 31, True))
        self.assertFalse(vpa.is_bamana_affine_identity(good, good, good, "32", True))
        self.assertFalse(vpa.is_bamana_affine_identity(good, good, good, 32, False))
        self.assertFalse(vpa.is_bamana_affine_identity(good, good, good, 32, 1))
        self.assertTrue(vpa.all_three_families_certified(True, True, True))
        for combo in ((False, True, True), (True, False, True), (True, True, False), (1, True, True), (True, True, None)):
            self.assertFalse(vpa.all_three_families_certified(*combo))

    def test_two_input_connectives(self) -> None:
        self.assertEqual(len(vpa.BINARY_NAMES), 16)
        self.assertEqual(len(set(vpa.BINARY_NAMES)), 16)
        self.assertEqual(vpa.BINARY_NAMES[vpa.CONN_NAND], "NAND")
        self.assertEqual(vpa.BINARY_NAMES[vpa.PROJ_X], "X")
        self.assertEqual(vpa.BINARY_NAMES[vpa.PROJ_Y], "Y")
        self.assertEqual(vpa.compose_binary(vpa.CONN_AND, vpa.PROJ_X, vpa.PROJ_Y), vpa.CONN_AND)
        self.assertEqual(vpa.compose_binary(vpa.CONN_AND, vpa.PROJ_Y, vpa.PROJ_X), vpa.CONN_AND)
        self.assertEqual(vpa.compose_binary(vpa.CONN_NAND, vpa.CONN_NAND, vpa.CONN_NAND), vpa.CONN_AND)
        self.assertEqual(vpa.compose_binary(vpa.CONN_NAND, vpa.PROJ_X, vpa.PROJ_X), 0b0011)
        self.assertEqual(vpa.compose_binary(0b0100, vpa.PROJ_Y, vpa.PROJ_X), 0b0010)
        self.assertEqual(vpa.compose_binary(vpa.CONN_XOR, vpa.CONN_OR, vpa.CONN_AND), vpa.CONN_XOR)
        for bad in (-1, 16, True, "1"):
            for args in ((bad, 0, 0), (0, bad, 0), (0, 0, bad)):
                with self.assertRaises(ValueError):
                    vpa.compose_binary(*args)
        table = vpa.composition_table()
        self.assertEqual(len(table), 4096)
        self.assertEqual(table[256 * vpa.CONN_NAND + 16 * vpa.CONN_NAND + vpa.CONN_NAND], vpa.CONN_AND)
        self.assertEqual(table[256 * vpa.CONN_XOR + 16 * vpa.CONN_OR + vpa.CONN_AND], vpa.CONN_XOR)
        base = (1 << vpa.PROJ_X) | (1 << vpa.PROJ_Y)
        self.assertEqual(vpa.close_binary_set(base, table), base)
        self.assertEqual(vpa.close_binary_set(base | (1 << vpa.CONN_NAND), table), vpa.BINARY_FULL_MASK)
        self.assertEqual(vpa.close_binary_set(base | (1 << vpa.CONN_NOR), table), vpa.BINARY_FULL_MASK)
        self.assertEqual(names_of(vpa.close_binary_set(base | (1 << vpa.CONN_AND), table)), {"X", "Y", "AND"})
        self.assertEqual(vpa.close_binary_set(0, table), 0)
        for bad_mask in (-1, 1 << 16, True, "3"):
            with self.assertRaises(ValueError):
                vpa.close_binary_set(bad_mask, table)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "table must be list"):
            vpa.close_binary_set(base, tuple(table))
        with self.assertRaisesRegex(ValueError, "4,096 compositions"):
            vpa.close_binary_set(base, table[:-1])

    def test_post_classes_and_test_predicate(self) -> None:
        classes = vpa.post_class_masks()
        self.assertEqual(tuple(classes), vpa.POST_CLASS_ORDER)
        self.assertEqual(
            names_of(classes["zero_preserving"]),
            {"FALSE", "NOT_X_AND_Y", "X_AND_NOT_Y", "XOR", "AND", "Y", "X", "OR"},
        )
        self.assertEqual(
            names_of(classes["one_preserving"]),
            {"AND", "XNOR", "Y", "X_IMPLIES_Y", "X", "Y_IMPLIES_X", "OR", "TRUE"},
        )
        self.assertEqual(names_of(classes["monotone"]), {"FALSE", "AND", "Y", "X", "OR", "TRUE"})
        self.assertEqual(names_of(classes["self_dual"]), {"NOT_X", "NOT_Y", "Y", "X"})
        self.assertEqual(
            names_of(classes["affine"]),
            {"FALSE", "NOT_X", "NOT_Y", "XOR", "XNOR", "Y", "X", "TRUE"},
        )
        class_list = [classes[name] for name in vpa.POST_CLASS_ORDER]
        nand = 1 << vpa.CONN_NAND
        xor_true = (1 << vpa.CONN_XOR) | (1 << vpa.CONN_TRUE)
        self.assertTrue(vpa.escapes_every_class(nand, class_list))
        self.assertFalse(vpa.escapes_every_class(xor_true, class_list))
        self.assertTrue(vpa.escapes_every_class(xor_true, class_list[:4]))
        self.assertFalse(vpa.escapes_every_class(1 << vpa.CONN_AND, class_list))
        self.assertTrue(vpa.escapes_every_class(0, []))
        self.assertFalse(vpa.escapes_every_class(0, class_list))
        with self.assertRaisesRegex(ValueError, "mask must be int"):
            vpa.escapes_every_class(True, class_list)  # type: ignore[arg-type]
        with self.assertRaisesRegex(ValueError, "class_masks must be list"):
            vpa.escapes_every_class(nand, tuple(class_list))  # type: ignore[arg-type]

        signature = vpa.class_signatures(class_list)
        self.assertEqual(len(signature), 65536)
        self.assertEqual(signature[nand], 0)
        self.assertEqual(signature[xor_true], 1 << 4)
        self.assertEqual(signature[1 << vpa.CONN_AND], 0b00111)
        self.assertEqual(signature[1 << vpa.PROJ_X], 0b11111)
        with self.assertRaisesRegex(ValueError, "class_masks must be list"):
            vpa.class_signatures(tuple(class_list))
        with self.assertRaisesRegex(ValueError, "five classes"):
            vpa.class_signatures(class_list[:4])

    def test_three_input_witness_helpers(self) -> None:
        majority = 0b11101000
        self.assertTrue(vpa.is_self_dual_ternary(majority))
        self.assertTrue(vpa.is_self_dual_ternary(vpa.TERNARY_X))
        self.assertFalse(vpa.is_self_dual_ternary(0b10000000))
        self.assertFalse(vpa.is_self_dual_ternary(0))
        for bad in (-1, 256, True, "1"):
            with self.assertRaises(ValueError):
                vpa.is_self_dual_ternary(bad)  # type: ignore[arg-type]
        closure = vpa.close_under_majority_and_not()
        self.assertEqual(len(closure), 16)
        self.assertIn(majority, closure)
        self.assertNotIn(0b10000000, closure)
        self.assertEqual(sum(1 for t in range(256) if vpa.is_self_dual_ternary(t)), 16)
        witness = vpa.self_dual_witness()
        self.assertEqual(witness["closure_size"], 16)
        self.assertIs(witness["all_self_dual"], True)

    def test_embedding(self) -> None:
        self.assertEqual(vpa.embed_binary(vpa.CONN_XOR, 0, 1), 0x6666)
        self.assertEqual(vpa.embed_binary(vpa.PROJ_X, 3, 0), 0xFF00)
        self.assertEqual(vpa.embed_binary(vpa.PROJ_Y, 3, 0), 0xAAAA)
        self.assertEqual(vpa.embed_binary(vpa.CONN_AND, 0, 1), 0x8888)
        self.assertEqual(vpa.embed_binary(0b0100, 1, 0), vpa.embed_binary(0b0010, 0, 1))
        for bad_args in ((16, 0, 1), (-1, 0, 1), (True, 0, 1), (6, 4, 1), (6, 0, -1), (6, 2, 2), (6, True, 1), (6, 0, "1")):
            with self.assertRaises(ValueError):
                vpa.embed_binary(*bad_args)


class TestPostAffineClassMustFail(unittest.TestCase):
    """Each route, each class and the package binding is broken in turn; the verifier must refuse."""

    def test_family_reports(self) -> None:
        p1 = vpa.run_theorem_p1()
        self.assertIs(p1["passed"], True)
        self.assertEqual(p1["affine_class_tables_hex"], EXPECTED_TABLES_HEX)
        p3 = vpa.run_theorem_p3()
        self.assertIs(p3["passed"], True)

    def test_p1_refuses_broken_routes_and_binding(self) -> None:
        points = vpa.package_points()
        good = [int(h, 16) for h in EXPECTED_TABLES_HEX]
        broken = (
            ("package_formula_tables", lambda pts: good[:-1] + [0x8888]),
            ("tables_of_degree_at_most", lambda d, degrees: good[:-1]),
            ("close_under_xor_and_not", lambda seed: good[:-1]),
            ("algebraic_degree", lambda table, n: 1),
            ("popcount", lambda val: 8),
        )
        for name, replacement in broken:
            with self.subTest(patched=name):
                with mock.patch.object(vpa, name, replacement):
                    self.assertIs(vpa.run_theorem_p1()["passed"], False)
        with mock.patch.object(vpa, "package_points", lambda: points[:15] + [points[0]]):
            with self.assertRaisesRegex(ValueError, "cover"):
                vpa.run_theorem_p1()
        for live in (
            {"bamana_rm14_codewords": 31, "bamana_rm14_orth_a16_verified": True},
            {"bamana_rm14_codewords": True, "bamana_rm14_orth_a16_verified": True},
            {"bamana_rm14_codewords": 32, "bamana_rm14_orth_a16_verified": False},
            {"bamana_rm14_codewords": 32},
            {},
        ):
            with self.subTest(live=live):
                with mock.patch.object(vpa.vho, "run_theorem_t2", lambda live=live: dict(live)):
                    self.assertIs(vpa.run_theorem_p1()["passed"], False)
        with mock.patch.object(vpa.vho, "run_theorem_t2", lambda: {"bamana_rm14_codewords": 31}):
            with self.assertRaisesRegex(ValueError, "p1 passed must be True"):
                vpa.build_certificate()
        # A different but still complete point order changes nothing.
        baseline = vpa.run_theorem_p1()
        with mock.patch.object(vpa, "package_points", lambda: points[::-1]):
            self.assertEqual(vpa.run_theorem_p1(), baseline)

    def test_p2_refuses_a_wrong_class_or_a_wrong_closure(self) -> None:
        real = vpa.post_class_masks()
        for name in vpa.POST_CLASS_ORDER:
            if name == "self_dual":
                continue
            with self.subTest(dropped=name):
                weakened = dict(real)
                weakened[name] = 0
                with mock.patch.object(vpa, "post_class_masks", lambda weakened=weakened: dict(weakened)):
                    report = vpa.run_theorem_p2()
                self.assertIs(report["passed"], False)
                self.assertLess(report["post_test_agrees_with_closure_on"], 65535)
        # At two inputs the self-dual class lies inside the affine class, so dropping it is not
        # detected by agreement; the member count catches it.
        weakened = dict(real)
        weakened["self_dual"] = 0
        with mock.patch.object(vpa, "post_class_masks", lambda: dict(weakened)):
            report = vpa.run_theorem_p2()
        self.assertEqual(report["post_test_agrees_with_closure_on"], 65535)
        self.assertIs(report["passed"], False)
        with mock.patch.object(vpa, "compose_binary", lambda f, g, h: f):
            self.assertIs(vpa.run_theorem_p2()["passed"], False)
        with mock.patch.object(vpa, "close_under_majority_and_not", lambda: list(range(256))):
            self.assertIs(vpa.run_theorem_p2()["passed"], False)
        with mock.patch.object(vpa, "is_self_dual_ternary", lambda table: False):
            self.assertIs(vpa.run_theorem_p2()["passed"], False)

    def test_p3_refuses_broken_slices(self) -> None:
        good = [int(h, 16) for h in EXPECTED_TABLES_HEX]
        broken = (
            ("close_under_xor_and_not", lambda seed: good[:-1]),
            ("embed_binary", lambda conn, x, y: vpa.FULL_TABLE if conn == vpa.CONN_AND else 0),
            ("algebraic_degree", lambda table, n: 1),
            ("compose_binary", lambda f, g, h: vpa.CONN_AND),
        )
        for name, replacement in broken:
            with self.subTest(patched=name):
                with mock.patch.object(vpa, name, replacement):
                    self.assertIs(vpa.run_theorem_p3()["passed"], False)
        with mock.patch.object(vpa, "embed_binary", lambda conn, x, y: 0):
            with self.assertRaisesRegex(ValueError, "p3 passed must be True"):
                vpa.build_certificate()


class TestPostAffineClassForgedCertificateAndCli(unittest.TestCase):
    """Forged-certificate refusal and CLI modes."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.committed_text = vpa.DEFAULT_CERT_PATH.read_text(encoding="utf-8")
        cls.committed = json.loads(cls.committed_text)

    def test_committed_certificate_is_current(self) -> None:
        checked = vpa.check_certificate_file(vpa.DEFAULT_CERT_PATH)
        self.assertIs(checked["overall_passed"], True)
        self.assertEqual(checked["theorems"][P1_KEY]["affine_class_tables_hex"], EXPECTED_TABLES_HEX)
        self.assertEqual(vpa.format_canonical_certificate_json(checked), self.committed_text)

    def test_invariant_refusals_on_resigned_forgeries(self) -> None:
        def forged(path: tuple, value: object) -> dict:
            cert = copy.deepcopy(self.committed)
            node = cert
            for key in path[:-1]:
                node = node[key]
            node[path[-1]] = value
            return resign_cert(cert)

        cases = (
            (("schema_version",), "v0", "schema_version mismatch"),
            (("arithmetic_domain",), "floats", "arithmetic_domain mismatch"),
            (("scope_statement",), "new mathematics", "scope_statement mismatch"),
            (("package_binding",), [], "package_binding must be an object"),
            (("package_binding", "module"), "other", "package module mismatch"),
            (("package_binding", "count_field"), "x", "package count field mismatch"),
            (("package_binding", "orthogonality_field"), "x", "package orth field mismatch"),
            (("theorems",), [], "theorems must be an object"),
            (("theorems", P1_KEY), [], "p1 must be an object"),
            (("theorems", P2_KEY, "passed"), 1, "p2 passed must be True"),
            (("theorems", P3_KEY, "novelty_class"), "N2", "p3 novelty_class mismatch"),
            (("theorems", P1_KEY, "package_live_bamana_rm14_codewords"), 31, "p1 live count must be 32"),
            (("theorems", P1_KEY, "package_live_bamana_rm14_codewords"), "32", "p1 live count must be int"),
            (("theorems", P1_KEY, "package_live_bamana_rm14_orth_a16_verified"), 1, "p1 live orth flag"),
            (("theorems", P1_KEY, "three_routes_one_set"), False, "p1 three routes flag"),
            (("theorems", P1_KEY, "route_b_moebius_degree_count"), 2048, "must be 32"),
            (("theorems", P1_KEY, "route_c_xor_not_closure_count"), True, "must be int"),
            (("theorems", P1_KEY, "affine_class_tables_hex"), "0000", "p1 tables must be list"),
            (("theorems", P1_KEY, "affine_class_tables_hex"), EXPECTED_TABLES_HEX[:31], "32 entries"),
            (("theorems", P1_KEY, "weight_distribution"), {"0": 1, "8": 31}, "p1 weight distribution"),
            (("theorems", P1_KEY, "pairwise_distance_distribution"), {"8": 496}, "p1 distance distribution"),
            (("theorems", P1_KEY, "closed_under_addition"), False, "p1 closure flag"),
            (("theorems", P1_KEY, "control_one_bit_changes_still_in_family"), False, "p1 one-bit control must be int"),
            (("theorems", P1_KEY, "control_one_bit_changes_still_in_family"), 1, "p1 one-bit control must be 0"),
            (("theorems", P2_KEY, "sets_checked"), 65536, "p2 sets_checked must be 65535"),
            (("theorems", P2_KEY, "complete_sets"), 64801, "p2 complete_sets must be 64800"),
            (("theorems", P2_KEY, "incomplete_sets"), True, "p2 incomplete_sets must be int"),
            (("theorems", P2_KEY, "distinct_closures_containing_both_inputs"), 27, "must be 26"),
            (("theorems", P2_KEY, "single_connectives_complete_alone"), ["NAND"], "p2 sole connectives"),
            (("theorems", P2_KEY, "control_sets_misjudged_when_class_left_out"), [], "p2 control must be an object"),
            (("theorems", P2_KEY, "sets_blocked_by_this_class_alone"), [], "p2 sole-obstruction counts must be an object"),
            (("theorems", P2_KEY, "control_sets_misjudged_when_class_left_out", "affine"), 0, "differ for affine"),
            (("theorems", P2_KEY, "control_sets_misjudged_when_class_left_out", "self_dual"), False, "p2 control self_dual must be int"),
            (("theorems", P2_KEY, "sets_blocked_by_this_class_alone", "monotone"), "12", "p2 sole-obstruction monotone must be int"),
            (("theorems", P2_KEY, "self_dual_class_inside_affine_class_at_two_inputs"), False, "self-dual inside affine flag"),
            (("theorems", P2_KEY, "self_dual_witness_three_inputs"), [], "p2 witness must be an object"),
            (("theorems", P2_KEY, "self_dual_witness_three_inputs", "all_self_dual"), False, "must be self-dual"),
            (("theorems", P2_KEY, "self_dual_witness_three_inputs", "closure_size"), True, "closure size must be int"),
            (("theorems", P2_KEY, "self_dual_witness_three_inputs", "closure_size"), 256, "must be incomplete"),
            (("theorems", P2_KEY, "self_dual_witness_three_inputs", "three_input_functions"), 255, "function count"),
            (("theorems", P2_KEY, "self_dual_witness_three_inputs", "majority_escapes"), {"affine": False}, "majority escapes"),
            (("theorems", P2_KEY, "self_dual_witness_three_inputs", "negation_escapes"), {}, "negation escapes"),
            (("theorems", P3_KEY, "xor_true_closure_is_affine_class"), False, "p3 xor-true closure flag"),
            (("theorems", P3_KEY, "parity_test_equals_degree_test"), 1, "p3 parity-degree flag"),
            (("theorems", P3_KEY, "and_xor_closure_is_zero_preserving_class"), False, "p3 and-xor flag"),
            (("theorems", P3_KEY, "and_xor_true_complete"), False, "p3 and-xor-true flag"),
            (("theorems", P3_KEY, "non_affine_connectives_that_complete_xor_true"), "AND", "must be list"),
            (("theorems", P3_KEY, "non_affine_connectives_that_complete_xor_true"), ["AND"], "all 8"),
            (("theorems", P3_KEY, "affine_compositions_staying_affine"), 511, "must be 512"),
            (("theorems", P3_KEY, "embedded_other_connectives_in_the_32"), False, "must be int"),
            (("theorems", P3_KEY, "embedded_other_connectives_in_the_32"), 1, "must be 0"),
            (("theorems", P3_KEY, "of_the_32_reached_by_one_connective_on_two_inputs"), 32, "must be 22"),
            (("overall_passed",), 1, "overall_passed must be True"),
        )
        for path, value, pattern in cases:
            with self.subTest(path=path, value=value):
                with self.assertRaisesRegex(ValueError, pattern):
                    vpa.validate_certificate(forged(path, value))
        for not_a_dict in ([], "cert", None, 3):
            with self.assertRaisesRegex(ValueError, "certificate must be a JSON object"):
                vpa.validate_certificate(not_a_dict)

        wrong_keys = copy.deepcopy(self.committed)
        del wrong_keys["theorems"][P2_KEY]["control_sets_misjudged_when_class_left_out"]["affine"]
        with self.assertRaisesRegex(ValueError, "p2 control keys"):
            vpa.validate_certificate(resign_cert(wrong_keys))
        wrong_keys = copy.deepcopy(self.committed)
        wrong_keys["theorems"][P2_KEY]["sets_blocked_by_this_class_alone"]["sixth"] = 0
        with self.assertRaisesRegex(ValueError, "p2 sole-obstruction keys"):
            vpa.validate_certificate(resign_cert(wrong_keys))

    def test_digest_and_live_oracle_refusals(self) -> None:
        cert = copy.deepcopy(self.committed)
        cert["theorems"][P1_KEY]["affine_class_tables_hex"][0] = "0001"
        with self.assertRaisesRegex(ValueError, "payload_sha256 digest mismatch"):
            vpa.validate_certificate(cert)
        # Re-hashed forgeries of fields the invariant list does not name are caught by recomputation.
        with self.assertRaisesRegex(ValueError, "diverges from freshly recomputed"):
            vpa.validate_certificate(resign_cert(cert))
        cert = copy.deepcopy(self.committed)
        cert["theorems"][P2_KEY]["class_members_among_16_connectives"]["affine"] = 9
        with self.assertRaisesRegex(ValueError, "diverges from freshly recomputed"):
            vpa.validate_certificate(resign_cert(cert))
        cert = copy.deepcopy(self.committed)
        cert["extra_field"] = "x"
        with self.assertRaisesRegex(ValueError, "diverges from freshly recomputed"):
            vpa.validate_certificate(resign_cert(cert))

        cert = copy.deepcopy(self.committed)
        cert["certificate_sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "certificate_sha256 digest mismatch"):
            vpa.validate_certificate(cert)
        for key, bad in (("payload_sha256", "abc"), ("certificate_sha256", 7), ("payload_sha256", "G" * 64)):
            cert = copy.deepcopy(self.committed)
            cert[key] = bad
            with self.assertRaisesRegex(ValueError, f"{key} must be 64-hex"):
                vpa.validate_certificate(cert)

    def test_on_disk_refusals(self) -> None:
        with self.assertRaisesRegex(ValueError, "cert_path must be Path"):
            vpa.check_certificate_file(str(vpa.DEFAULT_CERT_PATH))  # type: ignore[arg-type]
        with tempfile.TemporaryDirectory() as tmp:
            cpath = Path(tmp) / "cert.json"
            with self.assertRaisesRegex(ValueError, "certificate file not found"):
                vpa.check_certificate_file(cpath)
            cpath.write_bytes(self.committed_text.replace("\n", "\r\n").encode("utf-8"))
            with self.assertRaisesRegex(ValueError, "carriage return"):
                vpa.check_certificate_file(cpath)
            cpath.write_text(self.committed_text + "\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "formatting is not canonical"):
                vpa.check_certificate_file(cpath)
            cpath.write_text(json.dumps(self.committed, sort_keys=True) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "formatting is not canonical"):
                vpa.check_certificate_file(cpath)
            doubled = self.committed_text.replace('{\n', '{\n  "overall_passed": true,\n', 1)
            cpath.write_text(doubled, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate JSON key"):
                vpa.check_certificate_file(cpath)
            floated = self.committed_text.replace('"sets_checked": 65535', '"sets_checked": 65535.0')
            self.assertNotEqual(floated, self.committed_text)
            cpath.write_text(floated, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "forbidden JSON number"):
                vpa.check_certificate_file(cpath)

    def test_cli_modes(self) -> None:
        buf = io.StringIO()
        with mock.patch("sys.stdout", buf):
            self.assertEqual(vpa.main([]), 0)
            self.assertEqual(vpa.main(["--check"]), 0)
        line = f"PASS post_affine_class_certificate.json certificate_sha256={self.committed['certificate_sha256']}\n"
        self.assertEqual(buf.getvalue(), line + line)

        buf_j = io.StringIO()
        with mock.patch("sys.stdout", buf_j):
            self.assertEqual(vpa.main(["--json"]), 0)
        self.assertEqual(buf_j.getvalue(), self.committed_text)

        with tempfile.TemporaryDirectory() as tmp:
            cpath = Path(tmp) / "written.json"
            buf_w = io.StringIO()
            with mock.patch("sys.stdout", buf_w):
                self.assertEqual(vpa.main(["--write", "--cert-path", str(cpath)]), 0)
            self.assertEqual(
                buf_w.getvalue(),
                f"WROTE written.json certificate_sha256={self.committed['certificate_sha256']}\n",
            )
            self.assertEqual(cpath.read_text(encoding="utf-8"), self.committed_text)

        with mock.patch("sys.stderr", io.StringIO()):
            with self.assertRaises(SystemExit) as ctx:
                vpa.main(["--check", "--write"])
        self.assertEqual(ctx.exception.code, 2)

        cmd = [sys.executable, "-I", "-B"]
        if not __debug__:
            cmd.append("-O")
        if "error" in sys.warnoptions:
            cmd.extend(["-W", "error"])
        cmd.extend([str(VERIFIER_PATH), "--json"])
        proc = subprocess.run(cmd, check=True, capture_output=True, text=True)
        self.assertEqual(proc.stdout, self.committed_text)


if __name__ == "__main__":
    unittest.main()
