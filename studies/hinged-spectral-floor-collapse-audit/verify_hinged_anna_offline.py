#!/usr/bin/env python3
"""Deterministic pure-stdlib offline verifier for studies/hinged-spectral-floor-collapse-audit.

Replays offline from first principles:
  1. Five pure-rational (Fraction) exact mathematical proofs:
     - Chordal Dirichlet equivalence on S^3 (||z_a - z_b||_2^2 == 2 - 2<z_a, z_b>).
     - Exact Rank-1 antipodal collapse yielding L_ANNA == 0 identically.
     - Hinged spectral floor Gram determinants, r in {2,3} strict entropy-rank
       counterexamples, r = 4 equality non-concavity boundary, phi''(t) > 1/14 on (0, 1],
       inflection root t* in (1531/1000, 1532/1000), and unconditional guarantees for
       pre-specified floors r in {6, 10} via atanh bounds + 131-spectrum sweep.
     - Supercritical Rank-1 escape bifurcation margin (4*ln 2 < 14/5) on all 3 tasks.
     - Strictly decreasing k-NN schedules within [1, batch_size - 1].
  2. Strict O_NOFOLLOW ancestor-checked I/O, strict JSON parsing (duplicate keys,
     non-finite constants, float underflow/overflow, int bounds, exact-Q Fractions),
     and structural AST / exact-Q / hygiene / zero-internal-ID / zero-host-leak audits.
  3. Full deterministic verdict re-derivation from recorded GPU outcomes in
     outcomes.json, Student-t (df=2) paired tests, NVML telemetry consistency checks
     (UNCONTROLLED_LAPTOP_NOT_CLAIMED + mandatory disclaimer), 84 adversarial R5
     closure probes, whole-token label-keyed README.md/REPORT.md cross-checks, and
     canonical payload/certificate SHA-256 verification.

CLI Modes:
  --check   Re-derive verdict, run R5 closure probes, cross-check docs, verify sealed JSON.
  --write   Atomically write canonical hinged_anna_verdict.json.
  --json    Print canonical verdict JSON to stdout.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import math
import os
import re
import stat
import sys
import tempfile
import time
from fractions import Fraction
from pathlib import Path
from typing import Any


# ---------------------------------------------------------------------------
# Pinned Constants & Error Discipline (Zero Bare Asserts)
# ---------------------------------------------------------------------------

STUDY_SLUG = "hinged-spectral-floor-collapse-audit"
SCHEMA_VERSION = "cave-expedition.hinged-spectral-floor.verdict.v1"
SPEC_SCHEMA = "cave-expedition.hinged-spectral-floor.spec.v1"
OUTCOMES_SCHEMA = "cave-expedition.hinged-spectral-floor.outcomes.v1"

SPEC_FILENAME = "hinged_anna_spec.json"
SCRIPT_FILENAME = "verify_hinged_anna_offline.py"
TEST_FILENAME = "test_hinged_anna_r5.py"
OUTCOMES_FILENAME = "outcomes.json"
VERDICT_FILENAME = "hinged_anna_verdict.json"
README_FILENAME = "README.md"
REPORT_FILENAME = "REPORT.md"

PINNED_SPEC_SHA256 = "0eb181689ff1c9b3a8ae7edd13845f2889a8f0f06694b13daada4e44f5f1bd32"

MAX_JSON_BYTES = 32 * 1024 * 1024
MAX_INT_DIGITS = 64
EXPECTED_R5_PROBE_COUNT = 84

NVML_KNOWN_THROTTLE_MASK = 0x7FF
NVML_MAX_PLAUSIBLE_POWER_W = 250.0
NVML_MAX_PLAUSIBLE_TEMP_C = 115.0
PROBE0_MLP_LR_CONSTANT = 0.01
NVML_PROVENANCE_TAG = "UNCONTROLLED_LAPTOP_NOT_CLAIMED"
NVML_DISCLAIMER = (
    "Energy readings are not guaranteed to be consistent due to uncontrollable "
    "variables (thermal state, ambient temperature, fan curve, and dynamic power limits)."
)

EXPECTED_STUDY_FILES = frozenset({
    SPEC_FILENAME,
    SCRIPT_FILENAME,
    TEST_FILENAME,
    OUTCOMES_FILENAME,
    VERDICT_FILENAME,
    README_FILENAME,
    REPORT_FILENAME,
})

FORBIDDEN_HOME_NEEDLES = (
    ("/ho" + "me/").encode("ascii"),
    ("/Us" + "ers/").encode("ascii"),
)

EXACT_Q_FUNC_NAMES = frozenset({
    "_q_div",
    "_q_int_pow",
    "_q_ln_ratio_bounds",
    "_exact_det_q",
    "prove_anna_chordal_dirichlet_exact_q",
    "prove_anna_rank1_antipodal_collapse_exact_q",
    "prove_hinged_spectral_floor_exact_q",
    "prove_hinged_bifurcation_supercritical_exact_q",
    "prove_topk_schedule_bounds_exact_q",
})

def _script_path() -> Path:
    return Path(__file__).resolve()


def _study_dir() -> Path:
    return _script_path().parent


def _resolve_cli_path(raw_path: str) -> Path:
    return Path(raw_path)


SCRIPT_DIR = _study_dir()


class GateFailureError(RuntimeError):
    """Explicit verification/gate error carrying a machine-readable semantic code."""

    def __init__(self, message: str, code: str = "GATE_FAILURE") -> None:
        super().__init__(f"[{code}] {message}")
        self.code = code
        self.raw_message = message


def _require(cond: bool, msg: str, code: str = "GATE_FAILURE") -> None:
    if not cond:
        raise GateFailureError(msg, code=code)


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def is_hex64(val: Any) -> bool:
    return isinstance(val, str) and len(val) == 64 and all(ch in "0123456789abcdef" for ch in val)


def _internal_id_patterns() -> tuple[tuple[str, re.Pattern[str]], ...]:
    """Assemble internal-ID patterns programmatically so this file embeds zero literals."""
    return (
        ("track_s_ref", re.compile(r"\bTra" + r"ck\s+" + r"S\d+", re.IGNORECASE)),
        ("s2xx_id", re.compile(r"(?<![A-Za-z0-9])" + r"[sS]" + r"2\d\d(?![A-Za-z0-9])")),
        ("exp_q_id", re.compile(r"\bEX" + r"P-" + r"Q\w*", re.IGNORECASE)),
        ("kg_id", re.compile(r"\bK" + r"G-" + r"[1-4]\b", re.IGNORECASE)),
        ("sop_id", re.compile(r"\bSO" + r"P-" + r"\d+\b", re.IGNORECASE)),
        ("cs_id", re.compile(r"\bC" + r"S-" + r"\d+\b", re.IGNORECASE)),
        ("audit_id", re.compile(r"\bAUD" + r"IT-" + r"[A-Z0-9-]+\b")),
        ("board_seq", re.compile(r"#" + r"[45]\d{3}\b")),
        ("locked_spec_ref", re.compile(r"pre" + r"reg", re.IGNORECASE)),
        ("stage_prefix_ref", re.compile(r"STA" + r"GE" + r"[12]_", re.IGNORECASE)),
        ("council_tok", re.compile(r"\bcoun" + r"cil-[\w-]+\b", re.IGNORECASE)),
        ("probe_tok", re.compile(r"\bpro" + r"be-[\w-]+\b", re.IGNORECASE)),
        ("sibling_ref", re.compile(r"ale" + r"theia", re.IGNORECASE)),
    )


# ---------------------------------------------------------------------------
# Symlink-Safe, Ancestor-Checked File I/O (O_DIRECTORY | O_NOFOLLOW)
# ---------------------------------------------------------------------------

def _open_dir_nofollow(dir_path: Path) -> int:
    _require(dir_path.is_absolute(), f"Path must be absolute: {dir_path}", code="IO_NON_ABS")
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
    fd = os.open("/", flags)
    try:
        for part in dir_path.parts[1:]:
            _require(part not in ("", ".", ".."), f"Illegal path segment: {part!r}", code="IO_BAD_SEG")
            nxt = os.open(part, flags, dir_fd=fd)
            os.close(fd)
            fd = nxt
        return fd
    except BaseException:
        os.close(fd)
        raise


def _read_regular_bytes_nofollow(file_path: Path, max_bytes: int = MAX_JSON_BYTES) -> bytes:
    dir_fd = _open_dir_nofollow(file_path.parent)
    try:
        fd = os.open(file_path.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC, dir_fd=dir_fd)
    except OSError as exc:
        os.close(dir_fd)
        raise GateFailureError(f"Unable to open regular file {file_path.name}: {exc}", code="IO_OPEN_ERROR") from exc
    os.close(dir_fd)
    try:
        st = os.fstat(fd)
        _require(stat.S_ISREG(st.st_mode), f"Non-regular file rejected: {file_path.name}", code="IO_NON_REGULAR")
        _require(st.st_size <= max_bytes, f"File exceeds max_bytes ({st.st_size} > {max_bytes})", code="IO_TOO_LARGE")
        chunks: list[bytes] = []
        total = 0
        while True:
            blk = os.read(fd, 65536)
            if not blk:
                break
            total += len(blk)
            _require(total <= max_bytes, f"Stream exceeded max_bytes ({total} > {max_bytes})", code="IO_TOO_LARGE")
            chunks.append(blk)
        return b"".join(chunks)
    finally:
        os.close(fd)


def read_strict_utf8_text(file_path: Path, max_bytes: int = MAX_JSON_BYTES) -> str:
    raw = _read_regular_bytes_nofollow(file_path, max_bytes=max_bytes)
    _require(not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM forbidden in {file_path.name}", code="BOM_FORBIDDEN")
    _require(b"\r" not in raw, f"CR byte forbidden in {file_path.name}", code="CRLF_FORBIDDEN")
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise GateFailureError(f"Invalid UTF-8 in {file_path.name}: {exc}", code="UTF8_ERROR") from exc


def _write_bytes_atomic_nofollow(file_path: Path, data: bytes) -> None:
    _require(b"\r" not in data, f"CR byte forbidden in output {file_path.name}", code="CRLF_FORBIDDEN")
    dir_fd = _open_dir_nofollow(file_path.parent)
    tmp_name = f".{file_path.name}.tmp.{os.getpid()}.{time.monotonic_ns()}"
    tmp_fd = -1
    try:
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC
        tmp_fd = os.open(tmp_name, flags, 0o644, dir_fd=dir_fd)
        view = memoryview(data)
        written = 0
        while written < len(data):
            n = os.write(tmp_fd, view[written:])
            _require(n > 0, f"Short write to {tmp_name}", code="IO_SHORT_WRITE")
            written += n
        os.fsync(tmp_fd)
        os.close(tmp_fd)
        tmp_fd = -1
        os.replace(tmp_name, file_path.name, src_dir_fd=dir_fd, dst_dir_fd=dir_fd)
        os.fsync(dir_fd)
    except BaseException:
        if tmp_fd >= 0:
            try:
                os.close(tmp_fd)
            except OSError:
                pass
        try:
            os.unlink(tmp_name, dir_fd=dir_fd)
        except OSError:
            pass
        raise
    finally:
        os.close(dir_fd)


# ---------------------------------------------------------------------------
# Strict JSON Parsing, Canonical Serialization & Type-Strict Equality
# ---------------------------------------------------------------------------

def _strict_json_eq(a: Any, b: Any) -> bool:
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        if len(a) != len(b):
            return False
        for k, va in a.items():
            if k not in b or not _strict_json_eq(va, b[k]):
                return False
        return True
    if isinstance(a, list):
        if len(a) != len(b):
            return False
        return all(_strict_json_eq(x, y) for x, y in zip(a, b))
    if isinstance(a, float):
        if math.isnan(a) or math.isnan(b):
            return False
        if a == 0.0 and b == 0.0:
            return math.copysign(1.0, a) == math.copysign(1.0, b)
        return a == b
    return bool(a == b)


def _reject_dup_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for k, v in pairs:
        _require(type(k) is str, "Non-string JSON object key", code="JSON_KEY_TYPE")
        _require(k not in out, f"Duplicate JSON key rejected: {k!r}", code="JSON_DUP_KEY")
        out[k] = v
    return out


def _parse_int_bounded(tok: str) -> int:
    digits = tok[1:] if tok.startswith("-") else tok
    _require(len(digits) <= MAX_INT_DIGITS, f"Integer token exceeds {MAX_INT_DIGITS} digits", code="JSON_INT_OVERFLOW")
    return int(tok)


def _reject_nonfinite_const(tok: str) -> Any:
    raise GateFailureError(f"Non-finite JSON constant rejected: {tok!r}", code="JSON_NONFINITE")


def _parse_float_finite(tok: str) -> float:
    val = float(tok)
    _require(math.isfinite(val), f"Non-finite float overflow rejected: {tok!r}", code="JSON_NONFINITE_FLOAT")
    mant = tok.split("e", 1)[0].split("E", 1)[0]
    if val == 0.0 and any(ch in "123456789" for ch in mant):
        raise GateFailureError(f"Float underflow to 0.0 rejected: {tok!r}", code="JSON_FLOAT_UNDERFLOW")
    return val


def _parse_fraction_tok(tok: str) -> Fraction:
    _require(len(tok) <= MAX_INT_DIGITS * 2, f"Numeric token exceeds length bound: {len(tok)}", code="JSON_NUM_OVERFLOW")
    low = tok.strip().lower()
    if "e" in low:
        parts = low.split("e")
        if len(parts) != 2:
            raise GateFailureError(f"Invalid exact-Q numeric token {tok!r}", code="JSON_EXACT_Q_ERROR")
        exp_str = parts[1].strip()
        exp_digits = exp_str[1:] if exp_str[:1] in ("+", "-") else exp_str
        if not (exp_digits.isascii() and exp_digits.isdigit()):
            raise GateFailureError(f"Invalid exact-Q numeric exponent in {tok!r}", code="JSON_EXACT_Q_ERROR")
        exp_val = int(exp_str)
        _require(
            abs(exp_val) <= MAX_INT_DIGITS,
            f"Exact-Q scientific exponent exceeds {MAX_INT_DIGITS} bound: {exp_val}",
            code="JSON_EXACT_Q_EXP_OVERFLOW",
        )
    try:
        return Fraction(tok)
    except (ValueError, ArithmeticError) as exc:
        raise GateFailureError(f"Invalid exact-Q numeric token {tok!r}: {exc}", code="JSON_EXACT_Q_ERROR") from exc


def _parse_int_fraction(tok: str) -> Fraction:
    return Fraction(_parse_int_bounded(tok), 1)


def parse_json_bytes_strict(raw: bytes, label: str) -> Any:
    _require(not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM forbidden in {label}", code="BOM_FORBIDDEN")
    _require(b"\r" not in raw, f"CR byte forbidden in {label}", code="CRLF_FORBIDDEN")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise GateFailureError(f"Invalid UTF-8 in {label}: {exc}", code="JSON_UTF8_ERROR") from exc
    try:
        return json.loads(
            text,
            object_pairs_hook=_reject_dup_keys,
            parse_constant=_reject_nonfinite_const,
            parse_int=_parse_int_bounded,
            parse_float=_parse_float_finite,
        )
    except GateFailureError:
        raise
    except (ValueError, TypeError, RecursionError) as exc:
        raise GateFailureError(f"Strict JSON parse failure in {label}: {exc}", code="JSON_PARSE_ERROR") from exc


def parse_json_bytes_exact_q(raw: bytes, label: str) -> Any:
    """Parse JSON numbers directly as exact rational Fractions without any float intermediate."""
    _require(not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM forbidden in {label}", code="BOM_FORBIDDEN")
    _require(b"\r" not in raw, f"CR byte forbidden in {label}", code="CRLF_FORBIDDEN")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise GateFailureError(f"Invalid UTF-8 in {label}: {exc}", code="JSON_UTF8_ERROR") from exc
    try:
        return json.loads(
            text,
            object_pairs_hook=_reject_dup_keys,
            parse_constant=_reject_nonfinite_const,
            parse_int=_parse_int_fraction,
            parse_float=_parse_fraction_tok,
        )
    except GateFailureError:
        raise
    except (ValueError, TypeError, RecursionError) as exc:
        raise GateFailureError(f"Exact-Q JSON parse failure in {label}: {exc}", code="JSON_PARSE_ERROR") from exc


def canonical_json_bytes(obj: Any) -> bytes:
    try:
        s = json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False, ensure_ascii=True)
    except (ValueError, TypeError) as exc:
        raise GateFailureError(f"Canonical JSON serialization failed: {exc}", code="JSON_SER_ERROR") from exc
    return (s + "\n").encode("utf-8")


def pretty_json_bytes(obj: Any) -> bytes:
    try:
        s = json.dumps(obj, sort_keys=True, indent=2, allow_nan=False, ensure_ascii=True)
    except (ValueError, TypeError) as exc:
        raise GateFailureError(f"Pretty JSON serialization failed: {exc}", code="JSON_SER_ERROR") from exc
    return (s + "\n").encode("utf-8")


def _req_dict(obj: Any, ctx: str, code: str = "SCHEMA_TYPE_ERROR") -> dict[str, Any]:
    _require(type(obj) is dict, f"{ctx} must be dict, got {type(obj).__name__}", code=code)
    return obj


def _req_list(obj: Any, ctx: str, code: str = "SCHEMA_TYPE_ERROR") -> list[Any]:
    _require(type(obj) is list, f"{ctx} must be list, got {type(obj).__name__}", code=code)
    return obj


def _req_str(obj: Any, ctx: str, code: str = "SCHEMA_TYPE_ERROR") -> str:
    _require(type(obj) is str, f"{ctx} must be str, got {type(obj).__name__}", code=code)
    return obj


def _req_bool(obj: Any, ctx: str, code: str = "SCHEMA_TYPE_ERROR") -> bool:
    _require(type(obj) is bool, f"{ctx} must be bool, got {type(obj).__name__}", code=code)
    return obj


def _req_int(obj: Any, ctx: str, code: str = "SCHEMA_TYPE_ERROR") -> int:
    _require(type(obj) is int, f"{ctx} must be exact int (not bool/float), got {type(obj).__name__}", code=code)
    return obj


def _req_num(obj: Any, ctx: str, code: str = "SCHEMA_TYPE_ERROR") -> float:
    _require(type(obj) in (int, float), f"{ctx} must be int/float (not bool), got {type(obj).__name__}", code=code)
    val = float(obj)
    _require(math.isfinite(val), f"{ctx} must be finite", code="SCHEMA_NONFINITE")
    return val


def _req_fraction(obj: Any, ctx: str, code: str = "SCHEMA_TYPE_ERROR") -> Fraction:
    _require(type(obj) is Fraction, f"{ctx} must be exact Fraction, got {type(obj).__name__}", code=code)
    return obj


def _get_key(d: dict[str, Any], key: str, ctx: str, code: str = "MISSING_KEY") -> Any:
    _require(key in d, f"Missing required key {key!r} in {ctx}", code=code)
    return d[key]


# ---------------------------------------------------------------------------
# Pure-Q Exact Symbolic Proofs (Zero Float / Zero AnnAssign / Zero ast.Div)
# ---------------------------------------------------------------------------

def _q_div(a: Fraction, b: Fraction) -> Fraction:
    _require(type(a) is Fraction and type(b) is Fraction, "Non-Fraction in _q_div", code="EXACT_Q_TYPE")
    _require(b != Fraction(0, 1), "Zero division in _q_div", code="EXACT_Q_ZERO_DIV")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def _q_int_pow(base: int, exp: int) -> int:
    _require(type(base) is int and type(exp) is int and exp >= 0, "Invalid int pow args", code="EXACT_Q_POW")
    res = 1
    b = base
    e = exp
    while e > 0:
        if (e & 1) != 0:
            res = res * b
        e = e >> 1
        if e > 0:
            b = b * b
    return res


def _q_ln_ratio_bounds(y: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    """Exact-Q rational enclosure [lo, hi] for ln((1+y)/(1-y)) via atanh series + geometric remainder."""
    _require(type(y) is Fraction and Fraction(0, 1) < y < Fraction(1, 1), "Invalid atanh argument", code="EXACT_Q_LN")
    _require(type(terms) is int and terms >= 1, "Invalid atanh term count", code="EXACT_Q_LN")
    lo = Fraction(0, 1)
    y_pow = y
    y2 = y * y
    for k in range(terms):
        lo = lo + Fraction(2, 2 * k + 1) * y_pow
        y_pow = y_pow * y2
    rem = _q_div(Fraction(2, 2 * terms + 1) * y_pow, Fraction(1, 1) - y2)
    return lo, lo + rem


def _exact_det_q(mat: list[list[Fraction]]) -> Fraction:
    n = len(mat)
    _require(n >= 1, "Empty matrix in _exact_det_q", code="EXACT_Q_EMPTY")
    for row in mat:
        _require(len(row) == n, "Non-square matrix in _exact_det_q", code="EXACT_Q_NONSQUARE")
    a = [[Fraction(v) for v in row] for row in mat]
    sign = Fraction(1, 1)
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if a[r][col] != 0:
                piv = r
                break
        if piv == -1:
            return Fraction(0, 1)
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            sign = -sign
        pv = a[col][col]
        for r in range(col + 1, n):
            if a[r][col] != 0:
                fac = _q_div(a[r][col], pv)
                for c in range(col, n):
                    a[r][c] = a[r][c] - fac * a[col][c]
    det = sign
    for i in range(n):
        det = det * a[i][i]
    return det


def prove_anna_chordal_dirichlet_exact_q() -> dict[str, Any]:
    """Exact-Q proof: on unit sphere S^3, ||z_a - z_b||_2^2 == 2 - 2<z_a, z_b> identically."""
    pts = [
        [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)],
        [Fraction(3, 5), Fraction(4, 5), Fraction(0, 1), Fraction(0, 1)],
        [Fraction(0, 1), Fraction(0, 1), Fraction(5, 13), Fraction(12, 13)],
        [Fraction(-1, 2), Fraction(1, 2), Fraction(-1, 2), Fraction(1, 2)],
    ]
    checked = 0
    for i in range(len(pts)):
        norm_sq = sum(v * v for v in pts[i])
        _require(norm_sq == Fraction(1, 1), "Non-unit vector in chordal proof", code="EXACT_Q_NORM")
        for j in range(len(pts)):
            diff_sq = sum((pts[i][k] - pts[j][k]) * (pts[i][k] - pts[j][k]) for k in range(4))
            dot_ij = sum(pts[i][k] * pts[j][k] for k in range(4))
            rhs = Fraction(2, 1) - Fraction(2, 1) * dot_ij
            _require(diff_sq == rhs, "Chordal Dirichlet identity mismatch", code="EXACT_Q_CHORDAL")
            checked = checked + 1
    return {"passed": True, "pairs_checked": checked}


def prove_anna_rank1_antipodal_collapse_exact_q() -> dict[str, Any]:
    """Exact-Q proof: Rank-1 antipodal matrix H = u s^T + 1 m^T yields L_ANNA == 0 identically."""
    u = [Fraction(1, 1), Fraction(1, 1), Fraction(1, 1), Fraction(1, 1),
         Fraction(-1, 1), Fraction(-1, 1), Fraction(-1, 1), Fraction(-1, 1)]
    s = [Fraction(1, 1), Fraction(-1, 1), Fraction(1, 1), Fraction(-1, 1)]
    m = [Fraction(3, 7), Fraction(-5, 11), Fraction(2, 3), Fraction(13, 5)]
    n = len(u)
    d = len(s)
    h = [[u[i] * s[j] + m[j] for j in range(d)] for i in range(n)]
    col_means = [_q_div(sum(h[i][j] for i in range(n)), Fraction(n, 1)) for j in range(d)]
    for j in range(d):
        _require(col_means[j] == m[j], "Rank-1 column mean mismatch", code="EXACT_Q_MEAN")
    z_col = [[h[i][j] - col_means[j] for j in range(d)] for i in range(n)]
    for j in range(d):
        var_j = _q_div(sum(z_col[i][j] * z_col[i][j] for i in range(n)), Fraction(n, 1))
        _require(var_j == Fraction(1, 1), "Rank-1 column variance mismatch", code="EXACT_Q_VAR")
    z_hat = [[_q_div(z_col[i][j], Fraction(2, 1)) for j in range(d)] for i in range(n)]
    for i in range(n):
        _require(sum(v * v for v in z_hat[i]) == Fraction(1, 1), "Unit norm mismatch", code="EXACT_Q_UNIT")
    total_loss = Fraction(0, 1)
    for i in range(n):
        dists = []
        for j in range(n):
            if i != j:
                d2 = sum((z_hat[i][c] - z_hat[j][c]) * (z_hat[i][c] - z_hat[j][c]) for c in range(d))
                dists.append(d2)
        dists.sort()
        total_loss = total_loss + sum(dists[:3])
    _require(total_loss == Fraction(0, 1), "Rank-1 ANNA loss nonzero", code="EXACT_Q_RANK1_LOSS")
    return {"passed": True, "rank1_anna_loss_exact": "0/1"}


def prove_hinged_spectral_floor_exact_q() -> dict[str, Any]:
    """Exact-Q proof of Gram determinants, r in {2,3} counterexamples, r=4 boundary, phi''(t)>0 on (0,1], and r in {6,10} guarantees."""
    eta = Fraction(10, 1)
    mat_r1 = [
        [(Fraction(1, 1) if i == j else Fraction(0, 1)) + eta * Fraction(1, 4) for j in range(4)]
        for i in range(4)
    ]
    det_r1 = _exact_det_q(mat_r1)
    _require(det_r1 == Fraction(11, 1), "Exact Rank-1 det mismatch", code="EXACT_Q_DET_R1")

    mat_r6 = [
        [Fraction(1, 1) + eta * Fraction(1, 6) if i == j else Fraction(0, 1) for j in range(6)]
        for i in range(6)
    ]
    det_r6 = _exact_det_q(mat_r6)
    exp_r6 = Fraction(8, 3) ** 6
    _require(det_r6 == exp_r6 and det_r6 == Fraction(262144, 729), "Exact rank-6 det mismatch", code="EXACT_Q_DET_R6")

    mat_r10 = [
        [Fraction(1, 1) + eta * Fraction(1, 10) if i == j else Fraction(0, 1) for j in range(10)]
        for i in range(10)
    ]
    det_r10 = _exact_det_q(mat_r10)
    _require(det_r10 == Fraction(1024, 1), "Exact rank-10 det mismatch", code="EXACT_Q_DET_R10")
    _require(det_r1 < det_r6 and det_r6 < det_r10, "Determinant ordering failed", code="EXACT_Q_DET_ORDER")

    ratio_r6_r1 = _q_div(det_r6, det_r1)
    _require(ratio_r6_r1 == Fraction(262144, 8019), "Exact ratio mismatch", code="EXACT_Q_RATIO")
    _require(ratio_r6_r1 > Fraction(32, 1), "Rank-1 deficit lower bound failed", code="EXACT_Q_DEFICIT")

    det_r12 = Fraction(11, 6) ** 12
    _require(det_r12 > det_r10 and det_r12 > det_r6, "Dead-zone monotonicity failed", code="EXACT_Q_DEADZONE")

    ws_r1_upper = -Fraction(25, 4)
    ws_r6_exact = Fraction(0, 1)
    _require(ws_r1_upper < ws_r6_exact, "Wrong-sign inversion failed", code="EXACT_Q_WRONG_SIGN")

    _require((9 ** 9) < (2 ** 9) * (7 ** 7), "Exact r2 witness entropy bound failed", code="EXACT_Q_R2_ENT")
    det_r2_iso = (Fraction(1, 1) + eta * Fraction(1, 2)) ** 2
    det_r2_witness = (Fraction(1, 1) + eta * Fraction(7, 9)) * ((Fraction(1, 1) + eta * Fraction(1, 9)) ** 2)
    _require(det_r2_iso == Fraction(36, 1) and det_r2_witness == Fraction(28519, 729), "Exact r2 det mismatch", code="EXACT_Q_R2_DET")
    _require(det_r2_witness > det_r2_iso, "Exact r2 counterexample witness failed", code="EXACT_Q_R2_WITNESS")

    _require((8 ** 8) < (3 ** 8) * (5 ** 5), "Exact r3 witness entropy bound failed", code="EXACT_Q_R3_ENT")
    det_r3_iso = (Fraction(1, 1) + eta * Fraction(1, 3)) ** 3
    det_r3_witness = (Fraction(1, 1) + eta * Fraction(5, 8)) * ((Fraction(1, 1) + eta * Fraction(1, 8)) ** 3)
    _require(det_r3_iso == Fraction(2197, 27) and det_r3_witness == Fraction(21141, 256), "Exact r3 det mismatch", code="EXACT_Q_R3_DET")
    _require(det_r3_witness > det_r3_iso, "Exact r3 counterexample witness failed", code="EXACT_Q_R3_WITNESS")

    _require((8 ** 8) == (4 ** 8) * (4 ** 4), "Exact r4 witness integer entropy identity failed", code="EXACT_Q_R4_ENT")
    r4_ent_bits = Fraction(1, 2) * Fraction(1, 1) + Fraction(4, 1) * Fraction(1, 8) * Fraction(3, 1)
    _require(r4_ent_bits == Fraction(2, 1), "Exact r4 skewed entropy mismatch", code="EXACT_Q_R4_ENT")
    det_r4_iso = (Fraction(1, 1) + eta * Fraction(1, 4)) ** 4
    det_r4_skewed = (Fraction(1, 1) + eta * Fraction(1, 2)) * ((Fraction(1, 1) + eta * Fraction(1, 8)) ** 4)
    _require(det_r4_iso == Fraction(19208, 128) and det_r4_skewed == Fraction(19683, 128), "Exact r4 det mismatch", code="EXACT_Q_R4_DET")
    _require(det_r4_skewed > det_r4_iso, "Exact r4 non-concavity boundary witness failed", code="EXACT_Q_R4_WITNESS")

    ln2_lo, ln2_hi = _q_ln_ratio_bounds(Fraction(1, 3), 10)
    ln3_2_lo, ln3_2_hi = _q_ln_ratio_bounds(Fraction(1, 5), 8)
    ln3_lo = ln2_lo + ln3_2_lo
    ln3_hi = ln2_hi + ln3_2_hi
    ln5_4_lo, ln5_4_hi = _q_ln_ratio_bounds(Fraction(1, 9), 7)
    ln5_lo = 2 * ln2_lo + ln5_4_lo
    ln5_hi = 2 * ln2_hi + ln5_4_hi
    _ln7_5_lo, ln7_5_hi = _q_ln_ratio_bounds(Fraction(1, 6), 8)
    ln10_lo = ln2_lo + ln5_lo
    ln10_hi = ln2_hi + ln5_hi
    _ln11_10_lo, ln11_10_hi = _q_ln_ratio_bounds(Fraction(1, 21), 6)
    ln11_hi = ln10_hi + ln11_10_hi
    ln6_lo = ln2_lo + ln3_lo
    ln6_hi = ln2_hi + ln3_hi
    ln8_3_lo = 3 * ln2_lo - ln3_hi
    ln8_3_hi = 3 * ln2_hi - ln3_lo
    ln20_7_lo = 2 * ln2_lo - ln7_5_hi
    ln9_2_hi = 2 * ln3_hi - ln2_lo

    _require(ln3_lo > Fraction(1, 1), "Exact-Q ln(3) > 1 (e < 3) failed", code="EXACT_Q_PHI_E_BOUND")
    ln13_12_lo, _ln13_12_hi = _q_ln_ratio_bounds(Fraction(1, 25), 5)
    ln13_3_lo = 2 * ln2_lo + ln13_12_lo
    psi_10_3_lo = ln13_3_lo - Fraction(230, 169)
    psi_3_lo = 2 * ln2_lo - Fraction(21, 16)
    _require(psi_3_lo > Fraction(1, 15), "Exact-Q psi(3) > 1/15 failed", code="EXACT_Q_PHI_PP_POS")
    _require(psi_10_3_lo > Fraction(1, 10), "Exact-Q psi(10/3) > 1/10 failed", code="EXACT_Q_PHI_PP_POS")
    phi_pp_0_1_lb = _q_div(psi_10_3_lo, 2 * ln2_hi)
    _require(phi_pp_0_1_lb > Fraction(1, 14), "Exact-Q phi''(t) > 1/14 on (0, 1] failed", code="EXACT_Q_PHI_PP_POS")

    u_star_lo = Fraction(1081, 500)
    _ln527_lo, ln527_500_hi = _q_ln_ratio_bounds(Fraction(27, 1027), 5)
    psi_u_lo_hi = (ln3_hi + ln527_500_hi) - _q_div(
        u_star_lo * (Fraction(1, 1) + 2 * u_star_lo),
        (Fraction(1, 1) + u_star_lo) ** 2,
    )
    _require(psi_u_lo_hi < Fraction(0, 1), "Exact-Q psi(1081/500) < 0 failed", code="EXACT_Q_PHI_ROOT")

    u_star_hi = Fraction(2163, 1000)
    ln3163_3000_lo, _ln3163_hi = _q_ln_ratio_bounds(Fraction(163, 6163), 5)
    psi_u_hi_lo = (ln3_lo + ln3163_3000_lo) - _q_div(
        u_star_hi * (Fraction(1, 1) + 2 * u_star_hi),
        (Fraction(1, 1) + u_star_hi) ** 2,
    )
    _require(psi_u_hi_lo > Fraction(0, 1), "Exact-Q psi(2163/1000) > 0 failed", code="EXACT_Q_PHI_ROOT")

    ln1081_1000_lo, _ln1081_hi = _q_ln_ratio_bounds(Fraction(81, 2081), 5)
    _ln2163_lo, ln2163_2000_hi = _q_ln_ratio_bounds(Fraction(163, 4163), 5)
    t_star_lo = ln10_lo - (ln2_hi + ln2163_2000_hi)
    t_star_hi = ln10_hi - (ln2_lo + ln1081_1000_lo)
    _require(t_star_lo > Fraction(1531, 1000) and t_star_hi < Fraction(1532, 1000), "Exact-Q t* bracket failed", code="EXACT_Q_PHI_ROOT")
    _require(t_star_lo > Fraction(1, 1), "Exact-Q t* > 1 failed", code="EXACT_Q_PHI_ROOT")
    r_star_lo = _q_div(Fraction(10, 1), u_star_hi)
    r_star_hi = _q_div(Fraction(10, 1), u_star_lo)
    _require(r_star_lo == Fraction(10000, 2163) and r_star_hi == Fraction(5000, 1081), "Exact-Q r* bracket mismatch", code="EXACT_Q_PHI_ROOT")

    c2_10_lo = 10 * ln2_lo - Fraction(5, 1)
    c2_10_hi = 10 * ln2_hi - Fraction(5, 1)
    c1_10_lo = 10 * ln2_lo - c2_10_hi * ln10_hi
    c1_10_hi = 10 * ln2_hi - c2_10_lo * ln10_lo
    q10_01_lo = Fraction(30, 1) - 40 * ln2_hi
    q10_720_hi = Fraction(35, 1) - Fraction(81, 4) * c2_10_lo
    q10_1_hi = Fraction(100, 1) - 121 * c2_10_lo
    h10_1_lo = c1_10_lo - ln11_hi
    h10_720_lo = Fraction(7, 20) * c1_10_lo + Fraction(7, 20) * c2_10_lo * ln20_7_lo - ln9_2_hi
    _require(c2_10_lo > Fraction(19, 10), "Exact-Q r10 c2 > 0 failed", code="EXACT_Q_R10_C2")
    _require(q10_01_lo > Fraction(0, 1), "Exact-Q r10 Q(1/10) > 0 failed", code="EXACT_Q_R10_INFLECT")
    _require(q10_720_hi < Fraction(0, 1) and q10_1_hi < Fraction(0, 1), "Exact-Q r10 Q(7/20,1) < 0 failed", code="EXACT_Q_R10_INFLECT")
    _require(h10_1_lo > Fraction(1, 12) and h10_720_lo > Fraction(0, 1), "Exact-Q r10 boundary positivity failed", code="EXACT_Q_R10_MARGIN")

    c2_6_lo = 6 * ln8_3_lo - Fraction(15, 4)
    c2_6_hi = 6 * ln8_3_hi - Fraction(15, 4)
    c1_6_lo = 6 * ln8_3_lo - c2_6_hi * ln6_hi
    q6_16_lo = Fraction(50, 3) - Fraction(64, 9) * c2_6_hi
    q6_720_hi = Fraction(35, 1) - Fraction(81, 4) * c2_6_lo
    h6_720_lo = Fraction(7, 20) * c1_6_lo + Fraction(7, 20) * c2_6_lo * ln20_7_lo - ln9_2_hi
    k6_hi = c1_10_hi + c2_10_hi * ln6_hi - 6 * ln8_3_lo
    caseb_720_hi = k6_hi - h10_720_lo
    caseb_1_hi = k6_hi - h10_1_lo
    _require(c2_6_lo > Fraction(21, 10), "Exact-Q r6 c2 > 0 failed", code="EXACT_Q_R6_C2")
    _require(q6_16_lo > Fraction(0, 1) and q6_720_hi < Fraction(0, 1), "Exact-Q r6 inflection failed", code="EXACT_Q_R6_INFLECT")
    _require(h6_720_lo > Fraction(0, 1), "Exact-Q r6 Branch A cutoff failed", code="EXACT_Q_R6_BRANCH_A")
    _require(caseb_720_hi < Fraction(-1, 70) and caseb_1_hi < Fraction(-1, 70), "Exact-Q r6 Branch B failed", code="EXACT_Q_R6_BRANCH_B")

    sweep_checked = 0
    sweep_feasible = 0
    sweep_ce = 0
    for denom in (12, 24, 30, 36):
        d_pow_d = _q_int_pow(denom, denom)
        r6_pow_d = _q_int_pow(6, denom)
        for dim in (7, 8, 9, 10, 12, 16):
            if denom < dim:
                continue
            for k in (1, 2, 3, 4, 5):
                if k >= dim:
                    continue
                m = dim - k
                max_a2 = denom // dim
                for a2 in range(1, max_a2 + 1):
                    rem = denom - m * a2
                    if rem <= 0 or (rem % k) != 0:
                        continue
                    a1 = rem // k
                    if a1 <= a2:
                        continue
                    sweep_checked = sweep_checked + 1
                    rhs = r6_pow_d * _q_int_pow(a1, k * a1) * _q_int_pow(a2, m * a2)
                    if d_pow_d <= rhs:
                        sweep_feasible = sweep_feasible + 1
                        f1 = Fraction(1, 1) + eta * Fraction(a1, denom)
                        f2 = Fraction(1, 1) + eta * Fraction(a2, denom)
                        det_p = Fraction(1, 1)
                        for _ in range(k):
                            det_p = det_p * f1
                        for _ in range(m):
                            det_p = det_p * f2
                        if det_p > det_r6:
                            sweep_ce = sweep_ce + 1
    _require(sweep_checked > 0 and sweep_feasible > 0 and sweep_ce == 0, "Exact-Q r6 sweep found counterexample", code="EXACT_Q_R6_SWEEP")

    return {
        "passed": True,
        "det_r1_exact": str(det_r1),
        "det_r6_exact": str(det_r6),
        "det_r10_exact": str(det_r10),
        "h_min_r10_bits_exact": "5/1",
        "det_ratio_r6_over_r1": str(ratio_r6_r1),
        "rank1_deficit_strictly_gt_bits": "5/2",
        "r2_witness_spectrum": "d=3, p=(7/9, 1/9, 1/9)",
        "r2_iso_det_exact": str(det_r2_iso),
        "r2_witness_det_exact": str(det_r2_witness),
        "r3_witness_spectrum": "d=4, p=(5/8, 1/8, 1/8, 1/8)",
        "r3_iso_det_exact": str(det_r3_iso),
        "r3_witness_det_exact": str(det_r3_witness),
        "r4_witness_spectrum": "d=5, p=(1/2, 1/8, 1/8, 1/8, 1/8)",
        "r4_exact_boundary_r_eff": "4",
        "r4_iso_det_exact": str(det_r4_iso),
        "r4_skewed_boundary_det_exact": str(det_r4_skewed),
        "phi_pp_positive_on_0_1_proved": True,
        "phi_pp_0_1_lb": "1/14",
        "phi_pp_psi_10_3_lb": "1/10",
        "phi_pp_inflection_t_bracket": "1531/1000 < t* < 1532/1000",
        "phi_pp_inflection_r_bracket": "10000/2163 < r* < 5000/1081",
        "g_r_second_deriv_inflection_verified": True,
        "r6_analytical_proved": True,
        "r6_branch_cutoff_q": "7/20",
        "r6_case_b_margin_ub": "-1/70",
        "r6_sweep_checked": sweep_checked,
        "r6_sweep_feasible": sweep_feasible,
        "r6_sweep_counterexamples": sweep_ce,
        "r10_analytical_proved": True,
        "r10_h1_margin_lb": "1/12",
        "counterexample_floors_exact_q": [2, 3],
        "equality_boundary_floors_exact_q": [4],
    }


def prove_hinged_bifurcation_supercritical_exact_q(
    lam_anna_p0: Fraction,
    lam_hinge_p0: Fraction,
    lam_anna_t1: Fraction,
    lam_hinge_t1: Fraction,
    lam_anna_t2: Fraction,
    lam_hinge_t2: Fraction,
) -> dict[str, Any]:
    """Exact-Q proof: all 3 tasks satisfy supercritical Rank-1 escape 2*lam_hinge*Delta_0*eta/lam_anna > 14/5 > 4 ln 2."""
    eta = Fraction(10, 1)
    delta0_lb = Fraction(5, 2)
    _, ln2_hi = _q_ln_ratio_bounds(Fraction(1, 3), 10)
    four_ln2_exact_ub = Fraction(4, 1) * ln2_hi
    four_ln2_ub = Fraction(14, 5)
    _require(four_ln2_exact_ub < four_ln2_ub, "Exact-Q 4*ln(2) < 14/5 bound failed", code="EXACT_Q_BIF_LN2")
    lhs_p0 = _q_div(Fraction(2, 1) * lam_hinge_p0 * delta0_lb * eta, lam_anna_p0)
    lhs_t1 = _q_div(Fraction(2, 1) * lam_hinge_t1 * delta0_lb * eta, lam_anna_t1)
    lhs_t2 = _q_div(Fraction(2, 1) * lam_hinge_t2 * delta0_lb * eta, lam_anna_t2)
    _require(lhs_p0 > four_ln2_ub, "Probe 0 not supercritical", code="EXACT_Q_BIF_P0")
    _require(lhs_t1 > four_ln2_ub, "Task 1 not supercritical", code="EXACT_Q_BIF_T1")
    _require(lhs_t2 > four_ln2_ub, "Task 2 not supercritical", code="EXACT_Q_BIF_T2")
    return {
        "passed": True,
        "four_ln2_lt_14_5_proved": True,
        "supercritical_rhs_ub": str(four_ln2_ub),
        "probe0_lhs_lb": str(lhs_p0),
        "task1_lhs_lb": str(lhs_t1),
        "task2_lhs_lb": str(lhs_t2),
    }


def prove_topk_schedule_bounds_exact_q(
    ks_t1: list[int],
    ks_t2: list[int],
    batch_size_t1: int,
    batch_size_t2: int,
    expected_len_t1: int,
    expected_len_t2: int,
) -> dict[str, Any]:
    """Exact-Q verification of strictly decreasing ANNA k-NN schedules within [1, batch_size - 1]."""
    _require(
        expected_len_t1 >= 1 and expected_len_t2 >= 1 and len(ks_t1) == expected_len_t1 and len(ks_t2) == expected_len_t2,
        "Unexpected k-NN schedule lengths",
        code="EXACT_Q_KS_LEN",
    )
    for sched, bs in ((ks_t1, batch_size_t1), (ks_t2, batch_size_t2)):
        for i in range(len(sched)):
            k = Fraction(sched[i], 1)
            _require(k >= Fraction(1, 1) and k < Fraction(bs, 1), "k out of bounds", code="EXACT_Q_KS_BND")
            if i > 0:
                _require(k < Fraction(sched[i - 1], 1), "k not strictly decreasing", code="EXACT_Q_KS_MONO")
    return {"passed": True, "task1_ks": list(ks_t1), "task2_ks": list(ks_t2)}


def _exact_q_coeff_from_spec(
    q_sec: dict[str, Any],
    f_sec: dict[str, Any],
    key: str,
    ctx: str,
) -> Fraction:
    f_val = _req_num(_get_key(f_sec, key, ctx), f"{ctx}.{key}")
    q_val = _req_fraction(_get_key(q_sec, key, f"{ctx}_Q"), f"{ctx}_Q.{key}")
    _require(float(q_val) == f_val, f"Exact-Q/float mismatch for {ctx}.{key}", code="EXACT_Q_SPEC_MISMATCH")
    return q_val


def run_all_exact_q_proofs(spec: dict[str, Any], spec_raw: bytes | None = None) -> dict[str, Any]:
    _require(spec_raw is not None, "Raw spec bytes required for exact-Q proofs", code="SPEC_RAW_REQUIRED")
    p0 = _req_dict(_get_key(spec, "probe0_rank1_collapse", "spec"), "probe0")
    t1 = _req_dict(_get_key(spec, "task1_grokking", "spec"), "task1")
    t2 = _req_dict(_get_key(spec, "task2_manifold_ae", "spec"), "task2")
    ks_t1 = [_req_int(x, "task1.anna_ks[]") for x in _req_list(_get_key(t1, "anna_ks", "task1"), "task1.anna_ks")]
    ks_t2 = [_req_int(x, "task2.anna_ks[]") for x in _req_list(_get_key(t2, "anna_ks", "task2"), "task2.anna_ks")]
    bs_t1 = _req_int(_get_key(t1, "batch_size", "task1"), "task1.batch_size")
    bs_t2 = _req_int(_get_key(t2, "batch_size", "task2"), "task2.batch_size")
    len_t1 = _req_int(_get_key(t1, "n_layers", "task1"), "task1.n_layers")
    len_t2 = len(_req_list(_get_key(t2, "encoder_dims", "task2"), "task2.encoder_dims"))

    q_spec = _req_dict(parse_json_bytes_exact_q(spec_raw, SPEC_FILENAME), "SPEC_Q")
    q_ops = _req_dict(_get_key(q_spec, "operators", "SPEC_Q"), "q_ops")
    _require(
        _req_fraction(_get_key(q_ops, "epijepa_eta", "q_ops"), "q_ops.eta") == Fraction(10, 1)
        and _req_fraction(_get_key(q_ops, "r_floor_primary", "q_ops"), "q_ops.r_floor_primary") == Fraction(6, 1)
        and _req_fraction(_get_key(q_ops, "r_floor_mod", "q_ops"), "q_ops.r_floor_mod") == Fraction(10, 1)
        and _req_fraction(_get_key(q_ops, "h_min_mod_bits", "q_ops"), "q_ops.h_min_mod_bits") == Fraction(5, 1),
        "Exact-Q operator anchor mismatch against spec",
        code="EXACT_Q_SPEC_MISMATCH",
    )
    q_p0 = _req_dict(_get_key(q_spec, "probe0_rank1_collapse", "SPEC_Q"), "q_p0")
    q_t1 = _req_dict(_get_key(q_spec, "task1_grokking", "SPEC_Q"), "q_t1")
    q_t2 = _req_dict(_get_key(q_spec, "task2_manifold_ae", "SPEC_Q"), "q_t2")

    la_p0 = _exact_q_coeff_from_spec(q_p0, p0, "lam_anna", "p0")
    lh_p0 = _exact_q_coeff_from_spec(q_p0, p0, "lam_hinge", "p0")
    la_t1 = _exact_q_coeff_from_spec(q_t1, t1, "lam_anna", "t1")
    lh_t1 = _exact_q_coeff_from_spec(q_t1, t1, "lam_hinge", "t1")
    la_t2 = _exact_q_coeff_from_spec(q_t2, t2, "lam_anna", "t2")
    lh_t2 = _exact_q_coeff_from_spec(q_t2, t2, "lam_hinge", "t2")

    res: dict[str, Any] = {
        "chordal_dirichlet": prove_anna_chordal_dirichlet_exact_q(),
        "rank1_antipodal_collapse": prove_anna_rank1_antipodal_collapse_exact_q(),
        "hinged_spectral_floor": prove_hinged_spectral_floor_exact_q(),
        "hinged_bifurcation_supercritical": prove_hinged_bifurcation_supercritical_exact_q(
            la_p0, lh_p0, la_t1, lh_t1, la_t2, lh_t2
        ),
        "topk_schedule_bounds": prove_topk_schedule_bounds_exact_q(ks_t1, ks_t2, bs_t1, bs_t2, len_t1, len_t2),
    }
    res["all_passed"] = all(bool(v["passed"]) for v in res.values() if isinstance(v, dict))
    return res


# ---------------------------------------------------------------------------
# Full AST & Recursive No-Follow Study Hygiene Verification
# ---------------------------------------------------------------------------

def _collect_target_names(target: ast.AST, out: list[str]) -> None:
    if isinstance(target, ast.Name):
        out.append(target.id)
    elif isinstance(target, (ast.Tuple, ast.List)):
        for elt in target.elts:
            _collect_target_names(elt, out)
    elif isinstance(target, ast.Starred):
        _collect_target_names(target.value, out)


def _collect_pattern_names(pat: ast.AST, out: list[str]) -> None:
    if isinstance(pat, ast.MatchAs):
        if pat.name is not None:
            out.append(pat.name)
        if pat.pattern is not None:
            _collect_pattern_names(pat.pattern, out)
    elif isinstance(pat, ast.MatchStar):
        if pat.name is not None:
            out.append(pat.name)
    elif isinstance(pat, ast.MatchMapping):
        for p in pat.patterns:
            _collect_pattern_names(p, out)
        if pat.rest is not None:
            out.append(pat.rest)
    elif isinstance(pat, ast.MatchSequence):
        for p in pat.patterns:
            _collect_pattern_names(p, out)
    elif isinstance(pat, ast.MatchOr):
        for p in pat.patterns:
            _collect_pattern_names(p, out)
    elif isinstance(pat, ast.MatchClass):
        for p in pat.patterns:
            _collect_pattern_names(p, out)
        for p in pat.kwd_patterns:
            _collect_pattern_names(p, out)


def _collect_expr_walrus_names(expr: ast.AST | None, out: list[str]) -> None:
    if expr is None:
        return
    stack: list[ast.AST] = [expr]
    while stack:
        cur = stack.pop()
        if isinstance(cur, ast.Lambda):
            for d_expr in cur.args.defaults:
                stack.append(d_expr)
            for kd_expr in cur.args.kw_defaults:
                if kd_expr is not None:
                    stack.append(kd_expr)
            continue
        if isinstance(cur, ast.NamedExpr) and isinstance(cur.target, ast.Name):
            out.append(cur.target.id)
        for ch in ast.iter_child_nodes(cur):
            stack.append(ch)


def _collect_module_scope_bound_names(stmts: list[ast.stmt], out: list[str], is_top: bool = True) -> None:
    """Collect module-scope bindings across nested control-flow blocks without entering def/class."""
    for node in stmts:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            out.append(node.name)
        elif type(node).__name__ == "TypeAlias":
            ta_expr = node.name if isinstance(node, ast.TypeAlias) else None
            if isinstance(ta_expr, ast.Name):
                out.append(ta_expr.id)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            if not is_top:
                for alias in node.names:
                    out.append(alias.asname if alias.asname is not None else alias.name.split(".")[0])
        elif isinstance(node, ast.Assign):
            _collect_expr_walrus_names(node.value, out)
            for tgt in node.targets:
                _collect_expr_walrus_names(tgt, out)
                _collect_target_names(tgt, out)
        elif isinstance(node, ast.AugAssign):
            _collect_expr_walrus_names(node.value, out)
            _collect_expr_walrus_names(node.target, out)
            _collect_target_names(node.target, out)
        elif isinstance(node, ast.AnnAssign):
            _collect_expr_walrus_names(node.annotation, out)
            _collect_expr_walrus_names(node.value, out)
            _collect_expr_walrus_names(node.target, out)
            _collect_target_names(node.target, out)
        elif isinstance(node, (ast.Global, ast.Nonlocal)):
            out.extend(node.names)
        elif isinstance(node, ast.If):
            _collect_expr_walrus_names(node.test, out)
            _collect_module_scope_bound_names(node.body, out, is_top=False)
            _collect_module_scope_bound_names(node.orelse, out, is_top=False)
        elif isinstance(node, (ast.For, ast.AsyncFor)):
            _collect_expr_walrus_names(node.iter, out)
            _collect_target_names(node.target, out)
            _collect_module_scope_bound_names(node.body, out, is_top=False)
            _collect_module_scope_bound_names(node.orelse, out, is_top=False)
        elif isinstance(node, ast.While):
            _collect_expr_walrus_names(node.test, out)
            _collect_module_scope_bound_names(node.body, out, is_top=False)
            _collect_module_scope_bound_names(node.orelse, out, is_top=False)
        elif isinstance(node, (ast.With, ast.AsyncWith)):
            for item in node.items:
                _collect_expr_walrus_names(item.context_expr, out)
                if item.optional_vars is not None:
                    _collect_target_names(item.optional_vars, out)
            _collect_module_scope_bound_names(node.body, out, is_top=False)
        elif isinstance(node, (ast.Try, ast.TryStar)):
            _collect_module_scope_bound_names(node.body, out, is_top=False)
            for h in node.handlers:
                if h.name is not None:
                    out.append(h.name)
                _collect_module_scope_bound_names(h.body, out, is_top=False)
            _collect_module_scope_bound_names(node.orelse, out, is_top=False)
            _collect_module_scope_bound_names(node.finalbody, out, is_top=False)
        elif isinstance(node, ast.Match):
            _collect_expr_walrus_names(node.subject, out)
            for c in node.cases:
                _collect_pattern_names(c.pattern, out)
                _collect_expr_walrus_names(c.guard, out)
                _collect_module_scope_bound_names(c.body, out, is_top=False)
        elif isinstance(node, ast.Raise):
            _collect_expr_walrus_names(node.exc, out)
            _collect_expr_walrus_names(node.cause, out)
        elif isinstance(node, ast.Assert):
            _collect_expr_walrus_names(node.test, out)
            _collect_expr_walrus_names(node.msg, out)
        elif isinstance(node, ast.Delete):
            for tgt in node.targets:
                _collect_expr_walrus_names(tgt, out)
        elif isinstance(node, (ast.Expr, ast.Return)):
            _collect_expr_walrus_names(node.value, out)


def _attr_chain(node: ast.Attribute) -> tuple[str | None, list[str]]:
    parts: list[str] = [node.attr]
    cur: ast.AST = node.value
    while isinstance(cur, ast.Attribute):
        parts.append(cur.attr)
        cur = cur.value
    parts.reverse()
    if isinstance(cur, ast.Name):
        return cur.id, parts
    return None, parts


def _collect_block_dup_defs(
    stmts: list[ast.stmt],
    dup_names: list[str],
    initial_vars: set[str] | None = None,
    outer_defs: set[str] | None = None,
    outer_vars: set[str] | None = None,
) -> None:
    defs: set[str] = set()
    vars_bound: set[str] = set(initial_vars) if initial_vars else set()
    ann_bound: set[str] = set()
    ext_defs = outer_defs if outer_defs is not None else set()
    ext_vars = outer_vars if outer_vars is not None else set()

    for node in stmts:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            dec_walrus: list[str] = []
            for dec in node.decorator_list:
                _collect_expr_walrus_names(dec, dec_walrus)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                for d_expr in node.args.defaults:
                    _collect_expr_walrus_names(d_expr, dec_walrus)
                for kd_expr in node.args.kw_defaults:
                    _collect_expr_walrus_names(kd_expr, dec_walrus)
            else:
                for base_expr in node.bases:
                    _collect_expr_walrus_names(base_expr, dec_walrus)
                for kw in node.keywords:
                    _collect_expr_walrus_names(kw.value, dec_walrus)
            for wname in dec_walrus:
                if wname in defs or wname in ext_defs:
                    dup_names.append(wname)
                vars_bound.add(wname)
            if node.name in defs or node.name in vars_bound or node.name in ext_defs or node.name in ext_vars:
                dup_names.append(node.name)
            defs.add(node.name)
            param_names: set[str] = set()
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                args = node.args
                for arg in list(args.posonlyargs) + list(args.args) + list(args.kwonlyargs):
                    param_names.add(arg.arg)
                if args.vararg is not None:
                    param_names.add(args.vararg.arg)
                if args.kwarg is not None:
                    param_names.add(args.kwarg.arg)
            _collect_block_dup_defs(node.body, dup_names, initial_vars=param_names)
        elif type(node).__name__ == "TypeAlias":
            ta_expr = node.name if isinstance(node, ast.TypeAlias) else None
            ta_name = ta_expr.id if isinstance(ta_expr, ast.Name) else ""
            if ta_name:
                if ta_name in defs or ta_name in vars_bound or ta_name in ext_defs or ta_name in ext_vars:
                    dup_names.append(ta_name)
                defs.add(ta_name)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                bound = alias.asname if alias.asname is not None else alias.name.split(".")[0]
                if bound in defs or bound in vars_bound or bound in ext_defs or bound in ext_vars:
                    dup_names.append(bound)
                defs.add(bound)
        elif isinstance(node, ast.Assign):
            walrus_names: list[str] = []
            _collect_expr_walrus_names(node.value, walrus_names)
            for tgt in node.targets:
                _collect_expr_walrus_names(tgt, walrus_names)
            for wname in walrus_names:
                if wname in defs or wname in ext_defs:
                    dup_names.append(wname)
                vars_bound.add(wname)
            t_names: list[str] = []
            for tgt in node.targets:
                _collect_target_names(tgt, t_names)
            for tname in t_names:
                if tname in defs or tname in ext_defs:
                    dup_names.append(tname)
                vars_bound.add(tname)
        elif isinstance(node, ast.AugAssign):
            walrus_names = []
            _collect_expr_walrus_names(node.value, walrus_names)
            _collect_expr_walrus_names(node.target, walrus_names)
            for wname in walrus_names:
                if wname in defs or wname in ext_defs:
                    dup_names.append(wname)
                vars_bound.add(wname)
            t_names = []
            _collect_target_names(node.target, t_names)
            for tname in t_names:
                if tname in defs or tname in ext_defs:
                    dup_names.append(tname)
                vars_bound.add(tname)
        elif isinstance(node, ast.AnnAssign):
            walrus_names = []
            _collect_expr_walrus_names(node.annotation, walrus_names)
            _collect_expr_walrus_names(node.value, walrus_names)
            _collect_expr_walrus_names(node.target, walrus_names)
            for wname in walrus_names:
                if wname in defs or wname in ext_defs:
                    dup_names.append(wname)
                vars_bound.add(wname)
            t_names = []
            _collect_target_names(node.target, t_names)
            for tname in t_names:
                if tname in defs or tname in ext_defs or tname in ann_bound:
                    dup_names.append(tname)
                vars_bound.add(tname)
                ann_bound.add(tname)
        elif isinstance(node, (ast.Global, ast.Nonlocal)):
            for gname in node.names:
                if gname in defs or gname in vars_bound or gname in ext_defs or gname in ext_vars:
                    dup_names.append(gname)
                vars_bound.add(gname)
        elif isinstance(node, ast.Raise):
            walrus_names = []
            _collect_expr_walrus_names(node.exc, walrus_names)
            _collect_expr_walrus_names(node.cause, walrus_names)
            for wname in walrus_names:
                if wname in defs or wname in ext_defs:
                    dup_names.append(wname)
                vars_bound.add(wname)
        elif isinstance(node, ast.Assert):
            walrus_names = []
            _collect_expr_walrus_names(node.test, walrus_names)
            _collect_expr_walrus_names(node.msg, walrus_names)
            for wname in walrus_names:
                if wname in defs or wname in ext_defs:
                    dup_names.append(wname)
                vars_bound.add(wname)
        elif isinstance(node, ast.Delete):
            walrus_names = []
            for tgt in node.targets:
                _collect_expr_walrus_names(tgt, walrus_names)
            for wname in walrus_names:
                if wname in defs or wname in ext_defs:
                    dup_names.append(wname)
                vars_bound.add(wname)
        elif isinstance(node, ast.Expr):
            walrus_names = []
            _collect_expr_walrus_names(node.value, walrus_names)
            for wname in walrus_names:
                if wname in defs or wname in ext_defs:
                    dup_names.append(wname)
                vars_bound.add(wname)
        elif isinstance(node, ast.Return):
            walrus_names = []
            _collect_expr_walrus_names(node.value, walrus_names)
            for wname in walrus_names:
                if wname in defs or wname in ext_defs:
                    dup_names.append(wname)
                vars_bound.add(wname)
        elif isinstance(node, ast.If):
            walrus_names = []
            _collect_expr_walrus_names(node.test, walrus_names)
            for wname in walrus_names:
                if wname in defs or wname in ext_defs:
                    dup_names.append(wname)
                vars_bound.add(wname)
            sub_defs = ext_defs | defs
            sub_vars = ext_vars | vars_bound
            _collect_block_dup_defs(node.body, dup_names, outer_defs=sub_defs, outer_vars=sub_vars)
            _collect_block_dup_defs(node.orelse, dup_names, outer_defs=sub_defs, outer_vars=sub_vars)
        elif isinstance(node, (ast.For, ast.AsyncFor)):
            walrus_names = []
            _collect_expr_walrus_names(node.iter, walrus_names)
            for wname in walrus_names:
                if wname in defs or wname in ext_defs:
                    dup_names.append(wname)
                vars_bound.add(wname)
            t_names = []
            _collect_target_names(node.target, t_names)
            for tname in t_names:
                if tname in defs or tname in ext_defs:
                    dup_names.append(tname)
                vars_bound.add(tname)
            sub_defs = ext_defs | defs
            sub_vars = ext_vars | vars_bound
            _collect_block_dup_defs(node.body, dup_names, outer_defs=sub_defs, outer_vars=sub_vars)
            _collect_block_dup_defs(node.orelse, dup_names, outer_defs=sub_defs, outer_vars=sub_vars)
        elif isinstance(node, ast.While):
            walrus_names = []
            _collect_expr_walrus_names(node.test, walrus_names)
            for wname in walrus_names:
                if wname in defs or wname in ext_defs:
                    dup_names.append(wname)
                vars_bound.add(wname)
            sub_defs = ext_defs | defs
            sub_vars = ext_vars | vars_bound
            _collect_block_dup_defs(node.body, dup_names, outer_defs=sub_defs, outer_vars=sub_vars)
            _collect_block_dup_defs(node.orelse, dup_names, outer_defs=sub_defs, outer_vars=sub_vars)
        elif isinstance(node, (ast.With, ast.AsyncWith)):
            for item in node.items:
                walrus_names = []
                _collect_expr_walrus_names(item.context_expr, walrus_names)
                for wname in walrus_names:
                    if wname in defs or wname in ext_defs:
                        dup_names.append(wname)
                    vars_bound.add(wname)
                if item.optional_vars is not None:
                    t_names = []
                    _collect_target_names(item.optional_vars, t_names)
                    for tname in t_names:
                        if tname in defs or tname in ext_defs:
                            dup_names.append(tname)
                        vars_bound.add(tname)
            sub_defs = ext_defs | defs
            sub_vars = ext_vars | vars_bound
            _collect_block_dup_defs(node.body, dup_names, outer_defs=sub_defs, outer_vars=sub_vars)
        elif isinstance(node, (ast.Try, ast.TryStar)):
            sub_defs = ext_defs | defs
            sub_vars = ext_vars | vars_bound
            _collect_block_dup_defs(node.body, dup_names, outer_defs=sub_defs, outer_vars=sub_vars)
            for h in node.handlers:
                h_vars = set(sub_vars)
                if h.name is not None:
                    if h.name in sub_defs:
                        dup_names.append(h.name)
                    h_vars.add(h.name)
                _collect_block_dup_defs(h.body, dup_names, outer_defs=sub_defs, outer_vars=h_vars)
            _collect_block_dup_defs(node.orelse, dup_names, outer_defs=sub_defs, outer_vars=sub_vars)
            _collect_block_dup_defs(node.finalbody, dup_names, outer_defs=sub_defs, outer_vars=sub_vars)
        elif isinstance(node, ast.Match):
            walrus_names = []
            _collect_expr_walrus_names(node.subject, walrus_names)
            for wname in walrus_names:
                if wname in defs or wname in ext_defs:
                    dup_names.append(wname)
                vars_bound.add(wname)
            sub_defs = ext_defs | defs
            sub_vars = ext_vars | vars_bound
            for c in node.cases:
                p_names: list[str] = []
                _collect_pattern_names(c.pattern, p_names)
                c_vars = set(sub_vars)
                for pname in p_names:
                    if pname in sub_defs:
                        dup_names.append(pname)
                    c_vars.add(pname)
                g_walrus: list[str] = []
                _collect_expr_walrus_names(c.guard, g_walrus)
                for wname in g_walrus:
                    if wname in sub_defs:
                        dup_names.append(wname)
                    c_vars.add(wname)
                _collect_block_dup_defs(c.body, dup_names, outer_defs=sub_defs, outer_vars=c_vars)


def scan_python_ast_source_basic(raw: bytes, label: str = "source") -> dict[str, Any]:
    """Basic AST & hygiene check suitable for test files (zero bare asserts, dup defs, home leaks, CRLF)."""
    _require(not raw.startswith(b"\xef\xbb\xbf"), f"BOM found in {label}", code="BOM_FORBIDDEN")
    _require(b"\r" not in raw, f"CR byte found in {label}", code="CRLF_FORBIDDEN")
    for needle in FORBIDDEN_HOME_NEEDLES:
        _require(needle not in raw, f"Home path leak found in {label}", code="HOME_PATH_LEAK")
    src = raw.decode("utf-8")
    tree = ast.parse(src, filename=label)
    assert_count = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Assert))
    dup_defs: list[str] = []
    _collect_block_dup_defs(tree.body, dup_defs)
    _require(assert_count == 0, f"Bare assert count={assert_count} in {label}", code="AST_BARE_ASSERT")
    _require(len(dup_defs) == 0, f"Duplicate defs in {label}: {dup_defs}", code="AST_DUP_DEF")
    return {"ast_clean": True, "assert_count": assert_count, "dup_def_count": len(dup_defs)}


def scan_python_ast_and_hygiene(script_path: Path) -> dict[str, Any]:
    """Strict structural AST allowlist + exact-Q allowlist + hygiene scan for the offline verifier."""
    raw = _read_regular_bytes_nofollow(script_path, max_bytes=4 * 1024 * 1024)
    _require(not raw.startswith(b"\xef\xbb\xbf"), f"BOM found in {script_path.name}", code="BOM_FORBIDDEN")
    _require(b"\r" not in raw, f"CR byte found in {script_path.name}", code="CRLF_FORBIDDEN")
    for needle in FORBIDDEN_HOME_NEEDLES:
        _require(needle not in raw, f"Home path leak found in {script_path.name}", code="HOME_PATH_LEAK")
    src = raw.decode("utf-8")
    tree = ast.parse(src, filename=script_path.name)

    assert_count = 0
    forbidden_calls: list[str] = []
    forbidden_imports: list[str] = []
    forbidden_attrs: list[str] = []
    exact_q_violations: list[str] = []
    dup_defs: list[str] = []
    _collect_block_dup_defs(tree.body, dup_defs)

    spawn_exec_names = {
        "posix_spawn", "posix_spawnp", "fork", "forkpty", "vfork",
        "spawnl", "spawnle", "spawnlp", "spawnlpe", "spawnv", "spawnve", "spawnvp", "spawnvpe",
        "execl", "execle", "execlp", "execlpe", "execv", "execve", "execvp", "execvpe",
        "_execvpe", "_spawnvef",
    }
    subproc_exec_names = {
        "Popen", "run", "call", "check_call", "check_output", "getoutput", "getstatusoutput",
    }
    introspect_exec_attrs = {
        "__loader__", "__spec__", "__code__", "__closure__", "cell_contents",
        "gi_frame", "gi_code", "cr_frame", "ag_frame",
        "f_globals", "f_locals", "f_builtins", "f_back", "tb_frame",
        "__func__", "__self__", "__wrapped__", "co_consts",
        "load_module", "exec_module",
    }
    debug_hook_call_names = {
        "breakpoint", "set_trace", "post_mortem", "pm",
        "breakpointhook", "settrace", "setprofile", "addaudithook",
    }
    debug_hook_mod_names = {"pdb", "bdb"}
    dunder_introspect_attrs = {
        "__class__", "__base__", "__bases__", "__mro__", "__dict__",
        "__subclasses__", "__globals__", "__builtins__", "__getattribute__", "__reduce__", "__new__",
    } | introspect_exec_attrs
    bad_file_write_names = {
        "write_text", "read_text", "write_bytes", "read_bytes",
        "rename", "chmod", "lchmod", "symlink_to", "hardlink_to", "touch",
        "copy_into", "move", "move_into",
    }
    bad_disallowed_mod_names = {
        "pickle", "marshal", "importlib", "operator", "builtins", "subprocess", "io",
        "runpy", "socket", "shutil", "multiprocessing", "concurrent",
        "pty", "webbrowser", "urllib", "http", "pathlib", "ctypes", "torch",
    } | debug_hook_mod_names
    bad_disallowed_exec_names = {
        "run_path", "run_module", "rmtree", "Process",
        "urlopen", "urlretrieve", "InteractiveConsole", "InteractiveInterpreter", "compile_command", "interact",
    }
    bad_call_names = (
        {
            "eval", "exec", "compile", "__import__", "getattr", "setattr", "delattr",
            "globals", "locals", "vars", "builtins", "system", "popen", "open",
            "cdll", "pydll", "windll", "oledll", "PyDLL", "WinDLL", "OleDLL",
            "LibraryLoader", "LoadLibrary", "CFUNCTYPE", "WINFUNCTYPE", "CDLL",
            "string_at", "wstring_at", "memmove", "memset", "cast", "addressof", "get_errno",
            "from_address", "from_buffer", "_dump_snapshot",
        }
        | spawn_exec_names
        | subproc_exec_names
        | {"load_module", "exec_module"}
        | debug_hook_call_names
        | bad_file_write_names
        | bad_disallowed_exec_names
    )
    bad_bare_names = (
        {
            "__builtins__", "__import__", "builtins", "subprocess", "CDLL", "sys", "io", "open",
            "eval", "exec", "compile", "getattr", "setattr", "delattr", "globals", "locals", "vars",
        }
        | spawn_exec_names
        | subproc_exec_names
        | introspect_exec_attrs
        | (bad_disallowed_mod_names - {"io", "builtins", "subprocess"})
        | debug_hook_mod_names
        | (debug_hook_call_names - {"pm"})
        | bad_file_write_names
        | bad_disallowed_exec_names
    )
    bad_global_attrs = (
        dunder_introspect_attrs
        | spawn_exec_names
        | subproc_exec_names
        | bad_disallowed_mod_names
        | debug_hook_call_names
        | bad_file_write_names
        | bad_disallowed_exec_names
        | {
            "__import__", "modules", "attrgetter", "system", "popen", "sys", "io",
            "getattr", "setattr", "delattr", "exec", "compile", "globals", "locals", "vars",
            "cdll", "pydll", "windll", "oledll", "PyDLL", "WinDLL", "OleDLL",
            "LibraryLoader", "LoadLibrary", "CFUNCTYPE", "WINFUNCTYPE", "pythonapi",
            "string_at", "wstring_at", "memmove", "memset", "cast", "addressof", "get_errno",
            "from_address", "from_buffer", "_dump_snapshot", "_getframe", "load", "save", "hub",
        }
    )

    allowed_top_modules = {
        "__future__", "argparse", "ast", "fractions", "hashlib", "json",
        "math", "os", "pathlib", "re", "stat", "sys", "tempfile", "time", "typing",
    }
    allowed_direct_imports = {
        ("argparse", None),
        ("ast", None),
        ("hashlib", None),
        ("json", None),
        ("math", None),
        ("os", None),
        ("re", None),
        ("stat", None),
        ("sys", None),
        ("tempfile", None),
        ("time", None),
    }
    allowed_from_imports = {
        ("__future__", "annotations", None),
        ("fractions", "Fraction", None),
        ("pathlib", "Path", None),
        ("typing", "Any", None),
    }

    scoped_os_ops = {
        "open": (["_open_dir_nofollow"], ["_read_regular_bytes_nofollow"], ["_write_bytes_atomic_nofollow"]),
        "replace": (["_write_bytes_atomic_nofollow"],),
        "unlink": (["_write_bytes_atomic_nofollow"], ["run_r5_closure_probes"]),
        "mkdir": (["run_r5_closure_probes"],),
        "rmdir": (["run_r5_closure_probes"],),
        "write": (["_write_bytes_atomic_nofollow"],),
    }
    allowed_os_attrs = {
        "O_CLOEXEC", "O_CREAT", "O_DIRECTORY", "O_EXCL", "O_NOFOLLOW", "O_RDONLY", "O_WRONLY",
        "close", "fstat", "fsync", "getpid", "read", "walk",
    } | set(scoped_os_ops)
    allowed_sys_attrs = {"stdout", "stderr", "argv", "exit", "version_info"}
    allowed_path_fns = (["_script_path"], ["_resolve_cli_path"], ["scan_study_hygiene"], ["run_r5_closure_probes"])
    allowed_path_readonly_methods = {"resolve", "exists", "is_dir", "is_file", "is_symlink", "stat", "lstat"}
    allowed_tempfile_fns = (["run_r5_closure_probes"],)
    stdlib_attr_only_mods = {
        "argparse", "ast", "hashlib", "json", "math", "os", "re", "stat", "sys", "tempfile", "time",
    }

    fraction_aliased = False

    def _visit_ast(
        node: ast.AST,
        cls_stack: list[str],
        fn_stack: list[str],
        parent: ast.AST | None,
        in_fn_annotation: bool = False,
    ) -> None:
        nonlocal assert_count, fraction_aliased
        in_exact_q = (len(cls_stack) == 0 and len(fn_stack) > 0 and fn_stack[0] in EXACT_Q_FUNC_NAMES)
        if isinstance(node, ast.Assert):
            assert_count += 1
        elif isinstance(node, ast.Call):
            if in_fn_annotation:
                forbidden_calls.append("annotation_call")
            elif isinstance(node.func, ast.Name):
                if node.func.id in bad_call_names:
                    forbidden_calls.append(node.func.id)
                elif node.func.id in scoped_os_ops:
                    forbidden_calls.append(node.func.id)
                elif node.func.id == "Path" and not in_exact_q:
                    if not (len(cls_stack) == 0 and fn_stack in allowed_path_fns):
                        forbidden_calls.append("Path")
            elif isinstance(node.func, ast.Attribute):
                attr = node.func.attr
                val = node.func.value
                root_mod, chain = _attr_chain(node.func)
                is_re_compile = (root_mod == "re" and chain == ["compile"] and not in_exact_q)
                if attr in (bad_call_names - {"eval", "open"}) and not is_re_compile:
                    forbidden_calls.append(attr)
                elif attr in scoped_os_ops:
                    is_valid_os_op = (
                        len(cls_stack) == 0
                        and fn_stack in scoped_os_ops[attr]
                        and isinstance(val, ast.Name)
                        and val.id == "os"
                        and not isinstance(parent, ast.Attribute)
                    )
                    is_valid_sys_write = (
                        attr == "write"
                        and root_mod == "sys"
                        and len(chain) == 2
                        and chain[0] in ("stdout", "stderr")
                        and not isinstance(parent, ast.Attribute)
                    )
                    if not is_valid_os_op and not is_valid_sys_write:
                        forbidden_calls.append(attr)
                elif root_mod is not None and root_mod in stdlib_attr_only_mods:
                    if root_mod == "os":
                        if len(chain) != 1 or chain[0] not in allowed_os_attrs:
                            forbidden_calls.append(f"os.{'.'.join(chain)}")
                    elif root_mod == "sys":
                        valid_sys = (
                            (len(chain) == 1 and chain[0] in allowed_sys_attrs)
                            or (len(chain) == 2 and chain[0] in ("stdout", "stderr") and chain[1] == "write")
                        )
                        if not valid_sys:
                            forbidden_calls.append(f"sys.{'.'.join(chain)}")
                    elif root_mod == "tempfile":
                        if not in_exact_q:
                            is_valid_tmp = (
                                chain == ["TemporaryDirectory"]
                                and len(cls_stack) == 0
                                and fn_stack in allowed_tempfile_fns
                                and not isinstance(parent, ast.Attribute)
                            )
                            if not is_valid_tmp:
                                forbidden_calls.append(f"tempfile.{'.'.join(chain)}")
                    elif len(chain) > 1 and not (root_mod == "argparse" and chain[0] == "ArgumentParser"):
                        forbidden_calls.append(f"{root_mod}.{'.'.join(chain)}")
                elif attr == "eval":
                    forbidden_calls.append(attr)
                elif attr == "Path" and not in_exact_q:
                    forbidden_calls.append("Path")
                elif attr == "copy" and not in_exact_q:
                    if isinstance(val, ast.Call) and isinstance(val.func, ast.Name) and val.func.id == "Path":
                        forbidden_calls.append("Path.copy")
                    elif len(cls_stack) == 0 and fn_stack in allowed_path_fns:
                        forbidden_calls.append("copy_in_path_fn")
                elif isinstance(val, ast.Call) and isinstance(val.func, ast.Name) and val.func.id == "Path":
                    if attr not in allowed_path_readonly_methods:
                        forbidden_calls.append(f"Path.{attr}")
        elif isinstance(node, ast.Name):
            if node.id in bad_bare_names or node.id in scoped_os_ops:
                if not (node.id == "sys" and isinstance(node.ctx, ast.Load) and isinstance(parent, ast.Attribute) and parent.value is node):
                    forbidden_calls.append(node.id)
            elif node.id == "Path" and not in_exact_q:
                is_valid_path_name = (
                    isinstance(node.ctx, ast.Load)
                    and (
                        in_fn_annotation
                        or (
                            isinstance(parent, ast.Call)
                            and parent.func is node
                            and len(cls_stack) == 0
                            and fn_stack in allowed_path_fns
                        )
                    )
                )
                if not is_valid_path_name:
                    forbidden_calls.append("Path")
            elif node.id in stdlib_attr_only_mods and not in_exact_q:
                if not (isinstance(node.ctx, ast.Load) and isinstance(parent, ast.Attribute) and parent.value is node):
                    forbidden_calls.append(node.id)
        elif isinstance(node, ast.Attribute):
            root_mod, chain = _attr_chain(node)
            is_re_compile_attr = (
                root_mod == "re"
                and chain == ["compile"]
                and isinstance(parent, ast.Call)
                and parent.func is node
                and not in_exact_q
            )
            if node.attr in bad_global_attrs and not is_re_compile_attr:
                forbidden_attrs.append(node.attr)
            if node.attr in scoped_os_ops:
                is_valid_os_op_attr = (
                    len(cls_stack) == 0
                    and fn_stack in scoped_os_ops[node.attr]
                    and isinstance(node.value, ast.Name)
                    and node.value.id == "os"
                    and isinstance(parent, ast.Call)
                    and parent.func is node
                )
                is_valid_sys_write_attr = (
                    node.attr == "write"
                    and root_mod == "sys"
                    and chain in (["stdout", "write"], ["stderr", "write"])
                    and isinstance(parent, ast.Call)
                    and parent.func is node
                )
                if not is_valid_os_op_attr and not is_valid_sys_write_attr and not (isinstance(parent, ast.Call) and parent.func is node):
                    forbidden_attrs.append(node.attr)
            if node.attr == "Path" and not in_exact_q and not (isinstance(parent, ast.Call) and parent.func is node):
                forbidden_attrs.append("Path")
            if root_mod == "os":
                if len(chain) != 1 or (chain[0] not in allowed_os_attrs and not (isinstance(parent, ast.Call) and parent.func is node)):
                    forbidden_attrs.append(f"os.{'.'.join(chain)}")
            if root_mod == "sys":
                valid_sys_attr = (
                    (len(chain) == 1 and chain[0] in allowed_sys_attrs)
                    or (len(chain) == 2 and chain[0] in ("stdout", "stderr") and chain[1] == "write")
                )
                if not valid_sys_attr:
                    forbidden_attrs.append(f"sys.{'.'.join(chain)}")
            if root_mod == "tempfile" and not in_exact_q:
                is_valid_tmp_attr = (
                    chain == ["TemporaryDirectory"]
                    and len(cls_stack) == 0
                    and fn_stack in allowed_tempfile_fns
                    and isinstance(parent, ast.Call)
                    and parent.func is node
                )
                if not is_valid_tmp_attr and not (isinstance(parent, ast.Call) and parent.func is node):
                    forbidden_attrs.append(f"tempfile.{'.'.join(chain)}")
            if root_mod is not None and root_mod in (stdlib_attr_only_mods - {"os", "sys", "tempfile", "argparse"}) and len(chain) > 1:
                forbidden_attrs.append(f"{root_mod}.{'.'.join(chain)}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if (alias.name == "fractions" or alias.name.startswith("fractions.")) and alias.asname is not None:
                    fraction_aliased = True
                top_mod = alias.name.split(".")[0]
                if top_mod not in allowed_top_modules or (alias.name, alias.asname) not in allowed_direct_imports:
                    forbidden_imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.level > 0:
                forbidden_imports.append(f"relative:{'.' * node.level}{node.module or ''}")
            mod_name = node.module or ""
            top_mod = mod_name.split(".")[0] if mod_name else ""
            for alias in node.names:
                if mod_name == "fractions" and alias.name == "Fraction" and alias.asname is not None:
                    fraction_aliased = True
                if alias.name == "*":
                    forbidden_imports.append(f"{mod_name or '.'}.*")
                elif top_mod not in allowed_top_modules or (mod_name, alias.name, alias.asname) not in allowed_from_imports:
                    forbidden_imports.append(f"{mod_name or '.'}.{alias.name}")

        next_cls = cls_stack + [node.name] if isinstance(node, ast.ClassDef) else cls_stack
        next_fn = fn_stack + [node.name] if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) else fn_stack
        for child in ast.iter_child_nodes(node):
            child_ann = in_fn_annotation
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                child_ann = (child is node.returns)
            elif isinstance(node, ast.arg):
                child_ann = (child is node.annotation)
            _visit_ast(child, next_cls, next_fn, node, child_ann)

    _visit_ast(tree, [], [], None)

    # Structural exact-Q allowlist
    q_allowed_builtins = {
        "int", "Fraction", "bool", "str", "len", "range", "enumerate", "zip",
        "sum", "min", "max", "abs", "all", "any", "sorted", "list", "tuple",
        "dict", "set", "frozenset", "isinstance", "repr",
        "ValueError", "TypeError", "ZeroDivisionError", "RuntimeError", "ArithmeticError",
        "type",
    }
    q_allowed_name_calls = EXACT_Q_FUNC_NAMES | {"_require"} | q_allowed_builtins
    q_allowed_math_funcs = {"gcd", "isqrt", "lcm", "comb", "factorial"}
    q_allowed_attr_calls = {
        "append", "extend", "get", "items", "keys", "values", "update", "add",
        "copy", "strip", "split", "startswith", "endswith", "join", "lower", "upper", "sort",
    }
    q_allowed_prop_attrs = {"numerator", "denominator"}
    q_allowed_annotation_names = {
        "Any", "Fraction", "int", "bool", "str", "list", "tuple", "dict", "set", "frozenset",
    }
    q_allowed_free_names = q_allowed_name_calls
    q_reserved_names = q_allowed_free_names | {"math", "Any"}
    q_module_unshadowable = q_allowed_builtins | {"math", "Any", "Path"}
    q_forbidden_subnodes = (
        ast.AnnAssign, ast.NamedExpr, ast.Import, ast.ImportFrom,
        ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda,
        ast.Global, ast.Nonlocal, ast.Yield, ast.YieldFrom, ast.Await,
        ast.Delete, ast.With, ast.AsyncWith, ast.AsyncFor,
    )

    mod_bound_names: list[str] = []
    _collect_module_scope_bound_names(tree.body, mod_bound_names)
    for mb_name in mod_bound_names:
        if mb_name in q_module_unshadowable:
            exact_q_violations.append(f"module_shadow:{mb_name}")

    found_q_funcs: set[str] = set()
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in EXACT_Q_FUNC_NAMES:
            found_q_funcs.add(node.name)
            if len(node.decorator_list) > 0:
                exact_q_violations.append(f"{node.name}:decorator")
            if "type_params" in node._fields and node.type_params:
                exact_q_violations.append(f"{node.name}:type_params")

            ann_node_ids: set[int] = set()
            ann_roots: list[ast.AST] = []
            all_args = (
                list(node.args.posonlyargs)
                + list(node.args.args)
                + list(node.args.kwonlyargs)
                + ([node.args.vararg] if node.args.vararg is not None else [])
                + ([node.args.kwarg] if node.args.kwarg is not None else [])
            )
            for arg_node in all_args:
                if arg_node.annotation is not None:
                    ann_roots.append(arg_node.annotation)
            if node.returns is not None:
                ann_roots.append(node.returns)
            for ann_root in ann_roots:
                for ann_sub in ast.walk(ann_root):
                    ann_node_ids.add(id(ann_sub))
                    if isinstance(ann_sub, ast.Call):
                        exact_q_violations.append(f"{node.name}:ann_call")
                    elif isinstance(ann_sub, ast.Attribute):
                        exact_q_violations.append(f"{node.name}:ann_attr")
                    elif isinstance(ann_sub, ast.Name) and ann_sub.id not in q_allowed_annotation_names:
                        exact_q_violations.append(f"{node.name}:ann_name_{ann_sub.id}")

            local_bound_names: set[str] = {a.arg for a in all_args}
            for sub in ast.walk(node):
                if sub is node or id(sub) in ann_node_ids:
                    continue
                if isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Store):
                    local_bound_names.add(sub.id)
                elif isinstance(sub, ast.ExceptHandler) and sub.name is not None:
                    local_bound_names.add(sub.name)
                elif isinstance(sub, ast.Match):
                    pat_names_q: list[str] = []
                    for mc in sub.cases:
                        _collect_pattern_names(mc.pattern, pat_names_q)
                    local_bound_names.update(pat_names_q)
            for shadowed in sorted(local_bound_names & q_reserved_names):
                exact_q_violations.append(f"{node.name}:shadow_{shadowed}")

            allowed_call_attr_ids: set[int] = set()
            allowed_math_name_ids: set[int] = set()
            for sub in ast.walk(node):
                if sub is node or id(sub) in ann_node_ids:
                    continue
                if isinstance(sub, ast.Call):
                    if isinstance(sub.func, ast.Name):
                        if sub.func.id not in q_allowed_name_calls:
                            exact_q_violations.append(f"{node.name}:call_{sub.func.id}")
                        elif sub.func.id == "type" and (len(sub.args) != 1 or len(sub.keywords) != 0):
                            exact_q_violations.append(f"{node.name}:call_type_arity")
                    elif isinstance(sub.func, ast.Attribute):
                        if isinstance(sub.func.value, ast.Name) and sub.func.value.id == "math":
                            if sub.func.attr in q_allowed_math_funcs:
                                allowed_call_attr_ids.add(id(sub.func))
                                allowed_math_name_ids.add(id(sub.func.value))
                            else:
                                exact_q_violations.append(f"{node.name}:attr_call_math.{sub.func.attr}")
                        elif sub.func.attr in q_allowed_attr_calls:
                            allowed_call_attr_ids.add(id(sub.func))
                        else:
                            exact_q_violations.append(f"{node.name}:attr_call_{sub.func.attr}")
                    else:
                        exact_q_violations.append(f"{node.name}:call_{type(sub.func).__name__}")

            for sub in ast.walk(node):
                if sub is node or id(sub) in ann_node_ids:
                    continue
                if isinstance(sub, q_forbidden_subnodes) or type(sub).__name__ == "TypeAlias":
                    exact_q_violations.append(f"{node.name}:{type(sub).__name__}")
                elif isinstance(sub, ast.Constant) and isinstance(sub.value, (float, complex)):
                    exact_q_violations.append(f"{node.name}:const_{type(sub.value).__name__}")
                elif isinstance(sub, ast.Attribute):
                    is_allowed_prop = (
                        sub.attr in q_allowed_prop_attrs
                        and isinstance(sub.ctx, ast.Load)
                        and not (isinstance(sub.value, ast.Name) and sub.value.id == "math")
                    )
                    if id(sub) not in allowed_call_attr_ids and not is_allowed_prop:
                        exact_q_violations.append(f"{node.name}:attr_{sub.attr}")
                elif isinstance(sub, ast.Name):
                    if isinstance(sub.ctx, ast.Load):
                        if (
                            sub.id not in local_bound_names
                            and sub.id not in q_allowed_free_names
                            and id(sub) not in allowed_math_name_ids
                        ):
                            exact_q_violations.append(f"{node.name}:name_{sub.id}")
                    elif isinstance(sub.ctx, ast.Del):
                        exact_q_violations.append(f"{node.name}:del_{sub.id}")
                elif isinstance(sub, ast.BinOp) and isinstance(sub.op, ast.Div):
                    exact_q_violations.append(f"{node.name}:ast_Div")
                elif isinstance(sub, ast.BinOp) and isinstance(sub.op, ast.Pow):
                    if not (isinstance(sub.right, ast.Constant) and type(sub.right.value) is int and sub.right.value >= 0):
                        exact_q_violations.append(f"{node.name}:non_nat_pow")
                elif isinstance(sub, ast.AugAssign) and isinstance(sub.op, (ast.Div, ast.Pow)):
                    exact_q_violations.append(f"{node.name}:aug_{type(sub.op).__name__}")

    _require(not fraction_aliased, "Aliased Fraction import forbidden", code="AST_ALIASED_FRACTION")
    _require(found_q_funcs == EXACT_Q_FUNC_NAMES, "Missing exact-Q functions in AST", code="AST_MISSING_Q_FUNC")
    _require(assert_count == 0, f"Bare assert count={assert_count}", code="AST_BARE_ASSERT")
    _require(len(dup_defs) == 0, f"Duplicate defs: {dup_defs}", code="AST_DUP_DEF")
    _require(len(forbidden_calls) == 0, f"Forbidden calls: {forbidden_calls}", code="AST_FORBIDDEN_CALL")
    _require(len(forbidden_imports) == 0, f"Forbidden imports: {forbidden_imports}", code="AST_FORBIDDEN_IMPORT")
    _require(len(forbidden_attrs) == 0, f"Forbidden attrs: {forbidden_attrs}", code="AST_FORBIDDEN_ATTR")
    _require(len(exact_q_violations) == 0, f"Exact-Q AST violations: {exact_q_violations}", code="AST_EXACT_Q_VIOLATION")

    return {
        "ast_clean": True,
        "assert_count": assert_count,
        "dup_def_count": len(dup_defs),
        "forbidden_call_count": len(forbidden_calls),
        "forbidden_attr_count": len(forbidden_attrs),
        "exact_q_functions_verified": len(found_q_funcs),
    }


def scan_study_hygiene(
    study_dir: Path,
    allowed_files: frozenset[str] = EXPECTED_STUDY_FILES,
    extra_check: tuple[str, bytes] | None = None,
    require_all: bool = True,
) -> dict[str, Any]:
    """Recursive nofollow walk enforcing zero symlinks, pycache, ELF, CRLF, BOM, home leaks, internal IDs, and unlisted files."""
    id_pats = _internal_id_patterns()
    if extra_check is not None:
        ename, ebytes = extra_check
        _require(ename in allowed_files, f"Unlisted file: {ename}", code="UNLISTED_FILE")
        _require(not ebytes.startswith(b"\x7fELF"), f"ELF binary forbidden: {ename}", code="ELF_FORBIDDEN")
        _require(not ebytes.startswith(b"\xef\xbb\xbf"), f"BOM in {ename}", code="BOM_FORBIDDEN")
        _require(b"\r" not in ebytes, f"CR byte in {ename}", code="CRLF_FORBIDDEN")
        for needle in FORBIDDEN_HOME_NEEDLES:
            _require(needle not in ebytes, f"Home path leak in {ename}", code="HOME_PATH_LEAK")
        etext = ebytes.decode("utf-8")
        for lbl, pat in id_pats:
            _require(pat.search(etext) is None, f"Forbidden internal ID ({lbl}) in {ename}", code="INTERNAL_ID_LEAK")
        return {"extra_check_clean": True}

    bad_exts = (".pyc", ".pyo", ".npy", ".npz", ".pkl", ".pickle", ".pt", ".pth", ".safetensors", ".slqw")
    files_scanned = 0
    for root, dirs, files in os.walk(study_dir, followlinks=False):
        root_p = Path(root)
        for d in dirs:
            dp = root_p / d
            _require(not dp.is_symlink(), f"Symlink dir forbidden: {d}", code="SYMLINK_FORBIDDEN")
            _require(d != "__pycache__", "__pycache__ forbidden", code="PYCACHE_FORBIDDEN")
            _require(False, f"Unexpected subdirectory: {d}", code="UNLISTED_DIR")
        for fname in files:
            fp = root_p / fname
            _require(not fp.is_symlink(), f"Symlink file forbidden: {fname}", code="SYMLINK_FORBIDDEN")
            low = fname.lower()
            _require(not any(low.endswith(ext) for ext in bad_exts), f"Forbidden binary ext: {fname}", code="BINARY_ARTIFACT_FORBIDDEN")
            _require(fname in allowed_files, f"Unlisted file in study dir: {fname}", code="UNLISTED_FILE")
            raw = _read_regular_bytes_nofollow(fp, max_bytes=MAX_JSON_BYTES)
            _require(not raw.startswith(b"\x7fELF"), f"ELF binary forbidden: {fname}", code="ELF_FORBIDDEN")
            _require(not raw.startswith(b"\xef\xbb\xbf"), f"UTF-8 BOM found in {fname}", code="BOM_FORBIDDEN")
            _require(b"\r" not in raw, f"CR byte found in {fname}", code="CRLF_FORBIDDEN")
            for needle in FORBIDDEN_HOME_NEEDLES:
                _require(needle not in raw, f"Home path leak found in {fname}", code="HOME_PATH_LEAK")
            text = raw.decode("utf-8")
            for lbl, pat in id_pats:
                _require(pat.search(text) is None, f"Forbidden internal ID ({lbl}) in {fname}", code="INTERNAL_ID_LEAK")
            files_scanned += 1
    if require_all:
        _require(files_scanned == len(allowed_files), f"Expected {len(allowed_files)} files, found {files_scanned}", code="FILE_COUNT_MISMATCH")
    return {
        "dir_hygiene_clean": True,
        "files_scanned": files_scanned,
        "symlink_count": 0,
        "pycache_count": 0,
        "crlf_count": 0,
        "home_leak_count": 0,
        "internal_id_hits": 0,
    }


# ---------------------------------------------------------------------------
# Pure-Stdlib Statistics (Exact Student-t df=2 CDF for 3-Seed Paired Tests)
# ---------------------------------------------------------------------------

def _mean(xs: list[float]) -> float:
    _require(len(xs) > 0, "Empty list in _mean", code="STAT_EMPTY")
    return math.fsum(xs) / float(len(xs))


def _sample_std(xs: list[float]) -> float:
    n = len(xs)
    if n < 2:
        return 0.0
    m = _mean(xs)
    return math.sqrt(math.fsum((x - m) ** 2 for x in xs) / float(n - 1))


def _t_cdf_df2(t_val: float) -> float:
    """Exact closed-form CDF of Student's t distribution with df = 2: F(t) = 0.5 * (1 + t / sqrt(2 + t^2))."""
    return 0.5 * (1.0 + t_val / math.sqrt(2.0 + t_val * t_val))


