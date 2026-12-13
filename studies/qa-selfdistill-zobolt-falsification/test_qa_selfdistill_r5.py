#!/usr/bin/env python3
"""Assertion-free R5 tamper-refusal, AST-hygiene, leak-free, and 3x -I isolated test suite
for studies/qa-selfdistill-zobolt-falsification.

Zero bare asserts, zero stdout bytes on pass, passes under -I -B, -I -O -B, and -I -B -W error.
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

import verify_qa_selfdistill_offline as vq  # noqa: E402


VERIFIER_PATH = STUDY_DIR / "verify_qa_selfdistill_offline.py"
TEST_PATH = Path(__file__).resolve()
WORKFLOW_PATH = STUDY_DIR.parent.parent / ".github" / "workflows" / "verify-qa-selfdistill-zobolt.yml"

PURE_Q_FUNC_NAMES = frozenset({
    "qdiv",
    "had163_matrix_q",
    "prove_had163_ortho_exact_q",
    "_sr_outcomes_q",
    "prove_quzo_qrge_bias_exact_q",
    "prove_zobolt_inv_mu2_cancellation_exact_q",
})


def _copy_writable(src: Path, dst: Path) -> None:
    shutil.copy2(src, dst)
    os.chmod(dst, 0o644)


def _resign_verdict(doc: dict) -> dict:
    unsigned = {k: v for k, v in doc.items() if k not in ("payload_sha256", "certificate_sha256")}
    doc["payload_sha256"] = vq.sha256_bytes(vq.canonical_json_bytes(unsigned))
    with_p = dict(unsigned)
    with_p["payload_sha256"] = doc["payload_sha256"]
    doc["certificate_sha256"] = vq.sha256_bytes(vq.canonical_json_bytes(with_p))
    return doc


class TestStudyHygieneAndZeroLeaks(unittest.TestCase):
    """Static AST hygiene, pure-Q zero-float guarantee, and zero internal-ID / host-leak checks."""

    def test_zero_bare_asserts_and_pure_q_exact_functions(self) -> None:
        v_res = vq.scan_python_ast_and_hygiene(VERIFIER_PATH)
        self.assertEqual(v_res["bare_assert_count"], 0)
        self.assertEqual(v_res["ast_dup_def_count"], 0)
        self.assertEqual(v_res["backprop_ast_calls"], 0)
        self.assertEqual(v_res["backprop_raw_hits"], 0)
        self.assertEqual(v_res["lf_isolation_ast_violations"], 0)
        self.assertEqual(v_res["python_home_leaks"], 0)
        self.assertEqual(v_res["python_cr_bytes"], 0)

        t_raw = vq.read_regular_bytes_nofollow(TEST_PATH, max_bytes=4 * 1024 * 1024)
        t_res = vq.scan_python_ast_source(t_raw, label=TEST_PATH.name)
        self.assertEqual(t_res["bare_assert_count"], 0)
        self.assertEqual(t_res["ast_dup_def_count"], 0)
        self.assertEqual(t_res["backprop_raw_hits"], 0)
        self.assertEqual(t_res["lf_isolation_ast_violations"], 0)
        self.assertEqual(t_res["python_home_leaks"], 0)
        self.assertEqual(t_res["python_cr_bytes"], 0)

        allowed_pure_q_names = PURE_Q_FUNC_NAMES | {
            "Fraction", "int", "bool", "str", "len", "range", "enumerate", "zip",
            "sum", "min", "max", "abs", "all", "any", "sorted", "list", "tuple",
            "dict", "set", "frozenset", "isinstance", "repr", "require_ok",
        }
        allowed_pure_q_attrs = {"append", "extend", "numerator", "denominator"}
        src = vq.read_strict_utf8_text(VERIFIER_PATH)
        tree = ast.parse(src, filename=VERIFIER_PATH.name)
        checked_funcs: set[str] = set()
        for node in tree.body:
            if isinstance(node, ast.FunctionDef) and node.name in PURE_Q_FUNC_NAMES:
                checked_funcs.add(node.name)
                for sub in ast.walk(node):
                    if isinstance(sub, ast.Constant):
                        self.assertIsNot(type(sub.value), float, f"float literal in pure-Q {node.name}")
                    self.assertNotIsInstance(sub, ast.Div, f"ast.Div forbidden in pure-Q {node.name}")
                    self.assertNotIsInstance(sub, (ast.Import, ast.ImportFrom), f"import forbidden in pure-Q {node.name}")
                    if isinstance(sub, ast.Call):
                        if isinstance(sub.func, ast.Name):
                            self.assertIn(sub.func.id, allowed_pure_q_names, f"disallowed call {sub.func.id} in pure-Q {node.name}")
                        elif isinstance(sub.func, ast.Attribute):
                            self.assertIn(sub.func.attr, allowed_pure_q_attrs, f"disallowed attr call {sub.func.attr} in pure-Q {node.name}")
                        else:
                            self.fail(f"disallowed call form in pure-Q {node.name}")
        self.assertEqual(checked_funcs, PURE_Q_FUNC_NAMES)

    def test_zero_internal_ids_and_zero_host_leaks_across_study_and_workflow(self) -> None:
        hyg = vq.scan_study_hygiene(STUDY_DIR, check_unlisted=True)
        self.assertEqual(hyg["study_cr_files"], 0)
        self.assertEqual(hyg["study_home_leaks"], 0)
        self.assertEqual(hyg["internal_id_hits"], 0)
        self.assertEqual(hyg["pycache_count"], 0)
        self.assertEqual(hyg["weight_file_count"], 0)
        self.assertEqual(hyg["unlisted_file_count"], 0)

        id_pats = vq._internal_id_patterns()
        leaks = vq._leak_needles()
        files_to_scan = [p for p in sorted(STUDY_DIR.rglob("*")) if not p.is_dir()]
        if WORKFLOW_PATH.is_file():
            files_to_scan.append(WORKFLOW_PATH)
        for p in files_to_scan:
            self.assertFalse(p.is_symlink(), f"symlink forbidden: {p.name}")
            self.assertNotIn(p.suffix, (".pyc", ".pyo"))
            text = vq.read_strict_utf8_text(p)
            for nd in leaks:
                self.assertNotIn(nd, text, f"host leak {nd!r} in {p.name}")
            for lbl, pat in id_pats:
                self.assertIsNone(pat.search(text), f"forbidden internal id {lbl} in {p.name}")


class TestSafeIOAndStrictJSONRefusals(unittest.TestCase):
    """R5 negative controls for O_NOFOLLOW, fstat, CRLF, BOM, and strict JSON."""

    def test_io_and_json_refusal_controls(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)

            target = tdir / "real.json"
            target.write_text("{}", encoding="utf-8", newline="\n")
            sym = tdir / "link.json"
            sym.symlink_to(target)
            with self.assertRaises(vq.HygieneError) as ctx_sym:
                vq.read_regular_bytes_nofollow(sym)
            self.assertEqual(ctx_sym.exception.code, "UNSAFE_FILE")

            subdir = tdir / "adir"
            subdir.mkdir()
            with self.assertRaises(vq.HygieneError) as ctx_dir:
                vq.read_regular_bytes_nofollow(subdir)
            self.assertEqual(ctx_dir.exception.code, "NON_REGULAR_FILE")

            big = tdir / "big.txt"
            big.write_bytes(b"a" * 256)
            with self.assertRaises(vq.StudyVerificationError) as ctx_big:
                vq.read_regular_bytes_nofollow(big, max_bytes=128)
            self.assertEqual(ctx_big.exception.code, "FILE_TOO_LARGE")

            crlf = tdir / "crlf.txt"
            crlf.write_bytes(b"abc\r\ndef\n")
            with self.assertRaises(vq.HygieneError) as ctx_crlf:
                vq.read_strict_utf8_text(crlf)
            self.assertEqual(ctx_crlf.exception.code, "CRLF_FORBIDDEN")

            bom = tdir / "bom.txt"
            bom.write_bytes(b"\xef\xbb\xbf{}")
            with self.assertRaises(vq.HygieneError) as ctx_bom:
                vq.read_strict_utf8_text(bom)
            self.assertEqual(ctx_bom.exception.code, "BOM_FORBIDDEN")

            with self.assertRaises(vq.StudyVerificationError) as ctx_dup:
                vq.parse_json_bytes_strict(b'{"a": 1, "a": 2}', "dup")
            self.assertEqual(ctx_dup.exception.code, "JSON_DUP_KEY")

            with self.assertRaises(vq.StudyVerificationError) as ctx_nan:
                vq.parse_json_bytes_strict(b'{"x": NaN}', "nan")
            self.assertEqual(ctx_nan.exception.code, "JSON_NONFINITE")

            with self.assertRaises(vq.StudyVerificationError) as ctx_ovf:
                vq.parse_json_bytes_strict(b'{"x": 1e999}', "ovf")
            self.assertEqual(ctx_ovf.exception.code, "JSON_NONFINITE")

            with self.assertRaises(vq.StudyVerificationError) as ctx_und:
                vq.parse_json_bytes_strict(b'{"x": 1e-999}', "und")
            self.assertEqual(ctx_und.exception.code, "JSON_FLOAT_UNDERFLOW")


class TestExactMathAndVerdictTamperControls(unittest.TestCase):
    """R5 must-fail controls for pure-Q proofs, verdict sealing, paired outcomes, and doc cross-checks."""

    def test_exact_q_proofs_and_zero_division_guard(self) -> None:
        self.assertEqual(vq.qdiv(Fraction(3, 4), Fraction(9, 8)), Fraction(2, 3))
        with self.assertRaises(vq.StudyVerificationError) as ctx_z:
            vq.qdiv(Fraction(1, 1), Fraction(0, 1))
        self.assertEqual(ctx_z.exception.code, "ZERO_DIVISION")

        had = vq.prove_had163_ortho_exact_q()
        self.assertTrue(had["exact_ortho"])
        self.assertEqual(had["max_off_diag"], "0")
        self.assertEqual(had["dim"], 16)

        qrge = vq.prove_quzo_qrge_bias_exact_q()
        self.assertTrue(qrge["qrge2_exact_unbiased"])
        self.assertEqual(qrge["qrge2_bias_sum_q"], "0")
        self.assertEqual(qrge["qrge1_bias_sum_q"], "38/11025")
        self.assertTrue(qrge["qrge1_strictly_biased"])

        bolt = vq.prove_zobolt_inv_mu2_cancellation_exact_q()
        self.assertTrue(bolt["matched_var_zero"])
        self.assertEqual(bolt["var_matched_q"], "0")
        self.assertEqual(bolt["var_mismatched_q"], "625/2")
        self.assertEqual(bolt["true_slope_q"], "3/4")

    def test_verdict_valid_and_refuses_tampering_and_resealing(self) -> None:
        verdict = vq.check_verdict_file(STUDY_DIR / vq.VERDICT_FILENAME)
        self.assertEqual(verdict["decision"], "FALSIFIED")
        self.assertFalse(verdict["overall_pass"])
        self.assertEqual(verdict["best_lf_arm"], "LF_QA_CHOICE_KL_WT2")
        self.assertFalse(verdict["gates"]["G1_label_free_efficacy"]["pass"])
        self.assertFalse(verdict["gates"]["G2_mechanistic_capture"]["pass"])
        self.assertFalse(verdict["gates"]["G3_zero_backprop_isolation"]["pass"])
        self.assertTrue(verdict["gates"]["G4_hardware_telemetry_probes"]["pass"])
        self.assertEqual(verdict["r5_closure_probes"]["passed_count"], 92)

        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            copy_v = tdir / "verdict.json"
            _copy_writable(STUDY_DIR / vq.VERDICT_FILENAME, copy_v)

            # 1. Tamper field AND re-sign SHA-256 -> caught by live deterministic recomputation
            forged = json.loads(copy_v.read_text(encoding="utf-8"))
            forged["capture_fraction"] = 0.75
            forged = _resign_verdict(forged)
            copy_v.write_text(vq.pretty_json_text(forged), encoding="utf-8", newline="\n")
            with self.assertRaises(vq.StudyVerificationError) as ctx_drift:
                vq.check_verdict_file(copy_v)
            self.assertEqual(ctx_drift.exception.code, "VERDICT_DRIFT")

            # 2. Tamper decision/overall_pass -> caught immediately
            forged_dec = json.loads((STUDY_DIR / vq.VERDICT_FILENAME).read_text(encoding="utf-8"))
            forged_dec["decision"] = "ALL_GATES_PASSED"
            forged_dec["overall_pass"] = True
            with self.assertRaises(vq.StudyVerificationError) as ctx_dec:
                vq.validate_verdict_obj(forged_dec)
            self.assertEqual(ctx_dec.exception.code, "VERDICT_DECISION")

            # 3. Non-canonical whitespace formatting -> caught by VERDICT_FORMAT
            non_canon = tdir / "non_canon.json"
            non_canon.write_text((STUDY_DIR / vq.VERDICT_FILENAME).read_text(encoding="utf-8") + "\n", encoding="utf-8", newline="\n")
            with self.assertRaises(vq.StudyVerificationError) as ctx_fmt:
                vq.check_verdict_file(non_canon)
            self.assertEqual(ctx_fmt.exception.code, "VERDICT_FORMAT")

            # 4. CLI fail-closed exit code 2 on tampered verdict
            out_buf = io.StringIO()
            err_buf = io.StringIO()
            with redirect_stdout(out_buf), redirect_stderr(err_buf):
                rc_bad = vq.main(["--check", "--verdict-path", str(copy_v)])
            self.assertEqual(rc_bad, 2)
            self.assertIn("FAIL VERDICT_DRIFT", err_buf.getvalue())

            # 5. CLI --check fails (exit 2) when paired_outcomes.json is tampered
            copy_out = tdir / "outcomes.json"
            tampered_out = json.loads((STUDY_DIR / vq.OUTCOMES_FILENAME).read_text(encoding="utf-8"))
            tampered_out["runtime_stats"]["backprop_bytes"] = 64
            copy_out.write_text(json.dumps(tampered_out), encoding="utf-8", newline="\n")
            err_out = io.StringIO()
            with redirect_stdout(io.StringIO()), redirect_stderr(err_out):
                rc_out = vq.main(["--check", "--outcomes-path", str(copy_out)])
            self.assertEqual(rc_out, 2)
            self.assertIn("FAIL DOC_RP_OUT_SHA", err_out.getvalue())

            # 5b. Flipping a continuous outcome vector (L_ans) with matching REPORT hash still fails VERDICT_DRIFT
            tampered_out2 = json.loads((STUDY_DIR / vq.OUTCOMES_FILENAME).read_text(encoding="utf-8"))
            tampered_out2["eval_arms"]["K1_FROZEN"]["L_ans"][0] = -9.999
            copy_out2 = tdir / "outcomes2.json"
            copy_out2.write_text(json.dumps(tampered_out2), encoding="utf-8", newline="\n")
            tampered_report = tdir / "REPORT.md"
            new_out_sha = vq.sha256_bytes(copy_out2.read_bytes())
            orig_out_sha = verdict["paired_outcomes_sha256"]
            tampered_report.write_text(
                (STUDY_DIR / vq.REPORT_FILENAME).read_text(encoding="utf-8").replace(orig_out_sha, new_out_sha),
                encoding="utf-8",
                newline="\n",
            )
            err_out2 = io.StringIO()
            with redirect_stdout(io.StringIO()), redirect_stderr(err_out2):
                rc_out2 = vq.main(["--check", "--outcomes-path", str(copy_out2), "--report-path", str(tampered_report)])
            self.assertEqual(rc_out2, 2)
            self.assertIn("FAIL VERDICT_DRIFT", err_out2.getvalue())

            # 6. CLI --check fails (exit 2) when spec is tampered
            copy_spec = tdir / "spec.json"
            tampered_spec = json.loads((STUDY_DIR / vq.SPEC_FILENAME).read_text(encoding="utf-8"))
            tampered_spec["immutable_anchors"]["explicit_bos_token_id"] = 999
            copy_spec.write_text(vq.pretty_json_text(tampered_spec), encoding="utf-8", newline="\n")
            err_spec = io.StringIO()
            with redirect_stdout(io.StringIO()), redirect_stderr(err_spec):
                rc_spec = vq.main(["--check", "--spec-path", str(copy_spec)])
            self.assertEqual(rc_spec, 2)
            self.assertIn("FAIL SPEC_SHA_MISMATCH", err_spec.getvalue())

            # 7. CLI --write, --json, and --check roundtrip on temp verdict path
            gen_v = tdir / "fresh_verdict.json"
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                rc_w = vq.main(["--write", "--verdict-path", str(gen_v)])
            self.assertEqual(rc_w, 0)
            json_buf = io.StringIO()
            with redirect_stdout(json_buf), redirect_stderr(io.StringIO()):
                rc_j = vq.main(["--json"])
            self.assertEqual(rc_j, 0)
            self.assertEqual(json_buf.getvalue(), gen_v.read_text(encoding="utf-8"))
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                rc_c = vq.main(["--check", "--verdict-path", str(gen_v)])
            self.assertEqual(rc_c, 0)

    def test_whole_token_label_keyed_doc_crosschecks_kill_fooling_cases(self) -> None:
        verdict = json.loads(vq.read_strict_utf8_text(STUDY_DIR / vq.VERDICT_FILENAME))
        docs = {
            "README.md": vq.read_strict_utf8_text(STUDY_DIR / vq.README_FILENAME),
            "REPORT.md": vq.read_strict_utf8_text(STUDY_DIR / vq.REPORT_FILENAME),
        }
        base_res = vq.evaluate_doc_crosschecks(verdict, docs)
        self.assertTrue(all(r["passed"] for r in base_res))

        def _failed_ids(mod_docs: dict[str, str]) -> list[str]:
            return [r["id"] for r in vq.evaluate_doc_crosschecks(verdict, mod_docs) if not r["passed"]]

        # Fooling 1: prefix/extra-digit mutation 75.08% -> 75.081% must NOT match whole-token regex
        d1 = dict(docs)
        d1["README.md"] = docs["README.md"].replace("75.08%", "75.081%")
        self.assertIn("DOC_RM_BEST_ARM", _failed_ids(d1))

        # Fooling 2: sign flip -0.42 -> +0.42 on best LF arm
        d2 = dict(docs)
        d2["README.md"] = docs["README.md"].replace("-0.42 pp", "+0.42 pp")
        self.assertIn("DOC_RM_BEST_DK2", _failed_ids(d2))

        # Fooling 3: label-keyed table row mutation in REPORT.md Table 1 even if 75.08% remains elsewhere
        d3 = dict(docs)
        d3["REPORT.md"] = docs["REPORT.md"].replace(
            "| **`LF_QA_CHOICE_KL_WT2`** | `0` | `75.08% +/- 0.26%`",
            "| **`LF_QA_CHOICE_KL_WT2`** | `0` | `75.99% +/- 0.26%`",
        )
        self.assertIn("DOC_RP_T1_LF_QA_CHOICE_KL_WT2_AE", _failed_ids(d3))

        # Fooling 4: extra digit in REPORT.md Table 2 per-seed row (75.38% -> 75.389%)
        d4 = dict(docs)
        d4["REPORT.md"] = docs["REPORT.md"].replace(
            "| `LF_QA_CHOICE_KL_WT2_seed303` | `75.38%`",
            "| `LF_QA_CHOICE_KL_WT2_seed303` | `75.389%`",
        )
        self.assertIn("DOC_RP_T2_LF_QA_CHOICE_KL_WT2_seed303_AE", _failed_ids(d4))

        # Fooling 5: remove NVML disclaimer / UNCONTROLLED_LAPTOP_NOT_CLAIMED from README.md
        d5 = dict(docs)
        d5["README.md"] = docs["README.md"].replace("UNCONTROLLED_LAPTOP_NOT_CLAIMED", "CONTROLLED_LAB")
        self.assertIn("DOC_RM_DISCLAIMER", _failed_ids(d5))

        # Fooling 6: CLI --check rejects tampered README.md copy with exit code 2
        with tempfile.TemporaryDirectory() as tmp:
            bad_rm = Path(tmp) / "README.md"
            bad_rm.write_text(d1["README.md"], encoding="utf-8", newline="\n")
            err_rm = io.StringIO()
            with redirect_stdout(io.StringIO()), redirect_stderr(err_rm):
                rc_rm = vq.main(["--check", "--readme-path", str(bad_rm)])
            self.assertEqual(rc_rm, 2)
            self.assertIn("FAIL DOC_RM_BEST_ARM", err_rm.getvalue())


class TestR5ClosureChecksAndThreeModeParity(unittest.TestCase):
    """Run all 92 R5 closure checks and verify bit-identical 3-mode -I CLI parity."""

    def test_92_r5_closure_checks_pass(self) -> None:
        spec, spec_sha = vq.load_spec_strict(STUDY_DIR / vq.SPEC_FILENAME)
        r5 = vq.run_r5_closure_checks(spec, spec_sha)
        self.assertTrue(r5["all_passed"])
        self.assertEqual(r5["passed_count"], 92)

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


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    buf = io.StringIO()
    res = unittest.TextTestRunner(stream=buf, verbosity=0).run(suite)
    if not res.wasSuccessful():
        sys.stderr.write(buf.getvalue())
        raise SystemExit(1)
    raise SystemExit(0)
