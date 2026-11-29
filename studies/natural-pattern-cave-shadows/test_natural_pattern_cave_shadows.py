#!/usr/bin/env python3
"""Must-fail R5, AST-hygiene, leak-free, and 3x -I isolated verification suite
for studies/natural-pattern-cave-shadows.

Zero bare asserts, zero stdout on pass, passes under -I -B, -I -O -B, and -I -B -W error.
"""
from __future__ import annotations

import ast
import copy
from contextlib import redirect_stderr, redirect_stdout
from fractions import Fraction
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock


STUDY_DIR = Path(__file__).resolve().parent
if str(STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(STUDY_DIR))

import exact_operators as eo  # noqa: E402
import verify_study as vs  # noqa: E402


EXACT_PATH = STUDY_DIR / "exact_operators.py"
VERIFIER_PATH = STUDY_DIR / "verify_study.py"
TEST_PATH = Path(__file__).resolve()


def _copy_writable(src: Path, dst: Path) -> None:
    shutil.copy2(src, dst)
    os.chmod(dst, 0o644)


def _resign_receipt(doc: dict) -> dict:
    unsigned = {k: v for k, v in doc.items() if k not in ("payload_sha256", "certificate_sha256")}
    doc["payload_sha256"] = eo.sha256_bytes(eo.canonical_json_bytes(unsigned))
    with_p = dict(unsigned)
    with_p["payload_sha256"] = doc["payload_sha256"]
    doc["certificate_sha256"] = eo.sha256_bytes(eo.canonical_json_bytes(with_p))
    return doc


class TestStudyHygieneAndZeroLeaks(unittest.TestCase):
    """Static AST hygiene, zero-float pure-Q guarantee, and leak scanning."""

    def test_zero_bare_asserts_and_exact_module_zero_float_zero_div(self) -> None:
        forbidden_exact_attrs = {
            "log", "log2", "log10", "log1p", "sin", "cos", "tan",
            "asin", "acos", "atan", "sqrt", "exp", "pow",
        }
        for py_path in (EXACT_PATH, VERIFIER_PATH, TEST_PATH):
            src = eo.read_strict_utf8_text(py_path)
            tree = ast.parse(src, filename=py_path.name)
            for node in ast.walk(tree):
                self.assertNotIsInstance(node, ast.Assert, f"bare assert forbidden in {py_path.name}")
                if py_path == EXACT_PATH:
                    if isinstance(node, ast.Constant):
                        self.assertIsNot(type(node.value), float, f"float literal in exact_operators.py:{getattr(node, 'lineno', 0)}")
                    self.assertNotIsInstance(node, ast.Div, f"ast.Div forbidden in exact_operators.py:{getattr(node, 'lineno', 0)}")
                    if isinstance(node, ast.Import):
                        for alias in node.names:
                            self.assertNotIn(alias.name, ("math", "cmath", "random", "numpy", "scipy", "torch"))
                    if isinstance(node, ast.ImportFrom):
                        self.assertNotIn(node.module, ("math", "cmath", "random", "numpy", "scipy", "torch"))
                    if isinstance(node, ast.Call):
                        if isinstance(node.func, ast.Name):
                            self.assertNotEqual(node.func.id, "float")
                        if isinstance(node.func, ast.Attribute):
                            self.assertNotIn(node.func.attr, forbidden_exact_attrs)

    def test_zero_internal_ids_and_zero_host_leaks_across_study(self) -> None:
        banned_tokens = (
            "/" + "home" + "/",
            "/" + "Users" + "/",
            "Track " + "S",
            "EXP-" + "Q",
            "KG-" + "CLOUD",
            "KG-" + "SONAR",
            "KG-" + "WAVE",
            "KG-" + "CHEM",
            "SOP-" + "14",
            "SOP-" + "15",
            "SOP-" + "16",
            "CS-" + "06",
            "CS-" + "09",
            "AUDIT-" + "0",
            "AUDIT-" + "1",
            "shipper-" + "f0",
        )
        regex_banned = re.compile(r"\bS1[89]\d\b|\btrack-s\d+|#4[89]\d{2}\b", re.IGNORECASE)
        for p in sorted(STUDY_DIR.rglob("*")):
            if p.is_dir():
                continue
            self.assertFalse(p.is_symlink(), f"symlink forbidden: {p.name}")
            self.assertNotEqual(p.suffix, ".pyc")
            text = eo.read_strict_utf8_text(p)
            for tok in banned_tokens:
                self.assertNotIn(tok, text, f"forbidden token {tok!r} in {p.name}")
            self.assertIsNone(regex_banned.search(text), f"forbidden internal id pattern in {p.name}")