def paired_one_sided_t_test_gt(cand_vals: list[float], base_vals: list[float]) -> dict[str, Any]:
    """One-sided paired t-test for H1: mean(cand - base) > 0 (exact df=2 for 3 seeds)."""
    _require(len(cand_vals) == len(base_vals) and len(cand_vals) == 3, "Expected 3 paired seeds", code="STAT_LEN")
    diffs = [c - b for c, b in zip(cand_vals, base_vals)]
    m = _mean(diffs)
    s = _sample_std(diffs)
    zero_var = (s == 0.0)
    t_stat: float | None
    if zero_var:
        if m == 0.0:
            t_stat = 0.0
            p_val = 0.5
        else:
            t_stat = None
            p_val = 1.0
    else:
        se = s / math.sqrt(3.0)
        t_stat = m / se
        p_val = max(0.0, min(1.0, 1.0 - _t_cdf_df2(t_stat)))
    return {
        "mean_diff": m,
        "std_diff": s,
        "t_stat": t_stat,
        "p_value": p_val,
        "df": 2,
        "zero_variance": zero_var,
    }


def paired_one_sided_t_test_lt(cand_vals: list[float], base_vals: list[float]) -> dict[str, Any]:
    """One-sided paired t-test for H1: mean(cand - base) < 0 (exact df=2 for 3 seeds)."""
    res = paired_one_sided_t_test_gt(base_vals, cand_vals)
    md = res["mean_diff"]
    t_val = res["t_stat"]
    return {
        "mean_diff": 0.0 if md == 0.0 else -md,
        "std_diff": res["std_diff"],
        "t_stat": None if t_val is None else (0.0 if t_val == 0.0 else -t_val),
        "p_value": res["p_value"],
        "df": 2,
        "zero_variance": res["zero_variance"],
    }


