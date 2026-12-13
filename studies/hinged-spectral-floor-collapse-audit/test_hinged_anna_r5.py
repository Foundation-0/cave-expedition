#!/usr/bin/env python3
"""Assertion-free R5 unit, tamper-control, doc-fooling, and 3-mode parity suite."""

from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
from fractions import Fraction
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


STUDY_DIR = Path(__file__).resolve().parent
if str(STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(STUDY_DIR))

import verify_hinged_anna_offline as vh  # noqa: E402


VERIFIER_PATH = STUDY_DIR / vh.SCRIPT_FILENAME
TEST_PATH = Path(__file__).resolve()
WORKFLOW_PATH = STUDY_DIR.parent.parent / ".github" / "workflows" / "verify-hinged-spectral-floor.yml"


def _copy_writable(src: Path, dst: Path) -> None:
    shutil.copy2(src, dst)
    os.chmod(dst, 0o644)


def _resign_verdict(doc: dict) -> dict:
    return vh._seal_verdict(doc)


class TestStudyHygieneAndZeroLeaks(unittest.TestCase):
    """Static AST hygiene, exact-Q allowlist, and zero internal-ID / host-leak checks."""

    def test_zero_bare_asserts_and_structural_allowlist(self) -> None:
        v_res = vh.scan_python_ast_and_hygiene(VERIFIER_PATH)
        self.assertTrue(v_res["ast_clean"])
        self.assertEqual(v_res["assert_count"], 0)
        self.assertEqual(v_res["dup_def_count"], 0)
        self.assertEqual(v_res["forbidden_call_count"], 0)
        self.assertEqual(v_res["forbidden_attr_count"], 0)
        self.assertEqual(v_res["exact_q_functions_verified"], len(vh.EXACT_Q_FUNC_NAMES))

        t_raw = vh._read_regular_bytes_nofollow(TEST_PATH, max_bytes=4 * 1024 * 1024)
        t_res = vh.scan_python_ast_source_basic(t_raw, label=TEST_PATH.name)
        self.assertTrue(t_res["ast_clean"])
        self.assertEqual(t_res["assert_count"], 0)
        self.assertEqual(t_res["dup_def_count"], 0)

    def test_zero_internal_ids_and_host_leaks_across_study_and_workflow(self) -> None:
        hyg = vh.scan_study_hygiene(STUDY_DIR, vh.EXPECTED_STUDY_FILES, require_all=True)
        self.assertTrue(hyg["dir_hygiene_clean"])
        self.assertEqual(hyg["files_scanned"], len(vh.EXPECTED_STUDY_FILES))
        self.assertEqual(hyg["symlink_count"], 0)
        self.assertEqual(hyg["pycache_count"], 0)
        self.assertEqual(hyg["crlf_count"], 0)
        self.assertEqual(hyg["home_leak_count"], 0)
        self.assertEqual(hyg["internal_id_hits"], 0)

        if WORKFLOW_PATH.is_file():
            w_raw = vh._read_regular_bytes_nofollow(WORKFLOW_PATH, max_bytes=1024 * 1024)
            self.assertNotIn(b"\r", w_raw)
            for needle in vh.FORBIDDEN_HOME_NEEDLES:
                self.assertNotIn(needle, w_raw)
            w_txt = w_raw.decode("utf-8")
            for lbl, pat in vh._internal_id_patterns():
                self.assertIsNone(pat.search(w_txt), f"forbidden internal id {lbl} in workflow")