class TestSafeIOAndStrictJSONRefusals(unittest.TestCase):
    """R5 negative controls for O_NOFOLLOW, fstat, CRLF, BOM, and strict JSON."""

    def test_io_and_json_refusal_controls(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)

            target = tdir / "real.json"
            target.write_text("{}", encoding="utf-8", newline="\n")
            sym = tdir / "link.json"
            sym.symlink_to(target)
            with self.assertRaises(eo.StudyError) as ctx:
                eo.read_regular_bytes_capped(sym)
            self.assertEqual(ctx.exception.code, "UNSAFE_FILE")

            subdir = tdir / "adir"
            subdir.mkdir()
            with self.assertRaises(eo.StudyError) as ctx_dir:
                eo.read_regular_bytes_capped(subdir)
            self.assertEqual(ctx_dir.exception.code, "NON_REGULAR_FILE")

            big = tdir / "big.txt"
            big.write_bytes(b"a" * 256)
            with self.assertRaises(eo.StudyError) as ctx_big:
                eo.read_regular_bytes_capped(big, max_bytes=128)
            self.assertEqual(ctx_big.exception.code, "FILE_TOO_LARGE")

            crlf = tdir / "crlf.txt"
            crlf.write_bytes(b"abc\r\ndef\n")
            with self.assertRaises(eo.StudyError) as ctx_crlf:
                eo.read_strict_utf8_text(crlf)
            self.assertEqual(ctx_crlf.exception.code, "CRLF_FORBIDDEN")

            bom = tdir / "bom.txt"
            bom.write_bytes(b"\xef\xbb\xbf{}")
            with self.assertRaises(eo.StudyError) as ctx_bom:
                eo.read_strict_utf8_text(bom)
            self.assertEqual(ctx_bom.exception.code, "BOM_FORBIDDEN")

            with self.assertRaises(eo.StudyError) as ctx_dup:
                eo.strict_json_loads('{"a": 1, "a": 2}')
            self.assertEqual(ctx_dup.exception.code, "JSON_DUP_KEY")

            with self.assertRaises(eo.StudyError) as ctx_nan:
                eo.strict_json_loads('{"x": NaN}')
            self.assertEqual(ctx_nan.exception.code, "JSON_NONFINITE")