# ---------------------------------------------------------------------------
# Strict Spec Loader & NVML Telemetry Verifier
# ---------------------------------------------------------------------------

def load_spec_strict_with_raw(
    path: Path,
    expected_sha: str | None = PINNED_SPEC_SHA256,
) -> tuple[dict[str, Any], str, bytes]:
    raw = _read_regular_bytes_nofollow(path, max_bytes=2 * 1024 * 1024)
    sha = _sha256_bytes(raw)
    if expected_sha is not None:
        _require(sha == expected_sha, f"Spec SHA mismatch: got={sha} exp={expected_sha}", code="SPEC_SHA_MISMATCH")
    obj = _req_dict(parse_json_bytes_strict(raw, SPEC_FILENAME), "SPEC")
    _require(_req_str(_get_key(obj, "schema", "SPEC"), "schema") == SPEC_SCHEMA, "Bad spec schema", code="SPEC_BAD_SCHEMA")
    _require(_req_str(_get_key(obj, "study_slug", "SPEC"), "study_slug") == STUDY_SLUG, "Bad study_slug", code="SPEC_BAD_SLUG")
    _require(_req_str(_get_key(obj, "status", "SPEC"), "status") == "LOCKED_SPECIFICATION", "Bad spec status", code="SPEC_BAD_STATUS")
    seeds = [_req_int(s, "seeds[]") for s in _req_list(_get_key(obj, "seeds", "SPEC"), "seeds")]
    _require(seeds == [101, 202, 303], f"Unexpected seeds: {seeds}", code="SPEC_BAD_SEEDS")

    dev_pol = _req_dict(_get_key(obj, "device_policy", "SPEC"), "device_policy", code="SPEC_BAD_DEVPOL")
    _require(_req_num(_get_key(dev_pol, "peak_vram_max_gib", "device_policy"), "peak_vram_max_gib") > 0.0, "Non-positive peak_vram_max_gib", code="SPEC_BAD_DEVPOL")
    _require(_req_int(_get_key(dev_pol, "cuda_alloc_after_bytes_required", "device_policy"), "cuda_alloc_after_bytes_required") >= 0, "Negative cuda_alloc_after_bytes_required", code="SPEC_BAD_DEVPOL")
    _require(_req_num(_get_key(dev_pol, "nvml_min_hz", "device_policy"), "nvml_min_hz") > 0.0, "Non-positive nvml_min_hz", code="SPEC_BAD_DEVPOL")
    _require(_req_int(_get_key(dev_pol, "nvml_min_samples", "device_policy"), "nvml_min_samples") >= 1, "Invalid nvml_min_samples", code="SPEC_BAD_DEVPOL")
    mask_hex = _req_str(_get_key(dev_pol, "nvml_known_throttle_mask_hex", "device_policy"), "nvml_known_throttle_mask_hex")
    try:
        parsed_mask = int(mask_hex, 16)
    except ValueError as exc:
        raise GateFailureError(f"Invalid nvml_known_throttle_mask_hex: {mask_hex!r}", code="SPEC_BAD_DEVPOL") from exc
    _require(parsed_mask == NVML_KNOWN_THROTTLE_MASK, f"Throttle mask mismatch: {hex(parsed_mask)}", code="SPEC_BAD_DEVPOL")
    _require(len(_req_str(_get_key(dev_pol, "nvml_provenance_tag", "device_policy"), "nvml_provenance_tag")) > 0, "Empty nvml_provenance_tag", code="SPEC_BAD_DEVPOL")
    _require(len(_req_str(_get_key(dev_pol, "nvml_disclaimer", "device_policy"), "nvml_disclaimer")) > 0, "Empty nvml_disclaimer", code="SPEC_BAD_DEVPOL")

    ops = _req_dict(_get_key(obj, "operators", "SPEC"), "operators")
    eta = _req_num(_get_key(ops, "epijepa_eta", "operators"), "epijepa_eta")
    _require(eta > 0.0, f"epijepa_eta must be > 0, got {eta}", code="SPEC_BAD_ETA")
    r_pri = _req_int(_get_key(ops, "r_floor_primary", "operators"), "r_floor_primary")
    r_mod = _req_int(_get_key(ops, "r_floor_mod", "operators"), "r_floor_mod")
    _require(r_pri >= 1 and r_mod >= 1, f"r_floor must be >= 1: {r_pri}, {r_mod}", code="SPEC_BAD_RFLOOR")
    col_bn_eps = _req_num(_get_key(ops, "col_bn_eps", "operators"), "col_bn_eps")
    sphere_eps = _req_num(_get_key(ops, "sphere_norm_eps", "operators"), "sphere_norm_eps")
    _require(0.0 < col_bn_eps < 1.0 and 0.0 < sphere_eps < 1.0, "Operator epsilons must be in (0, 1)", code="SPEC_BAD_EPS")
    collapse_thr = _req_num(_get_key(ops, "antipodal_collapse_threshold_abs_cos", "operators"), "antipodal_collapse_threshold_abs_cos")
    _require(0.0 < collapse_thr < 1.0, f"Collapse threshold must be in (0, 1), got {collapse_thr}", code="SPEC_BAD_COLLAPSE_THR")
    rank1_sepi = _req_num(_get_key(ops, "rank1_sepi_bits", "operators"), "rank1_sepi_bits")
    _require(rank1_sepi > 0.0 and abs(rank1_sepi - 0.5 * math.log2(1.0 + eta)) < 1e-12, "Spec rank1_sepi_bits formula mismatch", code="SPEC_BAD_RANK1_SEPI")
    h_pri = _req_num(_get_key(ops, "h_min_primary_bits", "operators"), "h_min_primary_bits")
    h_mod = _req_num(_get_key(ops, "h_min_mod_bits", "operators"), "h_min_mod_bits")
    _require(abs(h_pri - 0.5 * float(r_pri) * math.log2(1.0 + eta / float(r_pri))) < 1e-12, "Spec h_min_primary formula mismatch", code="SPEC_BAD_HMIN")
    _require(abs(h_mod - 0.5 * float(r_mod) * math.log2(1.0 + eta / float(r_mod))) < 1e-12, "Spec h_min_mod formula mismatch", code="SPEC_BAD_HMIN")

    p0_cfg = _req_dict(_get_key(obj, "probe0_rank1_collapse", "SPEC"), "probe0")
    _require(_req_int(_get_key(p0_cfg, "n_samples", "p0"), "p0.n_samples") >= 2, "p0.n_samples < 2", code="SPEC_BAD_TASK_CFG")
    _require(_req_int(_get_key(p0_cfg, "dim", "p0"), "p0.dim") >= 1, "p0.dim < 1", code="SPEC_BAD_TASK_CFG")
    _require(_req_int(_get_key(p0_cfg, "k_neighbors", "p0"), "p0.k_neighbors") >= 1, "p0.k_neighbors < 1", code="SPEC_BAD_TASK_CFG")
    _require(_req_int(_get_key(p0_cfg, "steps", "p0"), "p0.steps") >= 1, "p0.steps < 1", code="SPEC_BAD_TASK_CFG")
    _require(_req_num(_get_key(p0_cfg, "lr", "p0"), "p0.lr") > 0.0, "p0.lr <= 0", code="SPEC_BAD_TASK_CFG")

    t1_cfg = _req_dict(_get_key(obj, "task1_grokking", "SPEC"), "task1")
    t1_mod = _req_int(_get_key(t1_cfg, "modulus", "t1"), "t1.modulus")
    t1_ntr = _req_int(_get_key(t1_cfg, "n_train", "t1"), "t1.n_train")
    t1_nva = _req_int(_get_key(t1_cfg, "n_val", "t1"), "t1.n_val")
    t1_tf = _req_num(_get_key(t1_cfg, "train_fraction", "t1"), "t1.train_fraction")
    _require(t1_mod >= 2 and t1_ntr >= 1 and t1_nva >= 1 and (t1_ntr + t1_nva == t1_mod * t1_mod), "Invalid task1 split", code="SPEC_BAD_TASK_CFG")
    _require(0.0 < t1_tf < 1.0, "Invalid task1 train_fraction", code="SPEC_BAD_TASK_CFG")
    _require(_req_int(_get_key(t1_cfg, "batch_size", "t1"), "t1.batch_size") >= 2, "t1.batch_size < 2", code="SPEC_BAD_TASK_CFG")
    _require(_req_int(_get_key(t1_cfg, "max_steps", "t1"), "t1.max_steps") >= 1, "t1.max_steps < 1", code="SPEC_BAD_TASK_CFG")
    _require(_req_int(_get_key(t1_cfg, "eval_every_steps", "t1"), "t1.eval_every_steps") >= 1, "t1.eval_every_steps < 1", code="SPEC_BAD_TASK_CFG")
    _require(0.0 < _req_num(_get_key(t1_cfg, "grok_acc_threshold", "t1"), "t1.grok_acc_threshold") <= 1.0, "Invalid grok_acc_threshold", code="SPEC_BAD_TASK_CFG")
    _require(
        0.0 < _req_num(_get_key(t1_cfg, "baseline_ref_acc_threshold", "t1"), "t1.baseline_ref_acc_threshold")
        <= float(t1_cfg["grok_acc_threshold"]),
        "Invalid baseline_ref_acc_threshold",
        code="SPEC_BAD_TASK_CFG",
    )

    t2_cfg = _req_dict(_get_key(obj, "task2_manifold_ae", "SPEC"), "task2")
    _require(_req_int(_get_key(t2_cfg, "ambient_dim", "t2"), "t2.ambient_dim") >= 1, "t2.ambient_dim < 1", code="SPEC_BAD_TASK_CFG")
    _require(_req_int(_get_key(t2_cfg, "n_train", "t2"), "t2.n_train") >= 1 and _req_int(_get_key(t2_cfg, "n_val", "t2"), "t2.n_val") >= 1, "Invalid t2 counts", code="SPEC_BAD_TASK_CFG")
    _require(_req_int(_get_key(t2_cfg, "sym_probe_n", "t2"), "t2.sym_probe_n") >= 1, "t2.sym_probe_n < 1", code="SPEC_BAD_TASK_CFG")
    _require(_req_int(_get_key(t2_cfg, "intrinsic_knn_k", "t2"), "t2.intrinsic_knn_k") >= 1, "t2.intrinsic_knn_k < 1", code="SPEC_BAD_TASK_CFG")
    _require(_req_int(_get_key(t2_cfg, "batch_size", "t2"), "t2.batch_size") >= 2, "t2.batch_size < 2", code="SPEC_BAD_TASK_CFG")
    _require(_req_int(_get_key(t2_cfg, "max_steps", "t2"), "t2.max_steps") >= 1, "t2.max_steps < 1", code="SPEC_BAD_TASK_CFG")

    fgates = _req_dict(_get_key(obj, "falsification_gates", "SPEC"), "falsification_gates")
    for gk in ("G1", "G2", "G3", "G4"):
        _req_dict(_get_key(fgates, gk, "falsification_gates"), f"falsification_gates.{gk}")

    gvs = _req_dict(_get_key(obj, "gate_verification_scope", "SPEC", code="SPEC_BAD_SCOPE"), "gate_verification_scope", code="SPEC_BAD_SCOPE")
    in_sc = [_req_str(x, "gate_verification_scope.in_script[]", code="SPEC_BAD_SCOPE") for x in _req_list(_get_key(gvs, "in_script", "gate_verification_scope", code="SPEC_BAD_SCOPE"), "in_script", code="SPEC_BAD_SCOPE")]
    ext_sc = [_req_str(x, "gate_verification_scope.external_cli_gates_required[]", code="SPEC_BAD_SCOPE") for x in _req_list(_get_key(gvs, "external_cli_gates_required", "gate_verification_scope", code="SPEC_BAD_SCOPE"), "external_cli_gates_required", code="SPEC_BAD_SCOPE")]
    _require(len(in_sc) > 0 and len(ext_sc) > 0, "Empty gate_verification_scope lists", code="SPEC_BAD_SCOPE")

    req_r5 = [_req_str(x, "required_r5_controls[]") for x in _req_list(_get_key(obj, "required_r5_controls", "SPEC"), "required_r5_controls")]
    _require(
        set(req_r5) == {"R5_RANK1_COLLAPSE_INJECT", "R5_WRONG_SIGN_HINGE", "R5_SHUFFLED_LABELS"},
        f"Incomplete required_r5_controls: {req_r5}",
        code="SPEC_BAD_R5",
    )
    return obj, sha, raw