class TestSafeIOAndStrictJSONRefusals(unittest.TestCase):
    """R5 negative controls for O_NOFOLLOW, fstat, CRLF, BOM, and strict JSON."""

    def test_io_and_json_refusal_controls(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)

            target = tdir / "real.json"
            target.write_text("{}", encoding="utf-8", newline="\n")
            sym = tdir / "link.json"
            sym.symlink_to(target)
            with self.assertRaises(vh.GateFailureError) as ctx_sym:
                vh._read_regular_bytes_nofollow(sym)
            self.assertEqual(ctx_sym.exception.code, "IO_OPEN_ERROR")

            subdir = tdir / "adir"
            subdir.mkdir()
            with self.assertRaises(vh.GateFailureError) as ctx_dir:
                vh._read_regular_bytes_nofollow(subdir)
            self.assertEqual(ctx_dir.exception.code, "IO_NON_REGULAR")

            big = tdir / "big.txt"
            big.write_bytes(b"a" * 256)
            with self.assertRaises(vh.GateFailureError) as ctx_big:
                vh._read_regular_bytes_nofollow(big, max_bytes=128)
            self.assertEqual(ctx_big.exception.code, "IO_TOO_LARGE")

            crlf = tdir / "crlf.txt"
            crlf.write_bytes(b"abc\r\ndef\n")
            with self.assertRaises(vh.GateFailureError) as ctx_crlf:
                vh.read_strict_utf8_text(crlf)
            self.assertEqual(ctx_crlf.exception.code, "CRLF_FORBIDDEN")

            bom = tdir / "bom.txt"
            bom.write_bytes(b"\xef\xbb\xbf{}")
            with self.assertRaises(vh.GateFailureError) as ctx_bom:
                vh.read_strict_utf8_text(bom)
            self.assertEqual(ctx_bom.exception.code, "BOM_FORBIDDEN")

            with self.assertRaises(vh.GateFailureError) as ctx_dup:
                vh.parse_json_bytes_strict(b'{"a": 1, "a": 2}', "dup")
            self.assertEqual(ctx_dup.exception.code, "JSON_DUP_KEY")

            with self.assertRaises(vh.GateFailureError) as ctx_nan:
                vh.parse_json_bytes_strict(b'{"x": NaN}', "nan")
            self.assertEqual(ctx_nan.exception.code, "JSON_NONFINITE")

            with self.assertRaises(vh.GateFailureError) as ctx_ovf:
                vh.parse_json_bytes_strict(b'{"x": 1e999}', "ovf")
            self.assertEqual(ctx_ovf.exception.code, "JSON_NONFINITE_FLOAT")

            with self.assertRaises(vh.GateFailureError) as ctx_und:
                vh.parse_json_bytes_strict(b'{"x": 1e-999}', "und")
            self.assertEqual(ctx_und.exception.code, "JSON_FLOAT_UNDERFLOW")

            with self.assertRaises(vh.GateFailureError) as ctx_int:
                vh.parse_json_bytes_strict(b'{"x": ' + b"9" * 80 + b"}", "int_ovf")
            self.assertEqual(ctx_int.exception.code, "JSON_INT_OVERFLOW")