class TestExactMathAndReceiptTamperControls(unittest.TestCase):
    """R5 must-fail controls for pure-Q invariants and committed JSON receipt."""

    def test_exact_primitives_and_r5_witnesses(self) -> None:
        self.assertEqual(eo.qdiv(Fraction(3, 4), Fraction(9, 8)), Fraction(2, 3))
        with self.assertRaises(eo.StudyError) as ctx_z:
            eo.qdiv(Fraction(1, 1), Fraction(0, 1))
        self.assertEqual(ctx_z.exception.code, "ZERO_DIVISION")

        self.assertTrue(eo.is_exact_int(7))
        self.assertFalse(eo.is_exact_int(True))
        self.assertEqual(eo.str_to_q("27/22", "z"), Fraction(27, 22))
        with self.assertRaises(eo.StudyError):
            eo.str_to_q("2/4", "unreduced")

        res = eo.run_all_exact_witnesses(run_tamper_controls=True)
        self.assertTrue(res["pure_q_zero_float"])
        self.assertEqual(res["r5_tamper_kills_count"], 6)
        self.assertEqual(res["a16_lattice_bounds"]["c16_codewords"], 2048)
        self.assertEqual(res["a16_lattice_bounds"]["c16_weight4_count"], 140)
        self.assertEqual(res["orthogonal_frames_and_minimax"]["had16_3_minimax_t6_q"], "-3/7")
        self.assertEqual(res["orthogonal_frames_and_minimax"]["vladimirov_kozyrev_eigenfunctions_verified"], 78)

        with self.assertRaises(eo.StudyError) as ctx_smi:
            eo.parse_smiles_graph("c1ccccc")
        self.assertEqual(ctx_smi.exception.code, "SMILES_UNCLOSED_RING")

        bad_tri = [
            [Fraction(0, 1), Fraction(1, 1), Fraction(9, 1), Fraction(1, 1)],
            [Fraction(1, 1), Fraction(0, 1), Fraction(1, 1), Fraction(1, 1)],
            [Fraction(9, 1), Fraction(1, 1), Fraction(0, 1), Fraction(1, 1)],
            [Fraction(1, 1), Fraction(1, 1), Fraction(1, 1), Fraction(0, 1)],
        ]
        with self.assertRaises(eo.StudyError) as ctx_tri:
            eo.exact_gromov_delta_rational(bad_tri)
        self.assertEqual(ctx_tri.exception.code, "METRIC_TRIANGLE_VIOLATION")

    def test_committed_receipt_valid_and_refuses_tampering(self) -> None:
        loaded = vs.check_receipt_file(vs.DEFAULT_RECEIPT_PATH)
        self.assertTrue(loaded["overall_passed"])

        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            copy_p = tdir / "receipt.json"
            _copy_writable(vs.DEFAULT_RECEIPT_PATH, copy_p)

            # 1. Tamper field + re-sign SHA-256 -> caught by live recomputation parity
            forged = json.loads(copy_p.read_text(encoding="utf-8"))
            forged["empirical_arcs"]["arc4_chemosensory_geometry_and_evolutionary_taste"]["chemtastesdb_v21_valid_smiles"] = 9999
            forged = _resign_receipt(forged)
            copy_p.write_text(vs.json_dumps_pretty(forged), encoding="utf-8", newline="\n")
            with self.assertRaises(eo.StudyError) as ctx_drift:
                vs.check_receipt_file(copy_p)
            self.assertEqual(ctx_drift.exception.code, "RECEIPT_DRIFT")

            # 2. Tamper boolean-for-int or overall_passed=False
            forged_bool = json.loads(eo.read_strict_utf8_text(vs.DEFAULT_RECEIPT_PATH))
            forged_bool["overall_passed"] = False
            with self.assertRaises(eo.StudyError) as ctx_ov:
                vs.validate_receipt(forged_bool)
            self.assertEqual(ctx_ov.exception.code, "RECEIPT_OVERALL")

            # 3. CLI fail-closed exit code 2 on tampered file
            out_buf = io.StringIO()
            err_buf = io.StringIO()
            with redirect_stdout(out_buf), redirect_stderr(err_buf):
                rc_bad = vs.main(["--check", "--cert-path", str(copy_p)])
            self.assertEqual(rc_bad, 2)
            self.assertIn("FAIL RECEIPT_DRIFT", err_buf.getvalue())

            # 4. CLI --write and --json and --check roundtrip
            gen_p = tdir / "fresh.json"
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                rc_w = vs.main(["--write", "--cert-path", str(gen_p)])
            self.assertEqual(rc_w, 0)
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                rc_c = vs.main(["--check", "--cert-path", str(gen_p)])
            self.assertEqual(rc_c, 0)

    def test_three_mode_cli_parity(self) -> None:
        outputs: list[bytes] = []
        for flags in (["-I", "-B"], ["-I", "-O", "-B"], ["-I", "-B", "-W", "error"]):
            proc = subprocess.run(
                [sys.executable, *flags, str(VERIFIER_PATH), "--check"],
                cwd=str(STUDY_DIR),
                capture_output=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr.decode("utf-8", "replace"))
            outputs.append(proc.stdout)
        self.assertEqual(outputs[0], outputs[1])
        self.assertEqual(outputs[0], outputs[2])