def load_spec_strict(path: Path, expected_sha: str | None = PINNED_SPEC_SHA256) -> tuple[dict[str, Any], str]:
    obj, sha, _raw = load_spec_strict_with_raw(path, expected_sha=expected_sha)
    return obj, sha


def _expected_suite_totals(spec: dict[str, Any]) -> tuple[int, int]:
    n_seeds = len(_req_list(_get_key(spec, "seeds", "spec"), "seeds"))
    p0 = _req_dict(_get_key(spec, "probe0_rank1_collapse", "spec"), "probe0")
    t1 = _req_dict(_get_key(spec, "task1_grokking", "spec"), "task1")
    t2 = _req_dict(_get_key(spec, "task2_manifold_ae", "spec"), "task2")
    s0 = n_seeds * len(_req_list(_get_key(p0, "arms", "p0"), "p0.arms")) * 2 * _req_int(_get_key(p0, "steps", "p0"), "p0.steps")
    e0 = s0 * _req_int(_get_key(p0, "n_samples", "p0"), "p0.n_samples")
    s1 = n_seeds * len(_req_list(_get_key(t1, "arms", "t1"), "t1.arms")) * _req_int(_get_key(t1, "max_steps", "t1"), "t1.max_steps")
    e1 = s1 * _req_int(_get_key(t1, "batch_size", "t1"), "t1.batch_size")
    s2 = n_seeds * len(_req_list(_get_key(t2, "arms", "t2"), "t2.arms")) * _req_int(_get_key(t2, "max_steps", "t2"), "t2.max_steps")
    e2 = s2 * _req_int(_get_key(t2, "batch_size", "t2"), "t2.batch_size")
    return (s0 + s1 + s2), (e0 + e1 + e2)


def verify_nvml_telemetry(nvml: dict[str, Any], spec: dict[str, Any]) -> dict[str, Any]:
    dev_pol = _req_dict(_get_key(spec, "device_policy", "spec"), "device_policy")
    min_hz = _req_num(_get_key(dev_pol, "nvml_min_hz", "device_policy"), "nvml_min_hz")
    min_samp = _req_int(_get_key(dev_pol, "nvml_min_samples", "device_policy"), "nvml_min_samples")
    exp_tag = _req_str(_get_key(dev_pol, "nvml_provenance_tag", "device_policy"), "nvml_provenance_tag")
    exp_disc = _req_str(_get_key(dev_pol, "nvml_disclaimer", "device_policy"), "nvml_disclaimer")
    known_mask_hex = _req_str(_get_key(dev_pol, "nvml_known_throttle_mask_hex", "device_policy"), "nvml_known_throttle_mask_hex")
    known_mask = int(known_mask_hex, 16)
    exp_steps, exp_toks = _expected_suite_totals(spec)

    tag = _req_str(_get_key(nvml, "provenance_tag", "nvml"), "nvml.provenance_tag")
    disc = _req_str(_get_key(nvml, "disclaimer", "nvml"), "nvml.disclaimer")
    dur = _req_num(_get_key(nvml, "duration_s", "nvml"), "nvml.duration_s")
    steps = _req_int(_get_key(nvml, "total_steps", "nvml"), "nvml.total_steps")
    toks = _req_int(_get_key(nvml, "tokens_processed", "nvml"), "nvml.tokens_processed")
    n_samp = _req_int(_get_key(nvml, "nvml_samples", "nvml"), "nvml.nvml_samples")
    hz = _req_num(_get_key(nvml, "nvml_hz", "nvml"), "nvml.nvml_hz")
    avg_w = _req_num(_get_key(nvml, "nvml_avg_power_w", "nvml"), "nvml.nvml_avg_power_w")
    e_j = _req_num(_get_key(nvml, "energy_j_total", "nvml"), "nvml.energy_j_total")
    e_j_step = _req_num(_get_key(nvml, "energy_j_per_step", "nvml"), "nvml.energy_j_per_step")
    e_j_sample = _req_num(_get_key(nvml, "energy_j_per_sample", "nvml"), "nvml.energy_j_per_sample")
    e_j_tok = _req_num(_get_key(nvml, "energy_j_per_tok", "nvml"), "nvml.energy_j_per_tok")
    e_tok_j = _req_num(_get_key(nvml, "energy_tok_per_j", "nvml"), "nvml.energy_tok_per_j")
    e_wh = _req_num(_get_key(nvml, "energy_wh_run", "nvml"), "nvml.energy_wh_run")
    peak_t = _req_num(_get_key(nvml, "peak_temp_c", "nvml"), "nvml.peak_temp_c")
    mean_t = _req_num(_get_key(nvml, "mean_temp_c", "nvml"), "nvml.mean_temp_c")
    th_mask = _req_int(_get_key(nvml, "throttle_or_mask", "nvml"), "nvml.throttle_or_mask")
    unk_bits = _req_int(_get_key(nvml, "unknown_throttle_bits", "nvml"), "nvml.unknown_throttle_bits")
    p_fails = _req_int(_get_key(nvml, "power_getter_fails", "nvml"), "nvml.power_getter_fails")
    t_fails = _req_int(_get_key(nvml, "temp_getter_fails", "nvml"), "nvml.temp_getter_fails")
    th_fails = _req_int(_get_key(nvml, "throttle_getter_fails", "nvml"), "nvml.throttle_getter_fails")
    claimed_complete = _req_bool(_get_key(nvml, "telemetry_complete", "nvml"), "nvml.telemetry_complete")

    recomputed_unk = int(th_mask & (~known_mask))
    disc_ok = (tag == exp_tag) and (disc == exp_disc)
    exp_e_j = avg_w * dur
    exp_e_wh = exp_e_j / 3600.0
    exp_j_step = exp_e_j / float(max(1, steps))
    exp_j_sample = exp_e_j / float(max(1, toks))
    exp_tok_j = float(max(1, toks)) / max(1e-12, exp_e_j)
    exp_hz = float(n_samp) / max(1e-6, dur)

    has_examples_processed = "examples_processed" in nvml
    has_energy_samples_per_j = "energy_samples_per_j" in nvml
    ex_proc_ok = True
    if has_examples_processed:
        ex_proc = _req_int(nvml["examples_processed"], "nvml.examples_processed")
        ex_proc_ok = (ex_proc == toks)
    samples_per_j_ok = True
    if has_energy_samples_per_j:
        es_j = _req_num(nvml["energy_samples_per_j"], "nvml.energy_samples_per_j")
        samples_per_j_ok = abs(es_j - exp_tok_j) <= 1e-3 * exp_tok_j

    math_ok = (
        exp_e_j > 0.0
        and exp_j_step > 0.0
        and exp_j_sample > 0.0
        and abs(e_j - exp_e_j) <= 1e-3 * exp_e_j
        and abs(e_wh - exp_e_wh) <= 1e-6 * exp_e_wh
        and abs(e_j_step - exp_j_step) <= 1e-4 * exp_j_step
        and abs(e_j_sample - exp_j_sample) <= 1e-4 * exp_j_sample
        and abs(e_j_tok - exp_j_sample) <= 1e-9 * exp_j_sample
        and abs(e_tok_j - exp_tok_j) <= 1e-3 * exp_tok_j
        and abs(hz - exp_hz) <= 1e-3 * max(1.0, exp_hz)
        and ex_proc_ok
        and samples_per_j_ok
    )
    plausible_hw = (
        0.0 < avg_w <= NVML_MAX_PLAUSIBLE_POWER_W
        and 0.0 < mean_t <= peak_t <= NVML_MAX_PLAUSIBLE_TEMP_C
    )
    rederived_complete = (
        disc_ok
        and math_ok
        and plausible_hw
        and dur > 0.0
        and steps == exp_steps
        and toks == exp_toks
        and n_samp >= min_samp
        and hz >= min_hz
        and avg_w > 0.0
        and e_j > 0.0
        and p_fails == 0
        and t_fails == 0
        and th_fails == 0
        and unk_bits == 0
        and recomputed_unk == 0
        and claimed_complete
    )
    return {
        "verified_complete": rederived_complete,
        "disclaimer_ok": disc_ok,
        "math_consistent": math_ok,
        "recomputed_unknown_throttle_bits": recomputed_unk,
        "nvml_avg_power_w": avg_w,
        "energy_j_total": e_j,
        "energy_j_per_step": e_j_step,
        "examples_processed": toks,
        "energy_j_per_sample": e_j_sample,
        "energy_samples_per_j": exp_tok_j,
        "energy_j_per_tok": e_j_tok,
        "energy_tok_per_j": e_tok_j,
        "raw_examples_fields_present": bool(has_examples_processed and has_energy_samples_per_j),
        "sample_unit_note": (
            f"Suite counts batch examples ({toks}); energy_j_per_tok and energy_tok_per_j are "
            "retained as schema aliases equal to per-sample energy metrics, while "
            "examples_processed and energy_samples_per_j are validated when present and "
            "deterministically derived when omitted from pinned outcomes.json."
        ),
        "energy_wh_run": e_wh,
        "nvml_samples": n_samp,
        "nvml_hz": hz,
        "peak_temp_c": peak_t,
        "mean_temp_c": mean_t,
        "throttle_or_mask_hex": hex(th_mask),
        "unknown_throttle_bits_hex": hex(recomputed_unk),
        "provenance_tag": tag,
        "disclaimer": disc,
    }


# ---------------------------------------------------------------------------
# Pure-Stdlib Verdict Re-Derivation & Whole-Token Doc Cross-Checks
# ---------------------------------------------------------------------------

def _validate_seed_map(
    arm_map: dict[str, Any],
    arm_name: str,
    seed_strs: list[str],
    required_fields: tuple[str, ...],
    ctx: str,
) -> dict[str, dict[str, Any]]:
    raw_arm = _req_dict(_get_key(arm_map, arm_name, ctx), f"{ctx}.{arm_name}")
    _require(set(raw_arm.keys()) == set(seed_strs), f"Seed set mismatch in {ctx}.{arm_name}", code="SEED_SET_MISMATCH")
    out: dict[str, dict[str, Any]] = {}
    for s in seed_strs:
        rec = _req_dict(raw_arm[s], f"{ctx}.{arm_name}.{s}")
        _require(_req_int(_get_key(rec, "seed", f"{ctx}.{arm_name}.{s}"), "seed") == int(s), "Seed mismatch", code="SEED_ID_MISMATCH")
        for fld in required_fields:
            _get_key(rec, fld, f"{ctx}.{arm_name}.{s}")
        out[s] = rec
    return out


def _req_prob(obj: Any, ctx: str, code: str) -> float:
    val = _req_num(obj, ctx)
    _require(0.0 <= val <= 1.0, f"{ctx} out of [0.0, 1.0]: {val}", code=code)
    return val


def _req_rank(obj: Any, ctx: str, code: str) -> float:
    val = _req_num(obj, ctx)
    _require(val >= 1.0, f"{ctx} must be >= 1.0: {val}", code=code)
    return val


def _req_nonneg(obj: Any, ctx: str, code: str) -> float:
    val = _req_num(obj, ctx)
    _require(val >= 0.0, f"{ctx} must be >= 0.0: {val}", code=code)
    return val


def _req_cos(obj: Any, ctx: str, code: str) -> float:
    val = _req_num(obj, ctx)
    _require(-1.0 <= val <= 1.0, f"{ctx} out of [-1.0, 1.0]: {val}", code=code)
    return val