class TestExactMathAndVerdictTamperControls(unittest.TestCase):
    """R5 must-fail controls for exact-Q proofs, verdict sealing, outcomes, and doc cross-checks."""

    def test_exact_q_proofs_and_zero_div(self) -> None:
        self.assertEqual(vh._q_div(Fraction(3, 4), Fraction(9, 8)), Fraction(2, 3))
        with self.assertRaises(vh.GateFailureError) as ctx_z:
            vh._q_div(Fraction(1, 1), Fraction(0, 1))
        self.assertEqual(ctx_z.exception.code, "EXACT_Q_ZERO_DIV")

        spec, _, spec_raw = vh.load_spec_strict_with_raw(STUDY_DIR / vh.SPEC_FILENAME)
        eq = vh.run_all_exact_q_proofs(spec, spec_raw=spec_raw)
        self.assertTrue(eq["all_passed"])
        hsf = eq["hinged_spectral_floor"]
        self.assertEqual(hsf["det_r1_exact"], "11")
        self.assertEqual(hsf["det_r6_exact"], "262144/729")
        self.assertEqual(hsf["det_r10_exact"], "1024")
        self.assertEqual(hsf["r2_witness_det_exact"], "28519/729")
        self.assertEqual(hsf["r3_witness_det_exact"], "21141/256")
        self.assertEqual(hsf["r4_skewed_boundary_det_exact"], "19683/128")
        self.assertEqual(hsf["phi_pp_0_1_lb"], "1/14")
        self.assertEqual(hsf["r6_sweep_counterexamples"], 0)
        self.assertGreater(hsf["r6_sweep_feasible"], 0)

    def test_verdict_valid_and_refuses_tampering_and_resealing(self) -> None:
        verdict = vh.check_verdict_file(STUDY_DIR / vh.VERDICT_FILENAME)
        self.assertEqual(verdict["decision"], "FALSIFIED")
        self.assertFalse(verdict["overall_pass"])
        fg = verdict["falsification_gates"]
        self.assertTrue(fg["G1"]["pass"])
        self.assertFalse(fg["G2"]["pass"])
        self.assertFalse(fg["G3"]["pass"])
        self.assertTrue(fg["G4"]["pass"])

        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            # 1. Tamper decision without resealing -> VERDICT_BAD_PAYLOAD_SHA
            bad_v = json.loads(json.dumps(verdict))
            bad_v["decision"] = "ALL_GATES_PASSED"
            bad_vp = tdir / vh.VERDICT_FILENAME
            vh._write_bytes_atomic_nofollow(bad_vp, vh.pretty_json_bytes(bad_v))
            with self.assertRaises(vh.GateFailureError) as ctx_sha:
                vh.check_verdict_file(bad_vp)
            self.assertEqual(ctx_sha.exception.code, "VERDICT_BAD_PAYLOAD_SHA")

            # 2. Tamper decision AND reseal -> VERDICT_DRIFT
            resealed = _resign_verdict(bad_v)
            vh._write_bytes_atomic_nofollow(bad_vp, vh.pretty_json_bytes(resealed))
            with self.assertRaises(vh.GateFailureError) as ctx_drift:
                vh.check_verdict_file(bad_vp)
            self.assertEqual(ctx_drift.exception.code, "VERDICT_DRIFT")

            # 3. Tamper spec file -> SPEC_SHA_MISMATCH
            bad_spec_p = tdir / vh.SPEC_FILENAME
            _copy_writable(STUDY_DIR / vh.SPEC_FILENAME, bad_spec_p)
            sp_obj = json.loads(bad_spec_p.read_text(encoding="utf-8"))
            sp_obj["operators"]["epijepa_eta"] = 12.0
            vh._write_bytes_atomic_nofollow(bad_spec_p, vh.pretty_json_bytes(sp_obj))
            with self.assertRaises(vh.GateFailureError) as ctx_sp:
                vh.check_verdict_file(STUDY_DIR / vh.VERDICT_FILENAME, spec_path=bad_spec_p)
            self.assertEqual(ctx_sp.exception.code, "SPEC_SHA_MISMATCH")

            # 4. Tamper outcomes -> OUTCOMES_SPEC_MISMATCH / P0_STATIC_ANCHOR_INVALID
            bad_out_p = tdir / vh.OUTCOMES_FILENAME
            _copy_writable(STUDY_DIR / vh.OUTCOMES_FILENAME, bad_out_p)
            out_obj = json.loads(bad_out_p.read_text(encoding="utf-8"))
            out_obj["probe0_rank1_collapse"]["static_exact_rank1_check"]["anna_loss_at_eps0"] = 0.5
            vh._write_bytes_atomic_nofollow(bad_out_p, vh.pretty_json_bytes(out_obj))
            with self.assertRaises(vh.GateFailureError) as ctx_out:
                vh.check_verdict_file(STUDY_DIR / vh.VERDICT_FILENAME, outcomes_path=bad_out_p)
            self.assertEqual(ctx_out.exception.code, "P0_STATIC_ANCHOR_INVALID")

    def test_doc_crosschecks_whole_token_fooling_controls(self) -> None:
        verdict = vh.check_verdict_file(STUDY_DIR / vh.VERDICT_FILENAME)
        docs = {
            "README.md": vh.read_strict_utf8_text(STUDY_DIR / vh.README_FILENAME),
            "REPORT.md": vh.read_strict_utf8_text(STUDY_DIR / vh.REPORT_FILENAME),
        }
        base_res = vh.evaluate_doc_crosschecks(verdict, docs)
        self.assertTrue(all(r["passed"] for r in base_res))

        def _failed_ids(mod_docs: dict[str, str]) -> list[str]:
            return [r["id"] for r in vh.evaluate_doc_crosschecks(verdict, mod_docs) if not r["passed"]]

        # Fooling 1: extra-digit suffix 35.03% -> 35.031% must fail whole-token boundary regex
        d1 = dict(docs)
        d1["README.md"] = docs["README.md"].replace("35.03%", "35.031%")
        self.assertIn("DOC_RM_T2_MSE_VS_UNCON", _failed_ids(d1))

        # Fooling 2: sign flip -5.96% -> +5.96%
        d2 = dict(docs)
        d2["README.md"] = docs["README.md"].replace("-5.96%", "+5.96%")
        self.assertIn("DOC_RM_T2_MSE_VS_ANNA", _failed_ids(d2))

        # Fooling 3: label-keyed table row mutation in REPORT.md Task 1
        d3 = dict(docs)
        d3["REPORT.md"] = docs["REPORT.md"].replace(
            "| `ANNA_HINGED_FLOOR` | `3/3` | `2216.7 +/- 436.8`",
            "| `ANNA_HINGED_FLOOR` | `3/3` | `9999.0 +/- 436.8`",
        )
        self.assertIn("DOC_RP_T1_ANNA_HINGED_FLOOR_STEPS", _failed_ids(d3))

        # Fooling 4: extra digit in REPORT.md Probe 0 table row (8.181 -> 8.1819)
        d4 = dict(docs)
        d4["REPORT.md"] = docs["REPORT.md"].replace(
            "| `ANNA_HINGED_FLOOR` | `8.181 +/- 0.007`",
            "| `ANNA_HINGED_FLOOR` | `8.1819 +/- 0.007`",
        )
        self.assertIn("DOC_RP_P0_ANNA_HINGED_FLOOR_REFF", _failed_ids(d4))

        # Fooling 5: remove UNCONTROLLED_LAPTOP_NOT_CLAIMED from README.md
        d5 = dict(docs)
        d5["README.md"] = docs["README.md"].replace("UNCONTROLLED_LAPTOP_NOT_CLAIMED", "CONTROLLED_LAB")
        self.assertIn("DOC_RM_NVML_TAG", _failed_ids(d5))

        # Fooling 6: CLI --check rejects tampered README.md copy with exit code 2
        with tempfile.TemporaryDirectory() as tmp:
            bad_rm = Path(tmp) / "README.md"
            bad_rm.write_text(d1["README.md"], encoding="utf-8", newline="\n")
            err_rm = io.StringIO()
            with redirect_stdout(io.StringIO()), redirect_stderr(err_rm):
                rc_rm = vh.main(["--check", "--readme-path", str(bad_rm)])
            self.assertEqual(rc_rm, 2)
            self.assertIn("FAIL DOC_RM_T2_MSE_VS_UNCON", err_rm.getvalue())


class TestR5ClosureChecksAndThreeModeParity(unittest.TestCase):
    """Run all 84 R5 closure probes and verify bit-identical 3-mode -I CLI parity."""

    def test_84_r5_closure_probes_pass(self) -> None:
        spec, spec_sha, spec_raw = vh.load_spec_strict_with_raw(STUDY_DIR / vh.SPEC_FILENAME)
        r5 = vh.run_r5_closure_probes(spec, spec_sha, spec_raw=spec_raw)
        self.assertTrue(r5["all_passed"])
        self.assertEqual(r5["passed_count"], 84)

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