class TestRecordedFigureTamperControls(unittest.TestCase):
    """Negative controls: a tampered recorded figure must fail, even when the receipt is re-sealed."""

    def _fail_ids(self, arcs: dict, docs: dict | None = None) -> list[str]:
        results = vs.evaluate_empirical_checks(arcs, vs.read_study_documents() if docs is None else docs)
        return [r["id"] for r in results if not r["passed"]]

    def test_untampered_recorded_figures_pass_and_overall_is_derived(self) -> None:
        arcs = vs.recorded_empirical_arcs()
        self.assertEqual(self._fail_ids(arcs), [])
        receipt = vs.build_receipt()
        self.assertTrue(receipt["overall_passed"])
        self.assertEqual(receipt["overall_passed"], all(c["passed"] for c in receipt["empirical_checks"]))
        self.assertEqual(receipt["empirical_arcs_status"], "recorded_source_claims_not_replayable_from_this_tree")
        self.assertNotIn("minimax_bayes_risk", receipt["live_stdlib_checks"])

    def test_tampered_headline_figures_fail_with_named_checks(self) -> None:
        a1, a2, a3, a4 = (
            "arc1_weight_clouds_and_actgram_ef",
            "arc2_odontocete_biosonar_tomography",
            "arc3_natural_waveform_atlas",
            "arc4_chemosensory_geometry_and_evolutionary_taste",
        )
        cases = [
            # (mutation, check id that must fail)
            (lambda a: a[a1].__setitem__("r_cell_mean_ratio", 9.9999), "EMP_DOC_00"),
            (lambda a: a[a4]["evolutionary_minimax_recorded"].__setitem__("implied_fn_fp_cost_ratio", 99.0), "EMP_DOC_31"),
            (lambda a: a[a4]["evolutionary_minimax_recorded"].__setitem__("implied_fn_fp_cost_ratio", 20.0), "EMP_A4_MINIMAX_BOUND"),
            (lambda a: a[a4]["hyperbolic_h3_vs_euclidean_r3_stress_ratio"].__setitem__("Hallem_2006_pos", 0.7001), "EMP_A4_STRESS_RANGE"),
            (lambda a: a[a3]["cave_shadow_4regime_falsification"].__setitem__("p_acc", 0.90), "EMP_A3_F1"),
            (lambda a: a[a2].__setitem__("invariants_beating_iaaft_p0001", "0/5"), "EMP_A2_BEATS_IAAFT"),
            (lambda a: a[a1]["actgram_ef_unlock"].__setitem__("qwen25_1p5b_wt2_ppl_after", 20.0), "EMP_A1_PPL_AFTER"),
            (lambda a: a[a3].__setitem__("cal_clips", 0), "EMP_A3_CLIPS"),
        ]
        for mutate, expected_id in cases:
            arcs = copy.deepcopy(vs.recorded_empirical_arcs())
            mutate(arcs)
            self.assertIn(expected_id, self._fail_ids(arcs), expected_id)

    def test_tampered_doc_figures_fail(self) -> None:
        arcs = vs.recorded_empirical_arcs()
        docs = vs.read_study_documents()
        stale = dict(docs)
        stale["README.md"] = docs["README.md"].replace("0.5046\u20130.6526", "0.5046\u20130.5929")
        self.assertNotEqual(stale["README.md"], docs["README.md"])
        self.assertIn("EMP_A4_STRESS_RANGE", self._fail_ids(arcs, stale))
        stale2 = dict(docs)
        stale2["STUDY_REPORT.md"] = docs["STUDY_REPORT.md"].replace("36.50", "99.00")
        self.assertIn("EMP_DOC_39", self._fail_ids(arcs, stale2))

    def test_tampered_literal_cannot_be_resealed_into_a_passing_receipt(self) -> None:
        tampered = copy.deepcopy(vs.recorded_empirical_arcs())
        tampered["arc4_chemosensory_geometry_and_evolutionary_taste"]["evolutionary_minimax_recorded"]["implied_fn_fp_cost_ratio"] = 99.0
        with mock.patch.object(vs, "recorded_empirical_arcs", return_value=tampered):
            with self.assertRaises(eo.StudyError) as ctx:
                vs.build_receipt()
        self.assertEqual(ctx.exception.code, "EMP_DOC_31")
        with tempfile.TemporaryDirectory() as tmp:
            out_p = Path(tmp) / "tampered.json"
            with mock.patch.object(vs, "recorded_empirical_arcs", return_value=tampered):
                with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                    rc = vs.main(["--write", "--cert-path", str(out_p)])
            self.assertEqual(rc, 2)
            self.assertFalse(out_p.exists())


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    buf = io.StringIO()
    res = unittest.TextTestRunner(stream=buf, verbosity=0).run(suite)
    if not res.wasSuccessful():
        sys.stderr.write(buf.getvalue())
        raise SystemExit(1)
    raise SystemExit(0)