def derive_verdict_from_outcomes(
    spec: dict[str, Any],
    spec_sha: str,
    outcomes: dict[str, Any],
    outcomes_sha: str,
    hygiene: dict[str, Any],
    r5_probes: dict[str, Any],
    spec_raw: bytes | None = None,
) -> dict[str, Any]:
    out = _req_dict(outcomes, "outcomes")
    _require(_req_str(_get_key(out, "schema", "outcomes"), "outcomes.schema") == OUTCOMES_SCHEMA, "Bad outcomes schema", code="OUTCOMES_BAD_SCHEMA")
    _require(_req_str(_get_key(out, "study_slug", "outcomes"), "outcomes.study_slug") == STUDY_SLUG, "Bad outcomes study_slug", code="OUTCOMES_BAD_SLUG")
    _require(_req_str(_get_key(out, "spec_sha256", "outcomes"), "outcomes.spec_sha256") == spec_sha, "outcomes.spec_sha256 mismatch", code="OUTCOMES_SPEC_MISMATCH")

    seeds = [_req_int(s, "seeds[]") for s in _req_list(_get_key(spec, "seeds", "spec"), "seeds")]
    seed_strs = [str(s) for s in seeds]
    ops = _req_dict(_get_key(spec, "operators", "spec"), "operators")
    r_floor_pri = _req_int(_get_key(ops, "r_floor_primary", "operators"), "r_floor_primary")
    r_floor_mod = _req_int(_get_key(ops, "r_floor_mod", "operators"), "r_floor_mod")
    h_pri_spec = _req_num(_get_key(ops, "h_min_primary_bits", "operators"), "h_min_primary_bits")
    h_mod_spec = _req_num(_get_key(ops, "h_min_mod_bits", "operators"), "h_min_mod_bits")
    rank1_sepi_spec = _req_num(_get_key(ops, "rank1_sepi_bits", "operators"), "rank1_sepi_bits")

    gvs_raw = _req_dict(_get_key(spec, "gate_verification_scope", "spec", code="SPEC_BAD_SCOPE"), "gate_verification_scope", code="SPEC_BAD_SCOPE")
    in_sc = [_req_str(x, "in_script[]", code="SPEC_BAD_SCOPE") for x in _req_list(_get_key(gvs_raw, "in_script", "gate_verification_scope", code="SPEC_BAD_SCOPE"), "in_script", code="SPEC_BAD_SCOPE")]
    ext_sc = [_req_str(x, "external_cli_gates_required[]", code="SPEC_BAD_SCOPE") for x in _req_list(_get_key(gvs_raw, "external_cli_gates_required", "gate_verification_scope", code="SPEC_BAD_SCOPE"), "external_cli_gates_required", code="SPEC_BAD_SCOPE")]
    _require(len(in_sc) > 0 and len(ext_sc) > 0, "Empty gate_verification_scope", code="SPEC_BAD_SCOPE")
    gate_scope = {"in_script": in_sc, "external_cli_gates_required": ext_sc}

    exact_q = run_all_exact_q_proofs(spec, spec_raw=spec_raw)

    # --- Probe 0 (R5_RANK1_COLLAPSE_INJECT) ---
    p0_cfg = _req_dict(_get_key(spec, "probe0_rank1_collapse", "spec"), "probe0")
    p0_n_samples = _req_int(_get_key(p0_cfg, "n_samples", "p0"), "p0.n_samples")
    p0_dim = _req_int(_get_key(p0_cfg, "dim", "p0"), "p0.dim")
    p0_direct_lr = _req_num(_get_key(p0_cfg, "lr", "p0"), "p0.lr")
    p0_arms = [_req_str(a, "p0.arms[]") for a in _req_list(_get_key(p0_cfg, "arms", "p0"), "p0.arms")]
    p0_raw = _req_dict(_get_key(out, "probe0_rank1_collapse", "outcomes"), "outcomes.probe0")
    p0_static = _req_dict(_get_key(p0_raw, "static_exact_rank1_check", "probe0"), "probe0.static")
    static_anna = _req_nonneg(_get_key(p0_static, "anna_loss_at_eps0", "p0.static"), "anna_loss_at_eps0", "P0_STATIC_ANCHOR_INVALID")
    static_sepi = _req_nonneg(_get_key(p0_static, "sepi_cov_bits_at_eps0", "p0.static"), "sepi_cov_bits_at_eps0", "P0_STATIC_ANCHOR_INVALID")
    static_def = _req_nonneg(_get_key(p0_static, "hinge_deficit_primary_at_eps0", "p0.static"), "hinge_deficit_primary_at_eps0", "P0_STATIC_ANCHOR_INVALID")
    static_rank = _req_rank(_get_key(p0_static, "effective_rank_at_eps0", "p0.static"), "effective_rank_at_eps0", "P0_STATIC_ANCHOR_INVALID")
    static_cf = _req_prob(_get_key(p0_static, "antipodal_collapse_frac_at_eps0", "p0.static"), "antipodal_collapse_frac_at_eps0", "P0_STATIC_ANCHOR_INVALID")
    _require(static_anna <= 1e-6, f"Static Rank-1 ANNA loss > 1e-6: {static_anna}", code="P0_STATIC_ANCHOR_INVALID")
    _require(abs(static_sepi - rank1_sepi_spec) <= 1e-5, f"Static Rank-1 S_epi mismatch: {static_sepi} vs {rank1_sepi_spec}", code="P0_STATIC_ANCHOR_INVALID")
    _require(
        abs(static_def - max(0.0, h_pri_spec - static_sepi)) <= 1e-5
        and abs(static_def - max(0.0, h_pri_spec - rank1_sepi_spec)) <= 1e-5,
        f"Static Rank-1 deficit mismatch: {static_def}",
        code="P0_STATIC_ANCHOR_INVALID",
    )
    _require(abs(static_rank - 1.0) <= 1e-5, f"Static Rank-1 rank mismatch: {static_rank}", code="P0_STATIC_ANCHOR_INVALID")
    _require(static_cf == 1.0, f"Static Rank-1 collapse frac mismatch: {static_cf}", code="P0_STATIC_ANCHOR_INVALID")

    p0_dir_raw = _req_dict(_get_key(p0_raw, "direct_dynamics", "probe0"), "probe0.direct_dynamics")
    p0_mlp_raw = _req_dict(_get_key(p0_raw, "mlp_dynamics", "probe0"), "probe0.mlp_dynamics")
    p0_dir_fields = (
        "final_effective_rank",
        "final_antipodal_collapse_frac",
        "final_nn_max_abs_cos_gt99_frac",
        "final_anna_loss",
        "final_sepi_cov_bits",
        "final_log2_det_bits",
        "delta_sepi_from_init",
    )
    p0_mlp_fields = (
        "final_effective_rank",
        "final_antipodal_collapse_frac",
        "final_sepi_cov_bits",
        "final_log2_det_bits",
    )
    p0_summary: dict[str, Any] = {
        "static_exact_rank1_check": {
            "anna_loss_at_eps0": static_anna,
            "sepi_cov_bits_at_eps0": static_sepi,
            "hinge_deficit_primary_at_eps0": static_def,
            "effective_rank_at_eps0": static_rank,
            "antipodal_collapse_frac_at_eps0": static_cf,
            "static_anchor_verified": True,
        },
        "protocol_notes": {
            "direct_lr_specified": p0_direct_lr,
            "mlp_lr_constant": PROBE0_MLP_LR_CONSTANT,
            "note": (
                f"Direct dynamics use hinged_anna_spec.json probe0_rank1_collapse.lr={p0_direct_lr}; "
                f"Sub-probe 0b 2-layer MLP uses baseline constant mlp_lr={PROBE0_MLP_LR_CONSTANT} "
                f"(inherited from the unconstrained baseline protocol)."
            ),
        },
        "direct_arms": {},
        "mlp_arms": {},
    }

    p0_dir_ranks: dict[str, list[float]] = {}
    p0_dir_cfs: dict[str, list[float]] = {}
    for arm in p0_arms:
        dmap = _validate_seed_map(p0_dir_raw, arm, seed_strs, p0_dir_fields, "probe0.direct")
        ranks = [_req_rank(dmap[s]["final_effective_rank"], f"p0.dir.{arm}.{s}.rank", "P0_RANK_RANGE") for s in seed_strs]
        cfs = [_req_prob(dmap[s]["final_antipodal_collapse_frac"], f"p0.dir.{arm}.{s}.cf", "P0_FRAC_RANGE") for s in seed_strs]
        nn99 = [_req_prob(dmap[s]["final_nn_max_abs_cos_gt99_frac"], f"p0.dir.{arm}.{s}.nn99", "P0_FRAC_RANGE") for s in seed_strs]
        aloss = [_req_nonneg(dmap[s]["final_anna_loss"], f"p0.dir.{arm}.{s}.aloss", "P0_LOSS_RANGE") for s in seed_strs]
        sepis = [_req_nonneg(dmap[s]["final_sepi_cov_bits"], f"p0.dir.{arm}.{s}.sepi", "P0_BITS_RANGE") for s in seed_strs]
        ldets = [_req_nonneg(dmap[s]["final_log2_det_bits"], f"p0.dir.{arm}.{s}.ldet", "P0_BITS_RANGE") for s in seed_strs]
        dsepis = [_req_num(dmap[s]["delta_sepi_from_init"], f"p0.dir.{arm}.{s}.dsepi") for s in seed_strs]
        p0_dir_ranks[arm] = ranks
        p0_dir_cfs[arm] = cfs
        p0_summary["direct_arms"][arm] = {
            "effective_rank_mean": _mean(ranks),
            "effective_rank_std": _sample_std(ranks),
            "effective_rank_min": min(ranks),
            "effective_rank_per_seed": ranks,
            "collapse_frac_mean": _mean(cfs),
            "collapse_frac_max": max(cfs),
            "collapse_frac_min": min(cfs),
            "nn99_mean": _mean(nn99),
            "anna_loss_mean": _mean(aloss),
            "sepi_cov_bits_mean": _mean(sepis),
            "log2_det_bits_mean": _mean(ldets),
            "delta_sepi_mean": _mean(dsepis),
        }

        mmap = _validate_seed_map(p0_mlp_raw, arm, seed_strs, p0_mlp_fields, "probe0.mlp")
        mranks = [_req_rank(mmap[s]["final_effective_rank"], f"p0.mlp.{arm}.{s}.rank", "P0_RANK_RANGE") for s in seed_strs]
        mcfs = [_req_prob(mmap[s]["final_antipodal_collapse_frac"], f"p0.mlp.{arm}.{s}.cf", "P0_FRAC_RANGE") for s in seed_strs]
        msepis = [_req_nonneg(mmap[s]["final_sepi_cov_bits"], f"p0.mlp.{arm}.{s}.sepi", "P0_BITS_RANGE") for s in seed_strs]
        mldets = [_req_nonneg(mmap[s]["final_log2_det_bits"], f"p0.mlp.{arm}.{s}.ldet", "P0_BITS_RANGE") for s in seed_strs]
        p0_summary["mlp_arms"][arm] = {
            "effective_rank_mean": _mean(mranks),
            "effective_rank_std": _sample_std(mranks),
            "collapse_frac_mean": _mean(mcfs),
            "sepi_cov_bits_mean": _mean(msepis),
            "log2_det_bits_mean": _mean(mldets),
        }

    # --- Task 1 (Modular Addition Grokking (a + b) mod p) ---
    t1_cfg = _req_dict(_get_key(spec, "task1_grokking", "spec"), "task1")
    t1_modulus = _req_int(_get_key(t1_cfg, "modulus", "t1"), "t1.modulus")
    t1_train_frac = _req_num(_get_key(t1_cfg, "train_fraction", "t1"), "t1.train_fraction")
    t1_arms = [_req_str(a, "t1.arms[]") for a in _req_list(_get_key(t1_cfg, "arms", "t1"), "t1.arms")]
    t1_max_steps = _req_int(_get_key(t1_cfg, "max_steps", "t1"), "t1.max_steps")
    t1_eval_every = _req_int(_get_key(t1_cfg, "eval_every_steps", "t1"), "t1.eval_every_steps")
    _require(t1_eval_every >= 1, "t1.eval_every_steps < 1", code="SPEC_BAD_TASK_CFG")
    t1_raw = _req_dict(_get_key(out, "task1_grokking", "outcomes"), "outcomes.task1")
    t1_fields = (
        "steps_to_grok",
        "steps_to_grok_99",
        "final_val_acc",
        "final_train_acc",
        "final_effective_rank",
        "final_antipodal_collapse_frac",
        "final_sepi_cov_bits",
        "final_log2_det_bits",
    )
    t1_summary: dict[str, Any] = {"arms": {}}
    t1_eff_steps: dict[str, list[float]] = {}
    t1_final_acc: dict[str, list[float]] = {}
    t1_grok_count: dict[str, int] = {}
    t1_ranks: dict[str, list[float]] = {}

    for arm in t1_arms:
        amap = _validate_seed_map(t1_raw, arm, seed_strs, t1_fields, "task1")
        raw_steps: list[int | None] = []
        raw_steps_99: list[int | None] = []
        eff_steps: list[float] = []
        vaccs: list[float] = []
        taccs: list[float] = []
        ranks: list[float] = []
        cfs: list[float] = []
        sepis: list[float] = []
        ldets: list[float] = []
        for s in seed_strs:
            rec = amap[s]
            st = rec["steps_to_grok"]
            if st is None:
                raw_steps.append(None)
                eff_steps.append(float(t1_max_steps))
            else:
                st_i = _req_int(st, f"t1.{arm}.{s}.steps_to_grok")
                _require(1 <= st_i <= t1_max_steps, f"steps_to_grok out of range: {st_i}", code="T1_STEPS_RANGE")
                _require(
                    (st_i % t1_eval_every == 0) or (st_i == t1_max_steps),
                    f"steps_to_grok {st_i} not aligned with eval_every_steps={t1_eval_every} or max_steps={t1_max_steps}",
                    code="T1_STEPS_CADENCE",
                )
                raw_steps.append(st_i)
                eff_steps.append(float(st_i))
            st99 = rec["steps_to_grok_99"]
            if st99 is None:
                raw_steps_99.append(None)
                _require(st is None, f"steps_to_grok={st} requires non-None steps_to_grok_99", code="T1_STEPS_ORDER")
            else:
                st99_i = _req_int(st99, f"t1.{arm}.{s}.steps_to_grok_99")
                _require(1 <= st99_i <= t1_max_steps, f"steps_to_grok_99 out of range: {st99_i}", code="T1_STEPS_RANGE")
                _require(
                    (st99_i % t1_eval_every == 0) or (st99_i == t1_max_steps),
                    f"steps_to_grok_99 {st99_i} not aligned with eval_every_steps={t1_eval_every} or max_steps={t1_max_steps}",
                    code="T1_STEPS_CADENCE",
                )
                if st is not None:
                    _require(st99_i <= int(st), f"Inconsistent grok steps: 99%={st99_i} > 99.5%={st}", code="T1_STEPS_ORDER")
                raw_steps_99.append(st99_i)
            va = _req_num(rec["final_val_acc"], f"t1.{arm}.{s}.val_acc")
            ta = _req_num(rec["final_train_acc"], f"t1.{arm}.{s}.train_acc")
            _require(0.0 <= va <= 1.0 and 0.0 <= ta <= 1.0, "Acc out of [0,1]", code="T1_ACC_RANGE")
            vaccs.append(va)
            taccs.append(ta)
            ranks.append(_req_rank(rec["final_effective_rank"], f"t1.{arm}.{s}.rank", "T1_RANK_RANGE"))
            cfs.append(_req_prob(rec["final_antipodal_collapse_frac"], f"t1.{arm}.{s}.cf", "T1_FRAC_RANGE"))
            sepis.append(_req_nonneg(rec["final_sepi_cov_bits"], f"t1.{arm}.{s}.sepi", "T1_BITS_RANGE"))
            ldets.append(_req_nonneg(rec["final_log2_det_bits"], f"t1.{arm}.{s}.ldet", "T1_BITS_RANGE"))

        gc_cnt = sum(1 for x in raw_steps if x is not None)
        t1_eff_steps[arm] = eff_steps
        t1_final_acc[arm] = vaccs
        t1_grok_count[arm] = gc_cnt
        t1_ranks[arm] = ranks
        t1_summary["arms"][arm] = {
            "grokked_count": gc_cnt,
            "steps_to_grok_per_seed": raw_steps,
            "steps_to_grok_99_per_seed": raw_steps_99,
            "effective_steps_mean": _mean(eff_steps),
            "effective_steps_std": _sample_std(eff_steps),
            "final_val_acc_mean": _mean(vaccs),
            "final_val_acc_std": _sample_std(vaccs),
            "final_val_acc_min": min(vaccs),
            "final_val_acc_max": max(vaccs),
            "final_val_acc_per_seed": vaccs,
            "final_train_acc_mean": _mean(taccs),
            "effective_rank_mean": _mean(ranks),
            "effective_rank_std": _sample_std(ranks),
            "collapse_frac_mean": _mean(cfs),
            "sepi_cov_bits_mean": _mean(sepis),
            "log2_det_bits_mean": _mean(ldets),
        }

    # --- Task 2 (Continuous Torus/Sphere Manifold AE) ---
    t2_cfg = _req_dict(_get_key(spec, "task2_manifold_ae", "spec"), "task2")
    t2_unit_grad = _req_bool(_get_key(t2_cfg, "anna_unit_grad", "t2"), "t2.anna_unit_grad")
    t2_r_start = _req_int(_get_key(t2_cfg, "reg_ramp_start", "t2"), "t2.reg_ramp_start")
    t2_max_steps = _req_int(_get_key(t2_cfg, "max_steps", "t2"), "t2.max_steps")
    t2_arms = [_req_str(a, "t2.arms[]") for a in _req_list(_get_key(t2_cfg, "arms", "t2"), "t2.arms")]
    t2_raw = _req_dict(_get_key(out, "task2_manifold_ae", "outcomes"), "outcomes.task2")
    t2_fields = (
        "val_mse",
        "val_manifold_dirichlet",
        "val_anna_dirichlet",
        "val_reflection_symmetry",
        "val_effective_rank",
        "val_bottleneck_effective_rank",
        "val_antipodal_collapse_frac",
        "val_sepi_cov_bits",
        "val_log2_det_bits",
    )
    t2_summary: dict[str, Any] = {
        "protocol_notes": {
            "anna_unit_grad": t2_unit_grad,
            "reg_ramp_start": t2_r_start,
            "max_steps": t2_max_steps,
            "note": (
                f"anna_unit_grad={t2_unit_grad} normalizes gradients globally on steps 1..{t2_max_steps} "
                f"for all regularized arms (including pre-ramp steps 1..{t2_r_start - 1}), matching upstream "
                "anna/train.py and accounting for the ~0.0025 regularized MSE floor vs BASELINE_STD."
            ),
        },
        "arms": {},
    }
    t2_mse: dict[str, list[float]] = {}
    t2_dir: dict[str, list[float]] = {}
    t2_ranks: dict[str, list[float]] = {}
    t2_b_ranks: dict[str, list[float]] = {}
    t2_cfs: dict[str, list[float]] = {}

    for arm in t2_arms:
        amap = _validate_seed_map(t2_raw, arm, seed_strs, t2_fields, "task2")
        mses = [_req_nonneg(amap[s]["val_mse"], f"t2.{arm}.{s}.mse", "T2_NEG_MSE") for s in seed_strs]
        dirs = [_req_nonneg(amap[s]["val_manifold_dirichlet"], f"t2.{arm}.{s}.mdir", "T2_DIRICHLET_RANGE") for s in seed_strs]
        adirs = [_req_nonneg(amap[s]["val_anna_dirichlet"], f"t2.{arm}.{s}.adir", "T2_DIRICHLET_RANGE") for s in seed_strs]
        syms = [_req_cos(amap[s]["val_reflection_symmetry"], f"t2.{arm}.{s}.sym", "T2_SYMMETRY_RANGE") for s in seed_strs]
        ranks = [_req_rank(amap[s]["val_effective_rank"], f"t2.{arm}.{s}.rank", "T2_RANK_RANGE") for s in seed_strs]
        branks = [_req_rank(amap[s]["val_bottleneck_effective_rank"], f"t2.{arm}.{s}.brank", "T2_RANK_RANGE") for s in seed_strs]
        cfs = [_req_prob(amap[s]["val_antipodal_collapse_frac"], f"t2.{arm}.{s}.cf", "T2_FRAC_RANGE") for s in seed_strs]
        sepis = [_req_nonneg(amap[s]["val_sepi_cov_bits"], f"t2.{arm}.{s}.sepi", "T2_BITS_RANGE") for s in seed_strs]
        ldets = [_req_nonneg(amap[s]["val_log2_det_bits"], f"t2.{arm}.{s}.ldet", "T2_BITS_RANGE") for s in seed_strs]
        t2_mse[arm] = mses
        t2_dir[arm] = dirs
        t2_ranks[arm] = ranks
        t2_b_ranks[arm] = branks
        t2_cfs[arm] = cfs
        t2_summary["arms"][arm] = {
            "val_mse_mean": _mean(mses),
            "val_mse_std": _sample_std(mses),
            "val_mse_per_seed": mses,
            "manifold_dirichlet_mean": _mean(dirs),
            "manifold_dirichlet_std": _sample_std(dirs),
            "manifold_dirichlet_per_seed": dirs,
            "anna_dirichlet_mean": _mean(adirs),
            "reflection_symmetry_mean": _mean(syms),
            "effective_rank_mean": _mean(ranks),
            "effective_rank_std": _sample_std(ranks),
            "effective_rank_per_seed": ranks,
            "bottleneck_effective_rank_mean": _mean(branks),
            "collapse_frac_mean": _mean(cfs),
            "sepi_cov_bits_mean": _mean(sepis),
            "log2_det_bits_mean": _mean(ldets),
        }

    # --- Hardware & NVML Verification ---
    hw_raw = _req_dict(_get_key(out, "hardware", "outcomes"), "outcomes.hardware")
    gpu_name = _req_str(_get_key(hw_raw, "cuda_device_name", "hardware"), "hardware.cuda_device_name")
    peak_vram_bytes = _req_int(_get_key(hw_raw, "peak_vram_bytes", "hardware"), "hardware.peak_vram_bytes")
    peak_vram_gib = _req_num(_get_key(hw_raw, "peak_vram_gib", "hardware"), "hardware.peak_vram_gib")
    cuda_alloc_after = _req_int(_get_key(hw_raw, "cuda_alloc_after_bytes", "hardware"), "hardware.cuda_alloc_after_bytes")
    _require(peak_vram_bytes >= 0 and peak_vram_gib >= 0.0 and cuda_alloc_after >= 0, "Negative hardware metric", code="HW_RANGE")
    _require(abs(peak_vram_gib - float(peak_vram_bytes) / float(1024 ** 3)) < 1e-6, "VRAM bytes/GiB mismatch", code="HW_VRAM_MISMATCH")

    nvml_raw = _req_dict(_get_key(out, "nvml_telemetry", "outcomes"), "outcomes.nvml_telemetry")
    nvml_ver = verify_nvml_telemetry(nvml_raw, spec)

    # --- Falsification Gates G1..G4 ---
    fgates = _req_dict(_get_key(spec, "falsification_gates", "spec"), "falsification_gates")
    g1_cfg = _req_dict(_get_key(fgates, "G1", "falsification_gates"), "G1")
    g2_cfg = _req_dict(_get_key(fgates, "G2", "falsification_gates"), "G2")
    g3_cfg = _req_dict(_get_key(fgates, "G3", "falsification_gates"), "G3")
    g4_cfg = _req_dict(_get_key(fgates, "G4", "falsification_gates"), "G4")

    cand = "ANNA_HINGED_FLOOR"
    uncon = "ANNA_EPI_UNCONSTRAINED"
    anna = "ANNA_ORIG"
    base = "BASELINE_STD"
    ws_arm = "R5_WRONG_SIGN_HINGE"
    shuf_arm = "R5_SHUFFLED_LABELS"

    p0_cand_cf_max = max(p0_dir_cfs[cand])
    p0_cand_rank_min = min(p0_dir_ranks[cand])
    p0_min_rank_req = float(r_floor_pri) * _req_num(_get_key(g1_cfg, "cand_min_rank_floor_ratio", "G1"), "G1.rank_ratio")
    p0_anna_cf_min = min(p0_dir_cfs[anna])
    p0_anna_rank_max = max(p0_dir_ranks[anna])
    p0_ws_cf_min = min(p0_dir_cfs[ws_arm])
    p0_ws_rank_mean = _mean(p0_dir_ranks[ws_arm])
    max_rank_ratio = _req_num(_get_key(g1_cfg, "task2_max_rank_ratio_vs_unconstrained", "G1"), "G1.task2_ratio")
    g1_alpha = _req_num(_get_key(g1_cfg, "task2_rank_ratio_alpha", "G1"), "G1.alpha")

    t2_rank_ratio = _mean(t2_ranks[cand]) / max(1e-12, _mean(t2_ranks[uncon]))
    t2_scaled_uncon = [max_rank_ratio * u for u in t2_ranks[uncon]]
    t2_rank_margin_t = {
        **paired_one_sided_t_test_lt(t2_ranks[cand], t2_scaled_uncon),
        "hypothesis": f"mean(r_hinged - {max_rank_ratio} * r_unconstrained) < 0",
    }
    t2_rank_raw_t = {
        **paired_one_sided_t_test_lt(t2_ranks[cand], t2_ranks[uncon]),
        "hypothesis": "mean(r_hinged - r_unconstrained) < 0",
    }
    t2_per_seed_ratios = [c / max(1e-12, u) for c, u in zip(t2_ranks[cand], t2_ranks[uncon])]

    g1_p0_cand_cf_ok = p0_cand_cf_max <= _req_num(_get_key(g1_cfg, "cand_max_collapse_frac", "G1"), "G1.cand_cf")
    g1_p0_cand_rank_ok = p0_cand_rank_min >= p0_min_rank_req
    g1_p0_anna_ok = p0_anna_cf_min >= _req_num(_get_key(g1_cfg, "anna_r5_min_collapse_frac", "G1"), "G1.anna_cf")
    g1_p0_ws_ok = p0_ws_cf_min > _req_num(_get_key(g1_cfg, "wrong_sign_r5_min_collapse_frac", "G1"), "G1.ws_cf")
    g1_t2_anti_inflate_ok = (
        (t2_rank_ratio < max_rank_ratio)
        and (t2_rank_margin_t["p_value"] < g1_alpha)
        and (not t2_rank_margin_t["zero_variance"])
    )
    g1_pass = bool(
        g1_p0_cand_cf_ok
        and g1_p0_cand_rank_ok
        and g1_p0_anna_ok
        and g1_p0_ws_ok
        and g1_t2_anti_inflate_ok
    )

    min_val_acc_req = _req_num(_get_key(g2_cfg, "min_final_val_acc", "G2"), "G2.min_final_val_acc")
    shuf_max_req = _req_num(_get_key(g2_cfg, "max_shuffled_label_val_acc", "G2"), "G2.max_shuf")
    t1_cand_steps_mean = _mean(t1_eff_steps[cand])
    t1_base_steps_mean = _mean(t1_eff_steps[base])
    t1_anna_steps_mean = _mean(t1_eff_steps[anna])
    t1_cand_acc_min = min(t1_final_acc[cand])
    t1_shuf_acc_max = max(t1_final_acc[shuf_arm])
    t1_steps_vs_base_t = paired_one_sided_t_test_lt(t1_eff_steps[cand], t1_eff_steps[base])

    n_seeds = len(seeds)
    g2_grok_3of3 = (t1_grok_count[cand] == n_seeds)
    g2_acc_all_seeds = (t1_cand_acc_min >= min_val_acc_req)
    g2_faster_base = (t1_cand_steps_mean < t1_base_steps_mean)
    g2_shuf_chance = (t1_shuf_acc_max < shuf_max_req and t1_grok_count[shuf_arm] == 0)
    g2_pass = bool(g2_grok_3of3 and g2_acc_all_seeds and g2_faster_base and g2_shuf_chance)

    min_mse_red_uncon = _req_num(_get_key(g3_cfg, "min_mse_reduction_vs_unconstrained", "G3"), "G3.mse_uncon")
    min_dir_red_uncon = _req_num(_get_key(g3_cfg, "min_edir_reduction_vs_unconstrained", "G3"), "G3.dir_uncon")
    min_mse_red_anna = _req_num(_get_key(g3_cfg, "min_mse_reduction_vs_anna", "G3"), "G3.mse_anna")

    mse_cand_mean = _mean(t2_mse[cand])
    mse_uncon_mean = _mean(t2_mse[uncon])
    mse_anna_mean = _mean(t2_mse[anna])
    mse_base_mean = _mean(t2_mse[base])
    mse_ws_mean = _mean(t2_mse[ws_arm])

    dir_cand_mean = _mean(t2_dir[cand])
    dir_uncon_mean = _mean(t2_dir[uncon])
    dir_anna_mean = _mean(t2_dir[anna])
    dir_base_mean = _mean(t2_dir[base])

    mse_red_vs_uncon = (mse_uncon_mean - mse_cand_mean) / max(1e-12, mse_uncon_mean)
    dir_red_vs_uncon = (dir_uncon_mean - dir_cand_mean) / max(1e-12, dir_uncon_mean)
    mse_red_vs_anna = (mse_anna_mean - mse_cand_mean) / max(1e-12, mse_anna_mean)

    t2_mse_vs_uncon_t = paired_one_sided_t_test_lt(t2_mse[cand], t2_mse[uncon])
    t2_dir_vs_uncon_t = paired_one_sided_t_test_lt(t2_dir[cand], t2_dir[uncon])
    t2_mse_vs_anna_t = paired_one_sided_t_test_lt(t2_mse[cand], t2_mse[anna])
    t2_dir_vs_base_t = paired_one_sided_t_test_lt(t2_dir[cand], t2_dir[base])

    g3_beats_uncon_mse = (
        mse_red_vs_uncon >= min_mse_red_uncon
        and all(c < u for c, u in zip(t2_mse[cand], t2_mse[uncon]))
    )
    g3_beats_uncon_dir = (
        dir_red_vs_uncon >= min_dir_red_uncon
        and all(c < u for c, u in zip(t2_dir[cand], t2_dir[uncon]))
    )
    g3_beats_anna_mse = (
        mse_red_vs_anna >= min_mse_red_anna
        and all(c < a for c, a in zip(t2_mse[cand], t2_mse[anna]))
    )
    g3_beats_base_dir = (
        dir_cand_mean < dir_base_mean
        and all(c < b for c, b in zip(t2_dir[cand], t2_dir[base]))
    )
    g3_ws_fails = (mse_ws_mean > mse_cand_mean) and (_mean(t2_cfs[ws_arm]) > _mean(t2_cfs[cand]))
    g3_pass = bool(
        g3_beats_uncon_mse
        and g3_beats_uncon_dir
        and g3_beats_anna_mse
        and g3_beats_base_dir
        and g3_ws_fails
    )

    max_vram = _req_num(_get_key(g4_cfg, "peak_vram_max_gib", "G4"), "G4.peak_vram_max_gib")
    req_alloc = _req_int(_get_key(g4_cfg, "cuda_alloc_after_bytes_required", "G4"), "G4.cuda_alloc_after")
    min_r5 = _req_int(_get_key(g4_cfg, "min_r5_closure_probes", "G4"), "G4.min_r5_closure_probes")
    hyg_ok = bool(hygiene.get("ast_clean") is True and hygiene.get("dir_hygiene_clean") is True)
    r5_ok = bool(r5_probes.get("all_passed") is True and int(r5_probes.get("passed_count", 0)) >= min_r5)
    g4_vram_ok = (0.0 < peak_vram_gib <= max_vram)
    g4_teardown_ok = (cuda_alloc_after == req_alloc)
    g4_nvml_ok = bool(nvml_ver["verified_complete"] is True)
    g4_exact_q_ok = bool(exact_q["all_passed"] is True)
    g4_pass = bool(g4_vram_ok and g4_teardown_ok and g4_nvml_ok and g4_exact_q_ok and r5_ok and hyg_ok)

    overall_pass = bool(g1_pass and g2_pass and g3_pass and g4_pass)
    decision = "ALL_GATES_PASSED" if overall_pass else "FALSIFIED"

    mod_arm = "ANNA_HINGED_MOD"
    mod_diag = {
        "r_floor": r_floor_mod,
        "probe0_rank_mean": _mean(p0_dir_ranks[mod_arm]),
        "probe0_collapse_frac_max": max(p0_dir_cfs[mod_arm]),
        "task1_grokked_count": t1_grok_count[mod_arm],
        "task1_effective_steps_mean": _mean(t1_eff_steps[mod_arm]),
        "task1_final_val_acc_min": min(t1_final_acc[mod_arm]),
        "task2_mse_mean": _mean(t2_mse[mod_arm]),
        "task2_mse_reduction_vs_anna": (mse_anna_mean - _mean(t2_mse[mod_arm])) / max(1e-12, mse_anna_mean),
        "task2_dirichlet_mean": _mean(t2_dir[mod_arm]),
        "task2_effective_rank_mean": _mean(t2_ranks[mod_arm]),
        "task2_bottleneck_rank_mean": _mean(t2_b_ranks[mod_arm]),
    }

    t1_tr_pct = int(round(100.0 * t1_train_frac))
    t1_va_pct = 100 - t1_tr_pct
    h_sf = exact_q["hinged_spectral_floor"]
    ce_floors = [_req_int(x, "h_sf.ce_floors[]") for x in _req_list(_get_key(h_sf, "counterexample_floors_exact_q", "h_sf"), "counterexample_floors_exact_q")]
    bd_floors = [_req_int(x, "h_sf.bd_floors[]") for x in _req_list(_get_key(h_sf, "equality_boundary_floors_exact_q", "h_sf"), "equality_boundary_floors_exact_q")]
    gf_floors = [r_floor_pri, r_floor_mod]

    return {
        "schema": SCHEMA_VERSION,
        "study_slug": STUDY_SLUG,
        "spec_sha256": spec_sha,
        "outcomes_sha256": outcomes_sha,
        "decision": decision,
        "overall_pass": overall_pass,
        "spec_context": {
            "seeds": seeds,
            "n_seeds": n_seeds,
            "r_floor_primary": r_floor_pri,
            "r_floor_mod": r_floor_mod,
            "probe0_n_samples": p0_n_samples,
            "probe0_dim": p0_dim,
            "task1_modulus": t1_modulus,
            "task1_split_label": f"{t1_tr_pct}/{t1_va_pct}",
        },
        "analytical_guarantee_scope": {
            "locked_spec_claim_preserved_verbatim": True,
            "counterexample_floors_exact_q": ce_floors,
            "equality_boundary_floors_exact_q": bd_floors,
            "guaranteed_floors_exact_q": gf_floors,
            "hard_rank_guarantee": (
                "For unit-norm rows ||z_i||_2 = 1 (so tr(Cov(Z)) = 1, enforced via _col_bn_sphere), "
                "S_epi(Z) >= H_min(r_floor, eta) => rank(Cov(Z)) >= r_floor holds unconditionally for all "
                "r_floor >= 1 and d >= r_floor by concavity of log2(1 + eta * lambda)."
            ),
            "entropy_rank_r_eff_nonconcavity_regime": (
                f"For entropy-rank r_eff = exp(H) and phi(t) = 0.5*e^t*log2(1 + 10*e^{{-t}}) (t = -ln p in [0, inf)), "
                f"phi''(t) > 0 strictly on ALL of t in (0, 1] (verified in-script via pure-Q bound phi''(t) > {h_sf['phi_pp_0_1_lb']}); "
                f"phi''(t) changes sign on t in [0, inf) (p = e^{{-t}} in (0, 1]) only at the inflection root "
                f"t* approx 1.53128 > 1 ({h_sf['phi_pp_inflection_t_bracket']}, r* approx 4.6241, {h_sf['phi_pp_inflection_r_bracket']}), "
                f"so phi(t) is strictly convex for all r < r* (while for g_r(p) := -h_r(p) = ln(1+10p) - c1_r*p + c2_r*p*ln(p), "
                f"g_10''(p) and g_6''(p) sign changes on p in (0, 1] are what "
                f"the in-script two-branch tangent proofs verify). Consequently, global concavity breaks at small floors: "
                f"strict r_eff < r_floor counterexamples at r_floor in {{{', '.join(str(x) for x in ce_floors)}}} "
                f"[r_floor=2 ({h_sf['r2_witness_spectrum']}, r_eff<2 via 9^9<2^9*7^7, "
                f"det={h_sf['r2_witness_det_exact']}>{h_sf['r2_iso_det_exact']}); "
                f"r_floor=3 ({h_sf['r3_witness_spectrum']}, r_eff<3 via 8^8<3^8*5^5, "
                f"det={h_sf['r3_witness_det_exact']}>{h_sf['r3_iso_det_exact']})] "
                f"and exact r_eff = {h_sf['r4_exact_boundary_r_eff']} equality non-concavity boundary at "
                f"r_floor in {{{', '.join(str(x) for x in bd_floors)}}} "
                f"[r_floor=4 ({h_sf['r4_witness_spectrum']}, r_eff=4 via 8^8=4^8*4^4, "
                f"det={h_sf['r4_skewed_boundary_det_exact']}>{h_sf['r4_iso_det_exact']})]."
            ),
            "entropy_rank_specified_floors": (
                f"Both pre-specified floors r_floor in {{{r_floor_pri}, {r_floor_mod}}} are proved unconditionally for "
                f"every d >= r_floor in-script via pure-Q atanh interval bounds and g_r''(p) inflection checks where "
                f"g_r(p) := -h_r(p) = ln(1+10p) - c1_r*p + c2_r*p*ln(p) "
                f"(g_r_second_deriv_inflection_verified={h_sf['g_r_second_deriv_inflection_verified']}): "
                f"r_floor={r_floor_mod} (H_min={h_mod_spec:.1f} bits, r10_analytical_proved={h_sf['r10_analytical_proved']}, "
                f"h10(1)=-g10(1)>{h_sf['r10_h1_margin_lb']}) via global tangent bound ln(1+10p) <= c1_10*p - c2_10*p*ln(p); "
                f"r_floor={r_floor_pri} (H_min={h_pri_spec:.4f} bits, r6_analytical_proved={h_sf['r6_analytical_proved']}, "
                f"cutoff={h_sf['r6_branch_cutoff_q']}, branch_B<{h_sf['r6_case_b_margin_ub']}) via two-branch exact-Q "
                f"tangent proof plus exact-Q 2-level sweep ({h_sf['r6_sweep_counterexamples']}/{h_sf['r6_sweep_feasible']} "
                f"feasible counterexamples out of {h_sf['r6_sweep_checked']} spectra, det_r6={h_sf['det_r6_exact']})."
            ),
        },
        "hardware": {
            "cuda_device_name": gpu_name,
            "peak_vram_bytes": peak_vram_bytes,
            "peak_vram_gib": peak_vram_gib,
            "cuda_alloc_after_bytes": cuda_alloc_after,
        },
        "nvml_telemetry": nvml_ver,
        "exact_q_proofs": exact_q,
        "hygiene": {
            "ast_clean": bool(hygiene.get("ast_clean") is True),
            "dir_hygiene_clean": bool(hygiene.get("dir_hygiene_clean") is True),
        },
        "r5_closure_probes": {
            "all_passed": bool(r5_probes.get("all_passed") is True),
            "passed_count": int(r5_probes.get("passed_count", 0)),
            "spec_min_r5_closure_probes": min_r5,
            "scope_tag_note": (
                f"Locked spec tag r5_offline_closure_probes (min_r5_closure_probes={min_r5}) satisfied; "
                f"actual executed R5 probes={int(r5_probes.get('passed_count', 0))}"
            ),
            "probe_ids": list(r5_probes.get("probe_ids", [])),
        },
        "gate_verification_scope": gate_scope,
        "probe0_summary": p0_summary,
        "task1_summary": t1_summary,
        "task2_summary": t2_summary,
        "secondary_hinged_mod_summary": mod_diag,
        "falsification_gates": {
            "G1": {
                "name": g1_cfg["name"],
                "pass": g1_pass,
                "probe0_cand_collapse_frac_max": p0_cand_cf_max,
                "probe0_cand_rank_min": p0_cand_rank_min,
                "probe0_cand_rank_required": p0_min_rank_req,
                "probe0_anna_collapse_frac_min": p0_anna_cf_min,
                "probe0_wrong_sign_collapse_frac_min": p0_ws_cf_min,
                "task2_max_rank_ratio_vs_unconstrained": max_rank_ratio,
                "task2_rank_ratio_of_means_hinged_over_uncon": t2_rank_ratio,
                "task2_rank_margin_vs_threshold_t_test": t2_rank_margin_t,
                "diagnostics": {
                    "non_gating_probe0_anna_rank_max": p0_anna_rank_max,
                    "non_gating_probe0_wrong_sign_rank_mean": p0_ws_rank_mean,
                    "non_gating_task2_rank_raw_t_test": t2_rank_raw_t,
                    "non_gating_task2_per_seed_rank_ratios": t2_per_seed_ratios,
                },
                "sub_checks": {
                    "probe0_cand_cf_ok": g1_p0_cand_cf_ok,
                    "probe0_cand_rank_ok": g1_p0_cand_rank_ok,
                    "probe0_anna_collapse_ok": g1_p0_anna_ok,
                    "probe0_wrong_sign_collapse_ok": g1_p0_ws_ok,
                    "task2_anti_inflation_ok": g1_t2_anti_inflate_ok,
                },
            },
            "G2": {
                "name": g2_cfg["name"],
                "pass": g2_pass,
                "n_seeds": n_seeds,
                "min_final_val_acc": min_val_acc_req,
                "cand_grokked_count": t1_grok_count[cand],
                "base_grokked_count": t1_grok_count[base],
                "anna_grokked_count": t1_grok_count[anna],
                "cand_effective_steps_mean": t1_cand_steps_mean,
                "base_effective_steps_mean": t1_base_steps_mean,
                "anna_effective_steps_mean": t1_anna_steps_mean,
                "speedup_vs_base": t1_base_steps_mean / max(1.0, t1_cand_steps_mean),
                "step_ratio_vs_anna": t1_cand_steps_mean / max(1.0, t1_anna_steps_mean),
                "steps_vs_base_t_test": t1_steps_vs_base_t,
                "cand_final_val_acc_min": t1_cand_acc_min,
                "shuffled_labels_val_acc_max": t1_shuf_acc_max,
                "sub_checks": {
                    "grokked_3of3": g2_grok_3of3,
                    "all_seeds_acc_ge_995": g2_acc_all_seeds,
                    "strictly_faster_than_base": g2_faster_base,
                    "shuffled_labels_at_chance": g2_shuf_chance,
                },
            },
            "G3": {
                "name": g3_cfg["name"],
                "pass": g3_pass,
                "min_mse_reduction_vs_unconstrained": min_mse_red_uncon,
                "min_edir_reduction_vs_unconstrained": min_dir_red_uncon,
                "min_mse_reduction_vs_anna": min_mse_red_anna,
                "mse_cand_mean": mse_cand_mean,
                "mse_uncon_mean": mse_uncon_mean,
                "mse_anna_mean": mse_anna_mean,
                "mse_base_mean": mse_base_mean,
                "mse_reduction_vs_unconstrained": mse_red_vs_uncon,
                "edir_reduction_vs_unconstrained": dir_red_vs_uncon,
                "mse_reduction_vs_anna": mse_red_vs_anna,
                "edir_cand_mean": dir_cand_mean,
                "edir_uncon_mean": dir_uncon_mean,
                "edir_anna_mean": dir_anna_mean,
                "edir_base_mean": dir_base_mean,
                "mse_vs_uncon_t_test": t2_mse_vs_uncon_t,
                "edir_vs_uncon_t_test": t2_dir_vs_uncon_t,
                "mse_vs_anna_t_test": t2_mse_vs_anna_t,
                "edir_vs_base_t_test": t2_dir_vs_base_t,
                "sub_checks": {
                    "beats_uncon_mse_ge25pct": g3_beats_uncon_mse,
                    "beats_uncon_edir_ge30pct": g3_beats_uncon_dir,
                    "beats_anna_mse_ge15pct": g3_beats_anna_mse,
                    "beats_base_edir_all_seeds": g3_beats_base_dir,
                    "wrong_sign_fails": g3_ws_fails,
                },
            },
            "G4": {
                "name": g4_cfg["name"],
                "pass": g4_pass,
                "peak_vram_gib": peak_vram_gib,
                "cuda_alloc_after_bytes": cuda_alloc_after,
                "r5_closure_probes_passed": int(r5_probes.get("passed_count", 0)),
                "sub_checks": {
                    "vram_within_2gib": g4_vram_ok,
                    "zero_teardown_alloc": g4_teardown_ok,
                    "nvml_complete_with_disclaimer": g4_nvml_ok,
                    "exact_q_proofs_ok": g4_exact_q_ok,
                    "r5_probes_ok": r5_ok,
                    "hygiene_ok": hyg_ok,
                },
            },
        },
    }


def _fmt_steps(lst: list[int | None]) -> str:
    return "/".join("NR" if x is None else str(x) for x in lst)


def _fmt_reduction_phrase(red: float) -> str:
    pct = 100.0 * red
    if pct >= 0.0:
        return f"`{pct:.2f}%` lower (`{pct:+.2f}%` reduction)"
    return f"`{abs(pct):.2f}%` higher (`{pct:+.2f}%` reduction)"


_CANONICAL_ARM_ORDER = (
    "BASELINE_STD",
    "ANNA_ORIG",
    "ANNA_EPI_UNCONSTRAINED",
    "ANNA_HINGED_FLOOR",
    "ANNA_HINGED_MOD",
    "R5_WRONG_SIGN_HINGE",
    "R5_SHUFFLED_LABELS",
)


def _ordered_arm_keys(d: dict[str, Any]) -> list[str]:
    rank = {name: i for i, name in enumerate(_CANONICAL_ARM_ORDER)}
    return sorted(d.keys(), key=lambda k: (rank.get(k, 999), k))


def render_report_summary(v: dict[str, Any]) -> str:
    hw = v["hardware"]
    nv = v["nvml_telemetry"]
    fg = v["falsification_gates"]
    p0 = v["probe0_summary"]
    t1 = v["task1_summary"]["arms"]
    t2 = v["task2_summary"]["arms"]
    st = p0["static_exact_rank1_check"]
    ctx = v["spec_context"]
    ags = v["analytical_guarantee_scope"]
    seeds_str = ", ".join(str(s) for s in ctx["seeds"])
    n_seeds = ctx["n_seeds"]
    r_pri = ctx["r_floor_primary"]
    g1, g2, g3, g4 = fg["G1"], fg["G2"], fg["G3"], fg["G4"]
    acc_pct = 100.0 * g2["min_final_val_acc"]

    lines: list[str] = [
        "# Hinged Spectral-Floor `ANNA + max(0, H_min - S_epi)^2` Falsification & Collapse Audit Report",
        "",
        f"- **Study Slug:** `{v['study_slug']}` | **Device:** `{hw['cuda_device_name']}`",
        f"- **spec_sha256:** `{v['spec_sha256']}` | **outcomes_sha256:** `{v['outcomes_sha256']}`",
        f"- **Decision:** `{v['decision']}` (`overall_pass={v['overall_pass']}`)",
        f"- **Gate Summary:** `G1={g1['pass']}`, `G2={g2['pass']}`, `G3={g3['pass']}`, `G4={g4['pass']}`",
        "",
        f"## 1. Probe 0 — `R5_RANK1_COLLAPSE_INJECT` ({n_seeds} Seeds: `{seeds_str}`)",
        "",
        (
            f"- **Static Exact Rank-1 Check (`eps=0`):** `L_ANNA={st['anna_loss_at_eps0']:.2e}`, "
            f"`r_eff={st['effective_rank_at_eps0']:.4f}`, `collapse_frac={st['antipodal_collapse_frac_at_eps0']:.4f}`, "
            f"`S_epi_cov={st['sepi_cov_bits_at_eps0']:.3f} bits`, `deficit(r{r_pri})={st['hinge_deficit_primary_at_eps0']:.3f} bits`."
        ),
        f"- **Protocol Note:** {p0['protocol_notes']['note']}",
        "",
        f"| Arm (Direct `{ctx['probe0_n_samples']}x{ctx['probe0_dim']}` Dynamics) | Final `r_eff` | `Collapse Frac` | `NN |cos|>.99` | `L_ANNA` | `S_epi_cov (b)` | `log2 det (b)` | MLP `r_eff` |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for arm in _ordered_arm_keys(p0["direct_arms"]):
        d = p0["direct_arms"][arm]
        m = p0["mlp_arms"][arm]
        lines.append(
            f"| `{arm}` | `{d['effective_rank_mean']:.3f} +/- {d['effective_rank_std']:.3f}` | "
            f"`{d['collapse_frac_mean']:.4f}` | `{d['nn99_mean']:.4f}` | `{d['anna_loss_mean']:.5f}` | "
            f"`{d['sepi_cov_bits_mean']:.3f}` | `{d['log2_det_bits_mean']:.3f}` | `{m['effective_rank_mean']:.3f}` |"
        )

    lines.extend([
        "",
        f"## 2. Task 1 — Modular Addition Grokking `(a + b) mod {ctx['task1_modulus']}` (`{ctx['task1_split_label']}` Split, {n_seeds} Seeds)",
        "",
        f"| Arm | Grokked (`>={acc_pct:.1f}%`) | Mean Steps (Eff) | Per-Seed (`>={acc_pct:.1f}%`) | Final Val Acc | Min Seed Acc | Final `r_eff` | `S_epi_cov (b)` | `CF` |",
        "|---|---:|---:|---|---:|---:|---:|---:|---:|",
    ])
    for arm in _ordered_arm_keys(t1):
        d = t1[arm]
        lines.append(
            f"| `{arm}` | `{d['grokked_count']}/{n_seeds}` | `{d['effective_steps_mean']:.1f} +/- {d['effective_steps_std']:.1f}` | "
            f"`{_fmt_steps(d['steps_to_grok_per_seed'])}` | `{100.0 * d['final_val_acc_mean']:.2f}% +/- {100.0 * d['final_val_acc_std']:.2f}%` | "
            f"`{100.0 * d['final_val_acc_min']:.2f}%` | `{d['effective_rank_mean']:.2f} +/- {d['effective_rank_std']:.2f}` | "
            f"`{d['sepi_cov_bits_mean']:.3f}` | `{d['collapse_frac_mean']:.4f}` |"
        )

    lines.extend([
        "",
        f"## 3. Task 2 — Continuous Torus/Sphere Multi-Scale Manifold Autoencoding ({n_seeds} Seeds)",
        "",
        f"- **Protocol Note:** {v['task2_summary']['protocol_notes']['note']}",
        "",
        "| Arm | Held-Out MSE | Intrinsic `E_Dir` | Self `ANNA E_Dir` | Refl Sym | Encoder `r_eff` | Bottleneck `r_eff` | `S_epi_cov (b)` | `CF` |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ])
    for arm in _ordered_arm_keys(t2):
        d = t2[arm]
        lines.append(
            f"| `{arm}` | `{d['val_mse_mean']:.5f} +/- {d['val_mse_std']:.5f}` | "
            f"`{d['manifold_dirichlet_mean']:.4f} +/- {d['manifold_dirichlet_std']:.4f}` | "
            f"`{d['anna_dirichlet_mean']:.4f}` | `{d['reflection_symmetry_mean']:.4f}` | "
            f"`{d['effective_rank_mean']:.2f} +/- {d['effective_rank_std']:.2f}` | `{d['bottleneck_effective_rank_mean']:.2f}` | "
            f"`{d['sepi_cov_bits_mean']:.3f}` | `{d['collapse_frac_mean']:.4f}` |"
        )

    max_rr = g1["task2_max_rank_ratio_vs_unconstrained"]
    req_mse_u = 100.0 * g3["min_mse_reduction_vs_unconstrained"]
    req_dir_u = 100.0 * g3["min_edir_reduction_vs_unconstrained"]
    req_mse_a = 100.0 * g3["min_mse_reduction_vs_anna"]
    lines.extend([
        "",
        "## 4. Pre-Specified Falsification Gates (`G1..G4`)",
        "",
        (
            f"- **`G1` (`{g1['pass']}`):** Probe 0 `ANNA_HINGED_FLOOR` `cf_max={g1['probe0_cand_collapse_frac_max']:.4f}`, "
            f"`r_min={g1['probe0_cand_rank_min']:.3f}` (req `>={g1['probe0_cand_rank_required']:.1f}`) vs "
            f"`ANNA_ORIG` `cf_min={g1['probe0_anna_collapse_frac_min']:.4f}` & `R5_WRONG_SIGN_HINGE` `cf_min={g1['probe0_wrong_sign_collapse_frac_min']:.4f}`; "
            f"Task 2 `r_hinged/r_uncon={g1['task2_rank_ratio_of_means_hinged_over_uncon']:.3f}` "
            f"(`<{max_rr}`, margin `p={g1['task2_rank_margin_vs_threshold_t_test']['p_value']:.5f}`)."
        ),
        (
            f"- **`G2` (`{g2['pass']}`):** Grokked `{g2['cand_grokked_count']}/{n_seeds}`, min seed val acc `{100.0 * g2['cand_final_val_acc_min']:.2f}%` "
            f"(req `>={acc_pct:.1f}%`); steps `{g2['cand_effective_steps_mean']:.1f}` vs `BASELINE_STD` `{g2['base_effective_steps_mean']:.1f}` "
            f"(`{g2['speedup_vs_base']:.3f}x`, `p={g2['steps_vs_base_t_test']['p_value']:.5f}`) vs `ANNA_ORIG` `{g2['anna_effective_steps_mean']:.1f}`; "
            f"`R5_SHUFFLED_LABELS` max acc `{100.0 * g2['shuffled_labels_val_acc_max']:.2f}%`."
        ),
        (
            f"- **`G3` (`{g3['pass']}`):** Task 2 vs `ANNA_EPI_UNCONSTRAINED`: MSE {_fmt_reduction_phrase(g3['mse_reduction_vs_unconstrained'])} "
            f"(`>={req_mse_u:.0f}%`, `p={g3['mse_vs_uncon_t_test']['p_value']:.5f}`), `E_Dir` {_fmt_reduction_phrase(g3['edir_reduction_vs_unconstrained'])} "
            f"(`>={req_dir_u:.0f}%`, `p={g3['edir_vs_uncon_t_test']['p_value']:.5f}`); vs `ANNA_ORIG`: MSE {_fmt_reduction_phrase(g3['mse_reduction_vs_anna'])} "
            f"(`>={req_mse_a:.0f}%`, `p={g3['mse_vs_anna_t_test']['p_value']:.5f}`); `E_Dir` `{g3['edir_cand_mean']:.4f}` vs `BASELINE_STD` `{g3['edir_base_mean']:.4f}` "
            f"(`p={g3['edir_vs_base_t_test']['p_value']:.5f}`)."
        ),
        (
            f"- **`G4` (`{g4['pass']}`):** `peak_vram_gib={g4['peak_vram_gib']:.4f}`, "
            f"`cuda_alloc_after_bytes={g4['cuda_alloc_after_bytes']} B`, `exact_q_ok={v['exact_q_proofs']['all_passed']}`, "
            f"`r5_closure_probes={g4['r5_closure_probes_passed']}`, `hygiene_ok={g4['sub_checks']['hygiene_ok']}`, "
            f"`nvml_ok={g4['sub_checks']['nvml_complete_with_disclaimer']}`."
        ),
    ])
    ce_floors_str = ", ".join(str(x) for x in ags["counterexample_floors_exact_q"])
    bd_floors_str = ", ".join(str(x) for x in ags["equality_boundary_floors_exact_q"])
    gf_floors_str = ", ".join(str(x) for x in ags["guaranteed_floors_exact_q"])
    lines.extend([
        "",
        f"## 5. Analytical Guarantee Scope (`{v['spec_sha256'][:8]}`)",
        "",
        f"- **Hard Rank (`rank(Cov)`):** {ags['hard_rank_guarantee']}",
        (
            f"- **Entropy-Rank Edge Cases (Strict Counterexamples `r_floor in {{{ce_floors_str}}}`; "
            f"Exact Boundary `r_floor in {{{bd_floors_str}}}`):** {ags['entropy_rank_r_eff_nonconcavity_regime']}"
        ),
        f"- **Pre-Specified Floors (`r_floor in {{{gf_floors_str}}}`):** {ags['entropy_rank_specified_floors']}",
        "",
        "## 6. Live NVML Energy Telemetry & Verification Scope",
        "",
        (
            f"- **Live NVML (`{nv['provenance_tag']}`):** `nvml_avg_power_w={nv['nvml_avg_power_w']:.2f} W`, "
            f"`energy_j_total={nv['energy_j_total']:.2f} J`, `energy_j_per_step={nv['energy_j_per_step']:.6f} J/step`, "
            f"`energy_j_per_sample={nv['energy_j_per_sample']:.8f} J/sample`, `energy_samples_per_j={nv['energy_samples_per_j']:.2f} samples/J`, "
            f"`energy_wh_run={nv['energy_wh_run']:.6f} Wh`, `peak={nv['peak_temp_c']:.1f} C`, "
            f"`samples={nv['nvml_samples']}` @ `{nv['nvml_hz']:.1f} Hz`, `throttle_mask={nv['throttle_or_mask_hex']}`, "
            f"`unknown_bits={nv['unknown_throttle_bits_hex']}`."
        ),
        f"- **Disclaimer:** {nv['disclaimer']}",
        (
            f"- **In-Script Scope:** `{', '.join(v['gate_verification_scope']['in_script'])}` "
            f"({v['r5_closure_probes']['scope_tag_note']})."
        ),
        f"- **External CLI Scope:** `{', '.join(v['gate_verification_scope']['external_cli_gates_required'])}`.",
        "",
    ])
    return "\n".join(lines)


def line_has_whole_token(text: str, line_pattern: str, token: str) -> bool:
    """Return True iff at least one line matching line_pattern contains token as a whole non-digit-bounded token."""
    line_rx = re.compile(line_pattern)
    val_rx = re.compile(rf"(?<![0-9.+-]){re.escape(token)}(?!\d|\.\d|,\d)")
    for line in text.splitlines():
        if line_rx.search(line) is not None and val_rx.search(line) is not None:
            return True
    return False


def evaluate_doc_crosschecks(verdict: dict[str, Any], docs: dict[str, str]) -> list[dict[str, Any]]:
    """Whole-token label-keyed prose and table verification across README.md and REPORT.md."""
    p0_dir = verdict["probe0_summary"]["direct_arms"]
    p0_mlp = verdict["probe0_summary"]["mlp_arms"]
    t1 = verdict["task1_summary"]["arms"]
    t2 = verdict["task2_summary"]["arms"]
    fg = verdict["falsification_gates"]
    g1, g2, g3, g4 = fg["G1"], fg["G2"], fg["G3"], fg["G4"]
    nv = verdict["nvml_telemetry"]
    hw = verdict["hardware"]
    h_sf = verdict["exact_q_proofs"]["hinged_spectral_floor"]
    n_seeds = verdict["spec_context"]["n_seeds"]

    checks_spec: list[tuple[str, str, str, str]] = [
        # README.md headline whole-token label-keyed checks
        ("README.md", "DOC_RM_DECISION", r"(?i)Decision.*FALSIFIED|overall_pass", verdict["decision"]),
        ("README.md", "DOC_RM_GATES_G1", r"G1=.*G2=", f"G1={g1['pass']}"),
        ("README.md", "DOC_RM_GATES_G2", r"G1=.*G2=", f"G2={g2['pass']}"),
        ("README.md", "DOC_RM_GATES_G3", r"G3=.*G4=", f"G3={g3['pass']}"),
        ("README.md", "DOC_RM_GATES_G4", r"G3=.*G4=", f"G4={g4['pass']}"),
        ("README.md", "DOC_RM_P0_HINGED_RANK", r"Probe 0.*ANNA_HINGED_FLOOR|ANNA_HINGED_FLOOR.*r_eff", f"{p0_dir['ANNA_HINGED_FLOOR']['effective_rank_mean']:.3f}"),
        ("README.md", "DOC_RM_P0_ORIG_CF", r"ANNA_ORIG.*1\.0000|ANNA_ORIG.*collapse", f"{p0_dir['ANNA_ORIG']['collapse_frac_mean']:.4f}"),
        ("README.md", "DOC_RM_T1_HINGED_STEPS", r"Task 1.*ANNA_HINGED_FLOOR|ANNA_HINGED_FLOOR.*2216\.7", f"{t1['ANNA_HINGED_FLOOR']['effective_steps_mean']:.1f}"),
        ("README.md", "DOC_RM_T1_HINGED_MIN_ACC", r"Task 1.*ANNA_HINGED_FLOOR|67\.95%", f"{100.0 * g2['cand_final_val_acc_min']:.2f}%"),
        ("README.md", "DOC_RM_T1_MOD_STEPS", r"ANNA_HINGED_MOD.*2250\.0|ANNA_HINGED_MOD.*100\.00%", f"{t1['ANNA_HINGED_MOD']['effective_steps_mean']:.1f}"),
        ("README.md", "DOC_RM_T1_BASE_STEPS", r"BASELINE_STD.*2616\.7", f"{t1['BASELINE_STD']['effective_steps_mean']:.1f}"),
        ("README.md", "DOC_RM_T2_MSE_VS_UNCON", r"ANNA_EPI_UNCONSTRAINED.*35\.03%|35\.03%.*MSE", f"{100.0 * g3['mse_reduction_vs_unconstrained']:.2f}%"),
        ("README.md", "DOC_RM_T2_EDIR_VS_UNCON", r"67\.37%.*E_Dir|E_Dir.*67\.37%", f"{100.0 * g3['edir_reduction_vs_unconstrained']:.2f}%"),
        ("README.md", "DOC_RM_T2_MSE_VS_ANNA", r"ANNA_ORIG.*5\.96%|-5\.96%", f"{100.0 * g3['mse_reduction_vs_anna']:+.2f}%"),
        ("README.md", "DOC_RM_EXACT_Q_PHIPP", r"phi''\(t\)|1/14", h_sf["phi_pp_0_1_lb"]),
        ("README.md", "DOC_RM_EXACT_Q_R2", r"28519/729", h_sf["r2_witness_det_exact"]),
        ("README.md", "DOC_RM_EXACT_Q_R3", r"21141/256", h_sf["r3_witness_det_exact"]),
        ("README.md", "DOC_RM_EXACT_Q_R4", r"19683/128", h_sf["r4_skewed_boundary_det_exact"]),
        ("README.md", "DOC_RM_EXACT_Q_R6", r"262144/729", h_sf["det_r6_exact"]),
        ("README.md", "DOC_RM_NVML_TAG", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED", NVML_PROVENANCE_TAG),
        ("README.md", "DOC_RM_NVML_W", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED|NVML", f"{nv['nvml_avg_power_w']:.2f}"),
        ("README.md", "DOC_RM_NVML_J", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED|NVML", f"{nv['energy_j_total']:.2f}"),
        ("README.md", "DOC_RM_NVML_HZ", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED|NVML", f"{nv['nvml_hz']:.1f}"),
        ("README.md", "DOC_RM_VRAM", r"peak_vram|VRAM", f"{hw['peak_vram_gib']:.4f}"),
        ("README.md", "DOC_RM_TEARDOWN", r"cuda_alloc_after_bytes|teardown", f"{hw['cuda_alloc_after_bytes']}"),
        ("README.md", "DOC_RM_R5_CNT", r"R5", str(verdict["r5_closure_probes"]["passed_count"])),
        # REPORT.md header, hashes, gates, exact-Q, NVML, and full table rows
        ("REPORT.md", "DOC_RP_SPEC_SHA", r"spec_sha256", verdict["spec_sha256"]),
        ("REPORT.md", "DOC_RP_OUT_SHA", r"outcomes_sha256", verdict["outcomes_sha256"]),
        ("REPORT.md", "DOC_RP_DECISION", r"Decision", verdict["decision"]),
        ("REPORT.md", "DOC_RP_G1", r"G1=", f"G1={g1['pass']}"),
        ("REPORT.md", "DOC_RP_G2", r"G2=", f"G2={g2['pass']}"),
        ("REPORT.md", "DOC_RP_G3", r"G3=", f"G3={g3['pass']}"),
        ("REPORT.md", "DOC_RP_G4", r"G4=", f"G4={g4['pass']}"),
        ("REPORT.md", "DOC_RP_G1_PVAL", r"`G1`", f"{g1['task2_rank_margin_vs_threshold_t_test']['p_value']:.5f}"),
        ("REPORT.md", "DOC_RP_G2_MINACC", r"`G2`", f"{100.0 * g2['cand_final_val_acc_min']:.2f}%"),
        ("REPORT.md", "DOC_RP_G2_SPEEDUP", r"`G2`", f"{g2['speedup_vs_base']:.3f}x"),
        ("REPORT.md", "DOC_RP_G3_MSE_U", r"`G3`", f"{100.0 * g3['mse_reduction_vs_unconstrained']:+.2f}%"),
        ("REPORT.md", "DOC_RP_G3_DIR_U", r"`G3`", f"{100.0 * g3['edir_reduction_vs_unconstrained']:+.2f}%"),
        ("REPORT.md", "DOC_RP_G3_MSE_A", r"`G3`", f"{100.0 * g3['mse_reduction_vs_anna']:+.2f}%"),
        ("REPORT.md", "DOC_RP_G4_VRAM", r"`G4`", f"{g4['peak_vram_gib']:.4f}"),
        ("REPORT.md", "DOC_RP_G4_R5", r"`G4`", str(g4["r5_closure_probes_passed"])),
        ("REPORT.md", "DOC_RP_EXACT_Q_PHIPP", r"phi''\(t\)", h_sf["phi_pp_0_1_lb"]),
        ("REPORT.md", "DOC_RP_EXACT_Q_R2", r"r_floor=2", h_sf["r2_witness_det_exact"]),
        ("REPORT.md", "DOC_RP_EXACT_Q_R3", r"r_floor=3", h_sf["r3_witness_det_exact"]),
        ("REPORT.md", "DOC_RP_EXACT_Q_R4", r"r_floor=4", h_sf["r4_skewed_boundary_det_exact"]),
        ("REPORT.md", "DOC_RP_EXACT_Q_R6", r"det_r6", h_sf["det_r6_exact"]),
        ("REPORT.md", "DOC_RP_EXACT_Q_R6_SWEEP", r"det_r6", f"{h_sf['r6_sweep_counterexamples']}/{h_sf['r6_sweep_feasible']}"),
        ("REPORT.md", "DOC_RP_NVML_TAG", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED", NVML_PROVENANCE_TAG),
        ("REPORT.md", "DOC_RP_NVML_W", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED", f"{nv['nvml_avg_power_w']:.2f}"),
        ("REPORT.md", "DOC_RP_NVML_J", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED", f"{nv['energy_j_total']:.2f}"),
        ("REPORT.md", "DOC_RP_NVML_JSTEP", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED", f"{nv['energy_j_per_step']:.6f}"),
        ("REPORT.md", "DOC_RP_NVML_JSAMP", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED", f"{nv['energy_j_per_sample']:.8f}"),
        ("REPORT.md", "DOC_RP_NVML_WH", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED", f"{nv['energy_wh_run']:.6f}"),
        ("REPORT.md", "DOC_RP_NVML_HZ", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED", f"{nv['nvml_hz']:.1f}"),
        ("REPORT.md", "DOC_RP_NVML_SAMP", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED", str(nv["nvml_samples"])),
        ("REPORT.md", "DOC_RP_DISCLAIMER", r"Disclaimer", nv["disclaimer"]),
    ]

    for arm in _ordered_arm_keys(p0_dir):
        d = p0_dir[arm]
        m = p0_mlp[arm]
        row_rx = rf"^\| `{re.escape(arm)}` \|.*\| `{d['anna_loss_mean']:.5f}` \|"
        checks_spec.append(("REPORT.md", f"DOC_RP_P0_{arm}_REFF", row_rx, f"{d['effective_rank_mean']:.3f}"))
        checks_spec.append(("REPORT.md", f"DOC_RP_P0_{arm}_CF", row_rx, f"{d['collapse_frac_mean']:.4f}"))
        checks_spec.append(("REPORT.md", f"DOC_RP_P0_{arm}_MLP", row_rx, f"{m['effective_rank_mean']:.3f}"))

    for arm in _ordered_arm_keys(t1):
        d = t1[arm]
        row_rx = rf"^\| `{re.escape(arm)}` \| `{d['grokked_count']}/{n_seeds}` \|"
        checks_spec.append(("REPORT.md", f"DOC_RP_T1_{arm}_STEPS", row_rx, f"{d['effective_steps_mean']:.1f}"))
        checks_spec.append(("REPORT.md", f"DOC_RP_T1_{arm}_ACC", row_rx, f"{100.0 * d['final_val_acc_mean']:.2f}%"))
        checks_spec.append(("REPORT.md", f"DOC_RP_T1_{arm}_MIN", row_rx, f"{100.0 * d['final_val_acc_min']:.2f}%"))

    for arm in _ordered_arm_keys(t2):
        d = t2[arm]
        row_rx = rf"^\| `{re.escape(arm)}` \| `{d['val_mse_mean']:.5f}"
        checks_spec.append(("REPORT.md", f"DOC_RP_T2_{arm}_MSE", row_rx, f"{d['val_mse_mean']:.5f}"))
        checks_spec.append(("REPORT.md", f"DOC_RP_T2_{arm}_EDIR", row_rx, f"{d['manifold_dirichlet_mean']:.4f}"))
        checks_spec.append(("REPORT.md", f"DOC_RP_T2_{arm}_REFF", row_rx, f"{d['effective_rank_mean']:.2f}"))

    results: list[dict[str, Any]] = []
    for doc_name, cid, line_pat, token in checks_spec:
        ok = line_has_whole_token(docs[doc_name], line_pat, token)
        results.append({
            "id": cid,
            "doc": doc_name,
            "token": token,
            "passed": ok,
        })
    return results


# ---------------------------------------------------------------------------
# 84 Domain-Valid Offline R5/Closure Probes (Real Verifier Exercise)
# ---------------------------------------------------------------------------

def _make_synthetic_passing_outcomes(spec: dict[str, Any], spec_sha: str) -> dict[str, Any]:
    """Construct a domain-valid synthetic outcomes dict that passes G1..G4 before R5 perturbations."""
    seeds = [101, 202, 303]
    p0_dir: dict[str, Any] = {a: {} for a in spec["probe0_rank1_collapse"]["arms"]}
    p0_mlp: dict[str, Any] = {a: {} for a in spec["probe0_rank1_collapse"]["arms"]}
    p0_spec = {
        "ANNA_ORIG": (1.0, 1.0, 1.0, 0.0, 1.73, 4.16, 1.65),
        "ANNA_EPI_UNCONSTRAINED": (31.6, 0.0, 0.0, 1.23, 6.26, 55.15, 30.9),
        "ANNA_HINGED_FLOOR": (6.4, 0.0, 0.0, 0.35, 4.30, 18.50, 7.2),
        "ANNA_HINGED_MOD": (10.5, 0.0, 0.0, 0.52, 5.05, 26.40, 11.1),
        "R5_WRONG_SIGN_HINGE": (1.0, 1.0, 1.0, 0.0, 1.73, 4.16, 1.15),
    }
    for i, s in enumerate(seeds):
        jit = 0.05 * float(i - 1)
        for arm, (r, cf, nn99, al, sc, ld, mr) in p0_spec.items():
            p0_dir[arm][str(s)] = {
                "seed": s,
                "final_effective_rank": max(1.0, r + (0.0 if r == 1.0 else jit)),
                "final_antipodal_collapse_frac": cf,
                "final_nn_max_abs_cos_gt99_frac": nn99,
                "final_anna_loss": al,
                "final_sepi_cov_bits": sc,
                "final_log2_det_bits": ld,
                "delta_sepi_from_init": sc - 1.74,
            }
            p0_mlp[arm][str(s)] = {
                "seed": s,
                "final_effective_rank": mr,
                "final_antipodal_collapse_frac": cf,
                "final_sepi_cov_bits": sc,
                "final_log2_det_bits": ld,
            }

    t1: dict[str, Any] = {a: {} for a in spec["task1_grokking"]["arms"]}
    t1_spec = {
        "BASELINE_STD": ([2600, 2400, 2650], [1.0, 1.0, 1.0], 18.4, 0.0, 5.80, 79.4),
        "ANNA_ORIG": ([2150, 1900, 2550], [1.0, 1.0, 0.9996], 2.9, 0.03, 3.10, 25.4),
        "ANNA_EPI_UNCONSTRAINED": ([2400, 2350, None], [0.999, 0.999, 0.962], 31.7, 0.0, 6.40, 115.1),
        "ANNA_HINGED_FLOOR": ([2150, 1950, 2450], [1.0, 1.0, 0.9994], 6.8, 0.0, 4.35, 42.0),
        "ANNA_HINGED_MOD": ([2250, 2100, 2500], [1.0, 0.9998, 0.999], 10.8, 0.0, 5.05, 58.0),
        "R5_WRONG_SIGN_HINGE": ([None, None, None], [0.02, 0.03, 0.02], 1.1, 0.95, 1.75, 8.0),
        "R5_SHUFFLED_LABELS": ([None, None, None], [0.01, 0.011, 0.009], 12.0, 0.0, 5.10, 65.0),
    }
    for i, s in enumerate(seeds):
        for arm, (st_l, va_l, r, cf, sc, ld) in t1_spec.items():
            t1[arm][str(s)] = {
                "seed": s,
                "steps_to_grok": st_l[i],
                "steps_to_grok_99": st_l[i],
                "final_val_acc": va_l[i],
                "final_train_acc": 1.0,
                "final_effective_rank": r + 0.1 * float(i),
                "final_antipodal_collapse_frac": cf,
                "final_sepi_cov_bits": sc,
                "final_log2_det_bits": ld,
            }

    t2: dict[str, Any] = {a: {} for a in spec["task2_manifold_ae"]["arms"]}
    t2_spec = {
        "BASELINE_STD": (0.00020, 0.0905, 0.428, 0.236, 13.8, 8.1, 0.0, 5.30, 48.6),
        "ANNA_ORIG": (0.00238, 0.0493, 0.060, 0.152, 2.96, 2.55, 0.001, 3.12, 17.6),
        "ANNA_EPI_UNCONSTRAINED": (0.00393, 0.2535, 0.354, 0.185, 28.8, 31.4, 0.0, 6.35, 74.2),
        "ANNA_HINGED_FLOOR": (0.00090, 0.0680, 0.095, 0.170, 6.80, 6.20, 0.0, 4.35, 31.0),
        "ANNA_HINGED_MOD": (0.00055, 0.0810, 0.120, 0.190, 10.6, 10.1, 0.0, 5.05, 42.0),
        "R5_WRONG_SIGN_HINGE": (0.02500, 0.0200, 0.015, 0.850, 1.20, 1.05, 0.92, 1.80, 7.5),
    }
    for i, s in enumerate(seeds):
        jit = 0.02 * float(i - 1)
        for arm, (mse, mdir, adir, sym, er, br, cf, sc, ld) in t2_spec.items():
            t2[arm][str(s)] = {
                "seed": s,
                "val_mse": mse * (1.0 + 0.03 * float(i - 1)),
                "val_manifold_dirichlet": mdir * (1.0 + 0.02 * float(i - 1)),
                "val_anna_dirichlet": adir,
                "val_reflection_symmetry": sym,
                "val_effective_rank": er + 0.15 * float(i - 1),
                "val_bottleneck_effective_rank": br + jit,
                "val_antipodal_collapse_frac": cf,
                "val_sepi_cov_bits": sc,
                "val_log2_det_bits": ld,
            }

    dur = 400.0
    avg_w = 45.0
    ej = avg_w * dur
    steps, toks = _expected_suite_totals(spec)
    return {
        "schema": OUTCOMES_SCHEMA,
        "study_slug": STUDY_SLUG,
        "spec_sha256": spec_sha,
        "probe0_rank1_collapse": {
            "static_exact_rank1_check": {
                "anna_loss_at_eps0": 0.0,
                "sepi_cov_bits_at_eps0": 1.7297158093186485,
                "hinge_deficit_primary_at_eps0": 2.515396688517883,
                "effective_rank_at_eps0": 1.0,
                "antipodal_collapse_frac_at_eps0": 1.0,
            },
            "direct_dynamics": p0_dir,
            "mlp_dynamics": p0_mlp,
        },
        "task1_grokking": t1,
        "task2_manifold_ae": t2,
        "hardware": {
            "cuda_device_name": "NVIDIA GeForce RTX 3080 Laptop GPU",
            "peak_vram_bytes": 128 * 1024 * 1024,
            "peak_vram_gib": 0.125,
            "cuda_alloc_after_bytes": 0,
        },
        "nvml_telemetry": {
            "provenance_tag": NVML_PROVENANCE_TAG,
            "disclaimer": NVML_DISCLAIMER,
            "duration_s": dur,
            "total_steps": steps,
            "tokens_processed": toks,
            "examples_processed": toks,
            "nvml_samples": 39000,
            "nvml_hz": 39000.0 / dur,
            "nvml_avg_power_w": avg_w,
            "energy_j_total": ej,
            "energy_j_per_step": ej / float(steps),
            "energy_j_per_sample": ej / float(toks),
            "energy_samples_per_j": float(toks) / ej,
            "energy_j_per_tok": ej / float(toks),
            "energy_tok_per_j": float(toks) / ej,
            "energy_wh_run": ej / 3600.0,
            "peak_temp_c": 69.0,
            "mean_temp_c": 64.0,
            "throttle_or_mask": 0x448,
            "unknown_throttle_bits": 0,
            "power_getter_fails": 0,
            "temp_getter_fails": 0,
            "throttle_getter_fails": 0,
            "telemetry_complete": True,
        },
    }


def _clone_json(obj: Any) -> Any:
    return json.loads(json.dumps(obj, allow_nan=False))


def _expect_gate_error(fn: Any, expected_code: str, probe_id: str) -> None:
    try:
        fn()
    except GateFailureError as exc:
        _require(
            exc.code == expected_code,
            f"{probe_id}: expected code {expected_code!r}, got {exc.code!r}",
            code="R5_WRONG_CODE",
        )
        return
    raise GateFailureError(f"{probe_id}: expected {expected_code!r} but succeeded", code="R5_NOT_REJECTED")


def _run_synthetic_ast_probe(
    tmp_dir: Path,
    fname: str,
    extra_body: str,
    expected_code: str,
    probe_id: str,
    q_override: dict[str, str] | None = None,
) -> None:
    q_bodies = {name: f"def {name}():\n    return 0\n" for name in sorted(EXACT_Q_FUNC_NAMES)}
    if q_override is not None:
        for k, v in q_override.items():
            q_bodies[k] = v
    src = extra_body + "\n" + "\n".join(q_bodies[k] for k in sorted(q_bodies))
    p = tmp_dir / fname
    _write_bytes_atomic_nofollow(p, src.encode("utf-8"))
    _expect_gate_error(lambda: scan_python_ast_and_hygiene(p), expected_code, probe_id)


def run_r5_closure_probes(spec: dict[str, Any], spec_sha: str, spec_raw: bytes | None = None) -> dict[str, Any]:
    """Run 84 domain-valid offline R5 closure probes through the real verifiers."""
    sdir = _study_dir()
    base_out = _make_synthetic_passing_outcomes(spec, spec_sha)
    base_hyg = {"ast_clean": True, "dir_hygiene_clean": True}
    stub_r5 = {"all_passed": True, "passed_count": EXPECTED_R5_PROBE_COUNT, "probe_ids": []}

    v_clean = derive_verdict_from_outcomes(spec, spec_sha, base_out, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(v_clean["overall_pass"] is True and v_clean["decision"] == "ALL_GATES_PASSED", "Clean R5 fixture failed", code="R5_FIXTURE_BROKEN")
    rep_clean = render_report_summary(v_clean)
    _require(STUDY_SLUG in rep_clean and "ALL_GATES_PASSED" in rep_clean, "Report smoke failed", code="R5_REPORT_BROKEN")

    passed_ids: list[str] = []

    # 1-7: Strict parser, type equality, and spec SHA pinning
    _expect_gate_error(lambda: load_spec_strict(sdir / SPEC_FILENAME, expected_sha="f" * 64), "SPEC_SHA_MISMATCH", "r5_01_spec_sha_mismatch")
    passed_ids.append("r5_01_spec_sha_mismatch")

    _expect_gate_error(lambda: parse_json_bytes_strict(b'{"a": 1, "a": 2}', "r5_dup"), "JSON_DUP_KEY", "r5_02_json_dup_key")
    passed_ids.append("r5_02_json_dup_key")

    _expect_gate_error(lambda: parse_json_bytes_strict(b'{"x": NaN}', "r5_nan"), "JSON_NONFINITE", "r5_03_json_nan_reject")
    passed_ids.append("r5_03_json_nan_reject")

    _expect_gate_error(lambda: parse_json_bytes_strict(b'{"x": 1e999}', "r5_ovf"), "JSON_NONFINITE_FLOAT", "r5_04_json_1e999_overflow_reject")
    passed_ids.append("r5_04_json_1e999_overflow_reject")

    _expect_gate_error(lambda: parse_json_bytes_strict(b'{"x": ' + b"9" * 80 + b"}", "r5_int"), "JSON_INT_OVERFLOW", "r5_05_json_int_overflow")
    passed_ids.append("r5_05_json_int_overflow")

    _expect_gate_error(lambda: parse_json_bytes_strict(b'{"x": 1}\r', "r5_cr"), "CRLF_FORBIDDEN", "r5_06_json_lone_cr_reject")
    passed_ids.append("r5_06_json_lone_cr_reject")

    _require(not _strict_json_eq({"k": True}, {"k": 1}), "r5_07 bool/int fail", code="R5_FAIL")
    _require(not _strict_json_eq({"k": False}, {"k": 0}), "r5_07 false/0 fail", code="R5_FAIL")
    _require(not _strict_json_eq({"k": 1}, {"k": 1.0}), "r5_07 int/float fail", code="R5_FAIL")
    passed_ids.append("r5_07_strict_eq_type_guard")

    # 8-13: G1 failure modes
    m = _clone_json(base_out)
    m["probe0_rank1_collapse"]["direct_dynamics"]["ANNA_HINGED_FLOOR"]["202"]["final_antipodal_collapse_frac"] = 0.02
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G1"]["pass"] is False and vm["decision"] == "FALSIFIED", "r5_08 fail", code="R5_FAIL")
    passed_ids.append("r5_08_g1_p0_collapse_leak")

    m = _clone_json(base_out)
    m["probe0_rank1_collapse"]["direct_dynamics"]["ANNA_HINGED_FLOOR"]["101"]["final_effective_rank"] = 4.9
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G1"]["pass"] is False, "r5_09 fail", code="R5_FAIL")
    passed_ids.append("r5_09_g1_p0_rank_below_floor")

    m = _clone_json(base_out)
    m["probe0_rank1_collapse"]["direct_dynamics"]["ANNA_ORIG"]["303"]["final_antipodal_collapse_frac"] = 0.25
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G1"]["pass"] is False, "r5_10 fail", code="R5_FAIL")
    passed_ids.append("r5_10_g1_anna_no_collapse")

    m = _clone_json(base_out)
    m["probe0_rank1_collapse"]["direct_dynamics"]["R5_WRONG_SIGN_HINGE"]["101"]["final_antipodal_collapse_frac"] = 0.0
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G1"]["pass"] is False, "r5_11 fail", code="R5_FAIL")
    passed_ids.append("r5_11_g1_wrong_sign_did_not_collapse")

    m = _clone_json(base_out)
    for s in ("101", "202", "303"):
        m["task2_manifold_ae"]["ANNA_HINGED_FLOOR"][s]["val_effective_rank"] = 20.0
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G1"]["pass"] is False, "r5_12 fail", code="R5_FAIL")
    passed_ids.append("r5_12_g1_t2_overinflation_ratio")

    m = _clone_json(base_out)
    m["task2_manifold_ae"]["ANNA_HINGED_FLOOR"]["101"]["val_effective_rank"] = 17.0
    m["task2_manifold_ae"]["ANNA_HINGED_FLOOR"]["202"]["val_effective_rank"] = 17.1
    m["task2_manifold_ae"]["ANNA_HINGED_FLOOR"]["303"]["val_effective_rank"] = 10.0
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G1"]["pass"] is False, "r5_13 fail", code="R5_FAIL")
    passed_ids.append("r5_13_g1_t2_rank_pvalue_fail")

    # 14-18: G2 failure modes
    m = _clone_json(base_out)
    m["task1_grokking"]["ANNA_HINGED_FLOOR"]["303"]["final_val_acc"] = 0.992
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G2"]["pass"] is False, "r5_14 fail", code="R5_FAIL")
    passed_ids.append("r5_14_g2_seed_acc_below_995")

    m = _clone_json(base_out)
    m["task1_grokking"]["ANNA_HINGED_FLOOR"]["202"]["steps_to_grok"] = None
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G2"]["pass"] is False, "r5_15 fail", code="R5_FAIL")
    passed_ids.append("r5_15_g2_grok_2of3_reject")

    m = _clone_json(base_out)
    for s in ("101", "202", "303"):
        m["task1_grokking"]["ANNA_HINGED_FLOOR"][s]["steps_to_grok"] = 3100
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G2"]["pass"] is False, "r5_16 fail", code="R5_FAIL")
    passed_ids.append("r5_16_g2_slower_than_baseline")

    m = _clone_json(base_out)
    m["task1_grokking"]["R5_SHUFFLED_LABELS"]["101"]["final_val_acc"] = 0.08
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G2"]["pass"] is False, "r5_17 fail", code="R5_FAIL")
    passed_ids.append("r5_17_g2_shuffled_label_leak")

    m = _clone_json(base_out)
    m["task1_grokking"]["R5_SHUFFLED_LABELS"]["202"]["steps_to_grok"] = 4000
    m["task1_grokking"]["R5_SHUFFLED_LABELS"]["202"]["steps_to_grok_99"] = 3800
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G2"]["pass"] is False, "r5_18 fail", code="R5_FAIL")
    passed_ids.append("r5_18_g2_shuffled_grok_reject")

    # 19-24: G3 failure modes
    m = _clone_json(base_out)
    for s in ("101", "202", "303"):
        m["task2_manifold_ae"]["ANNA_HINGED_FLOOR"][s]["val_mse"] = 0.0032
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G3"]["pass"] is False, "r5_19 fail", code="R5_FAIL")
    passed_ids.append("r5_19_g3_mse_vs_uncon_lt25")

    m = _clone_json(base_out)
    for s in ("101", "202", "303"):
        m["task2_manifold_ae"]["ANNA_HINGED_FLOOR"][s]["val_manifold_dirichlet"] = 0.20
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G3"]["pass"] is False, "r5_20 fail", code="R5_FAIL")
    passed_ids.append("r5_20_g3_edir_vs_uncon_lt30")

    m = _clone_json(base_out)
    for s in ("101", "202", "303"):
        m["task2_manifold_ae"]["ANNA_HINGED_FLOOR"][s]["val_mse"] = 0.0022
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G3"]["pass"] is False, "r5_21 fail", code="R5_FAIL")
    passed_ids.append("r5_21_g3_mse_vs_anna_lt15")

    m = _clone_json(base_out)
    m["task2_manifold_ae"]["ANNA_HINGED_FLOOR"]["202"]["val_manifold_dirichlet"] = 0.095
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G3"]["pass"] is False, "r5_22 fail", code="R5_FAIL")
    passed_ids.append("r5_22_g3_edir_worse_than_base")

    m = _clone_json(base_out)
    for s in ("101", "202", "303"):
        m["task2_manifold_ae"]["R5_WRONG_SIGN_HINGE"][s]["val_mse"] = 0.0005
        m["task2_manifold_ae"]["R5_WRONG_SIGN_HINGE"][s]["val_antipodal_collapse_frac"] = 0.0
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G3"]["pass"] is False, "r5_23 fail", code="R5_FAIL")
    passed_ids.append("r5_23_g3_wrong_sign_no_degradation")

    m = _clone_json(base_out)
    m["task2_manifold_ae"]["ANNA_HINGED_FLOOR"]["101"]["val_mse"] = -0.001
    _expect_gate_error(
        lambda: derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw),
        "T2_NEG_MSE",
        "r5_24_t2_neg_mse_reject",
    )
    passed_ids.append("r5_24_t2_neg_mse_reject")

    # 25-32: G4 Hardware, NVML & Hygiene gates
    m = _clone_json(base_out)
    m["hardware"]["peak_vram_bytes"] = 3 * 1024 * 1024 * 1024
    m["hardware"]["peak_vram_gib"] = 3.0
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G4"]["pass"] is False, "r5_25 fail", code="R5_FAIL")
    passed_ids.append("r5_25_g4_vram_gt_2gib")

    m = _clone_json(base_out)
    m["hardware"]["cuda_alloc_after_bytes"] = 4096
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G4"]["pass"] is False, "r5_26 fail", code="R5_FAIL")
    passed_ids.append("r5_26_g4_teardown_leak")

    m = _clone_json(base_out)
    m["nvml_telemetry"]["disclaimer"] = "Omitted disclaimer"
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G4"]["pass"] is False, "r5_27 fail", code="R5_FAIL")
    passed_ids.append("r5_27_g4_nvml_bad_disclaimer")

    m = _clone_json(base_out)
    m["nvml_telemetry"]["throttle_or_mask"] = 0x800
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G4"]["pass"] is False, "r5_28 fail", code="R5_FAIL")
    passed_ids.append("r5_28_g4_nvml_unknown_throttle_bit")

    m = _clone_json(base_out)
    m["nvml_telemetry"]["power_getter_fails"] = 1
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G4"]["pass"] is False, "r5_29 fail", code="R5_FAIL")
    passed_ids.append("r5_29_g4_nvml_getter_fail")

    m = _clone_json(base_out)
    m["nvml_telemetry"]["energy_j_per_sample"] = 999.0
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G4"]["pass"] is False, "r5_30 fail", code="R5_FAIL")
    passed_ids.append("r5_30_g4_nvml_energy_math_mismatch")

    _expect_gate_error(
        lambda: scan_study_hygiene(sdir, EXPECTED_STUDY_FILES, extra_check=(REPORT_FILENAME, b"path=" + FORBIDDEN_HOME_NEEDLES[0] + b"x\n")),
        "HOME_PATH_LEAK",
        "r5_31_hygiene_home_leak",
    )
    passed_ids.append("r5_31_hygiene_home_leak")

    _expect_gate_error(
        lambda: scan_study_hygiene(sdir, EXPECTED_STUDY_FILES, extra_check=("rogue.txt", b"ok\n")),
        "UNLISTED_FILE",
        "r5_32_hygiene_unlisted_file",
    )
    passed_ids.append("r5_32_hygiene_unlisted_file")

    # 33-54: Hardened parser, bounds, schema, dir walk & AST probes
    _expect_gate_error(lambda: parse_json_bytes_strict(b'{"x": 1e-999}', "r5_unf"), "JSON_FLOAT_UNDERFLOW", "r5_33_json_underflow_reject")
    passed_ids.append("r5_33_json_underflow_reject")

    _require(not _strict_json_eq({"k": -0.0}, {"k": 0.0}), "r5_34 -0.0 == 0.0 fail", code="R5_FAIL")
    passed_ids.append("r5_34_strict_eq_neg_zero")

    q_parsed = parse_json_bytes_exact_q(b'{"x": 0.1}', "r5_q")
    _require(type(q_parsed["x"]) is Fraction and q_parsed["x"] == Fraction(1, 10), "r5_35 exact-Q JSON fraction fail", code="R5_FAIL")
    passed_ids.append("r5_35_exact_q_json_fraction")

    m = _clone_json(base_out)
    m["probe0_rank1_collapse"]["static_exact_rank1_check"]["sepi_cov_bits_at_eps0"] = 99.0
    _expect_gate_error(
        lambda: derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw),
        "P0_STATIC_ANCHOR_INVALID",
        "r5_36_static_anchor_tamper",
    )
    passed_ids.append("r5_36_static_anchor_tamper")

    m = _clone_json(base_out)
    m["probe0_rank1_collapse"]["direct_dynamics"]["ANNA_HINGED_FLOOR"]["101"]["final_antipodal_collapse_frac"] = 999.0
    _expect_gate_error(
        lambda: derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw),
        "P0_FRAC_RANGE",
        "r5_37_p0_frac_bounds",
    )
    passed_ids.append("r5_37_p0_frac_bounds")

    m = _clone_json(base_out)
    m["probe0_rank1_collapse"]["direct_dynamics"]["ANNA_HINGED_FLOOR"]["101"]["final_effective_rank"] = -5.0
    _expect_gate_error(
        lambda: derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw),
        "P0_RANK_RANGE",
        "r5_38_p0_rank_and_t2_dir_bounds",
    )
    m2 = _clone_json(base_out)
    m2["task2_manifold_ae"]["ANNA_HINGED_FLOOR"]["101"]["val_manifold_dirichlet"] = -10.0
    _expect_gate_error(
        lambda: derive_verdict_from_outcomes(spec, spec_sha, m2, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw),
        "T2_DIRICHLET_RANGE",
        "r5_38_p0_rank_and_t2_dir_bounds",
    )
    passed_ids.append("r5_38_p0_rank_and_t2_dir_bounds")

    m = _clone_json(base_out)
    for s in ("101", "202", "303"):
        m["probe0_rank1_collapse"]["direct_dynamics"]["R5_WRONG_SIGN_HINGE"][s]["final_antipodal_collapse_frac"] = 0.60
        m["probe0_rank1_collapse"]["direct_dynamics"]["R5_WRONG_SIGN_HINGE"][s]["final_effective_rank"] = 3.10
        m["probe0_rank1_collapse"]["direct_dynamics"]["ANNA_ORIG"][s]["final_effective_rank"] = 1.15
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(
        vm["falsification_gates"]["G1"]["pass"] is True
        and vm["falsification_gates"]["G1"]["diagnostics"]["non_gating_probe0_wrong_sign_rank_mean"] == 3.10
        and vm["falsification_gates"]["G1"]["diagnostics"]["non_gating_probe0_anna_rank_max"] == 1.15,
        "r5_39 spec G1 alignment fail",
        code="R5_FAIL",
    )
    passed_ids.append("r5_39_ws_rank_aligned_g1")

    m = _clone_json(base_out)
    for s in ("101", "202", "303"):
        m["task2_manifold_ae"]["R5_WRONG_SIGN_HINGE"][s]["val_mse"] = 0.0005
        m["task2_manifold_ae"]["R5_WRONG_SIGN_HINGE"][s]["val_antipodal_collapse_frac"] = 0.01
    vm = derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(vm["falsification_gates"]["G3"]["pass"] is False and vm["falsification_gates"]["G3"]["sub_checks"]["wrong_sign_fails"] is False, "r5_40 fail", code="R5_FAIL")
    passed_ids.append("r5_40_g3_ws_conjunct")

    vm_hyg = derive_verdict_from_outcomes(spec, spec_sha, base_out, "0" * 64, {"ast_clean": False, "dir_hygiene_clean": True}, stub_r5, spec_raw=spec_raw)
    _require(vm_hyg["falsification_gates"]["G4"]["pass"] is False and vm_hyg["falsification_gates"]["G4"]["sub_checks"]["hygiene_ok"] is False, "r5_41 fail", code="R5_FAIL")
    passed_ids.append("r5_41_g4_hygiene_false")

    vm_r5a = derive_verdict_from_outcomes(spec, spec_sha, base_out, "0" * 64, base_hyg, {"all_passed": False, "passed_count": EXPECTED_R5_PROBE_COUNT, "probe_ids": []}, spec_raw=spec_raw)
    vm_r5b = derive_verdict_from_outcomes(spec, spec_sha, base_out, "0" * 64, base_hyg, {"all_passed": True, "passed_count": 20, "probe_ids": []}, spec_raw=spec_raw)
    _require(vm_r5a["falsification_gates"]["G4"]["pass"] is False and vm_r5b["falsification_gates"]["G4"]["pass"] is False, "r5_42 fail", code="R5_FAIL")
    passed_ids.append("r5_42_g4_r5_count_or_flag_false")

    p_bad_q = _clone_json(spec)
    p_bad_q["task1_grokking"]["anna_ks"] = [64, 64, 5]
    _expect_gate_error(
        lambda: derive_verdict_from_outcomes(p_bad_q, spec_sha, base_out, "0" * 64, base_hyg, stub_r5, spec_raw=canonical_json_bytes(p_bad_q)),
        "EXACT_Q_KS_MONO",
        "r5_43_g4_exact_q_fail",
    )
    passed_ids.append("r5_43_g4_exact_q_fail")

    m = _clone_json(base_out)
    m["spec_sha256"] = "0" * 64
    _expect_gate_error(
        lambda: derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw),
        "OUTCOMES_SPEC_MISMATCH",
        "r5_44_outcomes_spec_mismatch",
    )
    passed_ids.append("r5_44_outcomes_spec_mismatch")

    m = _clone_json(base_out)
    m["schema"] = "bad.schema"
    _expect_gate_error(
        lambda: derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw),
        "OUTCOMES_BAD_SCHEMA",
        "r5_45_outcomes_bad_schema",
    )
    passed_ids.append("r5_45_outcomes_bad_schema")

    m = _clone_json(base_out)
    del m["task1_grokking"]["BASELINE_STD"]["303"]
    _expect_gate_error(
        lambda: derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw),
        "SEED_SET_MISMATCH",
        "r5_46_seed_set_mismatch",
    )
    passed_ids.append("r5_46_seed_set_mismatch")

    m = _clone_json(base_out)
    m["task1_grokking"]["ANNA_HINGED_FLOOR"]["101"]["steps_to_grok"] = 0
    _expect_gate_error(
        lambda: derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw),
        "T1_STEPS_RANGE",
        "r5_47_t1_steps_and_acc_range",
    )
    m2 = _clone_json(base_out)
    m2["task1_grokking"]["ANNA_HINGED_FLOOR"]["101"]["final_val_acc"] = 1.05
    _expect_gate_error(
        lambda: derive_verdict_from_outcomes(spec, spec_sha, m2, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw),
        "T1_ACC_RANGE",
        "r5_47_t1_steps_and_acc_range",
    )
    passed_ids.append("r5_47_t1_steps_and_acc_range")

    m = _clone_json(base_out)
    m["hardware"]["peak_vram_gib"] = 1.5
    _expect_gate_error(
        lambda: derive_verdict_from_outcomes(spec, spec_sha, m, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw),
        "HW_VRAM_MISMATCH",
        "r5_48_hw_vram_mismatch",
    )
    passed_ids.append("r5_48_hw_vram_mismatch")

    with tempfile.TemporaryDirectory() as tmp_raw:
        tmp_p = Path(tmp_raw)
        for fn in EXPECTED_STUDY_FILES:
            _write_bytes_atomic_nofollow(tmp_p / fn, b"{}\n")
        clean_walk = scan_study_hygiene(tmp_p, EXPECTED_STUDY_FILES)
        _require(clean_walk["dir_hygiene_clean"] is True and clean_walk["files_scanned"] == len(EXPECTED_STUDY_FILES), "r5_49 clean walk fail", code="R5_FAIL")

        tmp_dir_fd = _open_dir_nofollow(tmp_p)
        try:
            _write_bytes_atomic_nofollow(tmp_p / "rogue.txt", b"x\n")
            _expect_gate_error(lambda: scan_study_hygiene(tmp_p, EXPECTED_STUDY_FILES), "UNLISTED_FILE", "r5_49_real_dir_unlisted")
            os.unlink("rogue.txt", dir_fd=tmp_dir_fd)

            _write_bytes_atomic_nofollow(tmp_p / "bad.PYC", b"x")
            _expect_gate_error(lambda: scan_study_hygiene(tmp_p, EXPECTED_STUDY_FILES), "BINARY_ARTIFACT_FORBIDDEN", "r5_49_real_dir_pyc")
            os.unlink("bad.PYC", dir_fd=tmp_dir_fd)

            os.mkdir("__pycache__", dir_fd=tmp_dir_fd)
            _expect_gate_error(lambda: scan_study_hygiene(tmp_p, EXPECTED_STUDY_FILES), "PYCACHE_FORBIDDEN", "r5_49_real_dir_pycache")
            os.rmdir("__pycache__", dir_fd=tmp_dir_fd)
        finally:
            os.close(tmp_dir_fd)

        _write_bytes_atomic_nofollow(tmp_p / REPORT_FILENAME, b"\x7fELF\n")
        _expect_gate_error(lambda: scan_study_hygiene(tmp_p, EXPECTED_STUDY_FILES), "ELF_FORBIDDEN", "r5_49_real_dir_elf")
        _write_bytes_atomic_nofollow(tmp_p / REPORT_FILENAME, b"ok\n")
    passed_ids.append("r5_49_real_dir_walk_hygiene")

    with tempfile.TemporaryDirectory() as tmp_py_raw:
        tmp_py = Path(tmp_py_raw)
        b_mod = "built" + "ins"
        s_mod = "s" + "ys"
        ev_call = ".ev" + "al(\"1+1\")"
        gt_call = "get" + "attr(x, 'a')"
        st_call = "set" + "attr(x, 'a', 1)"

        _run_synthetic_ast_probe(tmp_py, "p50a.py", f"import {b_mod}\n", "AST_FORBIDDEN_IMPORT", "r5_50_builtins_imp")
        _run_synthetic_ast_probe(tmp_py, "p50b.py", f"x = {b_mod}{ev_call}\n", "AST_FORBIDDEN_CALL", "r5_50_builtins_call")
        _run_synthetic_ast_probe(tmp_py, "p50c.py", f"import {s_mod} as s_alias\n", "AST_FORBIDDEN_IMPORT", "r5_50_sys_alias_imp")
        passed_ids.append("r5_50_ast_builtins_and_sys_alias")

        _run_synthetic_ast_probe(tmp_py, "p51a.py", f"def f(x):\n    return x.{gt_call}\n", "AST_FORBIDDEN_CALL", "r5_51_attr_getattr")
        _run_synthetic_ast_probe(tmp_py, "p51b.py", f"def f(x):\n    {st_call}\n", "AST_FORBIDDEN_CALL", "r5_51_setattr")
        _run_synthetic_ast_probe(tmp_py, "p51c.py", f"def f(x):\n    return x{ev_call}\n", "AST_FORBIDDEN_CALL", "r5_51_attr_eval")
        passed_ids.append("r5_51_ast_attr_call_and_setattr")

        op_mod = "oper" + "ator"
        _run_synthetic_ast_probe(tmp_py, "p52a.py", f"from . import {op_mod}\n", "AST_FORBIDDEN_IMPORT", "r5_52_rel_imp")
        _run_synthetic_ast_probe(tmp_py, "p52b.py", "from fractions import *\n", "AST_FORBIDDEN_IMPORT", "r5_52_star_imp")
        passed_ids.append("r5_52_ast_rel_and_wildcard_import")

        _run_synthetic_ast_probe(tmp_py, "p53a.py", "import fractions as fr\n", "AST_ALIASED_FRACTION", "r5_53_frac_mod_alias")
        _run_synthetic_ast_probe(tmp_py, "p53b.py", "from fractions import Fraction as Fr\n", "AST_ALIASED_FRACTION", "r5_53_frac_cls_alias")
        passed_ids.append("r5_53_ast_aliased_fraction_import")

        _run_synthetic_ast_probe(
            tmp_py,
            "p54a.py",
            "",
            "AST_EXACT_Q_VIOLATION",
            "r5_54_q_div",
            q_override={"_exact_det_q": "def _exact_det_q():\n    return 1 / 2\n"},
        )
        _run_synthetic_ast_probe(tmp_py, "p54b.py", "x = 1\ndef x():\n    return 2\n", "AST_DUP_DEF", "r5_54_dup_assign")
        passed_ids.append("r5_54_ast_exact_q_div_and_dup_assign")

        # 55-62: Exact-Q, AST, NVML, and report checks
        _expect_gate_error(
            lambda: derive_verdict_from_outcomes(spec, spec_sha, base_out, "0" * 64, base_hyg, stub_r5, spec_raw=None),
            "SPEC_RAW_REQUIRED",
            "r5_55_spec_raw_required",
        )
        passed_ids.append("r5_55_spec_raw_required")

        h_sf = v_clean["exact_q_proofs"]["hinged_spectral_floor"]
        ags = v_clean["analytical_guarantee_scope"]
        _require(
            h_sf["r2_witness_det_exact"] == "28519/729"
            and h_sf["r3_witness_det_exact"] == "21141/256"
            and h_sf["r4_skewed_boundary_det_exact"] == "19683/128"
            and h_sf["r4_exact_boundary_r_eff"] == "4"
            and h_sf["r6_analytical_proved"] is True
            and h_sf["r6_sweep_counterexamples"] == 0
            and h_sf["r6_sweep_feasible"] > 0
            and h_sf["r10_analytical_proved"] is True
            and h_sf["r2_witness_det_exact"] in ags["entropy_rank_r_eff_nonconcavity_regime"]
            and h_sf["r3_witness_det_exact"] in ags["entropy_rank_r_eff_nonconcavity_regime"]
            and str(h_sf["r6_sweep_feasible"]) in ags["entropy_rank_specified_floors"],
            "r5_56 exact-Q witness/verdict alignment fail",
            code="R5_FAIL",
        )
        passed_ids.append("r5_56_analytical_exact_q_witnesses")

        _run_synthetic_ast_probe(
            tmp_py,
            "p57a.py",
            "",
            "AST_EXACT_Q_VIOLATION",
            "r5_57_float_local_alias",
            q_override={"_exact_det_q": "def _exact_det_q():\n    f = float\n    return f(1)\n"},
        )
        _run_synthetic_ast_probe(
            tmp_py,
            "p57b.py",
            "f = float\n",
            "AST_EXACT_Q_VIOLATION",
            "r5_57_float_module_alias",
            q_override={"_exact_det_q": "def _exact_det_q():\n    return f(1)\n"},
        )
        passed_ids.append("r5_57_ast_float_alias_exact_q")

        sp_mod = "sub" + "process"
        sys_call = "sys" + "tem"
        pop_attr = "pop" + "en"
        _run_synthetic_ast_probe(tmp_py, "p58a.py", f"import {sp_mod}\n", "AST_FORBIDDEN_IMPORT", "r5_58_subprocess")
        _run_synthetic_ast_probe(tmp_py, "p58b.py", f"def f(o):\n    return o.{sys_call}('x')\n", "AST_FORBIDDEN_CALL", "r5_58_os_system")
        _run_synthetic_ast_probe(tmp_py, "p58c.py", f"def f(o):\n    return o.{pop_attr}\n", "AST_FORBIDDEN_ATTR", "r5_58_os_popen_attr")
        passed_ids.append("r5_58_ast_subprocess_and_os_system")

        _run_synthetic_ast_probe(
            tmp_py,
            "p59.py",
            "g = lambda x=(y := 1): x\ndef y():\n    return 2\n",
            "AST_DUP_DEF",
            "r5_59_lambda_default_walrus",
        )
        passed_ids.append("r5_59_ast_lambda_default_walrus")

        _run_synthetic_ast_probe(
            tmp_py,
            "p60a.py",
            "x = 0\nx += (y := 1)\ndef y():\n    return 2\n",
            "AST_DUP_DEF",
            "r5_60_augassign_walrus",
        )
        _run_synthetic_ast_probe(
            tmp_py,
            "p60b.py",
            "raise (y := ValueError())\ndef y():\n    return 2\n",
            "AST_DUP_DEF",
            "r5_60_raise_walrus",
        )
        _run_synthetic_ast_probe(
            tmp_py,
            "p60c.py",
            "x = 1\nclass x:\n    pass\n",
            "AST_DUP_DEF",
            "r5_60_class_dup",
        )
        if sys.version_info >= (3, 12):
            _run_synthetic_ast_probe(
                tmp_py,
                "p60d.py",
                "x = 1\ntype x = int\n",
                "AST_DUP_DEF",
                "r5_60_typealias_dup",
            )
        passed_ids.append("r5_60_ast_augassign_raise_typealias_dup")

        m_ord1 = _clone_json(base_out)
        m_ord1["task1_grokking"]["ANNA_HINGED_FLOOR"]["101"]["steps_to_grok"] = 2100
        m_ord1["task1_grokking"]["ANNA_HINGED_FLOOR"]["101"]["steps_to_grok_99"] = 2200
        _expect_gate_error(
            lambda: derive_verdict_from_outcomes(spec, spec_sha, m_ord1, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw),
            "T1_STEPS_ORDER",
            "r5_61_t1_steps_99_gt_995",
        )
        m_ord2 = _clone_json(base_out)
        m_ord2["task1_grokking"]["ANNA_HINGED_FLOOR"]["101"]["steps_to_grok"] = 2100
        m_ord2["task1_grokking"]["ANNA_HINGED_FLOOR"]["101"]["steps_to_grok_99"] = None
        _expect_gate_error(
            lambda: derive_verdict_from_outcomes(spec, spec_sha, m_ord2, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw),
            "T1_STEPS_ORDER",
            "r5_61_t1_steps_99_none",
        )
        passed_ids.append("r5_61_t1_steps_order")

        nv_ver = v_clean["nvml_telemetry"]
        v_rep_test = _clone_json(v_clean)
        v_rep_test["spec_sha256"] = "abcd1234" + ("0" * 56)
        rep_test = render_report_summary(v_rep_test)
        _require(
            nv_ver["examples_processed"] == base_out["nvml_telemetry"]["tokens_processed"]
            and nv_ver["energy_samples_per_j"] == nv_ver["energy_tok_per_j"]
            and nv_ver["energy_j_per_sample"] == nv_ver["energy_j_per_tok"]
            and "abcd1234" in rep_test
            and spec_sha[:8] not in rep_test,
            "r5_62 NVML/report dynamic formatting fail",
            code="R5_FAIL",
        )
        passed_ids.append("r5_62_report_dynamic_and_nvml_aliases")

        # 63-67: Analytical scope, spawn/fork/ctypes, NVML bounds
        _require(
            h_sf["phi_pp_positive_on_0_1_proved"] is True
            and h_sf["phi_pp_0_1_lb"] == "1/14"
            and h_sf["phi_pp_psi_10_3_lb"] == "1/10"
            and h_sf["phi_pp_inflection_t_bracket"] == "1531/1000 < t* < 1532/1000"
            and h_sf["phi_pp_inflection_r_bracket"] == "10000/2163 < r* < 5000/1081"
            and h_sf["g_r_second_deriv_inflection_verified"] is True
            and ags["counterexample_floors_exact_q"] == [2, 3]
            and ags["equality_boundary_floors_exact_q"] == [4]
            and "phi''(t) > 0 strictly on ALL of t in (0, 1]" in ags["entropy_rank_r_eff_nonconcavity_regime"]
            and "g_10''(p) and g_6''(p)" in ags["entropy_rank_r_eff_nonconcavity_regime"]
            and "r_floor in {2, 3}" in rep_clean
            and "r_floor in {4}" in rep_clean,
            "r5_63 phi''(t) > 0 and r4 boundary label fail",
            code="R5_FAIL",
        )
        passed_ids.append("r5_63_phi_pp_positive_and_r4_boundary")

        g1_clean = v_clean["falsification_gates"]["G1"]
        _require(
            "probe0_anna_rank_max" not in g1_clean
            and "probe0_wrong_sign_rank_mean" not in g1_clean
            and "task2_rank_raw_t_test" not in g1_clean
            and "non_gating_task2_rank_raw_t_test" in g1_clean["diagnostics"]
            and "r5_offline_closure_probes" in v_clean["r5_closure_probes"]["scope_tag_note"]
            and str(EXPECTED_R5_PROBE_COUNT) in v_clean["r5_closure_probes"]["scope_tag_note"]
            and "r5_offline_closure_probes" in rep_clean,
            "r5_64 G1 top-level binding or R5 scope note fail",
            code="R5_FAIL",
        )
        passed_ids.append("r5_64_g1_bound_and_scope_note")

        ps_fn = "posix_" + "spawn"
        fk_fn = "fo" + "rk"
        ct_mod = "cty" + "pes"
        cdll_fn = "CD" + "LL"
        _run_synthetic_ast_probe(tmp_py, "p65a.py", f"def f(o):\n    return o.{ps_fn}('/bin/sh', [], {{}})\n", "AST_FORBIDDEN_CALL", "r5_65_posix_spawn")
        _run_synthetic_ast_probe(tmp_py, "p65b.py", f"def f(o):\n    return o.{fk_fn}()\n", "AST_FORBIDDEN_CALL", "r5_65_os_fork")
        _run_synthetic_ast_probe(tmp_py, "p65c.py", f"from os import {ps_fn}\n", "AST_FORBIDDEN_IMPORT", "r5_65_from_posix_spawn")
        _run_synthetic_ast_probe(tmp_py, "p65d.py", f"from os import {fk_fn}\n", "AST_FORBIDDEN_IMPORT", "r5_65_from_fork")
        _run_synthetic_ast_probe(tmp_py, "p65e.py", f"import {ct_mod}\n", "AST_FORBIDDEN_IMPORT", "r5_65_ctypes_imp")
        _run_synthetic_ast_probe(tmp_py, "p65f.py", f"from {ct_mod} import {cdll_fn}\n", "AST_FORBIDDEN_IMPORT", "r5_65_from_ctypes")
        passed_ids.append("r5_65_ast_spawn_fork_ctypes")

    m_tc = _clone_json(base_out)
    m_tc["nvml_telemetry"]["telemetry_complete"] = False
    vm_tc = derive_verdict_from_outcomes(spec, spec_sha, m_tc, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(
        vm_tc["falsification_gates"]["G4"]["pass"] is False
        and vm_tc["falsification_gates"]["G4"]["sub_checks"]["nvml_complete_with_disclaimer"] is False
        and vm_tc["nvml_telemetry"]["verified_complete"] is False,
        "r5_66 telemetry_complete=False fail",
        code="R5_FAIL",
    )
    m_hz = _clone_json(base_out)
    dur_hz = 100.0
    n_samp_hz = 1000
    avg_w_hz = float(m_hz["nvml_telemetry"]["nvml_avg_power_w"])
    ej_hz = avg_w_hz * dur_hz
    steps_hz = int(m_hz["nvml_telemetry"]["total_steps"])
    toks_hz = int(m_hz["nvml_telemetry"]["tokens_processed"])
    m_hz["nvml_telemetry"]["duration_s"] = dur_hz
    m_hz["nvml_telemetry"]["nvml_samples"] = n_samp_hz
    m_hz["nvml_telemetry"]["nvml_hz"] = float(n_samp_hz) / dur_hz
    m_hz["nvml_telemetry"]["energy_j_total"] = ej_hz
    m_hz["nvml_telemetry"]["energy_j_per_step"] = ej_hz / float(steps_hz)
    m_hz["nvml_telemetry"]["energy_j_per_sample"] = ej_hz / float(toks_hz)
    m_hz["nvml_telemetry"]["energy_samples_per_j"] = float(toks_hz) / ej_hz
    m_hz["nvml_telemetry"]["energy_j_per_tok"] = ej_hz / float(toks_hz)
    m_hz["nvml_telemetry"]["energy_tok_per_j"] = float(toks_hz) / ej_hz
    m_hz["nvml_telemetry"]["energy_wh_run"] = ej_hz / 3600.0
    vm_hz = derive_verdict_from_outcomes(spec, spec_sha, m_hz, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(
        vm_hz["nvml_telemetry"]["math_consistent"] is True
        and vm_hz["nvml_telemetry"]["verified_complete"] is False
        and vm_hz["falsification_gates"]["G4"]["pass"] is False,
        "r5_66 nvml_hz < min_hz fail",
        code="R5_FAIL",
    )
    passed_ids.append("r5_66_nvml_complete_false_and_hz_low")

    m_ns = _clone_json(base_out)
    dur_ns = 0.05
    n_samp_ns = 5
    avg_w_ns = float(m_ns["nvml_telemetry"]["nvml_avg_power_w"])
    ej_ns = avg_w_ns * dur_ns
    steps_ns = int(m_ns["nvml_telemetry"]["total_steps"])
    toks_ns = int(m_ns["nvml_telemetry"]["tokens_processed"])
    m_ns["nvml_telemetry"]["duration_s"] = dur_ns
    m_ns["nvml_telemetry"]["nvml_samples"] = n_samp_ns
    m_ns["nvml_telemetry"]["nvml_hz"] = float(n_samp_ns) / dur_ns
    m_ns["nvml_telemetry"]["energy_j_total"] = ej_ns
    m_ns["nvml_telemetry"]["energy_j_per_step"] = ej_ns / float(steps_ns)
    m_ns["nvml_telemetry"]["energy_j_per_sample"] = ej_ns / float(toks_ns)
    m_ns["nvml_telemetry"]["energy_samples_per_j"] = float(toks_ns) / ej_ns
    m_ns["nvml_telemetry"]["energy_j_per_tok"] = ej_ns / float(toks_ns)
    m_ns["nvml_telemetry"]["energy_tok_per_j"] = float(toks_ns) / ej_ns
    m_ns["nvml_telemetry"]["energy_wh_run"] = ej_ns / 3600.0
    vm_ns = derive_verdict_from_outcomes(spec, spec_sha, m_ns, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(
        vm_ns["nvml_telemetry"]["math_consistent"] is True
        and vm_ns["nvml_telemetry"]["verified_complete"] is False
        and vm_ns["falsification_gates"]["G4"]["pass"] is False,
        "r5_67 nvml_samples < min_samples fail",
        code="R5_FAIL",
    )
    m_v0 = _clone_json(base_out)
    m_v0["hardware"]["peak_vram_bytes"] = 0
    m_v0["hardware"]["peak_vram_gib"] = 0.0
    vm_v0 = derive_verdict_from_outcomes(spec, spec_sha, m_v0, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
    _require(
        vm_v0["falsification_gates"]["G4"]["pass"] is False
        and vm_v0["falsification_gates"]["G4"]["sub_checks"]["vram_within_2gib"] is False,
        "r5_67 peak_vram_gib == 0.0 fail",
        code="R5_FAIL",
    )
    passed_ids.append("r5_67_nvml_samples_low_and_vram_zero")

    # 68-84: Structural AST allowlist, exact-Q allowlist, and defense-in-depth probes
    with tempfile.TemporaryDirectory() as tmp_r6_raw:
        tmp_r6 = Path(tmp_r6_raw)
        _run_synthetic_ast_probe(
            tmp_r6,
            "p68a.py",
            "",
            "AST_EXACT_Q_VIOLATION",
            "r5_68_augassign_div",
            q_override={"_exact_det_q": "def _exact_det_q():\n    q = 1\n    q /= 2\n    return q\n"},
        )
        _run_synthetic_ast_probe(
            tmp_r6,
            "p68b.py",
            "",
            "AST_EXACT_Q_VIOLATION",
            "r5_68_augassign_neg_pow",
            q_override={"_exact_det_q": "def _exact_det_q():\n    q = 2\n    q **= -1\n    return q\n"},
        )
        _run_synthetic_ast_probe(
            tmp_r6,
            "p68c.py",
            "",
            "AST_EXACT_Q_VIOLATION",
            "r5_68_augassign_pos_pow",
            q_override={"_exact_det_q": "def _exact_det_q():\n    q = 2\n    q **= 2\n    return q\n"},
        )
        passed_ids.append("r5_68_exact_q_augassign_div_and_pow")

        sp_v = "spa" + "wnv"
        ex_vp = "ex" + "ecvp"
        d_cls = "__cl" + "ass__"
        d_base = "__ba" + "se__"
        d_bases = "__bas" + "es__"
        d_mro = "__m" + "ro__"
        d_dict = "__di" + "ct__"
        _run_synthetic_ast_probe(tmp_r6, "p69a.py", f"def f(o):\n    return o.{sp_v}\n", "AST_FORBIDDEN_ATTR", "r5_69_spawnv_attr")
        _run_synthetic_ast_probe(tmp_r6, "p69b.py", f"def f(o):\n    return o.{ex_vp}\n", "AST_FORBIDDEN_ATTR", "r5_69_execvp_attr")
        _run_synthetic_ast_probe(tmp_r6, "p69c.py", f"def f(o):\n    return o.{sp_v}(0, '/bin/sh', [])\n", "AST_FORBIDDEN_CALL", "r5_69_spawnv_call")
        _run_synthetic_ast_probe(tmp_r6, "p69d.py", f"from os import {sp_v}\n", "AST_FORBIDDEN_IMPORT", "r5_69_from_spawnv")
        _run_synthetic_ast_probe(tmp_r6, "p69e.py", f"from os import {ex_vp}\n", "AST_FORBIDDEN_IMPORT", "r5_69_from_execvp")
        _run_synthetic_ast_probe(tmp_r6, "p69f.py", f"def f():\n    return {sp_v}\n", "AST_FORBIDDEN_CALL", "r5_69_spawnv_bare")
        for idx_d, d_attr in enumerate((d_cls, d_base, d_bases, d_mro, d_dict)):
            _run_synthetic_ast_probe(tmp_r6, f"p69g_{idx_d}.py", f"def f(o):\n    return o.{d_attr}\n", "AST_FORBIDDEN_ATTR", f"r5_69_dunder_{idx_d}")
        passed_ids.append("r5_69_ast_spawn_exec_and_dunder_attrs")

        m_leg = _clone_json(base_out)
        del m_leg["nvml_telemetry"]["examples_processed"]
        del m_leg["nvml_telemetry"]["energy_samples_per_j"]
        vm_leg = derive_verdict_from_outcomes(spec, spec_sha, m_leg, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
        _require(
            vm_leg["nvml_telemetry"]["verified_complete"] is True
            and vm_leg["nvml_telemetry"]["raw_examples_fields_present"] is False
            and vm_leg["nvml_telemetry"]["examples_processed"] == base_out["nvml_telemetry"]["tokens_processed"]
            and vm_leg["nvml_telemetry"]["energy_samples_per_j"] == vm_leg["nvml_telemetry"]["energy_tok_per_j"],
            "r5_70 legacy NVML schema reconciliation fail",
            code="R5_FAIL",
        )
        m_ex = _clone_json(base_out)
        m_ex["nvml_telemetry"]["examples_processed"] = 123
        vm_ex = derive_verdict_from_outcomes(spec, spec_sha, m_ex, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
        _require(
            vm_ex["nvml_telemetry"]["math_consistent"] is False
            and vm_ex["nvml_telemetry"]["verified_complete"] is False
            and vm_ex["falsification_gates"]["G4"]["pass"] is False,
            "r5_70 mismatched examples_processed fail",
            code="R5_FAIL",
        )
        m_cad1 = _clone_json(base_out)
        m_cad1["task1_grokking"]["ANNA_HINGED_FLOOR"]["101"]["steps_to_grok"] = 2125
        _expect_gate_error(
            lambda: derive_verdict_from_outcomes(spec, spec_sha, m_cad1, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw),
            "T1_STEPS_CADENCE",
            "r5_70_t1_cadence_grok",
        )
        passed_ids.append("r5_70_nvml_aliases_and_t1_cadence")

        m_neg_red = _clone_json(base_out)
        for s in ("101", "202", "303"):
            m_neg_red["task2_manifold_ae"]["ANNA_HINGED_FLOOR"][s]["val_mse"] = 1.0596 * float(
                m_neg_red["task2_manifold_ae"]["ANNA_ORIG"][s]["val_mse"]
            )
        vm_neg_red = derive_verdict_from_outcomes(spec, spec_sha, m_neg_red, "0" * 64, base_hyg, stub_r5, spec_raw=spec_raw)
        rep_neg_red = render_report_summary(vm_neg_red)
        _require(
            "higher (`-5.96%` reduction)" in rep_neg_red
            and "-5.96%` lower" not in rep_neg_red
            and "g_r(p) := -h_r(p) = ln(1+10p) - c1_r*p + c2_r*p*ln(p)" in ags["entropy_rank_r_eff_nonconcavity_regime"]
            and "tr(Cov(Z)) = 1" in ags["hard_rank_guarantee"]
            and "_col_bn_sphere" in ags["hard_rank_guarantee"],
            "r5_71 report sign phrasing or g_r/unit-trace analytical note fail",
            code="R5_FAIL",
        )
        passed_ids.append("r5_71_report_and_analytical_phrasing")

        t_zv_gt = paired_one_sided_t_test_gt([2.0, 2.0, 2.0], [1.0, 1.0, 1.0])
        t_zv_lt = paired_one_sided_t_test_lt([1.0, 1.0, 1.0], [2.0, 2.0, 2.0])
        t_zv_eq = paired_one_sided_t_test_lt([1.0, 1.0, 1.0], [1.0, 1.0, 1.0])
        all_v_tests = [
            v_clean["falsification_gates"]["G1"]["task2_rank_margin_vs_threshold_t_test"],
            v_clean["falsification_gates"]["G1"]["diagnostics"]["non_gating_task2_rank_raw_t_test"],
            v_clean["falsification_gates"]["G2"]["steps_vs_base_t_test"],
            v_clean["falsification_gates"]["G3"]["mse_vs_uncon_t_test"],
            v_clean["falsification_gates"]["G3"]["edir_vs_uncon_t_test"],
            v_clean["falsification_gates"]["G3"]["mse_vs_anna_t_test"],
            v_clean["falsification_gates"]["G3"]["edir_vs_base_t_test"],
        ]
        _require(
            t_zv_gt["zero_variance"] is True
            and t_zv_gt["t_stat"] is None
            and t_zv_gt["p_value"] == 1.0
            and t_zv_lt["zero_variance"] is True
            and t_zv_lt["t_stat"] is None
            and t_zv_lt["p_value"] == 1.0
            and t_zv_eq["zero_variance"] is True
            and t_zv_eq["t_stat"] == 0.0
            and t_zv_eq["p_value"] == 0.5
            and all(tt["zero_variance"] is False and tt["std_diff"] > 0.0 for tt in all_v_tests)
            and v_clean["exact_q_proofs"]["hinged_bifurcation_supercritical"]["four_ln2_lt_14_5_proved"] is True,
            "r5_72 t-test zero_variance or 4*ln2<14/5 fail",
            code="R5_FAIL",
        )
        passed_ids.append("r5_72_ttest_zerovar_ln2_and_floors")

        r5_calls = (
            "Po" + "pen",
            "r" + "un",
            "ca" + "ll",
            "check_" + "call",
            "check_" + "output",
            "get" + "output",
            "getstatus" + "output",
        )
        r5_attrs = (
            "__load" + "er__",
            "__sp" + "ec__",
            "__co" + "de__",
            "__clos" + "ure__",
            "cell_" + "contents",
            "gi_" + "frame",
            "gi_" + "code",
            "cr_" + "frame",
            "ag_" + "frame",
            "f_glob" + "als",
            "f_loc" + "als",
            "f_built" + "ins",
            "f_ba" + "ck",
            "tb_" + "frame",
            "__fu" + "nc__",
            "__se" + "lf__",
            "__wrap" + "ped__",
            "co_" + "consts",
            "load_" + "module",
            "exec_" + "module",
        )
        for idx_c, sym in enumerate(r5_calls):
            _run_synthetic_ast_probe(tmp_r6, f"p73a_{idx_c}.py", f"def f(o):\n    return o.{sym}\n", "AST_FORBIDDEN_ATTR", f"r5_73_attr_{idx_c}")
            _run_synthetic_ast_probe(tmp_r6, f"p73b_{idx_c}.py", f"def f():\n    return {sym}\n", "AST_FORBIDDEN_CALL", f"r5_73_bare_{idx_c}")
            _run_synthetic_ast_probe(tmp_r6, f"p73c_{idx_c}.py", f"def f(o):\n    return o.{sym}()\n", "AST_FORBIDDEN_CALL", f"r5_73_call_{idx_c}")
        for idx_i, sym in enumerate(r5_attrs):
            _run_synthetic_ast_probe(tmp_r6, f"p73d_{idx_i}.py", f"def f(o):\n    return o.{sym}\n", "AST_FORBIDDEN_ATTR", f"r5_73_iattr_{idx_i}")
            _run_synthetic_ast_probe(tmp_r6, f"p73e_{idx_i}.py", f"def f():\n    return {sym}\n", "AST_FORBIDDEN_CALL", f"r5_73_ibare_{idx_i}")
        passed_ids.append("r5_73_ast_subproc_and_loader_introspect")

        bp_fn = "break" + "point"
        pdb_m = "p" + "db"
        bdb_m = "b" + "db"
        st_fn = "set_" + "trace"
        pm_fn = "post_" + "mortem"
        pm_short = "p" + "m"
        sys_m = "s" + "ys"
        sys_hooks = ("break" + "pointhook", "set" + "trace", "set" + "profile", "addaudit" + "hook")
        _run_synthetic_ast_probe(tmp_r6, "p74a_bp_call.py", f"def f():\n    return {bp_fn}()\n", "AST_FORBIDDEN_CALL", "r5_74_bp_call")
        _run_synthetic_ast_probe(tmp_r6, "p74b_bp_bare.py", f"def f():\n    return {bp_fn}\n", "AST_FORBIDDEN_CALL", "r5_74_bp_bare")
        _run_synthetic_ast_probe(tmp_r6, "p74c_pdb_imp.py", f"import {pdb_m}\n", "AST_FORBIDDEN_IMPORT", "r5_74_pdb_imp")
        _run_synthetic_ast_probe(tmp_r6, "p74d_bdb_imp.py", f"import {bdb_m}\n", "AST_FORBIDDEN_IMPORT", "r5_74_bdb_imp")
        _run_synthetic_ast_probe(tmp_r6, "p74f_pdb_bare.py", f"def f():\n    return {pdb_m}\n", "AST_FORBIDDEN_CALL", "r5_74_pdb_bare")
        _run_synthetic_ast_probe(
            tmp_r6,
            "p74l_q_pm.py",
            "",
            "AST_EXACT_Q_VIOLATION",
            "r5_74_q_pm_bare",
            q_override={"_exact_det_q": f"def _exact_det_q():\n    return {pm_short}\n"},
        )
        for idx_d, dfn in enumerate((st_fn, pm_fn, pm_short)):
            _run_synthetic_ast_probe(tmp_r6, f"p74h_{idx_d}.py", f"def f(o):\n    return o.{dfn}()\n", "AST_FORBIDDEN_CALL", f"r5_74_dbg_call_{idx_d}")
        for idx_h, hk in enumerate(sys_hooks):
            _run_synthetic_ast_probe(tmp_r6, f"p74m_{idx_h}.py", f"def f(o):\n    return o.{hk}()\n", "AST_FORBIDDEN_CALL", f"r5_74_hk_call_{idx_h}")
            _run_synthetic_ast_probe(tmp_r6, f"p74p_{idx_h}.py", f"import {sys_m}\ndef f():\n    return {sys_m}.{hk}\n", "AST_FORBIDDEN_ATTR", f"r5_74_sys_hk_{idx_h}")
        passed_ids.append("r5_74_ast_debugger_and_sys_hooks")

        op_fn = "op" + "en"
        io_m = "i" + "o"
        os_m = "o" + "s"
        pth_n = "Pa" + "th"
        _run_synthetic_ast_probe(tmp_r6, "p75a_open_call.py", f"def f(p):\n    return {op_fn}(p, 'r').read()\n", "AST_FORBIDDEN_CALL", "r5_75_open_call")
        _run_synthetic_ast_probe(tmp_r6, "p75c_io_imp.py", f"import {io_m}\n", "AST_FORBIDDEN_IMPORT", "r5_75_io_imp")
        _run_synthetic_ast_probe(tmp_r6, "p75h_os_open_outside.py", f"def f(p):\n    return {os_m}.{op_fn}(p, 0)\n", "AST_FORBIDDEN_CALL", "r5_75_os_open_outside")
        _run_synthetic_ast_probe(
            tmp_r6,
            "p75k_q_path_call.py",
            "",
            "AST_EXACT_Q_VIOLATION",
            "r5_75_q_path_call",
            q_override={"_exact_det_q": f"def _exact_det_q():\n    return {pth_n}('.')\n"},
        )
        _run_synthetic_ast_probe(
            tmp_r6,
            "p75n_q_open.py",
            "",
            "AST_FORBIDDEN_CALL",
            "r5_75_q_open",
            q_override={"_exact_det_q": f"def _exact_det_q():\n    return {op_fn}('x')\n"},
        )
        passed_ids.append("r5_75_ast_open_io_and_exact_q_path_os_open")

        _expect_gate_error(lambda: _parse_fraction_tok("1e9999999"), "JSON_EXACT_Q_EXP_OVERFLOW", "r5_76_exp_pos_huge")
        _expect_gate_error(lambda: _parse_fraction_tok("1E-9999999"), "JSON_EXACT_Q_EXP_OVERFLOW", "r5_76_exp_neg_huge")
        _expect_gate_error(lambda: _parse_fraction_tok("1e65"), "JSON_EXACT_Q_EXP_OVERFLOW", "r5_76_exp_gt_64")
        _expect_gate_error(lambda: _parse_fraction_tok("1e-65"), "JSON_EXACT_Q_EXP_OVERFLOW", "r5_76_exp_lt_neg64")
        _expect_gate_error(lambda: _parse_fraction_tok("1e1e1"), "JSON_EXACT_Q_ERROR", "r5_76_exp_multi_e")
        _expect_gate_error(lambda: parse_json_bytes_exact_q(b'{"x": 1e9999999}', "r5_exp"), "JSON_EXACT_Q_EXP_OVERFLOW", "r5_76_json_exp_huge")
        _require(
            _parse_fraction_tok("1e-8") == Fraction(1, 100000000)
            and _parse_fraction_tok("1e64") == Fraction(10 ** 64, 1)
            and _parse_fraction_tok("1e-64") == Fraction(1, 10 ** 64)
            and parse_json_bytes_exact_q(b'{"x": 1.25e-2}', "r5_exp_ok")["x"] == Fraction(1, 80),
            "r5_76 valid scientific exponent parsing fail",
            code="R5_FAIL",
        )
        passed_ids.append("r5_76_exact_q_exponent_bound")

        # 77: Exact-Q structural allowlist
        m_mod = "ma" + "th"
        lg2_fn = "lo" + "g2"
        sq_fn = "sq" + "rt"
        js_mod = "js" + "on"
        lds_fn = "loa" + "ds"
        tf_mod = "temp" + "file"
        ntf_fn = "Named" + "TemporaryFile"
        td_fn = "Temporary" + "Directory"
        flt_fn = "flo" + "at"
        q_bad_list = (
            f"def _exact_det_q():\n    return {m_mod}.{lg2_fn}(2)\n",
            f"def _exact_det_q():\n    return {m_mod}.{sq_fn}(2)\n",
            f"def _exact_det_q():\n    return {m_mod}.pi\n",
            f"def _exact_det_q():\n    g = {m_mod}.gcd\n    return g(2, 4)\n",
            f"def _exact_det_q():\n    return {js_mod}.{lds_fn}('1.5')\n",
            f"def _exact_det_q():\n    return {tf_mod}.{ntf_fn}()\n",
            f"def _exact_det_q():\n    return {tf_mod}.{td_fn}()\n",
            f"def _exact_det_q():\n    return {flt_fn}(1)\n",
            "def _exact_det_q():\n    return pow(2, 3)\n",
            "def _exact_det_q():\n    return divmod(5, 2)\n",
            "def _exact_det_q():\n    return Fraction.from_float(1)\n",
            "def _exact_det_q():\n    return (lambda: 1)()\n",
            "@dec\ndef _exact_det_q():\n    return 0\n",
            "def _exact_det_q():\n    Fraction = int\n    return Fraction(1)\n",
            "def _exact_det_q():\n    return type('X', (), {})\n",
        )
        for idx_q, q_src in enumerate(q_bad_list):
            _run_synthetic_ast_probe(tmp_r6, f"p77a_{idx_q}.py", "", "AST_EXACT_Q_VIOLATION", f"r5_77_q_block_{idx_q}", q_override={"_exact_det_q": q_src})
        _run_synthetic_ast_probe(tmp_r6, "p77_shadow_math.py", f"{m_mod} = 1\n", "AST_FORBIDDEN_CALL", "r5_77_q_shadow_math")
        _run_synthetic_ast_probe(tmp_r6, "p77_shadow_frac.py", "Fraction = int\n", "AST_EXACT_Q_VIOLATION", "r5_77_q_shadow_frac")

        q_ok_src = (
            "def _exact_det_q(a: Fraction, s: str) -> dict[str, Any]:\n"
            "    xs = list(range(len(s)))\n"
            "    xs.append(int('1'))\n"
            "    xs.extend([abs(-2), min(3, 4), max(1, 2), sum([1, 2])])\n"
            "    xs.sort()\n"
            "    ys = sorted(zip(xs, enumerate(xs)))\n"
            "    b = bool(all([True, any([False, isinstance(a, Fraction)])]))\n"
            "    d = dict(k=repr(tuple(ys)))\n"
            "    d.update({'n': a.numerator + a.denominator})\n"
            "    dc = d.copy()\n"
            "    st = set([1])\n"
            "    st.add(2)\n"
            "    fz = frozenset(st)\n"
            "    t = s.strip().lower().upper().split(',')\n"
            "    ok = s.startswith('a') or s.endswith('z')\n"
            "    j = ','.join(t)\n"
            f"    mg = {m_mod}.gcd(6, 9) + {m_mod}.isqrt(9) + {m_mod}.lcm(2, 3) + {m_mod}.comb(4, 2) + {m_mod}.factorial(3)\n"
            "    q = _q_div(Fraction(mg, 1), Fraction(1, 1))\n"
            "    _require(type(q) is Fraction and b and ok and len(fz) > 0, 'ok')\n"
            "    return {'q': str(dc.get('n', 0)), 'j': j}\n"
        )
        q_ok_bodies = {name: f"def {name}():\n    return 0\n" for name in sorted(EXACT_Q_FUNC_NAMES)}
        q_ok_bodies["_exact_det_q"] = q_ok_src
        p77_ok = tmp_r6 / "p77_ok.py"
        _write_bytes_atomic_nofollow(p77_ok, ("\n".join(q_ok_bodies[k] for k in sorted(q_ok_bodies))).encode("utf-8"))
        res_p77_ok = scan_python_ast_and_hygiene(p77_ok)
        _require(res_p77_ok["ast_clean"] is True, "r5_77 positive exact-Q allowlist probe failed", code="R5_FAIL")
        passed_ids.append("r5_77_exact_q_call_allowlist")

        # 78: Global import allowlist
        bad_imps = (
            "import " + "run" + "py",
            "from " + "run" + "py import " + "run_" + "path",
            "import " + "soc" + "ket",
            "import " + "shu" + "til",
            "import " + "multi" + "processing",
            "import " + "url" + "lib.request",
            "import " + "ht" + "tp.client",
            "import " + "pic" + "kle",
            "import " + "p" + "ty",
            "import " + "web" + "browser",
            "import " + "co" + "de",
            "import " + "con" + "current.futures",
            "import os.path",
            f"import {js_mod} as j",
            f"import {tf_mod} as tf",
            f"from {tf_mod} import {ntf_fn}",
            "from " + "path" + "lib import " + "Pa" + "th as P",
            "from " + "path" + "lib import PurePosixPath",
            "from fractions import gcd",
            "import " + "tor" + "ch",
        )
        for idx_i, imp_line in enumerate(bad_imps):
            _run_synthetic_ast_probe(tmp_r6, f"p78i_{idx_i}.py", imp_line + "\n", "AST_FORBIDDEN_IMPORT", f"r5_78_imp_{idx_i}")
        for idx_s, bsym in enumerate(("run" + "py", "soc" + "ket", "shu" + "til", "multi" + "processing", "run_" + "path", "rm" + "tree", "Pro" + "cess")):
            _run_synthetic_ast_probe(tmp_r6, f"p78b_{idx_s}.py", f"def f():\n    return {bsym}\n", "AST_FORBIDDEN_CALL", f"r5_78_bare_{idx_s}")
            _run_synthetic_ast_probe(tmp_r6, f"p78a_{idx_s}.py", f"def f(o):\n    return o.{bsym}\n", "AST_FORBIDDEN_ATTR", f"r5_78_attr_{idx_s}")
        _run_synthetic_ast_probe(tmp_r6, "p78_ntf.py", f"def f():\n    return {tf_mod}.{ntf_fn}()\n", "AST_FORBIDDEN_CALL", "r5_78_tempfile_ntf")
        _run_synthetic_ast_probe(tmp_r6, "p78_os_rm.py", "def f(p):\n    return os.remove(p)\n", "AST_FORBIDDEN_CALL", "r5_78_os_remove")
        _run_synthetic_ast_probe(tmp_r6, "p78_os_env.py", "def f():\n    return os.environ\n", "AST_FORBIDDEN_ATTR", "r5_78_os_environ")
        _run_synthetic_ast_probe(tmp_r6, "p78_os_alias.py", "def f():\n    o = os\n    return o\n", "AST_FORBIDDEN_CALL", "r5_78_os_bare_alias")
        passed_ids.append("r5_78_import_allowlist")

        # 79: Path & write_text/read_text/write_bytes/read_bytes blocking
        wt_m = "write_" + "text"
        rt_m = "read_" + "text"
        wb_m = "write_" + "bytes"
        rb_m = "read_" + "bytes"
        for idx_rw, rw_m in enumerate((wt_m, rt_m, wb_m, rb_m)):
            arg_s = "'x'" if "write" in rw_m else ""
            _run_synthetic_ast_probe(tmp_r6, f"p79a_{idx_rw}.py", f"def f(p):\n    return p.{rw_m}({arg_s})\n", "AST_FORBIDDEN_CALL", f"r5_79_method_call_{idx_rw}")
            _run_synthetic_ast_probe(tmp_r6, f"p79b_{idx_rw}.py", f"def f(p):\n    return p.{rw_m}\n", "AST_FORBIDDEN_ATTR", f"r5_79_method_attr_{idx_rw}")
            _run_synthetic_ast_probe(tmp_r6, f"p79d_{idx_rw}.py", f"def run_r5_closure_probes():\n    return {pth_n}('x').{rw_m}({arg_s})\n", "AST_FORBIDDEN_CALL", f"r5_79_path_in_helper_{idx_rw}")
        _run_synthetic_ast_probe(tmp_r6, "p79_path_outside.py", f"def f(p):\n    return {pth_n}(p)\n", "AST_FORBIDDEN_CALL", "r5_79_path_outside_helper")
        _run_synthetic_ast_probe(tmp_r6, "p79_ann_call.py", f"def f(x: {pth_n}('y')) -> int:\n    return 0\n", "AST_FORBIDDEN_CALL", "r5_79_ann_call")
        passed_ids.append("r5_79_path_write_read_allowlist")

        # 80: Remaining filesystem mutation methods outside scoped helpers
        for idx_u, fop in enumerate(("ren" + "ame", "ch" + "mod", "symlink_" + "to", "hardlink_" + "to", "tou" + "ch")):
            _run_synthetic_ast_probe(tmp_r6, f"p80a_{idx_u}.py", f"def f(p):\n    return p.{fop}('y')\n", "AST_FORBIDDEN_CALL", f"r5_80_uncond_call_{idx_u}")
            _run_synthetic_ast_probe(tmp_r6, f"p80b_{idx_u}.py", f"def f(p):\n    return p.{fop}\n", "AST_FORBIDDEN_ATTR", f"r5_80_uncond_attr_{idx_u}")
        for idx_sc, sop in enumerate(("un" + "link", "rm" + "dir", "mk" + "dir", "rep" + "lace")):
            _run_synthetic_ast_probe(tmp_r6, f"p80d_{idx_sc}.py", f"def f(p):\n    return p.{sop}()\n", "AST_FORBIDDEN_CALL", f"r5_80_non_os_call_{idx_sc}")
            _run_synthetic_ast_probe(tmp_r6, f"p80f_{idx_sc}.py", f"def f():\n    return os.{sop}('x')\n", "AST_FORBIDDEN_CALL", f"r5_80_os_outside_call_{idx_sc}")
        _run_synthetic_ast_probe(tmp_r6, "p80_os_write_out.py", "def f():\n    return os.write(1, b'x')\n", "AST_FORBIDDEN_CALL", "r5_80_os_write_outside")
        passed_ids.append("r5_80_fs_mutation_scoped_helpers")

        # 81-84: Defense-in-depth closures (chained attrs, nested module shadow, Py3.14 Path copy/move, internal-ID leak)
        _run_synthetic_ast_probe(tmp_r6, "p81_chained.py", "import os\ndef f():\n    return os.path.join('a', 'b')\n", "AST_FORBIDDEN_CALL", "r5_81_chained_mod_attr_call")
        _run_synthetic_ast_probe(tmp_r6, "p81_chained_sys.py", "import sys\ndef f():\n    return sys.stdout.fileno()\n", "AST_FORBIDDEN_CALL", "r5_81_chained_sys_call")
        passed_ids.append("r5_81_chained_module_attrs_blocked")

        _run_synthetic_ast_probe(tmp_r6, "p82_sys_mod.py", "import sys\ndef f():\n    return sys.modules\n", "AST_FORBIDDEN_ATTR", "r5_82_sys_modules_blocked")
        _run_synthetic_ast_probe(tmp_r6, "p82_sys_alias.py", "import sys\ndef f():\n    s = sys\n    return s\n", "AST_FORBIDDEN_CALL", "r5_82_sys_alias_blocked")
        passed_ids.append("r5_82_sys_modules_and_aliasing_blocked")

        _run_synthetic_ast_probe(tmp_r6, "p83_nested_shadow.py", "if True:\n    sum = 1\n", "AST_EXACT_Q_VIOLATION", "r5_83_nested_block_shadow_if")
        _run_synthetic_ast_probe(tmp_r6, "p83_nested_try.py", "try:\n    min = max\nexcept Exception:\n    pass\n", "AST_EXACT_Q_VIOLATION", "r5_83_nested_block_shadow_try")
        passed_ids.append("r5_83_nested_block_builtin_shadow_blocked")

        for idx_p314, m314 in enumerate(("copy_" + "into", "mo" + "ve", "move_" + "into", "lch" + "mod")):
            _run_synthetic_ast_probe(tmp_r6, f"p84_{idx_p314}.py", f"def f(p):\n    return p.{m314}('x')\n", "AST_FORBIDDEN_CALL", f"r5_84_path_{m314}")
        _run_synthetic_ast_probe(tmp_r6, "p84_path_copy.py", f"def run_r5_closure_probes():\n    return {pth_n}('a').copy('b')\n", "AST_FORBIDDEN_CALL", "r5_84_path_copy")
        _expect_gate_error(
            lambda: scan_study_hygiene(sdir, EXPECTED_STUDY_FILES, extra_check=(README_FILENAME, b"Track " + b"S" + b"230 note\n")),
            "INTERNAL_ID_LEAK",
            "r5_84_internal_id_leak",
        )
        passed_ids.append("r5_84_py314_path_copy_move_and_id_leak_blocked")

    _require(
        len(passed_ids) == EXPECTED_R5_PROBE_COUNT,
        f"Expected {EXPECTED_R5_PROBE_COUNT} R5 probes, got {len(passed_ids)}",
        code="R5_COUNT_MISMATCH",
    )
    return {
        "all_passed": True,
        "passed_count": len(passed_ids),
        "probe_ids": passed_ids,
    }


# ---------------------------------------------------------------------------
# Verdict Sealing, Validation, & CLI Entrypoint
# ---------------------------------------------------------------------------

def _seal_verdict(unsigned: dict[str, Any]) -> dict[str, Any]:
    body = {k: v for k, v in unsigned.items() if k not in ("payload_sha256", "certificate_sha256")}
    payload_sha = _sha256_bytes(canonical_json_bytes(body))
    body["payload_sha256"] = payload_sha
    cert_sha = _sha256_bytes(canonical_json_bytes(body))
    body["certificate_sha256"] = cert_sha
    return body


def build_verdict(
    *,
    spec_path: Path = SCRIPT_DIR / SPEC_FILENAME,
    outcomes_path: Path = SCRIPT_DIR / OUTCOMES_FILENAME,
    readme_path: Path = SCRIPT_DIR / README_FILENAME,
    report_path: Path = SCRIPT_DIR / REPORT_FILENAME,
    check_doc_crosschecks: bool = True,
    require_all_files: bool = True,
) -> dict[str, Any]:
    sdir = _study_dir()
    ast_hyg = scan_python_ast_and_hygiene(_script_path())
    dir_hyg = scan_study_hygiene(sdir, EXPECTED_STUDY_FILES, require_all=require_all_files)
    hygiene = {
        "ast_clean": bool(ast_hyg["ast_clean"]),
        "dir_hygiene_clean": bool(dir_hyg["dir_hygiene_clean"]),
    }

    spec, spec_sha, spec_raw = load_spec_strict_with_raw(spec_path, expected_sha=PINNED_SPEC_SHA256)
    outcomes_raw = _read_regular_bytes_nofollow(outcomes_path, max_bytes=MAX_JSON_BYTES)
    outcomes_sha = _sha256_bytes(outcomes_raw)
    outcomes = _req_dict(parse_json_bytes_strict(outcomes_raw, OUTCOMES_FILENAME), "outcomes")

    r5_probes = run_r5_closure_probes(spec, spec_sha, spec_raw=spec_raw)
    verdict = derive_verdict_from_outcomes(
        spec,
        spec_sha,
        outcomes,
        outcomes_sha,
        hygiene,
        r5_probes,
        spec_raw=spec_raw,
    )

    if check_doc_crosschecks:
        docs = {
            "README.md": read_strict_utf8_text(readme_path, max_bytes=MAX_JSON_BYTES),
            "REPORT.md": read_strict_utf8_text(report_path, max_bytes=MAX_JSON_BYTES),
        }
        doc_res = evaluate_doc_crosschecks(verdict, docs)
        for row in doc_res:
            _require(bool(row["passed"]), f"Doc cross-check failed in {row['doc']} (token={row['token']!r})", code=row["id"])
        verdict["doc_crosschecks"] = doc_res
    else:
        verdict["doc_crosschecks"] = []

    return _seal_verdict(verdict)


def validate_verdict_obj(
    verdict: dict[str, Any],
    *,
    spec_path: Path = SCRIPT_DIR / SPEC_FILENAME,
    outcomes_path: Path = SCRIPT_DIR / OUTCOMES_FILENAME,
    readme_path: Path = SCRIPT_DIR / README_FILENAME,
    report_path: Path = SCRIPT_DIR / REPORT_FILENAME,
) -> dict[str, Any]:
    _req_dict(verdict, "verdict")
    payload_sha = verdict.get("payload_sha256")
    cert_sha = verdict.get("certificate_sha256")
    _require(is_hex64(payload_sha), "Missing or malformed payload_sha256", code="VERDICT_BAD_PAYLOAD_SHA")
    _require(is_hex64(cert_sha), "Missing or malformed certificate_sha256", code="VERDICT_BAD_CERT_SHA")

    without_shas = {k: v for k, v in verdict.items() if k not in ("payload_sha256", "certificate_sha256")}
    exp_payload = _sha256_bytes(canonical_json_bytes(without_shas))
    _require(payload_sha == exp_payload, "payload_sha256 mismatch", code="VERDICT_BAD_PAYLOAD_SHA")
    with_payload = {k: v for k, v in verdict.items() if k != "certificate_sha256"}
    exp_cert = _sha256_bytes(canonical_json_bytes(with_payload))
    _require(cert_sha == exp_cert, "certificate_sha256 mismatch", code="VERDICT_BAD_CERT_SHA")

    recomputed = build_verdict(
        spec_path=spec_path,
        outcomes_path=outcomes_path,
        readme_path=readme_path,
        report_path=report_path,
        check_doc_crosschecks=True,
    )
    _require(
        _strict_json_eq(verdict, recomputed) and canonical_json_bytes(verdict) == canonical_json_bytes(recomputed),
        "On-disk verdict diverges from fresh deterministic recomputation",
        code="VERDICT_DRIFT",
    )
    return recomputed


def check_verdict_file(
    verdict_path: Path,
    *,
    spec_path: Path = SCRIPT_DIR / SPEC_FILENAME,
    outcomes_path: Path = SCRIPT_DIR / OUTCOMES_FILENAME,
    readme_path: Path = SCRIPT_DIR / README_FILENAME,
    report_path: Path = SCRIPT_DIR / REPORT_FILENAME,
) -> dict[str, Any]:
    raw = _read_regular_bytes_nofollow(verdict_path, max_bytes=MAX_JSON_BYTES)
    txt = read_strict_utf8_text(verdict_path, max_bytes=MAX_JSON_BYTES)
    loaded = parse_json_bytes_strict(raw, verdict_path.name)
    recomputed = validate_verdict_obj(
        loaded,
        spec_path=spec_path,
        outcomes_path=outcomes_path,
        readme_path=readme_path,
        report_path=report_path,
    )
    _require(txt.encode("utf-8") == pretty_json_bytes(recomputed), "Verdict JSON formatting is not canonical", code="VERDICT_FORMAT")
    return recomputed


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Offline verifier for studies/hinged-spectral-floor-collapse-audit.")
    mode = ap.add_mutually_exclusive_group(required=False)
    mode.add_argument("--check", action="store_true", help="Re-derive verdict, run R5 closure probes, cross-check docs, and verify sealed JSON.")
    mode.add_argument("--write", dest="write_verdict", action="store_true", help="Atomically write canonical hinged_anna_verdict.json.")
    mode.add_argument("--json", action="store_true", help="Print full canonical verdict JSON to stdout.")
    ap.add_argument("--spec-path", type=str, default=str(SCRIPT_DIR / SPEC_FILENAME))
    ap.add_argument("--outcomes-path", type=str, default=str(SCRIPT_DIR / OUTCOMES_FILENAME))
    ap.add_argument("--verdict-path", type=str, default=str(SCRIPT_DIR / VERDICT_FILENAME))
    ap.add_argument("--readme-path", type=str, default=str(SCRIPT_DIR / README_FILENAME))
    ap.add_argument("--report-path", type=str, default=str(SCRIPT_DIR / REPORT_FILENAME))
    args = ap.parse_args(argv)
    spec_path = _resolve_cli_path(args.spec_path)
    outcomes_path = _resolve_cli_path(args.outcomes_path)
    verdict_path = _resolve_cli_path(args.verdict_path)
    readme_path = _resolve_cli_path(args.readme_path)
    report_path = _resolve_cli_path(args.report_path)

    try:
        if args.write_verdict:
            verdict = build_verdict(
                spec_path=spec_path,
                outcomes_path=outcomes_path,
                readme_path=readme_path,
                report_path=report_path,
                check_doc_crosschecks=True,
                require_all_files=False,
            )
            _write_bytes_atomic_nofollow(verdict_path, pretty_json_bytes(verdict))
            sys.stdout.write(f"WROTE {verdict_path.name} certificate_sha256={verdict['certificate_sha256']}\n")
            return 0
        if args.json:
            verdict = build_verdict(
                spec_path=spec_path,
                outcomes_path=outcomes_path,
                readme_path=readme_path,
                report_path=report_path,
                check_doc_crosschecks=True,
            )
            sys.stdout.write(pretty_json_bytes(verdict).decode("utf-8"))
            return 0
        verdict = check_verdict_file(
            verdict_path,
            spec_path=spec_path,
            outcomes_path=outcomes_path,
            readme_path=readme_path,
            report_path=report_path,
        )
        verdict_raw = _read_regular_bytes_nofollow(verdict_path, max_bytes=MAX_JSON_BYTES)
        summary = {
            "status": "CHECK_PASS",
            "study_slug": verdict["study_slug"],
            "decision": verdict["decision"],
            "overall_pass": verdict["overall_pass"],
            "gates": {k: verdict["falsification_gates"][k]["pass"] for k in sorted(verdict["falsification_gates"])},
            "exact_q_all_passed": verdict["exact_q_proofs"]["all_passed"],
            "r5_closure_probes": verdict["r5_closure_probes"]["passed_count"],
            "doc_crosschecks": len(verdict["doc_crosschecks"]),
            "spec_sha256": verdict["spec_sha256"],
            "outcomes_sha256": verdict["outcomes_sha256"],
            "verdict_sha256": _sha256_bytes(verdict_raw),
            "payload_sha256": verdict["payload_sha256"],
            "certificate_sha256": verdict["certificate_sha256"],
        }
        sys.stdout.write(json.dumps(summary, sort_keys=True, indent=2) + "\n")
        return 0
    except GateFailureError as exc:
        sys.stderr.write(f"FAIL {exc.code}: {exc.raw_message}\n")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
