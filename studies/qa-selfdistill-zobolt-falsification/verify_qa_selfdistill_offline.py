#!/usr/bin/env python3
"""Offline CPU-only verifier for studies/qa-selfdistill-zobolt-falsification.

Combines:
  1. Pure-Z/Q (zero-float, zero-div) Fraction proofs:
     - 16x16 Had.16.3 exact orthogonality (H^T H = I_16).
     - Q-RGE2 (independent perturbations u1, u2) exact unbiasedness E[u1*u2] = u^2
       vs. Q-RGE1 (shared u1=u2) strictly positive diagonal variance bias.
     - ZO-BOLT paired-seed +/-mu minibatch-noise 1/mu^2 cancellation (Var = 0
       vs. mismatched-seed variance > 0).
  2. Deterministic offline re-derivation from recorded GPU outcomes
     (paired_outcomes.json) bound to qa_selfdistill_spec.json:
     - 24 evaluation arms (3 anchors + 7 families x 3 seeds) over 1,100 items
       (800 ARC-Easy + 300 ARC-Challenge) and WikiText-2 (exp(NLL) == PPL).
     - Deterministic 10,000-permutation paired sign-flip p-values, capture
       fractions, 2x2 loop-interaction statistics, LoopQuant algebra, and
       NVML energy telemetry validation (with UNCONTROLLED_LAPTOP_NOT_CLAIMED).
  3. Static AST backprop ban, label-isolation scanner, strict ancestor-walking
     O_NOFOLLOW I/O, strict JSON checks, and 92 adversarial R5 closure checks.
  4. Whole-token, label-keyed cross-checks enforcing that headline and table
     figures in README.md and REPORT.md match derived values, plus SHA-256
     sealed qa_selfdistill_verdict.json parity against fresh recomputation.

Distinction of verification scope:
  - Offline-replayed in CI: pure-Q proofs, paired permutation stats, derived
    metrics/gates, AST/hygiene checks, 92 R5 closure checks, doc cross-checks.
  - Recorded (not re-run without GPU/weights): forward-pass GPU measurements in
    paired_outcomes.json and live 100 Hz NVML samples.

Exit codes: 0 on PASS/WROTE/JSON, 2 on contract/tamper failure or CLI error.
"""
from __future__ import annotations

import argparse
import ast
from fractions import Fraction
import hashlib
import json
import math
import os
from pathlib import Path
import random
import re
import stat
import sys
import tempfile
import threading
import time
from typing import Any, Sequence


SCRIPT_DIR = Path(__file__).resolve().parent
SPEC_FILENAME = "qa_selfdistill_spec.json"
OUTCOMES_FILENAME = "paired_outcomes.json"
VERDICT_FILENAME = "qa_selfdistill_verdict.json"
README_FILENAME = "README.md"
REPORT_FILENAME = "REPORT.md"

SCHEMA_SPEC = "cave-expedition.qa-selfdistill-zobolt.spec.v1"
SCHEMA_OUTCOMES = "cave-expedition.qa-selfdistill-zobolt.outcomes.v1"
SCHEMA_VERDICT = "cave-expedition.qa-selfdistill-zobolt.verdict.v1"
STUDY_SLUG = "qa-selfdistill-zobolt-falsification"

PINNED_SPEC_SHA256 = "6c029051c08e65f3e823aea2c04b59bf0cfded479068ecb6d22c9af1696e1295"

QWEN2_BOS_TOKEN_ID = 151643
QWEN2_VOCAB_SIZE = 151936
QWEN2_TOTAL_PARAMS = 1_543_714_304

HAD163_ROW_NEG_MASKS = (
    0x0000, 0xAAAA, 0xCCCC, 0x6666, 0xF0F0, 0x5A5A, 0x3C3C, 0x9696,
    0xFF00, 0x17E8, 0x8B74, 0x639C, 0x2DD2, 0xC53A, 0x59A6, 0xB14E,
)

NVML_KNOWN_THROTTLE_MASK = 0x00000000000007FF
NVML_DISCLAIMER = (
    "Energy readings are not guaranteed to be consistent due to uncontrollable variables "
    "(thermal state, ambient temperature, fan curve, and dynamic power limits)."
)

MAX_JSON_BYTES = 32 * 1024 * 1024
MAX_INT_STR_DIGITS = 64

SEEDS_3 = (101, 202, 303)
ANCHOR_ARMS = ("K1_FROZEN", "K2_FROZEN", "K2_LQ_ONLY")
LABEL_FREE_FAMILIES = ("LF_QA_CHOICE_KL", "LF_QA_CHOICE_ENT", "LF_QA_CHOICE_KL_WT2")
POSITIVE_FAMILIES = ("SUP_L_ANS",)
R5_CONTROL_FAMILIES = ("R5_QA_SHUF_LABELS", "R5_NOISE_CHOICE", "R5_K1_QA_ENT")
ADAPTED_FAMILIES = (*LABEL_FREE_FAMILIES, *POSITIVE_FAMILIES, *R5_CONTROL_FAMILIES)
ADAPTED_RUNS = tuple(f"{fam}_seed{s}" for fam in ADAPTED_FAMILIES for s in SEEDS_3)
ALL_EVAL_ARMS = (*ANCHOR_ARMS, *ADAPTED_RUNS)

FAMILY_SPECS: dict[str, dict[str, Any]] = {
    "LF_QA_CHOICE_KL": {"h15_src": "lq_k2", "basis_src": "qa_lq_k2", "mode": "lf_qa_kl", "zero_task_labels": True},
    "LF_QA_CHOICE_ENT": {"h15_src": "lq_k2", "basis_src": "qa_lq_k2", "mode": "lf_qa_ent", "zero_task_labels": True},
    "LF_QA_CHOICE_KL_WT2": {"h15_src": "lq_k2", "basis_src": "qa_lq_k2", "mode": "lf_qa_kl_wt2", "zero_task_labels": True},
    "SUP_L_ANS": {"h15_src": "lq_k2", "basis_src": "sup_lq_k2", "mode": "sup_lans", "zero_task_labels": False},
    "R5_QA_SHUF_LABELS": {"h15_src": "lq_k2", "basis_src": "sup_lq_k2", "mode": "r5_shuf_lans", "zero_task_labels": False},
    "R5_NOISE_CHOICE": {"h15_src": "lq_k2", "basis_src": "qa_lq_k2", "mode": "r5_noise_choice", "zero_task_labels": True},
    "R5_K1_QA_ENT": {"h15_src": "base_k1", "basis_src": "qa_base_k1", "mode": "lf_qa_ent", "zero_task_labels": True},
}

LABEL_FREE_GUARDED_FUNCS = frozenset({
    "_load_unlabeled_arc_qa_prompts",
    "prepare_unlabeled_qa_choice_prompts",
    "build_readout_lora_specs_unlabeled_qa",
    "hoist_qa_choice_states",
    "eval_qa_choice_batch",
    "eval_qa_choice_split_chunked",
    "run_step0_diagnostics",
    "train_lf_qa_zo_arm",
})

ALLOWED_STUDY_FILES = frozenset({
    README_FILENAME,
    REPORT_FILENAME,
    "verify_qa_selfdistill_offline.py",
    "test_qa_selfdistill_r5.py",
    SPEC_FILENAME,
    VERDICT_FILENAME,
    OUTCOMES_FILENAME,
})


class StudyVerificationError(RuntimeError):
    """Fail-closed contract, gate, or tamper error."""

    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


class HygieneError(StudyVerificationError):
    """AST, leak, symlink, or file-format hygiene error."""


class BosContractError(StudyVerificationError):
    """Explicit BOS token contract violation."""


def require_ok(cond: bool, code: str, message: str, exc_cls: type[StudyVerificationError] = StudyVerificationError) -> None:
    if not cond:
        raise exc_cls(code, message)


def _require_strict_int(val: Any, label: str) -> int:
    require_ok(type(val) is int, "STRICT_INT", f"Expected strict int for {label}, got {type(val).__name__}")
    return val


def _require_strict_bool(val: Any, label: str) -> bool:
    require_ok(type(val) is bool, "STRICT_BOOL", f"Expected strict bool for {label}, got {type(val).__name__}")
    return val


def _require_finite(val: Any, label: str) -> float:
    require_ok(type(val) in (int, float), "STRICT_NUM", f"Expected numeric for {label}, got {type(val).__name__}")
    fval = float(val)
    require_ok(math.isfinite(fval), "NONFINITE_NUM", f"Non-finite value for {label}: {val!r}")
    return fval


def _require_json_finite(obj: Any, label: str = "json") -> Any:
    """Iteratively reject non-finite floats, lone surrogates, and excessive depth."""
    stack: list[tuple[Any, str, int]] = [(obj, label, 0)]
    while stack:
        cur, cur_lbl, depth = stack.pop()
        require_ok(depth <= 10_000, "JSON_DEPTH", f"JSON depth cap exceeded at {cur_lbl}")
        t = type(cur)
        if cur is None or t in (bool, int):
            continue
        if t is str:
            if any(0xD800 <= ord(ch) <= 0xDFFF for ch in cur):
                raise StudyVerificationError("JSON_SURROGATE", f"Lone surrogate in {cur_lbl}")
            continue
        if t is float:
            require_ok(math.isfinite(cur), "JSON_NONFINITE", f"Non-finite float in {cur_lbl}: {cur!r}")
            continue
        if t is list:
            for idx, item in enumerate(cur):
                stack.append((item, f"{cur_lbl}[{idx}]", depth + 1))
            continue
        if t is dict:
            for k, v in cur.items():
                require_ok(type(k) is str, "JSON_KEY_TYPE", f"Non-string JSON key in {cur_lbl}")
                if any(0xD800 <= ord(ch) <= 0xDFFF for ch in k):
                    raise StudyVerificationError("JSON_SURROGATE", f"Lone surrogate key in {cur_lbl}")
                stack.append((v, f"{cur_lbl}.{k}", depth + 1))
            continue
        raise StudyVerificationError("JSON_VALUE_TYPE", f"Unsupported JSON value type {t.__name__} in {cur_lbl}")
    return obj


def _strict_json_eq(a: Any, b: Any) -> bool:
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        if len(a) != len(b) or set(a.keys()) != set(b.keys()):
            return False
        return all(_strict_json_eq(a[k], b[k]) for k in a)
    if isinstance(a, list):
        if len(a) != len(b):
            return False
        return all(_strict_json_eq(x, y) for x, y in zip(a, b))
    if isinstance(a, float):
        if not (math.isfinite(a) and math.isfinite(b)):
            return False
        if a == 0.0 and b == 0.0:
            return math.copysign(1.0, a) == math.copysign(1.0, b)
        return a == b
    return bool(a == b)


def is_hex64(val: Any) -> bool:
    return isinstance(val, str) and len(val) == 64 and all(c in "0123456789abcdef" for c in val)


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


# ---------------------------------------------------------------------------
# Ancestor-Walking O_NOFOLLOW I/O & Strict JSON Parser
# ---------------------------------------------------------------------------

def _open_dir_nofollow(dir_path: Path) -> int:
    abs_p = dir_path.absolute()
    dir_flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    cur_fd = os.open("/", dir_flags)
    try:
        for part in abs_p.parts[1:]:
            if part in ("", "."):
                continue
            require_ok(part != "..", "UNSAFE_PATH", f"Parent segment '..' rejected in {dir_path}", HygieneError)
            nxt_fd = os.open(part, dir_flags, dir_fd=cur_fd)
            os.close(cur_fd)
            cur_fd = nxt_fd
        st = os.fstat(cur_fd)
        require_ok(stat.S_ISDIR(st.st_mode), "NOT_A_DIR", f"Expected directory: {dir_path}", HygieneError)
        return cur_fd
    except OSError as exc:
        os.close(cur_fd)
        raise HygieneError("UNSAFE_DIR", f"Unsafe directory component in {dir_path}: {exc}") from None
    except Exception:
        os.close(cur_fd)
        raise


def _open_regular_nofollow(path: Path, flags: int) -> int:
    abs_p = path.absolute()
    dir_fd = _open_dir_nofollow(abs_p.parent)
    try:
        try:
            fd = os.open(abs_p.name, flags | os.O_NOFOLLOW, 0o644, dir_fd=dir_fd)
        except OSError as exc:
            raise HygieneError("UNSAFE_FILE", f"Cannot safely open regular file {path}: {exc}") from None
        try:
            st = os.fstat(fd)
            require_ok(stat.S_ISREG(st.st_mode), "NON_REGULAR_FILE", f"Expected regular file: {path}", HygieneError)
            return fd
        except Exception:
            os.close(fd)
            raise
    finally:
        os.close(dir_fd)


def read_regular_bytes_nofollow(path: Path, *, max_bytes: int = MAX_JSON_BYTES) -> bytes:
    fd = _open_regular_nofollow(path, os.O_RDONLY)
    try:
        st = os.fstat(fd)
        require_ok(st.st_size <= max_bytes, "FILE_TOO_LARGE", f"File exceeds max_bytes ({st.st_size} > {max_bytes}): {path}")
        chunks: list[bytes] = []
        tot = 0
        while True:
            b = os.read(fd, 1 << 20)
            if not b:
                break
            tot += len(b)
            require_ok(tot <= max_bytes, "FILE_TOO_LARGE", f"Read exceeded max_bytes: {path}")
            chunks.append(b)
        return b"".join(chunks)
    finally:
        os.close(fd)


def read_strict_utf8_text(path: Path, *, max_bytes: int = MAX_JSON_BYTES) -> str:
    raw = read_regular_bytes_nofollow(path, max_bytes=max_bytes)
    require_ok(not raw.startswith(b"\xef\xbb\xbf"), "BOM_FORBIDDEN", f"UTF-8 BOM rejected in {path.name}", HygieneError)
    require_ok(b"\r" not in raw, "CRLF_FORBIDDEN", f"CR byte rejected in {path.name}", HygieneError)
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise HygieneError("INVALID_UTF8", f"Invalid UTF-8 in {path.name}: {exc}") from None


def parse_json_bytes_strict(raw: bytes, label: str) -> Any:
    require_ok(not raw.startswith(b"\xef\xbb\xbf"), "BOM_FORBIDDEN", f"UTF-8 BOM rejected in {label}", HygieneError)
    require_ok(b"\r" not in raw, "CRLF_FORBIDDEN", f"CR byte rejected in {label}", HygieneError)

    def _reject_const(tok: str) -> Any:
        raise StudyVerificationError("JSON_NONFINITE", f"Non-finite JSON token {tok!r} in {label}")

    def _bounded_int(s: str) -> int:
        digits = s[1:] if s.startswith("-") else s
        require_ok(len(digits) <= MAX_INT_STR_DIGITS, "JSON_INT_OVERFLOW", f"Integer exceeds {MAX_INT_STR_DIGITS} digits in {label}")
        return int(s)

    def _finite_float(s: str) -> float:
        require_ok(len(s) <= 512, "JSON_FLOAT_LEN", f"Float token exceeds length bound in {label}")
        val = float(s)
        require_ok(math.isfinite(val), "JSON_NONFINITE", f"Non-finite float overflow {s!r} in {label}")
        if val == 0.0:
            mantissa = s.lstrip("+-").split("e", 1)[0].split("E", 1)[0]
            require_ok(
                bool(mantissa) and all(ch in ("0", ".") for ch in mantissa) and "0" in mantissa,
                "JSON_FLOAT_UNDERFLOW",
                f"Float underflow to zero {s!r} in {label}",
            )
        return val

    def _reject_dups(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        out: dict[str, Any] = {}
        for k, v in pairs:
            require_ok(type(k) is str, "JSON_KEY_TYPE", f"Non-string JSON key in {label}")
            require_ok(k not in out, "JSON_DUP_KEY", f"Duplicate JSON key {k!r} in {label}")
            out[k] = v
        return out

    try:
        parsed = json.loads(
            raw.decode("utf-8"),
            parse_constant=_reject_const,
            parse_int=_bounded_int,
            parse_float=_finite_float,
            object_pairs_hook=_reject_dups,
        )
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise StudyVerificationError("JSON_MALFORMED", f"Malformed JSON in {label}: {exc}") from exc
    return _require_json_finite(parsed, label)


def canonical_json_bytes(obj: Any) -> bytes:
    txt = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
    raw = txt.encode("utf-8")
    require_ok(b"\r" not in raw, "CRLF_FORBIDDEN", "CR byte in canonical JSON", HygieneError)
    return raw


def pretty_json_text(obj: Any) -> str:
    txt = json.dumps(obj, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    require_ok("\r" not in txt, "CRLF_FORBIDDEN", "CR byte in pretty JSON", HygieneError)
    return txt


def atomic_write_bytes(path: Path, payload: bytes) -> None:
    require_ok(b"\r" not in payload, "CRLF_FORBIDDEN", f"Refusing CR write to {path.name}", HygieneError)
    abs_p = path.absolute()
    dir_fd = _open_dir_nofollow(abs_p.parent)
    tmp_name = f".{abs_p.name}.{os.getpid()}.{time.time_ns()}.tmp"
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW
    fd = -1
    try:
        fd = os.open(tmp_name, flags, 0o644, dir_fd=dir_fd)
        mv = memoryview(payload)
        sent = 0
        while sent < len(payload):
            n = os.write(fd, mv[sent:])
            require_ok(n > 0, "SHORT_WRITE", f"Short write to {tmp_name}")
            sent += n
        os.fsync(fd)
        os.close(fd)
        fd = -1
        os.replace(tmp_name, abs_p.name, src_dir_fd=dir_fd, dst_dir_fd=dir_fd)
        os.fsync(dir_fd)
    except Exception:
        if fd >= 0:
            os.close(fd)
        try:
            os.unlink(tmp_name, dir_fd=dir_fd)
        except OSError:
            pass
        raise
    finally:
        os.close(dir_fd)


def load_spec_strict(path: Path) -> tuple[dict[str, Any], str]:
    raw = read_regular_bytes_nofollow(path, max_bytes=2 * 1024 * 1024)
    obj = parse_json_bytes_strict(raw, path.name)
    require_ok(isinstance(obj, dict), "SPEC_TYPE", f"{path.name} root must be a JSON object")
    return obj, sha256_bytes(raw)


# ---------------------------------------------------------------------------
# AST Hygiene, Backprop Ban, Label-Isolation, & Internal-ID Scanner
# ---------------------------------------------------------------------------

def _leak_needles() -> tuple[str, ...]:
    return (
        "/" + "ho" + "me/",
        "/" + "Us" + "ers/",
        "C:" + "\\" + "Users\\",
    )


def _internal_id_patterns() -> tuple[tuple[str, re.Pattern[str]], ...]:
    # Assembled programmatically so this source never embeds internal ID literals.
    return (
        ("track_s_ref", re.compile(r"\bTrack\s+" + r"S\d+", re.IGNORECASE)),
        ("s2xx_id", re.compile(r"(?<![A-Za-z0-9])" + r"[sS]" + r"2\d\d(?![A-Za-z0-9])")),
        ("exp_q_id", re.compile(r"\bEXP-" + r"Q\w*", re.IGNORECASE)),
        ("kg_id", re.compile(r"\bKG-" + r"[1-4]\b", re.IGNORECASE)),
        ("sop_id", re.compile(r"\bSOP-" + r"\d+\b", re.IGNORECASE)),
        ("cs_id", re.compile(r"\bCS-" + r"\d+\b", re.IGNORECASE)),
        ("audit_id", re.compile(r"\bAUDIT-" + r"[A-Z0-9-]+\b")),
        ("board_seq", re.compile(r"#" + r"[45]\d{3}\b")),
        ("locked_spec_ref", re.compile(r"pre" + r"reg", re.IGNORECASE)),
        ("stage_prefix_ref", re.compile(r"STAGE" + r"[12]_", re.IGNORECASE)),
        ("council_tok", re.compile(r"\bcoun" + r"cil-[\w-]+\b", re.IGNORECASE)),
        ("probe_tok", re.compile(r"\bpro" + r"be-[\w-]+\b", re.IGNORECASE)),
        ("sibling_ref", re.compile(r"ale" + r"theia", re.IGNORECASE)),
    )


def _backprop_call_tokens() -> tuple[str, str]:
    return ("back" + "ward", "auto" + "grad")


def _lf_forbidden_tokens() -> tuple[str, ...]:
    return (
        "gold" + "_idx",
        "answer" + "Key",
        "eval" + "_tasks",
        "eval" + "_items",
        "test-" + "00000",
        "shuf" + "_labels",
    )


def validate_bos_guard(ids: Sequence[int], *, bos_id: int = QWEN2_BOS_TOKEN_ID, label: str = "seq") -> None:
    require_ok(
        bool(ids) and type(ids[0]) is int and ids[0] == bos_id,
        "BOS_CONTRACT",
        f"Missing explicit BOS token {bos_id} at index 0 in {label}",
        BosContractError,
    )


def assert_unlabeled_qa_item(item: dict[str, Any], *, label: str = "qa_item") -> None:
    """Runtime zero-label / zero-eval contract enforced inside label-free QA functions."""
    require_ok(isinstance(item, dict), "LF_ITEM_TYPE", f"Unlabeled QA item must be dict ({label})")
    forb = _lf_forbidden_tokens()
    for fk in forb:
        require_ok(fk not in item, "LF_LABEL_LEAK", f"Forbidden label/eval field {fk!r} leaked into {label}")
    for k, v in item.items():
        ks = str(k)
        for fk in forb:
            require_ok(fk not in ks, "LF_KEY_LEAK", f"Forbidden label/eval key {ks!r} leaked into {label}")
        if k in ("item_id", "suite", "split") and isinstance(v, str):
            for fk in forb:
                require_ok(fk not in v, "LF_VAL_LEAK", f"Forbidden label/eval token {fk!r} leaked in {k}={v!r} ({label})")
    require_ok(item.get("split") == "cal", "LF_NON_CAL_SPLIT", f"Non-cal split leaked into {label}: {item.get('split')!r}")
    if "options" in item:
        require_ok(isinstance(item["options"], list) and len(item["options"]) == 4, "LF_OPT_COUNT", f"Expected 4 options in {label}")


def scan_python_ast_source(raw: bytes, label: str = "source") -> dict[str, Any]:
    """Scan Python source bytes for AST defects, backprop evasion, LF leaks, bare asserts, and home leaks."""
    require_ok(b"\r" not in raw, "CRLF_FORBIDDEN", f"CR byte found in {label}", HygieneError)
    src = raw.decode("utf-8")
    tree = ast.parse(src, filename=label)

    bw_tok, ag_tok = _backprop_call_tokens()
    bw_paren = bw_tok + "("
    ag_grad = ag_tok + ".grad"
    forbidden_attrs = frozenset({
        bw_tok, ag_tok, "attrgetter", "import_module", "modules",
        "__getattribute__", "__globals__", "__builtins__", "__subclasses__",
        "__dict__", "__class__", "__base__", "__bases__", "__mro__", "__reduce__",
        "vars", "setattr", "delattr", "locals", "globals", "eval", "exec", "compile", "__import__",
    })
    forbidden_names = frozenset({
        "attrgetter", "eval", "exec", "compile", "__import__", "import_module",
        "vars", "setattr", "delattr", "locals", "globals", "dir", "breakpoint",
        "__builtins__", "__dict__",
    })
    forbidden_attr_calls = forbidden_names | forbidden_attrs
    forbidden_imports = frozenset({ag_tok, "attrgetter", "operator", "importlib", "builtins"})
    forbidden_sub_keys = (forbidden_attrs | forbidden_names | {"grad", "getattr"}) - {"eval"}
    lf_forb = _lf_forbidden_tokens()

    bare_asserts = 0
    dup_defs = 0
    backprop_calls = 0
    lf_iso_violations = 0

    def _collect_dup_defs(stmts: Sequence[ast.stmt]) -> None:
        nonlocal dup_defs
        seen_scope: set[str] = set()
        for st in stmts:
            if isinstance(st, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                if st.name in seen_scope:
                    dup_defs += 1
                seen_scope.add(st.name)
                _collect_dup_defs(st.body)
            elif isinstance(st, ast.If):
                _collect_dup_defs(st.body)
                _collect_dup_defs(st.orelse)
            elif isinstance(st, (ast.For, ast.AsyncFor, ast.While)):
                _collect_dup_defs(st.body)
                _collect_dup_defs(st.orelse)
            elif isinstance(st, (ast.With, ast.AsyncWith)):
                _collect_dup_defs(st.body)
            elif isinstance(st, ast.Try):
                _collect_dup_defs(st.body)
                for h in st.handlers:
                    _collect_dup_defs(h.body)
                _collect_dup_defs(st.orelse)
                _collect_dup_defs(st.finalbody)
            elif hasattr(ast, "TryStar") and isinstance(st, ast.TryStar):
                _collect_dup_defs(st.body)
                for h in st.handlers:
                    _collect_dup_defs(h.body)
                _collect_dup_defs(st.orelse)
                _collect_dup_defs(st.finalbody)
            elif hasattr(ast, "Match") and isinstance(st, ast.Match):
                for case in st.cases:
                    _collect_dup_defs(case.body)

    _collect_dup_defs(tree.body)

    def _target_names(tgt: ast.AST) -> set[str]:
        return {sub.id for sub in ast.walk(tgt) if isinstance(sub, ast.Name)}

    re_imported = False
    re_shadowed = False
    sys_shadowed = False
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for al in n.names:
                if al.name == "re" and al.asname is None:
                    re_imported = True
                elif al.asname == "re":
                    re_shadowed = True
                if al.asname == "sys":
                    sys_shadowed = True
        elif isinstance(n, ast.ImportFrom):
            for al in n.names:
                bound = al.asname if al.asname is not None else al.name
                if bound == "re":
                    re_shadowed = True
                if bound == "sys":
                    sys_shadowed = True
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            if n.name == "re":
                re_shadowed = True
            if n.name == "sys":
                sys_shadowed = True
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                for a in (*n.args.posonlyargs, *n.args.args, *n.args.kwonlyargs, n.args.vararg, n.args.kwarg):
                    if a is not None and a.arg == "re":
                        re_shadowed = True
                    if a is not None and a.arg == "sys":
                        sys_shadowed = True
        elif isinstance(n, ast.Assign):
            for t in n.targets:
                tn = _target_names(t)
                if "re" in tn:
                    re_shadowed = True
                if "sys" in tn:
                    sys_shadowed = True
        elif isinstance(n, ast.AnnAssign):
            tn = _target_names(n.target)
            if "re" in tn:
                re_shadowed = True
            if "sys" in tn:
                sys_shadowed = True
        elif isinstance(n, ast.NamedExpr):
            if n.target.id == "re":
                re_shadowed = True
            if n.target.id == "sys":
                sys_shadowed = True
        elif isinstance(n, (ast.For, ast.AsyncFor)):
            tn = _target_names(n.target)
            if "re" in tn:
                re_shadowed = True
            if "sys" in tn:
                sys_shadowed = True
        elif isinstance(n, (ast.With, ast.AsyncWith)):
            for it in n.items:
                if it.optional_vars is not None:
                    tn = _target_names(it.optional_vars)
                    if "re" in tn:
                        re_shadowed = True
                    if "sys" in tn:
                        sys_shadowed = True
        elif isinstance(n, ast.ExceptHandler) and n.name in ("re", "sys"):
            if n.name == "re":
                re_shadowed = True
            if n.name == "sys":
                sys_shadowed = True
    re_bound_clean = re_imported and not re_shadowed
    sys_bound_clean = not sys_shadowed

    def _const_dict(
        expr: ast.AST,
        s_env: dict[str, str],
        d_env: dict[str, dict[str, str | None]],
        _depth: int = 0,
    ) -> dict[str, str | None] | None:
        if _depth > 16:
            return None
        if isinstance(expr, ast.Name):
            got = d_env.get(expr.id)
            return dict(got) if got is not None else None
        if isinstance(expr, ast.Dict):
            out: dict[str, str | None] = {}
            found_any = False
            for kn, vn in zip(expr.keys, expr.values):
                if kn is None:
                    sub_d = _const_dict(vn, s_env, d_env, _depth + 1)
                    if sub_d is not None:
                        out.update(sub_d)
                        found_any = True
                else:
                    ks = _const_str(kn, s_env, d_env, _depth + 1)
                    if ks is not None:
                        vs = _const_str(vn, s_env, d_env, _depth + 1)
                        out[ks] = vs
                        found_any = True
            return out if found_any else None
        if isinstance(expr, ast.Call) and isinstance(expr.func, ast.Name) and expr.func.id == "dict":
            out_c: dict[str, str | None] = {}
            found_c = False
            for kw in expr.keywords:
                if kw.arg is None:
                    sub_d = _const_dict(kw.value, s_env, d_env, _depth + 1)
                    if sub_d is not None:
                        out_c.update(sub_d)
                        found_c = True
                else:
                    out_c[kw.arg] = _const_str(kw.value, s_env, d_env, _depth + 1)
                    found_c = True
            return out_c if found_c else None
        return None

    def _const_str(
        expr: ast.AST,
        s_env: dict[str, str],
        d_env: dict[str, dict[str, str | None]],
        _depth: int = 0,
    ) -> str | None:
        if _depth > 16:
            return None
        if isinstance(expr, ast.Constant) and isinstance(expr.value, str):
            return expr.value
        if isinstance(expr, ast.Name):
            return s_env.get(expr.id)
        if isinstance(expr, ast.BinOp) and isinstance(expr.op, ast.Add):
            ls = _const_str(expr.left, s_env, d_env, _depth + 1)
            rs = _const_str(expr.right, s_env, d_env, _depth + 1)
            if ls is not None and rs is not None:
                return ls + rs
        if isinstance(expr, ast.JoinedStr):
            parts: list[str] = []
            for v in expr.values:
                if isinstance(v, ast.Constant) and isinstance(v.value, str):
                    parts.append(v.value)
                elif isinstance(v, ast.FormattedValue) and v.format_spec is None and v.conversion == -1:
                    pv = _const_str(v.value, s_env, d_env, _depth + 1)
                    if pv is None:
                        return None
                    parts.append(pv)
                else:
                    return None
            return "".join(parts)
        if isinstance(expr, ast.Call) and isinstance(expr.func, ast.Attribute) and expr.func.attr == "join":
            sep = _const_str(expr.func.value, s_env, d_env, _depth + 1)
            if sep is not None and len(expr.args) == 1 and not expr.keywords and isinstance(expr.args[0], (ast.List, ast.Tuple)):
                parts_j: list[str] = []
                for el in expr.args[0].elts:
                    pe = _const_str(el, s_env, d_env, _depth + 1)
                    if pe is None:
                        return None
                    parts_j.append(pe)
                return sep.join(parts_j)
        if isinstance(expr, ast.Subscript):
            d_val = _const_dict(expr.value, s_env, d_env, _depth + 1)
            if d_val is not None:
                k_val = _const_str(expr.slice, s_env, d_env, _depth + 1)
                if k_val is not None:
                    return d_val.get(k_val)
            if isinstance(expr.value, (ast.Tuple, ast.List)) and isinstance(expr.slice, ast.Constant) and type(expr.slice.value) is int:
                idx = expr.slice.value
                if -len(expr.value.elts) <= idx < len(expr.value.elts):
                    return _const_str(expr.value.elts[idx], s_env, d_env, _depth + 1)
        return None

    def _walk_scope_nodes(stmts: Sequence[ast.stmt]) -> list[ast.AST]:
        out_nodes: list[ast.AST] = []

        def _visit(node: ast.AST) -> None:
            out_nodes.append(node)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                return
            for ch in ast.iter_child_nodes(node):
                _visit(ch)

        for st in stmts:
            _visit(st)
        return out_nodes

    def _build_scope_envs(
        stmts: Sequence[ast.stmt],
        base_str: dict[str, str],
        base_dict: dict[str, dict[str, str | None]],
    ) -> tuple[dict[str, str], dict[str, dict[str, str | None]], list[ast.AST]]:
        s_env = dict(base_str)
        d_env = {k: dict(v) for k, v in base_dict.items()}
        scope_nodes = _walk_scope_nodes(stmts)
        for _ in range(6):
            next_s = dict(base_str)
            next_d = {k: dict(v) for k, v in base_dict.items()}
            for node in scope_nodes:
                cur_s = {**s_env, **next_s}
                cur_d = {**d_env, **next_d}
                if isinstance(node, ast.Assign) and len(node.targets) == 1:
                    tgt = node.targets[0]
                    if isinstance(tgt, ast.Name):
                        sv = _const_str(node.value, cur_s, cur_d)
                        if sv is not None:
                            next_s[tgt.id] = sv
                        dv = _const_dict(node.value, cur_s, cur_d)
                        if dv is not None:
                            next_d[tgt.id] = dv
                    elif isinstance(tgt, ast.Subscript) and isinstance(tgt.value, ast.Name):
                        ks = _const_str(tgt.slice, cur_s, cur_d)
                        if ks is not None:
                            vs = _const_str(node.value, cur_s, cur_d)
                            upd_d = dict(cur_d.get(tgt.value.id, {}))
                            upd_d[ks] = vs
                            next_d[tgt.value.id] = upd_d
                elif isinstance(node, ast.AugAssign) and isinstance(node.target, ast.Name) and isinstance(node.op, ast.Add):
                    prev_s = cur_s.get(node.target.id)
                    add_s = _const_str(node.value, cur_s, cur_d)
                    if prev_s is not None and add_s is not None:
                        next_s[node.target.id] = prev_s + add_s
                elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) and node.value is not None:
                    sv = _const_str(node.value, cur_s, cur_d)
                    if sv is not None:
                        next_s[node.target.id] = sv
                    dv = _const_dict(node.value, cur_s, cur_d)
                    if dv is not None:
                        next_d[node.target.id] = dv
                elif isinstance(node, ast.NamedExpr):
                    sv = _const_str(node.value, cur_s, cur_d)
                    if sv is not None:
                        next_s[node.target.id] = sv
                    dv = _const_dict(node.value, cur_s, cur_d)
                    if dv is not None:
                        next_d[node.target.id] = dv
            if next_s == s_env and next_d == d_env:
                break
            s_env, d_env = next_s, next_d
        return s_env, d_env, scope_nodes

    def _is_safe_getattr_attr(attr_s: str | None) -> bool:
        return (
            attr_s is not None
            and attr_s not in forbidden_attrs
            and attr_s not in forbidden_names
            and attr_s not in ("grad", "getattr", "modules")
            and bw_tok not in attr_s
            and ag_tok not in attr_s
        )

    def _is_forbidden_sub_key(key_s: str | None) -> bool:
        return (
            key_s is not None
            and (
                key_s in forbidden_sub_keys
                or bw_tok in key_s
                or key_s == ag_tok
                or ag_tok in key_s.split(".")
            )
        )

    def _scan_scope_stmts(
        stmts: Sequence[ast.stmt],
        base_str: dict[str, str],
        base_dict: dict[str, dict[str, str | None]],
        *,
        in_lf_guarded: bool = False,
        fn_args: ast.arguments | None = None,
    ) -> None:
        nonlocal bare_asserts, backprop_calls, lf_iso_violations
        s_env, d_env, scope_nodes = _build_scope_envs(stmts, base_str, base_dict)

        safe_getattr_nodes: set[int] = set()
        safe_sys_name_nodes: set[int] = set()
        safe_re_compile_nodes: set[int] = set()
        for node in scope_nodes:
            if isinstance(node, ast.Call):
                fn = node.func
                if isinstance(fn, ast.Name) and fn.id == "getattr" and len(node.args) >= 2:
                    attr_s = _const_str(node.args[1], s_env, d_env)
                    if _is_safe_getattr_attr(attr_s):
                        safe_getattr_nodes.add(id(fn))
            elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
                if node.value.id == "sys" and sys_bound_clean and node.attr in ("stdout", "stderr"):
                    safe_sys_name_nodes.add(id(node.value))
                elif node.value.id == "re" and re_bound_clean and node.attr == "compile":
                    safe_re_compile_nodes.add(id(node))

        if in_lf_guarded:
            if fn_args is not None:
                for a in (*fn_args.posonlyargs, *fn_args.args, *fn_args.kwonlyargs, fn_args.vararg, fn_args.kwarg):
                    if a is not None and any(ft in a.arg for ft in lf_forb):
                        lf_iso_violations += 1
            for sub in scope_nodes:
                if isinstance(sub, ast.Constant) and isinstance(sub.value, str):
                    if any(ft in sub.value for ft in lf_forb):
                        lf_iso_violations += 1
                elif isinstance(sub, ast.Name):
                    if any(ft in sub.id for ft in lf_forb):
                        lf_iso_violations += 1
                    sv_n = s_env.get(sub.id)
                    if sv_n is not None and any(ft in sv_n for ft in lf_forb):
                        lf_iso_violations += 1
                    dv_n = d_env.get(sub.id)
                    if dv_n is not None and any(
                        any(ft in dk for ft in lf_forb) or (dv is not None and any(ft in dv for ft in lf_forb))
                        for dk, dv in dv_n.items()
                    ):
                        lf_iso_violations += 1
                elif isinstance(sub, ast.Attribute):
                    if any(ft in sub.attr for ft in lf_forb):
                        lf_iso_violations += 1
                elif isinstance(sub, ast.keyword):
                    if sub.arg is not None and any(ft in sub.arg for ft in lf_forb):
                        lf_iso_violations += 1
                elif isinstance(sub, (ast.BinOp, ast.JoinedStr, ast.Call, ast.Subscript)):
                    if isinstance(sub, ast.Subscript):
                        sl_s = _const_str(sub.slice, s_env, d_env)
                        if sl_s is not None and any(ft in sl_s for ft in lf_forb):
                            lf_iso_violations += 1
                    expr_s = _const_str(sub, s_env, d_env)
                    if expr_s is not None and any(ft in expr_s for ft in lf_forb):
                        lf_iso_violations += 1
                if isinstance(sub, (ast.Dict, ast.Call)):
                    d_val = _const_dict(sub, s_env, d_env)
                    if d_val is not None:
                        for dk, dv in d_val.items():
                            if any(ft in dk for ft in lf_forb) or (dv is not None and any(ft in dv for ft in lf_forb)):
                                lf_iso_violations += 1

        for node in scope_nodes:
            if isinstance(node, ast.Assert):
                bare_asserts += 1
            elif isinstance(node, ast.Attribute):
                if id(node) in safe_re_compile_nodes:
                    pass
                elif isinstance(node.value, ast.Name) and node.value.id == "sys":
                    if not (sys_bound_clean and node.attr in ("stdout", "stderr")):
                        backprop_calls += 1
                elif node.attr in forbidden_attrs:
                    backprop_calls += 1
                elif node.attr == "grad":
                    if isinstance(node.value, ast.Attribute) and node.value.attr == ag_tok:
                        backprop_calls += 1
                    elif isinstance(node.value, ast.Name) and node.value.id == ag_tok:
                        backprop_calls += 1
            elif isinstance(node, ast.Import):
                for al in node.names:
                    parts = al.name.split(".")
                    if ag_tok in parts or any(p in forbidden_imports for p in parts):
                        backprop_calls += 1
                    elif al.name == "sys":
                        if al.asname is not None:
                            backprop_calls += 1
                    elif "sys" in parts:
                        backprop_calls += 1
            elif isinstance(node, ast.ImportFrom):
                mod_parts = node.module.split(".") if node.module else []
                if ag_tok in mod_parts or any(p in forbidden_imports for p in mod_parts) or "sys" in mod_parts:
                    backprop_calls += 1
                for al in node.names:
                    if al.name in forbidden_imports or ag_tok in al.name or al.name == "sys":
                        backprop_calls += 1
            elif isinstance(node, ast.Subscript):
                sub_s = _const_str(node.slice, s_env, d_env)
                if _is_forbidden_sub_key(sub_s):
                    backprop_calls += 1
            elif isinstance(node, ast.Dict):
                d_val = _const_dict(node, s_env, d_env)
                if d_val is not None:
                    for dk in d_val:
                        if _is_forbidden_sub_key(dk):
                            backprop_calls += 1
            elif isinstance(node, ast.Call):
                fn = node.func
                if isinstance(fn, ast.Attribute) and id(fn) in safe_re_compile_nodes:
                    pass
                elif isinstance(fn, ast.Name) and fn.id in forbidden_names:
                    backprop_calls += 1
                elif isinstance(fn, ast.Attribute) and fn.attr in forbidden_attr_calls:
                    backprop_calls += 1
                elif isinstance(fn, ast.Subscript):
                    sub_fn_s = _const_str(fn.slice, s_env, d_env)
                    if sub_fn_s == "eval" or _is_forbidden_sub_key(sub_fn_s):
                        backprop_calls += 1
                elif isinstance(fn, ast.Attribute) and fn.attr == "get" and node.args:
                    get_k = _const_str(node.args[0], s_env, d_env)
                    if _is_forbidden_sub_key(get_k):
                        backprop_calls += 1
                elif (isinstance(fn, ast.Name) and fn.id == "getattr") or (isinstance(fn, ast.Attribute) and fn.attr == "getattr"):
                    attr_s = _const_str(node.args[1], s_env, d_env) if len(node.args) >= 2 else None
                    if not _is_safe_getattr_attr(attr_s):
                        backprop_calls += 1
                elif isinstance(fn, ast.Call) and isinstance(fn.func, ast.Name) and fn.func.id == "getattr":
                    attr_s = _const_str(fn.args[1], s_env, d_env) if len(fn.args) >= 2 else None
                    if not _is_safe_getattr_attr(attr_s):
                        backprop_calls += 1
                for kw in node.keywords:
                    if kw.arg is None:
                        kw_d = _const_dict(kw.value, s_env, d_env)
                        if kw_d is not None and any(_is_forbidden_sub_key(dk) for dk in kw_d):
                            backprop_calls += 1
            elif isinstance(node, ast.Name):
                if node.id in forbidden_names:
                    backprop_calls += 1
                elif node.id == "getattr" and id(node) not in safe_getattr_nodes:
                    backprop_calls += 1
                elif node.id == "sys" and id(node) not in safe_sys_name_nodes:
                    backprop_calls += 1

        for node in scope_nodes:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                _scan_scope_stmts(
                    node.body,
                    s_env,
                    d_env,
                    in_lf_guarded=(in_lf_guarded or node.name in LABEL_FREE_GUARDED_FUNCS),
                    fn_args=node.args,
                )
            elif isinstance(node, ast.ClassDef):
                _scan_scope_stmts(node.body, s_env, d_env, in_lf_guarded=in_lf_guarded)

    _scan_scope_stmts(tree.body, {}, {}, in_lf_guarded=False)

    bw_re = re.compile(r"\b" + bw_tok + r"\s*\(")
    raw_backprop_hits = len(bw_re.findall(src)) + src.count(ag_grad) + src.count(bw_paren)
    home_leaks = sum(src.count(nd) for nd in _leak_needles())

    return {
        "bare_assert_count": bare_asserts,
        "ast_dup_def_count": dup_defs,
        "backprop_ast_calls": backprop_calls,
        "backprop_raw_hits": raw_backprop_hits,
        "lf_isolation_ast_violations": lf_iso_violations,
        "python_home_leaks": home_leaks,
        "python_cr_bytes": raw.count(b"\r"),
    }


def scan_python_ast_and_hygiene(py_path: Path) -> dict[str, Any]:
    raw = read_regular_bytes_nofollow(py_path, max_bytes=4 * 1024 * 1024)
    res = scan_python_ast_source(raw, label=py_path.name)
    require_ok(res["bare_assert_count"] == 0, "BARE_ASSERT", f"Bare asserts detected: {res['bare_assert_count']}", HygieneError)
    require_ok(res["lf_isolation_ast_violations"] == 0, "LF_AST_LEAK", f"Label-free AST isolation violations: {res['lf_isolation_ast_violations']}", HygieneError)
    require_ok(res["ast_dup_def_count"] == 0, "AST_DUP_DEF", f"Duplicate defs detected: {res['ast_dup_def_count']}", HygieneError)
    require_ok(res["backprop_ast_calls"] == 0, "BACKPROP_AST", f"Backprop AST calls: {res['backprop_ast_calls']}", HygieneError)
    require_ok(res["backprop_raw_hits"] == 0, "BACKPROP_RAW", f"Backprop raw hits: {res['backprop_raw_hits']}", HygieneError)
    require_ok(res["python_home_leaks"] == 0, "HOME_LEAK", f"Home path leaks in {py_path.name}", HygieneError)
    return res


def scan_study_hygiene(sdir: Path, *, check_unlisted: bool = True) -> dict[str, Any]:
    needles = _leak_needles()
    id_pats = _internal_id_patterns()
    cr_files = 0
    leak_hits = 0
    internal_id_hits = 0
    pycache_dirs = 0
    weight_files = 0
    unlisted_files: list[str] = []
    banned_exts = (".pt", ".pth", ".bin", ".safetensors", ".slqw", ".slgb", ".gguf", ".npy", ".npz", ".pkl")

    for root_str, dirnames, filenames in os.walk(sdir, topdown=True, followlinks=False):
        root_p = Path(root_str)
        kept_dirs: list[str] = []
        for dname in sorted(dirnames):
            dp = root_p / dname
            require_ok(not dp.is_symlink(), "SYMLINK_FORBIDDEN", f"Symlink directory rejected: {dp}", HygieneError)
            if dname.lower() == "__pycache__":
                pycache_dirs += 1
                continue
            if check_unlisted:
                unlisted_files.append(str(dp.relative_to(sdir)))
            kept_dirs.append(dname)
        dirnames[:] = kept_dirs

        for fname in sorted(filenames):
            fp = root_p / fname
            require_ok(not fp.is_symlink(), "SYMLINK_FORBIDDEN", f"Symlink file rejected: {fp}", HygieneError)
            lower = fname.lower()
            if lower.endswith((".pyc", ".pyo")):
                pycache_dirs += 1
                continue
            if lower.endswith(banned_exts):
                weight_files += 1
            rel = str(fp.relative_to(sdir))
            if check_unlisted and (root_p != sdir or fname not in ALLOWED_STUDY_FILES):
                unlisted_files.append(rel)
            raw = read_regular_bytes_nofollow(fp, max_bytes=MAX_JSON_BYTES)
            require_ok(not raw.startswith(b"\x7fELF"), "ELF_FORBIDDEN", f"ELF binary rejected: {rel}", HygieneError)
            if b"\r" in raw:
                cr_files += 1
            if fp.suffix.lower() in (".py", ".md", ".json", ".txt", ".yaml", ".yml", ".toml"):
                txt = raw.decode("utf-8")
                for nd in needles:
                    leak_hits += txt.count(nd)
                for _id_lbl, pat in id_pats:
                    internal_id_hits += len(pat.findall(txt))

    res = {
        "study_cr_files": cr_files,
        "study_home_leaks": leak_hits,
        "internal_id_hits": internal_id_hits,
        "pycache_count": pycache_dirs,
        "weight_file_count": weight_files,
        "unlisted_file_count": len(unlisted_files),
    }
    require_ok(cr_files == 0, "CRLF_FORBIDDEN", f"CRLF files detected in study: {cr_files}", HygieneError)
    require_ok(leak_hits == 0, "HOME_LEAK", f"Home path leaks detected in study: {leak_hits}", HygieneError)
    require_ok(internal_id_hits == 0, "INTERNAL_ID_LEAK", f"Internal ID hits detected in study: {internal_id_hits}", HygieneError)
    require_ok(pycache_dirs == 0, "PYCACHE_FORBIDDEN", f"Pycache detected in study: {pycache_dirs}", HygieneError)
    require_ok(weight_files == 0, "WEIGHTS_FORBIDDEN", f"Weight files detected in study: {weight_files}", HygieneError)
    if check_unlisted:
        require_ok(not unlisted_files, "UNLISTED_FILES", f"Unlisted files in study dir: {unlisted_files}", HygieneError)
    return res


# ---------------------------------------------------------------------------
# Pure-Z/Q (Exact Fraction, Zero-Float, Zero-Div) Mathematical Proofs
# ---------------------------------------------------------------------------

def qdiv(num: Fraction, den: Fraction) -> Fraction:
    require_ok(den != 0, "ZERO_DIVISION", "Exact rational division by zero")
    return Fraction(num.numerator * den.denominator, num.denominator * den.numerator)


def had163_matrix_q() -> list[list[Fraction]]:
    rows: list[list[Fraction]] = []
    for mask in HAD163_ROW_NEG_MASKS:
        rows.append([Fraction(-1 if ((mask >> j) & 1) else 1, 4) for j in range(16)])
    return rows


def prove_had163_ortho_exact_q() -> dict[str, Any]:
    h = had163_matrix_q()
    off_max = Fraction(0)
    diag_ok = True
    for i in range(16):
        for j in range(16):
            dot = sum((h[k][i] * h[k][j] for k in range(16)), Fraction(0))
            if i == j:
                if dot != Fraction(1, 1):
                    diag_ok = False
            else:
                if abs(dot) > off_max:
                    off_max = abs(dot)
    passed = diag_ok and (off_max == Fraction(0))
    require_ok(passed, "EXACT_Q_HAD163", "Exact Q Had16_3 orthogonality failed")
    return {"exact_ortho": passed, "max_off_diag": str(off_max), "dim": 16}


def _sr_outcomes_q(val: Fraction, delta: Fraction, qmax: int) -> list[tuple[Fraction, Fraction]]:
    q_f = qdiv(val, delta)
    fl = q_f.numerator // q_f.denominator
    frac = q_f - fl
    lo = max(-qmax, min(qmax, fl))
    hi = max(-qmax, min(qmax, fl + 1))
    out: list[tuple[Fraction, Fraction]] = []
    if frac < 1:
        out.append((Fraction(lo) * delta, Fraction(1) - frac))
    if frac > 0:
        out.append((Fraction(hi) * delta, frac))
    return out


def prove_quzo_qrge_bias_exact_q() -> dict[str, Any]:
    """Exact Fraction proof: Q-RGE2 (independent seeds u1, u2) is strictly unbiased E[u1*u2]=u^2
    while Q-RGE1 (same seed u1=u2) has strictly positive variance bias E[u1^2] > u^2."""
    qmax = 7
    u_vec = [Fraction(3, 5), Fraction(-1, 3), Fraction(7, 10), Fraction(-2, 7)]
    max_abs = max(abs(x) for x in u_vec)
    delta = qdiv(max_abs, Fraction(qmax))

    qrge1_bias_sum = Fraction(0)
    qrge2_bias_sum = Fraction(0)
    for u in u_vec:
        outs = _sr_outcomes_q(u, delta, qmax)
        e_u1 = sum((v * p for v, p in outs), Fraction(0))
        e_u1_sq = sum(((v * v) * p for v, p in outs), Fraction(0))
        e_u1_u2 = sum(((v1 * v2) * (p1 * p2) for v1, p1 in outs for v2, p2 in outs), Fraction(0))
        require_ok(e_u1 == u, "EXACT_Q_SR_BIAS", f"SR unbiasedness violated: {e_u1} != {u}")
        require_ok(e_u1_u2 == u * u, "EXACT_Q_QRGE2_BIAS", f"Q-RGE2 unbiasedness violated: {e_u1_u2} != {u * u}")
        qrge1_bias_sum += (e_u1_sq - u * u)
        qrge2_bias_sum += abs(e_u1_u2 - u * u)

    passed = (qrge2_bias_sum == Fraction(0)) and (qrge1_bias_sum > Fraction(0))
    require_ok(passed, "EXACT_Q_QRGE", "Exact Q Q-RGE2 vs Q-RGE1 proof failed")
    return {
        "qrge2_exact_unbiased": qrge2_bias_sum == Fraction(0),
        "qrge2_bias_sum_q": str(qrge2_bias_sum),
        "qrge1_bias_sum_q": str(qrge1_bias_sum),
        "qrge1_strictly_biased": qrge1_bias_sum > Fraction(0),
    }


def prove_zobolt_inv_mu2_cancellation_exact_q() -> dict[str, Any]:
    """Exact Fraction proof: paired-seed +/-mu evaluation cancels 1/mu^2 minibatch noise exactly."""
    mu = Fraction(1, 50)
    two_mu = Fraction(2, 1) * mu
    true_slope = Fraction(3, 4)
    noise_vals = [Fraction(-1, 2), Fraction(1, 2)]

    matched_ests = [qdiv((true_slope * mu + eps) - (-true_slope * mu + eps), two_mu) for eps in noise_vals]
    mismatched_ests = [
        qdiv((true_slope * mu + e1) - (-true_slope * mu + e2), two_mu)
        for e1 in noise_vals for e2 in noise_vals
    ]

    m_matched = qdiv(sum(matched_ests, Fraction(0)), Fraction(len(matched_ests)))
    var_matched = qdiv(sum(((x - m_matched) ** 2 for x in matched_ests), Fraction(0)), Fraction(len(matched_ests)))
    m_mis = qdiv(sum(mismatched_ests, Fraction(0)), Fraction(len(mismatched_ests)))
    var_mis = qdiv(sum(((x - m_mis) ** 2 for x in mismatched_ests), Fraction(0)), Fraction(len(mismatched_ests)))

    passed = (var_matched == Fraction(0)) and (var_mis > Fraction(0)) and (m_matched == true_slope)
    require_ok(passed, "EXACT_Q_ZOBOLT", "Exact Q ZO-BOLT 1/mu^2 cancellation proof failed")
    return {
        "matched_var_zero": var_matched == Fraction(0),
        "var_matched_q": str(var_matched),
        "var_mismatched_q": str(var_mis),
        "true_slope_q": str(true_slope),
    }


# ---------------------------------------------------------------------------
# Thread-Safe NVML Shutdown Guard & Telemetry Consistency Validation
# ---------------------------------------------------------------------------

class NvmlEnergyMonitor:
    """Thread-safe NVML monitor model verifying Lock + retry join + pre-shutdown thread-stop invariant."""

    def __init__(
        self,
        device_index: int = 0,
        sample_hz: float = 100.0,
        *,
        known_throttle_mask: int = NVML_KNOWN_THROTTLE_MASK,
        min_samples: int = 10,
        min_hz: float = 50.0,
        join_timeout_s: float = 2.0,
    ) -> None:
        self.device_index = int(device_index)
        self.sample_hz = float(sample_hz)
        self.known_throttle_mask = int(known_throttle_mask)
        self.min_samples = int(min_samples)
        self.min_hz = float(min_hz)
        self.join_timeout_s = float(join_timeout_s)
        self._lock = threading.Lock()
        self.samples_mw: list[int] = []
        self.temps_c: list[int] = []
        self.throttle_or_mask: int = 0
        self.power_getter_fails: int = 0
        self.temp_getter_fails: int = 0
        self.throttle_getter_fails: int = 0
        self.t_start: float | None = None
        self.t_end: float | None = None
        self._stop = False
        self._thread: Any = None
        self._lib: Any = None
        self._exited = False
        self._thread_stopped = False
        self._shutdown_ok = False
        self._nvml_inited = False

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self._stop = True
        if self._thread is not None:
            self._thread.join(timeout=self.join_timeout_s)
            if self._thread.is_alive():
                retry_t = min(3.0, max(0.05, self.join_timeout_s * 1.5))
                self._thread.join(timeout=retry_t)
        stopped = self._thread is None or not self._thread.is_alive()
        shutdown_ok = True
        if self._nvml_inited and self._lib is not None:
            if stopped:
                try:
                    self._lib.nvmlShutdown()
                    self._nvml_inited = False
                except Exception:
                    shutdown_ok = False
            else:
                shutdown_ok = False
        with self._lock:
            self.t_end = time.monotonic()
            self._thread_stopped = stopped
            self._shutdown_ok = shutdown_ok
            self._exited = True

    def summary(self, tokens: int) -> dict[str, Any]:
        with self._lock:
            require_ok(self._exited, "NVML_PRE_EXIT", "NvmlEnergyMonitor.summary() must run strictly AFTER __exit__")
            require_ok(self.t_start is not None and self.t_end is not None, "NVML_TIMESTAMPS", "Missing NVML timestamps")
            stopped_now = bool(self._thread_stopped and (self._thread is None or not self._thread.is_alive()))
            shutdown_ok = bool(self._shutdown_ok and not self._nvml_inited)
            dur = max(1e-6, float(self.t_end - self.t_start))
            n_samp = len(self.samples_mw)
            require_ok(n_samp >= 1, "NVML_EMPTY", "Zero NVML samples captured")
            avg_w = (sum(self.samples_mw) / float(n_samp)) * 1e-3
            peak_t = float(max(self.temps_c) if self.temps_c else 0.0)
            mean_t = float(sum(self.temps_c) / float(len(self.temps_c)) if self.temps_c else 0.0)
            th_mask = int(self.throttle_or_mask)
            p_fails = int(self.power_getter_fails)
            t_fails = int(self.temp_getter_fails)
            th_fails = int(self.throttle_getter_fails)
        energy_j = avg_w * dur
        tok = max(1, int(tokens))
        hz = float(n_samp) / dur
        unknown_th = int(th_mask & (~self.known_throttle_mask))
        telemetry_complete = (
            stopped_now
            and shutdown_ok
            and p_fails == 0
            and t_fails == 0
            and th_fails == 0
            and unknown_th == 0
            and n_samp >= self.min_samples
            and hz >= self.min_hz
            and avg_w > 0.0
            and energy_j > 0.0
        )
        return {
            "provenance_tag": "UNCONTROLLED_LAPTOP_NOT_CLAIMED",
            "disclaimer": NVML_DISCLAIMER,
            "duration_s": dur,
            "tokens_processed": tok,
            "nvml_samples": n_samp,
            "nvml_hz": hz,
            "nvml_avg_power_w": avg_w,
            "energy_j_total": energy_j,
            "energy_j_per_tok": energy_j / float(tok),
            "energy_tok_per_j": float(tok) / max(energy_j, 1e-12),
            "energy_wh_run": energy_j / 3600.0,
            "gpu_temp_c": peak_t,
            "gpu_temp_mean_c": mean_t,
            "throttle_reasons_mask": th_mask,
            "unknown_throttle_bits": unknown_th,
            "power_getter_fails": p_fails,
            "temp_getter_fails": t_fails,
            "throttle_getter_fails": th_fails,
            "telemetry_complete": telemetry_complete,
        }


def validate_nvml_telemetry(
    nvml: dict[str, Any],
    spec: dict[str, Any],
    expected_tokens: int,
    *,
    min_tokens: int = 1,
) -> dict[str, Any]:
    req_keys = (
        "provenance_tag", "disclaimer", "duration_s", "tokens_processed",
        "nvml_samples", "nvml_hz", "nvml_avg_power_w", "energy_j_total",
        "energy_j_per_tok", "energy_tok_per_j", "energy_wh_run",
        "gpu_temp_c", "gpu_temp_mean_c", "throttle_reasons_mask",
        "unknown_throttle_bits", "power_getter_fails", "temp_getter_fails",
        "throttle_getter_fails", "telemetry_complete",
    )
    missing = [k for k in req_keys if k not in nvml]
    if missing:
        return {"pass": False, "reason": f"missing_keys:{','.join(missing)}"}

    anc = spec["immutable_anchors"]
    try:
        dur = _require_finite(nvml["duration_s"], "nvml.duration_s")
        tok = _require_strict_int(nvml["tokens_processed"], "nvml.tokens_processed")
        n_samp = _require_strict_int(nvml["nvml_samples"], "nvml.nvml_samples")
        hz = _require_finite(nvml["nvml_hz"], "nvml.nvml_hz")
        avg_w = _require_finite(nvml["nvml_avg_power_w"], "nvml.nvml_avg_power_w")
        ej = _require_finite(nvml["energy_j_total"], "nvml.energy_j_total")
        j_per_tok = _require_finite(nvml["energy_j_per_tok"], "nvml.energy_j_per_tok")
        tok_per_j = _require_finite(nvml["energy_tok_per_j"], "nvml.energy_tok_per_j")
        wh = _require_finite(nvml["energy_wh_run"], "nvml.energy_wh_run")
        temp_peak = _require_finite(nvml["gpu_temp_c"], "nvml.gpu_temp_c")
        temp_mean = _require_finite(nvml["gpu_temp_mean_c"], "nvml.gpu_temp_mean_c")
        th_mask = _require_strict_int(nvml["throttle_reasons_mask"], "nvml.throttle_reasons_mask")
        unk_th = _require_strict_int(nvml["unknown_throttle_bits"], "nvml.unknown_throttle_bits")
        p_fails = _require_strict_int(nvml["power_getter_fails"], "nvml.power_getter_fails")
        t_fails = _require_strict_int(nvml["temp_getter_fails"], "nvml.temp_getter_fails")
        th_fails = _require_strict_int(nvml["throttle_getter_fails"], "nvml.throttle_getter_fails")
        t_comp = _require_strict_bool(nvml["telemetry_complete"], "nvml.telemetry_complete")
    except StudyVerificationError as exc:
        return {"pass": False, "reason": str(exc)}

    known_mask = _require_strict_int(anc["nvml_known_throttle_mask"], "anc.nvml_known_throttle_mask")
    min_hz = _require_finite(anc["nvml_min_hz"], "anc.nvml_min_hz")
    recomputed_unk = int(th_mask & (~known_mask))
    checks = {
        "provenance_tag_ok": nvml["provenance_tag"] == str(anc["energy_power_status"]),
        "disclaimer_exact": nvml["disclaimer"] == NVML_DISCLAIMER,
        "duration_pos": 0.0 < dur <= 86400.0,
        "tokens_match_runtime": tok == expected_tokens and tok >= max(1, int(min_tokens)),
        "samples_ge_min": n_samp >= int(anc["nvml_min_samples"]),
        "hz_ge_min": min_hz <= hz <= 500.0 and abs(hz - float(n_samp) / max(dur, 1e-9)) <= 1e-4 * max(hz, 1.0),
        "power_pos": 1.0 <= avg_w <= 600.0,
        "temp_in_bounds": 0.0 < temp_mean <= temp_peak <= 115.0,
        "energy_j_consistent": ej > 0.0 and abs(ej - avg_w * dur) <= 1e-4 * max(ej, 1.0),
        "j_per_tok_consistent": j_per_tok > 0.0 and abs(j_per_tok - ej / float(max(tok, 1))) <= 1e-5 * max(j_per_tok, 1e-9),
        "tok_per_j_consistent": tok_per_j > 0.0 and abs(tok_per_j - float(tok) / max(ej, 1e-12)) <= 1e-4 * max(tok_per_j, 1.0),
        "wh_consistent": wh > 0.0 and abs(wh - ej / 3600.0) <= 1e-5 * max(wh, 1e-9),
        "getters_zero_fails": p_fails == 0 and t_fails == 0 and th_fails == 0,
        "throttle_bits_known": unk_th == 0 and recomputed_unk == 0,
        "telemetry_complete_flag": t_comp is True,
    }
    return {"pass": all(checks.values()), "checks": checks}


# ---------------------------------------------------------------------------
# Pure-Stdlib Paired Permutation Tests & Outcome Aggregation
# ---------------------------------------------------------------------------

def paired_sign_flip_p(
    vals_better: Sequence[float],
    vals_worse: Sequence[float],
    *,
    seed: int,
    n_perm: int = 10000,
) -> dict[str, Any]:
    require_ok(len(vals_better) == len(vals_worse) and len(vals_better) >= 4, "PERM_LEN", "Need >=4 paired values")
    diffs = [float(a) - float(b) for a, b in zip(vals_better, vals_worse)]
    return paired_sign_flip_diffs_p(diffs, seed=seed, n_perm=n_perm)


def paired_sign_flip_diffs_p(
    diffs: Sequence[float],
    *,
    seed: int,
    n_perm: int = 10000,
) -> dict[str, Any]:
    n = len(diffs)
    require_ok(n >= 4, "PERM_LEN", "Need >=4 paired diffs")
    d_list = [float(x) for x in diffs]
    obs = math.fsum(d_list) / float(n)
    nonzero = [d for d in d_list if d != 0.0]
    gains = sum(1 for d in d_list if d > 0.0)
    losses = sum(1 for d in d_list if d < 0.0)
    if not nonzero:
        return {"n": n, "mean_delta": obs, "gains": gains, "losses": losses, "p_one_sided": 1.0}
    rng = random.Random(int(seed))
    getrandbits = rng.getrandbits
    ge_cnt = 0
    obs_thresh = obs * float(n) - 1e-12
    for _ in range(int(n_perm)):
        s = 0.0
        for d in nonzero:
            s += d if (getrandbits(1) == 1) else -d
        if s >= obs_thresh:
            ge_cnt += 1
    p_val = float(ge_cnt + 1) / float(int(n_perm) + 1)
    return {
        "n": n,
        "mean_delta": _require_finite(obs, "mean_delta"),
        "gains": gains,
        "losses": losses,
        "p_one_sided": _require_finite(p_val, "p_one_sided"),
    }


def _mean_std(vals: Sequence[float]) -> dict[str, float]:
    n = len(vals)
    require_ok(n >= 1, "EMPTY_STATS", "Empty mean_std input")
    m = math.fsum(vals) / float(n)
    if n >= 2:
        var = math.fsum((x - m) ** 2 for x in vals) / float(n - 1)
        sd = math.sqrt(max(var, 0.0))
    else:
        sd = 0.0
    return {
        "mean": _require_finite(m, "mean"),
        "std": _require_finite(sd, "std"),
        "min": _require_finite(min(vals), "min"),
        "max": _require_finite(max(vals), "max"),
    }


def _extract_suite_vec(arm_d: dict[str, Any], suites: Sequence[str], target_suite: str | None, field: str) -> list[float]:
    require_ok(isinstance(arm_d, dict) and field in arm_d, "EVAL_FIELD", f"Missing eval field {field!r}")
    vec = arm_d[field]
    require_ok(isinstance(vec, list) and len(vec) == len(suites), "EVAL_LEN", f"Eval vector length mismatch for {field!r}")
    is_binary_acc = field in ("acc_01", "acc_norm", "ans_acc_tok")
    out: list[float] = []
    for idx, (raw_val, s) in enumerate(zip(vec, suites)):
        if is_binary_acc:
            require_ok(type(raw_val) is int and raw_val in (0, 1), "EVAL_BINARY", f"Non-binary {field}[{idx}]={raw_val!r}")
            val = float(raw_val)
        else:
            val = _require_finite(raw_val, f"{field}[{idx}]")
        if target_suite is None or s == target_suite:
            out.append(val)
    return out


def _mean_vecs(vecs: Sequence[Sequence[float]]) -> list[float]:
    require_ok(len(vecs) >= 1, "EMPTY_VECS", "Empty vecs for _mean_vecs")
    n = len(vecs[0])
    require_ok(all(len(v) == n for v in vecs), "VEC_LEN", "Unequal vector lengths in _mean_vecs")
    m = float(len(vecs))
    return [math.fsum(float(v[i]) for v in vecs) / m for i in range(n)]


# ---------------------------------------------------------------------------
# Deterministic Verdict Derivation (Core of Offline Replay)
# ---------------------------------------------------------------------------

def derive_verdict_from_outcomes(
    spec: dict[str, Any],
    spec_sha: str,
    outcomes: dict[str, Any],
    outcomes_sha: str,
    hygiene: dict[str, Any],
    r5_probes: dict[str, Any],
    *,
    enforce_full_eval_count: bool = True,
) -> dict[str, Any]:
    require_ok(isinstance(spec, dict) and isinstance(outcomes, dict), "INPUT_TYPE", "Spec and outcomes must be JSON objects")
    _require_json_finite(spec, "spec")
    _require_json_finite(outcomes, "outcomes")
    require_ok(spec.get("schema") == SCHEMA_SPEC, "SPEC_SCHEMA", f"Unexpected spec schema: {spec.get('schema')!r}")
    require_ok(outcomes.get("schema") == SCHEMA_OUTCOMES, "OUTCOMES_SCHEMA", f"Unexpected outcomes schema: {outcomes.get('schema')!r}")
    require_ok(outcomes.get("spec_sha256") == spec_sha, "SPEC_SHA_LINK", "outcomes spec_sha256 mismatch")
    require_ok(outcomes.get("study_slug") == spec.get("study_slug") == STUDY_SLUG, "STUDY_SLUG", "study_slug mismatch")

    raw_arms = spec["arms"]["all_eval_arms"]
    require_ok(isinstance(raw_arms, list) and len(raw_arms) == len(set(raw_arms)), "SPEC_DUP_ARMS", "Duplicate arms in spec")
    require_ok(set(raw_arms) == set(ALL_EVAL_ARMS), "SPEC_ARM_SET", "spec all_eval_arms mismatch")
    expected_arms = list(ALL_EVAL_ARMS)
    req_r5 = spec["required_r5_controls"]
    require_ok(
        isinstance(req_r5, list) and len(req_r5) == len(set(req_r5)) and set(req_r5) == set(R5_CONTROL_FAMILIES),
        "SPEC_R5_CONTROLS",
        "spec required_r5_controls mismatch",
    )
    seeds = [_require_strict_int(s, "spec.seed") for s in spec["zo_config"]["seeds"]]
    require_ok(len(seeds) == len(set(seeds)) and set(seeds) == set(SEEDS_3), "SPEC_SEEDS", "spec seeds mismatch")

    bm_cfg = spec["benchmarks"]
    for bname in ("arc_easy", "arc_challenge", "wikitext2"):
        require_ok(
            str(bm_cfg[bname]["val_parquet_sha256"]) != str(bm_cfg[bname]["test_parquet_sha256"]),
            "PARQUET_SHA_COLLISION",
            f"spec val/test parquet sha256 collision on {bname}",
        )

    eval_arms = outcomes.get("eval_arms")
    choice_eval = outcomes.get("choice_eval")
    wt2_eval = outcomes.get("wt2_eval")
    train_stats = outcomes.get("train_stats")
    require_ok(
        isinstance(eval_arms, dict) and isinstance(choice_eval, dict)
        and isinstance(wt2_eval, dict) and isinstance(train_stats, dict),
        "OUTCOMES_SECTIONS",
        "outcomes sections must be dicts",
    )

    raw_suites = outcomes.get("eval_suites")
    raw_item_ids = outcomes.get("eval_item_ids")
    require_ok(isinstance(raw_suites, list) and isinstance(raw_item_ids, list), "EVAL_LISTS", "eval_suites and eval_item_ids must be lists")
    require_ok(all(type(s) is str and s in ("arc_easy", "arc_challenge") for s in raw_suites), "EVAL_SUITE_VAL", "Invalid suite entry in eval_suites")
    require_ok(all(type(x) is str and len(x) > 0 for x in raw_item_ids), "EVAL_ITEM_ID", "Invalid item_id entry in eval_item_ids")
    suites = list(raw_suites)
    n_eval = len(suites)
    require_ok(len(raw_item_ids) == n_eval, "EVAL_ITEM_LEN", f"eval_item_ids length {len(raw_item_ids)} != {n_eval}")
    require_ok(len(set(raw_item_ids)) == n_eval, "DUP_EVAL_ITEM_IDS", f"Duplicate eval_item_ids detected: {len(set(raw_item_ids))} != {n_eval}")
    n_arc_easy = sum(1 for s in suites if s == "arc_easy")
    n_arc_chal = sum(1 for s in suites if s == "arc_challenge")

    gates_cfg = spec["falsification_gates"]
    g1_cfg = gates_cfg["G1_label_free_efficacy"]
    g2_cfg = gates_cfg["G2_mechanistic_capture"]
    g3_cfg = gates_cfg["G3_zero_backprop_isolation"]
    g4_cfg = gates_cfg["G4_hardware_telemetry_probes"]
    anc = spec["immutable_anchors"]
    zcfg = spec["zo_config"]
    lq_cfg = spec["loopquant_config"]
    wt2_cfg = bm_cfg["wikitext2"]

    exp_bos_id = _require_strict_int(anc.get("explicit_bos_token_id"), "anc.explicit_bos_token_id")
    require_ok(exp_bos_id == QWEN2_BOS_TOKEN_ID, "ANC_BOS_ID", f"explicit_bos_token_id {exp_bos_id} != {QWEN2_BOS_TOKEN_ID}")
    c_tok_anc = anc.get("choice_token_ids_qwen2")
    require_ok(
        isinstance(c_tok_anc, list)
        and len(c_tok_anc) == 4
        and all(type(x) is int and 0 <= x < QWEN2_VOCAB_SIZE for x in c_tok_anc)
        and len(set(c_tok_anc)) == 4,
        "ANC_CHOICE_IDS",
        "Invalid choice_token_ids_qwen2",
    )
    require_ok(
        _require_strict_int(anc.get("min_r5_closure_probes"), "anc.min_r5_closure_probes")
        == _require_strict_int(g4_cfg["min_r5_closure_probes"], "g4.min_r5_closure_probes"),
        "ANC_R5_MIN",
        "min_r5_closure_probes anchor/G4 mismatch",
    )
    post_smi_max = _require_finite(anc.get("post_run_smi_max_mib"), "anc.post_run_smi_max_mib")
    require_ok(0.0 < post_smi_max <= 100.0, "ANC_SMI_MAX", f"Invalid post_run_smi_max_mib: {post_smi_max}")
    require_ok(_require_strict_bool(anc.get("require_cache_free_looping"), "anc.require_cache_free_looping") is True, "ANC_CACHE_FREE", "require_cache_free_looping must be True")
    require_ok(_require_strict_bool(anc.get("require_slqw_exact_dequant"), "anc.require_slqw_exact_dequant") is True, "ANC_SLQW_EXACT", "require_slqw_exact_dequant must be True")
    require_ok(_require_strict_bool(anc.get("require_zero_backprop"), "anc.require_zero_backprop") is True, "ANC_ZERO_BP", "require_zero_backprop must be True")

    for prior_acc_k in (
        "prior_k2_k1_frozen_arc_easy",
        "prior_k2_k2_frozen_arc_easy",
        "prior_k2_k2_lq_only_arc_easy",
        "prior_k2_lf_wt2_nll_arc_easy",
        "prior_k2_sup_l_ans_arc_easy",
    ):
        pv = _require_finite(anc.get(prior_acc_k), f"anc.{prior_acc_k}")
        require_ok(0.0 <= pv <= 1.0, "ANC_PRIOR_ACC", f"Invalid {prior_acc_k}: {pv}")
    for prior_ppl_k in (
        "prior_k2_k1_frozen_wt2_ppl",
        "prior_k2_k2_frozen_wt2_ppl",
        "prior_k2_k2_lq_only_wt2_ppl",
    ):
        pp = _require_finite(anc.get(prior_ppl_k), f"anc.{prior_ppl_k}")
        require_ok(pp > 1.0, "ANC_PRIOR_PPL", f"Invalid {prior_ppl_k}: {pp}")
    prior_snr = _require_finite(anc.get("prior_k2_lf_self_kl_step0_snr"), "anc.prior_k2_lf_self_kl_step0_snr")
    require_ok(prior_snr >= 0.0, "ANC_PRIOR_SNR", f"Invalid prior_k2_lf_self_kl_step0_snr: {prior_snr}")

    if enforce_full_eval_count:
        require_ok(n_arc_easy == int(g1_cfg["min_arc_easy_eval_items"]), "EVAL_COUNT_AE", f"ARC-Easy eval count {n_arc_easy} != {g1_cfg['min_arc_easy_eval_items']}")
        require_ok(n_arc_chal == int(bm_cfg["arc_challenge"]["eval_items"]), "EVAL_COUNT_AC", f"ARC-Challenge eval count mismatch: {n_arc_chal}")
    else:
        require_ok(n_arc_easy >= 4, "EVAL_COUNT_AE", "Need >=4 ARC-Easy items")

    wt2_seq_len = _require_strict_int(wt2_cfg["seq_len"], "wt2.seq_len")
    wt2_eval_seqs = _require_strict_int(wt2_cfg["eval_seqs"], "wt2.eval_seqs")
    expected_wt2_tokens = wt2_eval_seqs * (wt2_seq_len - 1)

    for arm in expected_arms:
        require_ok(arm in eval_arms and isinstance(eval_arms[arm], dict), "MISSING_ARM", f"Missing/invalid eval_arms[{arm}]")
        require_ok(arm in choice_eval and isinstance(choice_eval[arm], dict), "MISSING_CHOICE", f"Missing/invalid choice_eval[{arm}]")
        require_ok(arm in wt2_eval and isinstance(wt2_eval[arm], dict), "MISSING_WT2", f"Missing/invalid wt2_eval[{arm}]")
        for fld in ("acc_01", "acc_norm", "ans_acc_tok"):
            vec = eval_arms[arm].get(fld)
            require_ok(isinstance(vec, list) and len(vec) == n_eval, "EVAL_VEC_LEN", f"Vector length mismatch for {arm}.{fld}")
            require_ok(all(type(x) is int and x in (0, 1) for x in vec), "EVAL_VEC_BIN", f"Non-binary value in {arm}.{fld}")
        la_vec = eval_arms[arm].get("L_ans")
        require_ok(isinstance(la_vec, list) and len(la_vec) == n_eval, "EVAL_VEC_LEN", f"Vector length mismatch for {arm}.L_ans")
        for idx_la, la_val in enumerate(la_vec):
            _require_finite(la_val, f"eval_arms.{arm}.L_ans[{idx_la}]")
        ce = choice_eval[arm]
        c_ae = _require_finite(ce.get("arc_easy_choice_acc"), f"ce.{arm}.ae_acc")
        c_ac = _require_finite(ce.get("arc_chal_choice_acc"), f"ce.{arm}.ac_acc")
        c_kl = _require_finite(ce.get("arc_easy_choice_kl_to_k1"), f"ce.{arm}.kl")
        c_ent = _require_finite(ce.get("arc_easy_choice_ent"), f"ce.{arm}.ent")
        n_ae_4c = _require_strict_int(ce.get("n_arc_easy_4c"), f"ce.{arm}.n_ae_4c")
        n_ac_4c = _require_strict_int(ce.get("n_arc_chal_4c"), f"ce.{arm}.n_ac_4c")
        require_ok(0.0 <= c_ae <= 1.0 and 0.0 <= c_ac <= 1.0, "CHOICE_ACC_BOUNDS", f"Choice acc out of [0,1] for {arm}")
        require_ok(c_kl >= 0.0 and 0.0 <= c_ent <= math.log(4.0) + 1e-3, "CHOICE_KL_BOUNDS", f"Choice KL/ent out of bounds for {arm}")
        if arm == "K1_FROZEN":
            require_ok(c_kl <= 1e-4, "K1_CHOICE_KL", f"K1_FROZEN choice KL to K1 must be ~0, got {c_kl}")
        if enforce_full_eval_count:
            require_ok(780 <= n_ae_4c <= n_arc_easy and 290 <= n_ac_4c <= n_arc_chal, "CHOICE_4C_COUNT", f"4-choice eval counts out of range: {n_ae_4c}/{n_ac_4c}")
        else:
            require_ok(n_ae_4c >= 4 and n_ac_4c >= 0, "CHOICE_4C_COUNT", "Invalid mock 4-choice eval counts")

    max_th = _require_finite(zcfg["max_theta_norm"], "zo.max_theta_norm")
    th_tol = max_th + 1e-5
    n_steps_cfg = _require_strict_int(zcfg["n_steps"], "zo.n_steps")
    train_diag_by_run: dict[str, dict[str, Any]] = {}
    all_lf_runtime_guarded = True
    for fam in ADAPTED_FAMILIES:
        expected_zlbl = bool(FAMILY_SPECS[fam]["zero_task_labels"])
        for s in SEEDS_3:
            rn = f"{fam}_seed{s}"
            require_ok(rn in train_stats and isinstance(train_stats[rn], dict), "TRAIN_STATS_MISSING", f"Missing/invalid train_stats[{rn}]")
            ts = train_stats[rn]
            n_steps_run = _require_strict_int(ts.get("n_steps"), f"{rn}.n_steps")
            if enforce_full_eval_count:
                require_ok(n_steps_run == n_steps_cfg, "TRAIN_N_STEPS", f"{rn}.n_steps {n_steps_run} != {n_steps_cfg}")
            else:
                require_ok(n_steps_run >= 1, "TRAIN_N_STEPS", f"{rn}.n_steps must be >= 1")
            acc_steps = _require_strict_int(ts.get("accepted_steps"), f"{rn}.accepted_steps")
            require_ok(0 <= acc_steps <= n_steps_run, "TRAIN_ACCEPTED_STEPS", f"{rn}.accepted_steps {acc_steps} out of [0, {n_steps_run}]")
            best_step = _require_strict_int(ts.get("best_val_step"), f"{rn}.best_val_step")
            require_ok(0 <= best_step <= n_steps_run, "TRAIN_BEST_STEP", f"{rn}.best_val_step {best_step} out of [0, {n_steps_run}]")
            best_norm = _require_finite(ts.get("best_theta_norm"), f"{rn}.best_theta_norm")
            final_norm = _require_finite(ts.get("final_theta_norm"), f"{rn}.final_theta_norm")
            head_norm = _require_finite(ts.get("best_lm_head_norm"), f"{rn}.best_lm_head_norm")
            require_ok(0.0 <= best_norm <= th_tol, "TRAIN_BEST_NORM", f"{rn}.best_theta_norm {best_norm} > {th_tol}")
            require_ok(0.0 <= final_norm <= th_tol, "TRAIN_FINAL_NORM", f"{rn}.final_theta_norm {final_norm} > {th_tol}")
            require_ok(0.0 <= head_norm <= best_norm + 1e-5, "TRAIN_HEAD_NORM", f"{rn}.best_lm_head_norm {head_norm} > {best_norm}")
            if best_step == 0:
                require_ok(best_norm <= 1e-12 and head_norm <= 1e-12, "TRAIN_STEP0_NORM", f"{rn}: best_val_step==0 requires zero best_theta_norm")
            snr_val = _require_finite(ts.get("pooled_split_half_snr"), f"{rn}.pooled_split_half_snr")
            q_bias = _require_finite(ts.get("qrge_abs_diag_bias"), f"{rn}.qrge_abs_diag_bias")
            require_ok(q_bias >= 0.0, "TRAIN_QRGE_BIAS", f"{rn}.qrge_abs_diag_bias negative")
            z_lbl = _require_strict_bool(ts.get("zero_task_labels"), f"{rn}.zero_task_labels")
            require_ok(z_lbl is expected_zlbl, "TRAIN_ZERO_LABELS", f"{rn}.zero_task_labels {z_lbl} != expected {expected_zlbl}")
            rt_guard = _require_strict_bool(ts.get("runtime_label_guard_checked"), f"{rn}.runtime_label_guard_checked")
            if expected_zlbl and not rt_guard:
                all_lf_runtime_guarded = False
            cv0 = ts.get("cal_val_step0")
            cvb = ts.get("cal_val_best")
            require_ok(isinstance(cv0, dict) and isinstance(cvb, dict) and "sel_score" in cv0 and "sel_score" in cvb, "TRAIN_CAL_VAL", f"{rn} missing cal_val diagnostics")
            _require_finite(cv0["sel_score"], f"{rn}.cal_val_step0.sel_score")
            _require_finite(cvb["sel_score"], f"{rn}.cal_val_best.sel_score")
            train_diag_by_run[rn] = {
                "n_steps": n_steps_run,
                "accepted_steps": acc_steps,
                "best_val_step": best_step,
                "best_theta_norm": best_norm,
                "final_theta_norm": final_norm,
                "best_lm_head_norm": head_norm,
                "pooled_split_half_snr": snr_val,
                "cal_val_step0": cv0,
                "cal_val_best": cvb,
            }

    sanity = outcomes.get("sanity_checks")
    require_ok(isinstance(sanity, dict) and "sanity_nll" in sanity, "SANITY_MISSING", "Missing sanity_checks.sanity_nll")
    sanity_nll = _require_finite(sanity["sanity_nll"], "sanity_checks.sanity_nll")
    require_ok(0.2 < sanity_nll < 8.0, "SANITY_OOB", f"sanity_nll out of range (0.2, 8.0): {sanity_nll}")

    rt = outcomes.get("runtime_stats")
    require_ok(isinstance(rt, dict), "RUNTIME_STATS", "runtime_stats must be dict")
    rot_mode = _require_strict_int(rt.get("rot_mode"), "rt.rot_mode")
    expected_rot_mode = _require_strict_int(anc["slqw_rot_mode"], "anc.slqw_rot_mode")
    require_ok(rot_mode == expected_rot_mode, "ROT_MODE_MISMATCH", f"runtime_stats.rot_mode {rot_mode} != {expected_rot_mode}")

    lq = outcomes.get("loopquant_diagnostics")
    require_ok(isinstance(lq, dict), "LQ_DICT", "loopquant_diagnostics must be dict")
    cldc_b = _require_strict_int(lq.get("cldc_fp16_bytes"), "lq.cldc_fp16_bytes")
    lctc_b = _require_strict_int(lq.get("lctc_fp16_bytes"), "lq.lctc_fp16_bytes")
    tot_lq_b = _require_strict_int(lq.get("total_overhead_bytes"), "lq.total_overhead_bytes")
    require_ok(cldc_b >= 0 and lctc_b >= 0 and tot_lq_b == cldc_b + lctc_b, "LQ_BYTES", "LoopQuant overhead bytes mismatch")
    ov_bpw = _require_finite(lq.get("overhead_bpw"), "lq.overhead_bpw")
    exp_bpw = (float(tot_lq_b) * 8.0) / float(QWEN2_TOTAL_PARAMS)
    require_ok(abs(ov_bpw - exp_bpw) <= 1e-12, "LQ_OVERHEAD_BPW", f"LoopQuant overhead_bpw {ov_bpw} != {exp_bpw}")
    max_ov_bpw = _require_finite(lq_cfg["max_overhead_bpw"], "lq_cfg.max_overhead_bpw")
    require_ok(0.0 <= ov_bpw <= max_ov_bpw, "LQ_OVERHEAD_CAP", f"LoopQuant overhead_bpw {ov_bpw} > {max_ov_bpw}")
    min_cut = _require_finite(lq.get("min_func_mse_cut_pct"), "lq.min_func_mse_cut_pct")
    max_cut = _require_finite(lq.get("max_func_mse_cut_pct"), "lq.max_func_mse_cut_pct")
    mean_cut = _require_finite(lq.get("mean_func_mse_cut_pct"), "lq.mean_func_mse_cut_pct")
    require_ok(min_cut <= mean_cut <= max_cut, "LQ_MSE_ORDER", "LoopQuant func_mse_cut_pct ordering invalid")
    b_drift = _require_finite(lq.get("cal_h15_base_cos_drift"), "lq.cal_h15_base_cos_drift")
    l_drift = _require_finite(lq.get("cal_h15_lq_cos_drift"), "lq.cal_h15_lq_cos_drift")
    d_cut = _require_finite(lq.get("cal_h15_drift_cut_pct"), "lq.cal_h15_drift_cut_pct")
    require_ok(b_drift > 0.0 and l_drift >= 0.0, "LQ_DRIFT_BOUNDS", "LoopQuant H15 drift bounds invalid")
    exp_d_cut = round(100.0 * (b_drift - l_drift) / max(b_drift, 1e-12), 2)
    require_ok(abs(d_cut - exp_d_cut) <= 0.02, "LQ_DRIFT_CUT", f"LoopQuant cal_h15_drift_cut_pct {d_cut} != {exp_d_cut}")
    lq_layers = lq.get("layers")
    if enforce_full_eval_count or lq_layers is not None:
        require_ok(isinstance(lq_layers, dict), "LQ_LAYERS", "lq.layers must be dict")
        exp_layer_keys = sorted(f"L{int(li)}" for li in spec["loop_config"]["middle_band"])
        require_ok(sorted(lq_layers.keys()) == exp_layer_keys, "LQ_LAYER_KEYS", f"lq.layers keys mismatch")
        lctc_layer_bytes = 0
        layer_cuts: list[float] = []
        for lk in exp_layer_keys:
            ld = lq_layers[lk]
            require_ok(isinstance(ld, dict), "LQ_LAYER_DICT", f"lq.layers.{lk} must be dict")
            for kname in ("lctc_k1", "lctc_k2"):
                require_ok(isinstance(ld.get(kname), dict), "LQ_LCTC_MISSING", f"Missing {lk}.{kname}")
                lctc_layer_bytes += _require_strict_int(ld[kname].get("bytes"), f"{lk}.{kname}.bytes")
            lins = ld.get("linears")
            require_ok(isinstance(lins, dict) and len(lins) >= 1, "LQ_LINEARS", f"Missing {lk}.linears")
            for ln, linfo in lins.items():
                layer_cuts.append(_require_finite(linfo.get("func_mse_cut_pct"), f"{lk}.{ln}.func_mse_cut_pct"))
        require_ok(lctc_layer_bytes == lctc_b, "LQ_LCTC_SUM", f"LoopQuant layer LCTC bytes {lctc_layer_bytes} != {lctc_b}")
        require_ok(abs(min_cut - round(min(layer_cuts), 2)) <= 0.02, "LQ_MIN_CUT", "LoopQuant min_func_mse_cut_pct mismatch")
        require_ok(abs(max_cut - round(max(layer_cuts), 2)) <= 0.02, "LQ_MAX_CUT", "LoopQuant max_func_mse_cut_pct mismatch")
        require_ok(abs(mean_cut - round(math.fsum(layer_cuts) / float(len(layer_cuts)), 2)) <= 0.02, "LQ_MEAN_CUT", "LoopQuant mean_func_mse_cut_pct mismatch")

    arm_summaries: dict[str, Any] = {}
    wt2_tokens_total = 0
    for arm in expected_arms:
        ae_acc = _extract_suite_vec(eval_arms[arm], suites, "arc_easy", "acc_norm")
        ae_a01 = _extract_suite_vec(eval_arms[arm], suites, "arc_easy", "acc_01")
        ae_la = _extract_suite_vec(eval_arms[arm], suites, "arc_easy", "L_ans")
        ac_acc = _extract_suite_vec(eval_arms[arm], suites, "arc_challenge", "acc_norm") if n_arc_chal > 0 else []
        all_acc = _extract_suite_vec(eval_arms[arm], suites, None, "acc_norm")
        wt_ppl = _require_finite(wt2_eval[arm].get("wt2_ppl"), f"wt2_ppl.{arm}")
        wt_nll = _require_finite(wt2_eval[arm].get("wt2_nll"), f"wt2_nll.{arm}")
        wt_tok = _require_finite(wt2_eval[arm].get("wt2_tokens"), f"wt2_tokens.{arm}")
        require_ok(wt_ppl > 0.0 and wt_nll <= 80.0, "WT2_BOUNDS", f"Invalid wt2_ppl/nll bounds for {arm}")
        require_ok(abs(wt_ppl - math.exp(wt_nll)) <= 1e-6 * max(wt_ppl, 1.0), "WT2_EXP_NLL", f"wt2_ppl != exp(wt2_nll) for {arm}")
        require_ok(wt_tok > 0.0 and wt_tok.is_integer(), "WT2_TOKENS", f"Invalid wt2_tokens for {arm}: {wt_tok}")
        if enforce_full_eval_count:
            require_ok(int(wt_tok) == expected_wt2_tokens, "WT2_TOKENS", f"wt2_tokens {int(wt_tok)} != {expected_wt2_tokens} for {arm}")
        wt2_tokens_total += int(wt_tok)
        ce = choice_eval[arm]
        arm_entry: dict[str, Any] = {
            "arc_easy_acc_norm": _require_finite(math.fsum(ae_acc) / float(len(ae_acc)), f"{arm}.ae_acc"),
            "arc_easy_acc_01": _require_finite(math.fsum(ae_a01) / float(len(ae_a01)), f"{arm}.ae_a01"),
            "arc_easy_l_ans": _require_finite(math.fsum(ae_la) / float(len(ae_la)), f"{arm}.ae_la"),
            "arc_chal_acc_norm": _require_finite(math.fsum(ac_acc) / float(len(ac_acc)), f"{arm}.ac_acc") if ac_acc else 0.0,
            "all_acc_norm": _require_finite(math.fsum(all_acc) / float(len(all_acc)), f"{arm}.all_acc"),
            "arc_easy_choice_acc": float(ce["arc_easy_choice_acc"]),
            "arc_easy_choice_kl_to_k1": float(ce["arc_easy_choice_kl_to_k1"]),
            "arc_easy_choice_ent": float(ce["arc_easy_choice_ent"]),
            "arc_chal_choice_acc": float(ce["arc_chal_choice_acc"]),
            "wt2_ppl": wt_ppl,
            "wt2_nll": wt_nll,
            "wt2_tokens": int(wt_tok),
        }
        if arm in train_diag_by_run:
            arm_entry["train_diagnostics"] = train_diag_by_run[arm]
        arm_summaries[arm] = arm_entry

    k1_ae = _extract_suite_vec(eval_arms["K1_FROZEN"], suites, "arc_easy", "acc_norm")
    k2_ae = _extract_suite_vec(eval_arms["K2_FROZEN"], suites, "arc_easy", "acc_norm")
    k2_lq_ae = _extract_suite_vec(eval_arms["K2_LQ_ONLY"], suites, "arc_easy", "acc_norm")
    k1_ac = _extract_suite_vec(eval_arms["K1_FROZEN"], suites, "arc_challenge", "acc_norm") if n_arc_chal > 0 else []
    k2_ac = _extract_suite_vec(eval_arms["K2_FROZEN"], suites, "arc_challenge", "acc_norm") if n_arc_chal > 0 else []
    k1_ae_mean = arm_summaries["K1_FROZEN"]["arc_easy_acc_norm"]
    k2_ae_mean = arm_summaries["K2_FROZEN"]["arc_easy_acc_norm"]
    k2_ac_mean = arm_summaries["K2_FROZEN"]["arc_chal_acc_norm"]
    k1_wt2 = arm_summaries["K1_FROZEN"]["wt2_ppl"]
    k2_wt2 = arm_summaries["K2_FROZEN"]["wt2_ppl"]
    k2_lq_wt2 = arm_summaries["K2_LQ_ONLY"]["wt2_ppl"]

    step0 = outcomes.get("step0_diagnostics")
    require_ok(isinstance(step0, dict), "STEP0_DICT", "step0_diagnostics must be dict")
    k_diag = _require_finite(step0.get("k_diag"), "step0.k_diag")
    require_ok(k_diag >= 1.0, "STEP0_K_DIAG", f"Invalid step0.k_diag: {k_diag}")
    if enforce_full_eval_count:
        require_ok(k_diag == float(_require_strict_int(zcfg["diag_k_dirs"], "zo.diag_k_dirs")), "STEP0_K_DIAG", "step0.k_diag mismatch")
    _require_finite(step0.get("step0_mean_qa_kl_nats"), "step0.mean_qa_kl_nats")
    _require_finite(step0.get("step0_mean_qa_ent_nats"), "step0.mean_qa_ent_nats")
    matched_var = _require_finite(step0.get("zobolt_qa_kl_matched_fd_var"), "step0.matched_var")
    mismatched_var = _require_finite(step0.get("zobolt_qa_kl_mismatched_fd_var"), "step0.mismatched_var")
    live_var_cut = _require_finite(step0.get("zobolt_var_cut_ratio"), "step0.var_cut")
    require_ok(matched_var > 0.0 and mismatched_var > 0.0, "STEP0_VAR_POS", "step0 FD variances must be positive")
    exp_var_cut = mismatched_var / max(matched_var, 1e-12)
    require_ok(abs(live_var_cut - exp_var_cut) <= 1e-6 * max(exp_var_cut, 1.0), "STEP0_VAR_CUT", "step0 zobolt_var_cut_ratio mismatch")
    q1_mean = _require_finite(step0.get("qrge1_mean_u1u1_over_d"), "step0.qrge1_mean")
    q2_mean = _require_finite(step0.get("qrge2_mean_u1u2_over_d"), "step0.qrge2_mean")
    live_qrge1_bias = _require_finite(step0.get("qrge1_abs_diag_bias"), "step0.qrge1_bias")
    live_qrge2_bias = _require_finite(step0.get("qrge2_abs_diag_bias"), "step0.qrge2_bias")
    require_ok(abs(live_qrge1_bias - abs(q1_mean - 1.0)) <= 1e-9, "STEP0_QRGE1_BIAS", "step0 qrge1_abs_diag_bias mismatch")
    require_ok(abs(live_qrge2_bias - abs(q2_mean - 1.0)) <= 1e-9, "STEP0_QRGE2_BIAS", "step0 qrge2_abs_diag_bias mismatch")
    step0_snr_map = {
        "LF_QA_CHOICE_KL": _require_finite(step0.get("step0_snr_qa_choice_kl"), "step0.snr_kl"),
        "LF_QA_CHOICE_ENT": _require_finite(step0.get("step0_snr_qa_choice_ent"), "step0.snr_ent"),
        "LF_QA_CHOICE_KL_WT2": _require_finite(step0.get("step0_snr_qa_choice_kl_wt2"), "step0.snr_kl_wt2"),
    }

    n_perm_1 = _require_strict_int(g1_cfg["n_perm"], "g1.n_perm")
    seed_b1 = _require_strict_int(g1_cfg["perm_seed_base"], "g1.perm_seed_base")
    family_summaries: dict[str, Any] = {}
    family_mean_ae_vecs: dict[str, list[float]] = {}
    family_mean_ac_vecs: dict[str, list[float]] = {}

    for f_idx, fam in enumerate(ADAPTED_FAMILIES):
        runs = [f"{fam}_seed{s}" for s in SEEDS_3]
        ae_vecs = [_extract_suite_vec(eval_arms[r], suites, "arc_easy", "acc_norm") for r in runs]
        mean_ae_vec = _mean_vecs(ae_vecs)
        family_mean_ae_vecs[fam] = mean_ae_vec
        if n_arc_chal > 0:
            ac_vecs = [_extract_suite_vec(eval_arms[r], suites, "arc_challenge", "acc_norm") for r in runs]
            family_mean_ac_vecs[fam] = _mean_vecs(ac_vecs)
        else:
            family_mean_ac_vecs[fam] = []

        ae_vals = [arm_summaries[r]["arc_easy_acc_norm"] for r in runs]
        ac_vals = [arm_summaries[r]["arc_chal_acc_norm"] for r in runs]
        all_vals = [arm_summaries[r]["all_acc_norm"] for r in runs]
        c_ae_vals = [arm_summaries[r]["arc_easy_choice_acc"] for r in runs]
        c_kl_vals = [arm_summaries[r]["arc_easy_choice_kl_to_k1"] for r in runs]
        c_ac_vals = [arm_summaries[r]["arc_chal_choice_acc"] for r in runs]
        wt_vals = [arm_summaries[r]["wt2_ppl"] for r in runs]
        norm_vals = [train_diag_by_run[r]["best_theta_norm"] for r in runs]
        final_norm_vals = [train_diag_by_run[r]["final_theta_norm"] for r in runs]
        head_vals = [train_diag_by_run[r]["best_lm_head_norm"] for r in runs]
        snr_vals = [train_diag_by_run[r]["pooled_split_half_snr"] for r in runs]
        acc_vals = [train_diag_by_run[r]["accepted_steps"] for r in runs]
        best_step_vals = [train_diag_by_run[r]["best_val_step"] for r in runs]
        bias_vals = [_require_finite(train_stats[r]["qrge_abs_diag_bias"], f"{r}.qbias") for r in runs]
        z_lbls = all(train_stats[r]["zero_task_labels"] is True for r in runs)

        p_vs_k2 = paired_sign_flip_p(mean_ae_vec, k2_ae, seed=seed_b1 + f_idx * 10 + 1, n_perm=n_perm_1)
        p_vs_k1 = paired_sign_flip_p(mean_ae_vec, k1_ae, seed=seed_b1 + f_idx * 10 + 2, n_perm=n_perm_1)
        p_vs_lq = paired_sign_flip_p(mean_ae_vec, k2_lq_ae, seed=seed_b1 + f_idx * 10 + 3, n_perm=n_perm_1)
        per_seed_vs_k2 = [
            paired_sign_flip_p(ae_vecs[si], k2_ae, seed=seed_b1 + f_idx * 10 + 4 + si, n_perm=n_perm_1)
            for si in range(len(SEEDS_3))
        ]
        p_ac_vs_k2 = (
            paired_sign_flip_p(family_mean_ac_vecs[fam], k2_ac, seed=seed_b1 + f_idx * 10 + 8, n_perm=n_perm_1)
            if len(k2_ac) >= 4 else {"n": 0, "mean_delta": 0.0, "gains": 0, "losses": 0, "p_one_sided": 1.0}
        )

        wt_mean = math.fsum(wt_vals) / float(len(wt_vals))
        family_summaries[fam] = {
            "runs": runs,
            "zero_task_labels": z_lbls,
            "arc_easy_acc_norm": _mean_std(ae_vals),
            "arc_chal_acc_norm": _mean_std(ac_vals),
            "all_acc_norm": _mean_std(all_vals),
            "arc_easy_choice_acc": _mean_std(c_ae_vals),
            "arc_easy_choice_kl_to_k1": _mean_std(c_kl_vals),
            "arc_chal_choice_acc": _mean_std(c_ac_vals),
            "wt2_ppl": _mean_std(wt_vals),
            "wt2_delta_vs_k2_frozen": _require_finite(wt_mean - k2_wt2, f"{fam}.dwt_k2"),
            "wt2_delta_vs_k2_lq_only": _require_finite(wt_mean - k2_lq_wt2, f"{fam}.dwt_lq"),
            "wt2_delta_vs_k1_frozen": _require_finite(wt_mean - k1_wt2, f"{fam}.dwt_k1"),
            "best_theta_norm": _mean_std(norm_vals),
            "final_theta_norm": _mean_std(final_norm_vals),
            "best_lm_head_norm": _mean_std(head_vals),
            "pooled_snr": _mean_std(snr_vals),
            "accepted_steps_per_seed": {str(s): acc_vals[i] for i, s in enumerate(SEEDS_3)},
            "best_val_step_per_seed": {str(s): best_step_vals[i] for i, s in enumerate(SEEDS_3)},
            "rollback_to_step0_seeds": sum(1 for bs in best_step_vals if bs == 0),
            "all_3_seeds_moved_and_selected": all(n > 0.0 and bs > 0 for n, bs in zip(norm_vals, best_step_vals)),
            "qrge_abs_diag_bias": _mean_std(bias_vals),
            "vs_k2_frozen": p_vs_k2,
            "vs_k1_frozen": p_vs_k1,
            "vs_k2_lq_only": p_vs_lq,
            "arc_chal_vs_k2_frozen": p_ac_vs_k2,
            "per_seed_vs_k2_frozen": {str(s): per_seed_vs_k2[i] for i, s in enumerate(SEEDS_3)},
            "all_3_seeds_beat_k2_frozen": all(v > k2_ae_mean for v in ae_vals),
        }

    best_lf_arm = sorted(
        LABEL_FREE_FAMILIES,
        key=lambda f: (
            -family_summaries[f]["arc_easy_acc_norm"]["mean"],
            family_summaries[f]["wt2_ppl"]["mean"],
            LABEL_FREE_FAMILIES.index(f),
        ),
    )[0]

    # Gate 1: Label-Free QA-Prompt Efficacy
    min_gain_k2 = float(g1_cfg["min_gain_vs_k2_frozen_pp"]) / 100.0
    min_step0_snr = float(g1_cfg["min_step0_snr"])
    p_th_1 = _require_finite(g1_cfg["p_threshold"], "g1.p_threshold")
    max_wt2_d = float(g1_cfg["max_wt2_delta_vs_k2_frozen"])
    lf_iso_ast = _require_strict_int(hygiene["lf_isolation_ast_violations"], "hyg.lf_iso")

    g1_per_arm: dict[str, Any] = {}
    for fam in LABEL_FREE_FAMILIES:
        fs = family_summaries[fam]
        c_zero = (fs["zero_task_labels"] is True and lf_iso_ast == 0 and all_lf_runtime_guarded) if bool(g1_cfg["require_zero_task_labels"]) else True
        c_snr = step0_snr_map[fam] >= min_step0_snr - 1e-12
        c_moved = (fs["all_3_seeds_moved_and_selected"] is True) if bool(g1_cfg["require_all_3_seeds_moved_and_selected"]) else True
        c_gain = fs["vs_k2_frozen"]["mean_delta"] >= min_gain_k2 - 1e-12
        c_pval = fs["vs_k2_frozen"]["p_one_sided"] < p_th_1
        c_wt2 = fs["wt2_delta_vs_k2_frozen"] <= max_wt2_d + 1e-12
        g1_per_arm[fam] = {
            "pass": bool(c_zero and c_snr and c_moved and c_gain and c_pval and c_wt2),
            "step0_snr": step0_snr_map[fam],
            "checks": {
                "zero_task_labels_and_isolation": c_zero,
                "step0_snr_ge_1p5": c_snr,
                "all_3_seeds_moved_and_selected": c_moved,
                "mean_gain_ge_0p75pp": c_gain,
                "paired_p_lt_0p05": c_pval,
                "wt2_delta_le_0p15": c_wt2,
            },
        }
    g1_pass = any(v["pass"] for v in g1_per_arm.values())

    # Gate 2: Mechanistic Capture & Degrading Noise Control Separation
    n_perm_2 = _require_strict_int(g2_cfg["n_perm"], "g2.n_perm")
    seed_b2 = _require_strict_int(g2_cfg["perm_seed_base"], "g2.perm_seed_base")
    sup_gain = family_summaries["SUP_L_ANS"]["arc_easy_acc_norm"]["mean"] - k2_ae_mean
    best_lf_gain = family_summaries[best_lf_arm]["arc_easy_acc_norm"]["mean"] - k2_ae_mean
    shuf_gain = family_summaries["R5_QA_SHUF_LABELS"]["arc_easy_acc_norm"]["mean"] - k2_ae_mean
    capture_frac = (best_lf_gain / sup_gain) if sup_gain > 1e-12 else 0.0
    shuf_capture_frac = (shuf_gain / sup_gain) if sup_gain > 1e-12 else 0.0
    lf_capture_by_arm = {
        fam: _require_finite(((family_summaries[fam]["arc_easy_acc_norm"]["mean"] - k2_ae_mean) / sup_gain) if sup_gain > 1e-12 else 0.0, f"cap.{fam}")
        for fam in LABEL_FREE_FAMILIES
    }
    sup_ac_gain = family_summaries["SUP_L_ANS"]["arc_chal_acc_norm"]["mean"] - k2_ac_mean
    best_lf_ac_gain = family_summaries[best_lf_arm]["arc_chal_acc_norm"]["mean"] - k2_ac_mean
    shuf_ac_gain = family_summaries["R5_QA_SHUF_LABELS"]["arc_chal_acc_norm"]["mean"] - k2_ac_mean
    capture_frac_ac = (best_lf_ac_gain / sup_ac_gain) if sup_ac_gain > 1e-12 else 0.0
    shuf_capture_frac_ac = (shuf_ac_gain / sup_ac_gain) if sup_ac_gain > 1e-12 else 0.0

    best_vs_noise = paired_sign_flip_p(
        family_mean_ae_vecs[best_lf_arm],
        family_mean_ae_vecs["R5_NOISE_CHOICE"],
        seed=seed_b2 + 1,
        n_perm=n_perm_2,
    )
    lf_vs_noise_all = {
        fam: paired_sign_flip_p(
            family_mean_ae_vecs[fam],
            family_mean_ae_vecs["R5_NOISE_CHOICE"],
            seed=seed_b2 + 10 + i,
            n_perm=n_perm_2,
        )
        for i, fam in enumerate(LABEL_FREE_FAMILIES)
    }
    best_vs_shuf = paired_sign_flip_p(
        family_mean_ae_vecs[best_lf_arm],
        family_mean_ae_vecs["R5_QA_SHUF_LABELS"],
        seed=seed_b2 + 20,
        n_perm=n_perm_2,
    )
    sup_vs_shuf = paired_sign_flip_p(
        family_mean_ae_vecs["SUP_L_ANS"],
        family_mean_ae_vecs["R5_QA_SHUF_LABELS"],
        seed=seed_b2 + 21,
        n_perm=n_perm_2,
    )
    r5_noise_norm_mean = family_summaries["R5_NOISE_CHOICE"]["best_theta_norm"]["mean"]
    r5_shuf_norm_mean = family_summaries["R5_QA_SHUF_LABELS"]["best_theta_norm"]["mean"]
    r5_noise_degrades = family_summaries["R5_NOISE_CHOICE"]["vs_k2_frozen"]["mean_delta"] < 0.0
    p_vs_noise_th = _require_finite(g2_cfg["p_vs_noise_threshold"], "g2.p_vs_noise_threshold")

    g2_checks = {
        "sup_gain_positive": (sup_gain > 0.0) if bool(g2_cfg["require_positive_sup_gain"]) else True,
        "r5_shuf_genuinely_perturbed": r5_shuf_norm_mean >= float(g2_cfg["min_r5_shuf_mean_theta_norm"]),
        "r5_noise_genuinely_perturbed": r5_noise_norm_mean >= float(g2_cfg["min_r5_noise_mean_theta_norm"]),
        "r5_noise_degrades_vs_k2_frozen": r5_noise_degrades if bool(g2_cfg["require_r5_noise_degrades_vs_k2"]) else True,
        "best_lf_beats_r5_noise_p_lt_0p01": (
            best_vs_noise["mean_delta"] > 0.0
            and best_vs_noise["p_one_sided"] < p_vs_noise_th
        ),
    }
    g2_pass = all(g2_checks.values())

    # Gate 3: 0 B Backprop, ZO-BOLT Var Cut >= 10x, Q-RGE2, Isolation, & 2x2 Loop Control
    n_perm_3 = _require_strict_int(g3_cfg["n_perm"], "g3.n_perm")
    seed_b3 = _require_strict_int(g3_cfg["perm_seed_base"], "g3.perm_seed_base")
    best_lf_vec = family_mean_ae_vecs[best_lf_arm]
    ent_lf_vec = family_mean_ae_vecs["LF_QA_CHOICE_ENT"]
    k1_ent_vec = family_mean_ae_vecs["R5_K1_QA_ENT"]
    require_ok(len(best_lf_vec) == len(k2_ae) == len(k1_ent_vec) == len(k1_ae) == len(ent_lf_vec), "VEC_2X2_LEN", "2x2 vector length mismatch")

    inter_best_diffs = [(a - b) - (c - d) for a, b, c, d in zip(best_lf_vec, k2_ae, k1_ent_vec, k1_ae)]
    inter_best_stat = paired_sign_flip_diffs_p(inter_best_diffs, seed=seed_b3 + 1, n_perm=n_perm_3)
    inter_ent_diffs = [(a - b) - (c - d) for a, b, c, d in zip(ent_lf_vec, k2_ae, k1_ent_vec, k1_ae)]
    inter_ent_stat = paired_sign_flip_diffs_p(inter_ent_diffs, seed=seed_b3 + 2, n_perm=n_perm_3)

    exact_had = prove_had163_ortho_exact_q()
    exact_qrge = prove_quzo_qrge_bias_exact_q()
    exact_bolt = prove_zobolt_inv_mu2_cancellation_exact_q()
    exact_q_ok = bool(
        exact_had["exact_ortho"]
        and exact_qrge["qrge2_exact_unbiased"]
        and exact_qrge["qrge1_strictly_biased"]
        and exact_bolt["matched_var_zero"]
    )
    k1_ent_norm_mean = family_summaries["R5_K1_QA_ENT"]["best_theta_norm"]["mean"]
    bp_bytes = _require_strict_int(rt.get("backprop_bytes"), "rt.backprop_bytes")
    bp_ast = _require_strict_int(hygiene["backprop_ast_calls"], "hyg.backprop_ast_calls")
    bp_raw = _require_strict_int(hygiene["backprop_raw_hits"], "hyg.backprop_raw_hits")

    g3_checks = {
        "backprop_bytes_0": bp_bytes == 0,
        "zero_backprop_calls_ast_raw": (bp_ast == 0 and bp_raw == 0) if bool(g3_cfg["require_zero_backprop_calls"]) else True,
        "zero_lf_label_or_eval_access": (lf_iso_ast == 0 and all_lf_runtime_guarded) if bool(g3_cfg["require_zero_lf_isolation_violations"]) else True,
        "exact_q_qrge2_and_zobolt_proved": exact_q_ok if bool(g3_cfg["require_exact_q_proofs"]) else True,
        "live_step0_qrge2_lower_bias": (live_qrge2_bias < live_qrge1_bias) if bool(g3_cfg["require_live_qrge2_lower_bias_than_qrge1"]) else True,
        "live_zobolt_var_cut_ge_10x": live_var_cut >= float(g3_cfg["min_zobolt_var_cut_ratio"]),
        "r5_k1_qa_ent_non_vacuous": k1_ent_norm_mean >= float(g3_cfg["min_k1_qa_ent_mean_theta_norm"]),
    }
    g3_pass = all(g3_checks.values())

    # Gate 4: Hardware, Live NVML, >=40 R5 Closure Probes, & Zero Hygiene Defects
    peak_vram = _require_finite(rt.get("peak_vram_gib"), "rt.peak_vram_gib")
    alloc_after = _require_strict_int(rt.get("cuda_alloc_after_bytes"), "rt.cuda_alloc_after_bytes")
    tot_toks = _require_strict_int(rt.get("total_tokens_processed"), "rt.total_tokens_processed")
    if enforce_full_eval_count:
        seq_tok = wt2_seq_len - 1
        k_pairs_cfg = _require_strict_int(zcfg["k_pairs"], "zo.k_pairs")
        qa_b_items = _require_strict_int(zcfg["qa_zo_batch_items"], "zo.qa_zo_batch_items")
        sup_b_items = _require_strict_int(zcfg["sup_batch_items"], "zo.sup_batch_items")
        sup_wt_seqs = _require_strict_int(zcfg["sup_wt_batch_seqs"], "zo.sup_wt_batch_seqs")
        n_qa_runs = 5 * len(SEEDS_3)
        n_sup_runs = 2 * len(SEEDS_3)
        min_train_tok = (
            n_qa_runs * n_steps_cfg * (1 + 2 * k_pairs_cfg) * qa_b_items * 25
            + n_sup_runs * n_steps_cfg * (1 + 2 * k_pairs_cfg) * (sup_b_items + sup_wt_seqs * seq_tok)
        )
        min_tokens_floor = wt2_tokens_total + len(expected_arms) * n_eval + min_train_tok
    else:
        min_tokens_floor = wt2_tokens_total + len(expected_arms) * n_eval

    nvml_check = validate_nvml_telemetry(outcomes["nvml_telemetry"], spec, tot_toks, min_tokens=min_tokens_floor)
    hyg_zero = all(
        _require_strict_int(hygiene[k], f"hyg.{k}") == 0
        for k in (
            "bare_assert_count", "ast_dup_def_count", "backprop_ast_calls",
            "backprop_raw_hits", "lf_isolation_ast_violations", "python_home_leaks",
            "python_cr_bytes", "study_cr_files", "study_home_leaks",
            "internal_id_hits", "pycache_count", "weight_file_count", "unlisted_file_count",
        )
    )
    r5_count = _require_strict_int(r5_probes["passed_count"], "r5.passed_count")
    r5_all_ok = _require_strict_bool(r5_probes["all_passed"], "r5.all_passed")

    g4_checks = {
        "peak_vram_within_bounds": float(g4_cfg["min_vram_gib"]) <= peak_vram <= float(g4_cfg["max_vram_gib"]),
        "teardown_cuda_alloc_zero": (alloc_after == 0) if bool(g4_cfg["require_zero_post_teardown_alloc"]) else True,
        "backprop_bytes_0": bp_bytes == 0,
        "nvml_telemetry_complete": nvml_check["pass"] if bool(g4_cfg["require_nvml_telemetry_complete"]) else True,
        "r5_closure_probes_ge_40": r5_all_ok and r5_count >= int(g4_cfg["min_r5_closure_probes"]),
        "hygiene_all_zero_defects": hyg_zero if bool(g4_cfg["require_zero_hygiene_defects"]) else True,
    }
    g4_pass = all(g4_checks.values())

    any_lf_partial = any(
        step0_snr_map[fam] >= min_step0_snr - 1e-12
        and family_summaries[fam]["all_3_seeds_moved_and_selected"] is True
        and family_summaries[fam]["vs_k2_frozen"]["mean_delta"] > 0.0
        and family_summaries[fam]["vs_k2_frozen"]["p_one_sided"] < p_th_1
        and lf_vs_noise_all[fam]["mean_delta"] > 0.0
        and lf_vs_noise_all[fam]["p_one_sided"] < p_vs_noise_th
        for fam in LABEL_FREE_FAMILIES
    )
    if g1_pass and g2_pass and g3_pass and g4_pass:
        decision = "ALL_GATES_PASSED"
        overall_pass = True
    elif g4_pass and g3_pass and any_lf_partial:
        decision = "PARTIAL_UNLOCK"
        overall_pass = False
    else:
        decision = "FALSIFIED"
        overall_pass = False

    spec_summary = {
        "slqw_rot_mode": expected_rot_mode,
        "slqw_base_bpw": _require_finite(anc["slqw_base_bpw"], "anc.slqw_base_bpw"),
        "trainable_params": _require_strict_int(spec["lora_config"]["trainable_params"], "lora.trainable_params"),
        "wt2_eval_seqs": wt2_eval_seqs,
        "wt2_seq_len": wt2_seq_len,
        "middle_band": [int(x) for x in spec["loop_config"]["middle_band"]],
        "n_steps": n_steps_cfg,
        "qa_unlabeled_fit_items": _require_strict_int(bm_cfg["arc_easy"]["qa_unlabeled_fit_items"], "ae.qa_fit"),
        "qa_unlabeled_val_items": _require_strict_int(bm_cfg["arc_easy"]["qa_unlabeled_val_items"], "ae.qa_val"),
    }

    return {
        "schema": SCHEMA_VERDICT,
        "study_slug": STUDY_SLUG,
        "execution_profile": "cpu_only_stdlib_offline_replayed_over_recorded_gpu_outcomes",
        "model": spec["model"],
        "model_snapshot": spec["model_snapshot"],
        "siliqwen2_slqw_filename": spec["siliqwen2_slqw_filename"],
        "siliqwen2_slqw_sha256": spec["siliqwen2_slqw_sha256"],
        "spec_sha256": spec_sha,
        "paired_outcomes_sha256": outcomes_sha,
        "spec_summary": spec_summary,
        "decision": decision,
        "overall_pass": overall_pass,
        "best_lf_arm": best_lf_arm,
        "capture_fraction": _require_finite(capture_frac, "capture_fraction"),
        "shuf_capture_fraction": _require_finite(shuf_capture_frac, "shuf_capture_fraction"),
        "lf_capture_by_arm": lf_capture_by_arm,
        "capture_fraction_arc_chal": _require_finite(capture_frac_ac, "capture_fraction_ac"),
        "shuf_capture_fraction_arc_chal": _require_finite(shuf_capture_frac_ac, "shuf_capture_fraction_ac"),
        "sup_gain_vs_k2_frozen": _require_finite(sup_gain, "sup_gain"),
        "best_lf_gain_vs_k2_frozen": _require_finite(best_lf_gain, "best_lf_gain"),
        "shuf_gain_vs_k2_frozen": _require_finite(shuf_gain, "shuf_gain"),
        "eval_counts": {
            "arc_easy": n_arc_easy,
            "arc_challenge": n_arc_chal,
            "total": n_eval,
            "arc_easy_4c": int(choice_eval["K1_FROZEN"]["n_arc_easy_4c"]),
            "arc_chal_4c": int(choice_eval["K1_FROZEN"]["n_arc_chal_4c"]),
        },
        "anchors": {a: arm_summaries[a] for a in ANCHOR_ARMS},
        "family_summaries": family_summaries,
        "arm_summaries": arm_summaries,
        "comparisons": {
            "best_lf_vs_r5_noise": best_vs_noise,
            "lf_vs_r5_noise_all": lf_vs_noise_all,
            "best_lf_vs_r5_shuf": best_vs_shuf,
            "sup_vs_r5_shuf": sup_vs_shuf,
            "interaction_2x2_best_lf": inter_best_stat,
            "interaction_2x2_qa_ent_matched": inter_ent_stat,
        },
        "exact_q_proofs": {
            "had163_ortho": exact_had,
            "quzo_qrge2_vs_qrge1": exact_qrge,
            "zobolt_inv_mu2": exact_bolt,
        },
        "step0_diagnostics": step0,
        "loopquant_diagnostics": outcomes["loopquant_diagnostics"],
        "runtime_stats": rt,
        "nvml_telemetry": outcomes["nvml_telemetry"],
        "nvml_validation": nvml_check,
        "hygiene": hygiene,
        "r5_closure_probes": r5_probes,
        "gates": {
            "G1_label_free_efficacy": {"pass": g1_pass, "per_arm": g1_per_arm},
            "G2_mechanistic_capture": {"pass": g2_pass, "checks": g2_checks},
            "G3_zero_backprop_isolation": {"pass": g3_pass, "checks": g3_checks},
            "G4_hardware_telemetry_probes": {"pass": g4_pass, "checks": g4_checks},
        },
        "verification_scope": {
            "offline_replayed_in_ci": [
                "qa_selfdistill_spec.json SHA-256 & schema/bounds binding",
                "paired_outcomes.json SHA-256 & 10,000-perm paired sign-flip re-derivation",
                "Pure-Q Fraction proofs (Had16_3 ortho, Q-RGE2 vs Q-RGE1, ZO-BOLT 1/mu^2)",
                f"{r5_count} R5 negative-control closure checks",
                "AST backprop/label-isolation/hygiene/internal-ID scan & NVML validation",
                "Whole-token label-keyed README.md/REPORT.md cross-checks & SHA-256 verdict parity",
            ],
            "recorded_external_gpu_measurements": [
                "SiliQwen 2.0 .slqw payload & WT2-only LoopQuant L12..L15 calibration",
                "0 B-backprop ZO-BOLT trajectories across 21 adapted runs (3 seeds x 7 families)",
                "Held-out ARC-Easy (N=800), ARC-Challenge (N=300), 4-choice letter head_logprobs, & WT2_eval (32x128)",
                "Peak VRAM, zero post-teardown allocation, and 100 Hz live NVML telemetry (UNCONTROLLED_LAPTOP_NOT_CLAIMED)",
            ],
        },
    }


# ---------------------------------------------------------------------------
# Whole-Token, Label-Keyed Prose Cross-Checks (README.md & REPORT.md)
# ---------------------------------------------------------------------------

def line_has_whole_token(text: str, line_pattern: str, token: str) -> bool:
    """Return True iff at least one line matching line_pattern contains token as a whole non-digit-bounded token."""
    line_rx = re.compile(line_pattern)
    val_rx = re.compile(rf"(?<![0-9.+-]){re.escape(token)}(?!\d|\.\d|,\d)")
    for line in text.splitlines():
        if line_rx.search(line) is not None and val_rx.search(line) is not None:
            return True
    return False


def evaluate_doc_crosschecks(verdict: dict[str, Any], docs: dict[str, str]) -> list[dict[str, Any]]:
    """Verify headline, gate, per-family, per-seed, LoopQuant, and NVML figures in README.md & REPORT.md."""
    fs = verdict["family_summaries"]
    anc = verdict["anchors"]
    arm_s = verdict["arm_summaries"]
    s0 = verdict["step0_diagnostics"]
    lq = verdict["loopquant_diagnostics"]
    nv = verdict["nvml_telemetry"]
    rt = verdict["runtime_stats"]
    cmp_d = verdict["comparisons"]
    gates = verdict["gates"]
    best = verdict["best_lf_arm"]
    k2_ae = anc["K2_FROZEN"]["arc_easy_acc_norm"]
    k2_wt = anc["K2_FROZEN"]["wt2_ppl"]

    checks_spec: list[tuple[str, str, str, str]] = [
        # README.md headline whole-token label-keyed checks
        ("README.md", "DOC_RM_DECISION", r"(?i)Decision.*FALSIFIED|overall_pass", verdict["decision"]),
        ("README.md", "DOC_RM_BEST_ARM", rf"`{best}`", f"{fs[best]['arc_easy_acc_norm']['mean']*100:.2f}%"),
        ("README.md", "DOC_RM_BEST_DK2", rf"`{best}`", f"{verdict['best_lf_gain_vs_k2_frozen']*100:+.2f}"),
        ("README.md", "DOC_RM_BEST_PVAL", rf"`{best}`", f"{fs[best]['vs_k2_frozen']['p_one_sided']:.5f}"),
        ("README.md", "DOC_RM_BEST_WT2", rf"`{best}`", f"{fs[best]['wt2_ppl']['mean']:.3f}"),
        ("README.md", "DOC_RM_BEST_CAP", r"(?i)capture", f"{verdict['capture_fraction']*100:.1f}%"),
        ("README.md", "DOC_RM_SUP_GAIN", r"SUP_L_ANS", f"{fs['SUP_L_ANS']['arc_easy_acc_norm']['mean']*100:.2f}%"),
        ("README.md", "DOC_RM_SUP_DK2", r"SUP_L_ANS", f"{verdict['sup_gain_vs_k2_frozen']*100:+.2f}"),
        ("README.md", "DOC_RM_SHUF_CAP", r"R5_QA_SHUF_LABELS", f"{verdict['shuf_capture_fraction']*100:.1f}%"),
        ("README.md", "DOC_RM_NOISE_DK2", r"R5_NOISE_CHOICE", f"{fs['R5_NOISE_CHOICE']['vs_k2_frozen']['mean_delta']*100:+.2f}"),
        ("README.md", "DOC_RM_K2_AE", r"K2_FROZEN", f"{k2_ae*100:.2f}%"),
        ("README.md", "DOC_RM_STEP0_SNR_ENT", r"Step-0.*SNR|LF_QA_CHOICE_ENT", f"{s0['step0_snr_qa_choice_ent']:.3f}"),
        ("README.md", "DOC_RM_STEP0_SNR_WT2", r"Step-0.*SNR|LF_QA_CHOICE_KL_WT2", f"{s0['step0_snr_qa_choice_kl_wt2']:.3f}"),
        ("README.md", "DOC_RM_ZOBOLT_CUT", r"ZO-BOLT", f"{s0['zobolt_var_cut_ratio']:.1f}x"),
        ("README.md", "DOC_RM_QRGE2", r"Q-RGE2", f"{s0['qrge2_abs_diag_bias']:.4f}"),
        ("README.md", "DOC_RM_QRGE1", r"Q-RGE1", f"{s0['qrge1_abs_diag_bias']:.4f}"),
        ("README.md", "DOC_RM_NVML_W", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED|NVML", f"{nv['nvml_avg_power_w']:.2f}"),
        ("README.md", "DOC_RM_NVML_J", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED|NVML", f"{nv['energy_j_per_tok']:.6f}"),
        ("README.md", "DOC_RM_VRAM", r"peak_vram|VRAM", f"{rt['peak_vram_gib']:.3f}"),
        ("README.md", "DOC_RM_BP0", r"backprop", "0"),
        ("README.md", "DOC_RM_R5_CNT", r"R5", str(verdict["r5_closure_probes"]["passed_count"])),
        # REPORT.md metadata, hashes, NVML, LoopQuant, Step-0, and gate summary checks
        ("REPORT.md", "DOC_RP_SPEC_SHA", r"spec_sha256", verdict["spec_sha256"]),
        ("REPORT.md", "DOC_RP_OUT_SHA", r"paired_outcomes_sha256", verdict["paired_outcomes_sha256"]),
        ("REPORT.md", "DOC_RP_DECISION", r"Decision", verdict["decision"]),
        ("REPORT.md", "DOC_RP_GATES", r"Gate Summary|G1_label_free_efficacy", f"G1={gates['G1_label_free_efficacy']['pass']}"),
        ("REPORT.md", "DOC_RP_GATES_4", r"Gate Summary|G4_hardware_telemetry_probes", f"G4={gates['G4_hardware_telemetry_probes']['pass']}"),
        ("REPORT.md", "DOC_RP_LQ_BPW", r"LoopQuant", f"+{lq['overhead_bpw']:.5f}"),
        ("REPORT.md", "DOC_RP_LQ_DRIFT", r"LoopQuant|H15", f"{lq['cal_h15_drift_cut_pct']:+.2f}%"),
        ("REPORT.md", "DOC_RP_ZOBOLT_VAR", r"ZO-BOLT", f"{s0['zobolt_var_cut_ratio']:.1f}x"),
        ("REPORT.md", "DOC_RP_QRGE2", r"Q-RGE2", f"{s0['qrge2_abs_diag_bias']:.4f}"),
        ("REPORT.md", "DOC_RP_QRGE1", r"Q-RGE1", f"{s0['qrge1_abs_diag_bias']:.4f}"),
        ("REPORT.md", "DOC_RP_BEST_VS_NOISE", r"R5_NOISE_CHOICE", f"{cmp_d['best_lf_vs_r5_noise']['p_one_sided']:.5f}"),
        ("REPORT.md", "DOC_RP_2X2_ENT", r"2x2.*LF_QA_CHOICE_ENT|LF_QA_CHOICE_ENT.*R5_K1_QA_ENT", f"{cmp_d['interaction_2x2_qa_ent_matched']['p_one_sided']:.5f}"),
        ("REPORT.md", "DOC_RP_NVML_TAG", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED", "UNCONTROLLED_LAPTOP_NOT_CLAIMED"),
        ("REPORT.md", "DOC_RP_NVML_W", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED", f"{nv['nvml_avg_power_w']:.2f}"),
        ("REPORT.md", "DOC_RP_NVML_J", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED", f"{nv['energy_j_per_tok']:.6f}"),
        ("REPORT.md", "DOC_RP_NVML_TPJ", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED", f"{nv['energy_tok_per_j']:.2f}"),
        ("REPORT.md", "DOC_RP_NVML_WH", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED", f"{nv['energy_wh_run']:.6f}"),
        ("REPORT.md", "DOC_RP_NVML_HZ", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED", f"{nv['nvml_hz']:.1f}"),
        ("REPORT.md", "DOC_RP_NVML_SAMP", r"UNCONTROLLED_LAPTOP_NOT_CLAIMED", str(nv["nvml_samples"])),
        ("REPORT.md", "DOC_RP_VRAM", r"peak_vram_gib", f"{rt['peak_vram_gib']:.3f}"),
    ]

    # Check every anchor row and every adapted family row in REPORT.md Table 1
    for a_name in ANCHOR_ARMS:
        a = anc[a_name]
        row_pat = rf"^\|\s*`{re.escape(a_name)}`\s*\|"
        checks_spec.append(("REPORT.md", f"DOC_RP_T1_{a_name}_AE", row_pat, f"{a['arc_easy_acc_norm']*100:.2f}%"))
        checks_spec.append(("REPORT.md", f"DOC_RP_T1_{a_name}_AC", row_pat, f"{a['arc_chal_acc_norm']*100:.2f}%"))
        checks_spec.append(("REPORT.md", f"DOC_RP_T1_{a_name}_WT2", row_pat, f"{a['wt2_ppl']:.3f}"))

    for fam in ADAPTED_FAMILIES:
        f = fs[fam]
        row_pat = rf"^\|\s*(?:\*\*)?`{re.escape(fam)}`(?:\*\*)?\s*\|"
        checks_spec.append(("REPORT.md", f"DOC_RP_T1_{fam}_AE", row_pat, f"{f['arc_easy_acc_norm']['mean']*100:.2f}%"))
        checks_spec.append(("REPORT.md", f"DOC_RP_T1_{fam}_DK2", row_pat, f"{f['vs_k2_frozen']['mean_delta']*100:+.2f}"))
        checks_spec.append(("REPORT.md", f"DOC_RP_T1_{fam}_PVAL", row_pat, f"{f['vs_k2_frozen']['p_one_sided']:.5f}"))
        checks_spec.append(("REPORT.md", f"DOC_RP_T1_{fam}_WT2", row_pat, f"{f['wt2_ppl']['mean']:.3f}"))
        checks_spec.append(("REPORT.md", f"DOC_RP_T1_{fam}_NORM", row_pat, f"{f['best_theta_norm']['mean']:.3f}"))

    # Check every per-seed row in REPORT.md Table 2
    for fam in ADAPTED_FAMILIES:
        for s in SEEDS_3:
            rn = f"{fam}_seed{s}"
            a = arm_s[rn]
            td = a["train_diagnostics"]
            row_pat = rf"^\|\s*`{re.escape(rn)}`\s*\|"
            checks_spec.append(("REPORT.md", f"DOC_RP_T2_{rn}_AE", row_pat, f"{a['arc_easy_acc_norm']*100:.2f}%"))
            checks_spec.append(("REPORT.md", f"DOC_RP_T2_{rn}_DK2", row_pat, f"{(a['arc_easy_acc_norm'] - k2_ae)*100:+.2f}"))
            checks_spec.append(("REPORT.md", f"DOC_RP_T2_{rn}_WT2", row_pat, f"{a['wt2_ppl']:.3f}"))
            checks_spec.append(("REPORT.md", f"DOC_RP_T2_{rn}_DWT2", row_pat, f"{a['wt2_ppl'] - k2_wt:+.3f}"))
            checks_spec.append(("REPORT.md", f"DOC_RP_T2_{rn}_NORM", row_pat, f"{td['best_theta_norm']:.3f}"))

    results: list[dict[str, Any]] = []
    for doc_name, cid, line_pat, val_tok in checks_spec:
        txt = docs.get(doc_name, "")
        passed = line_has_whole_token(txt, line_pat, val_tok)
        results.append({"id": cid, "doc": doc_name, "passed": passed})

    # Required explicit disclaimers & scope disclosures in both docs
    results.append({
        "id": "DOC_RM_DISCLAIMER",
        "doc": "README.md",
        "passed": (NVML_DISCLAIMER in docs.get("README.md", "")) and ("UNCONTROLLED_LAPTOP_NOT_CLAIMED" in docs.get("README.md", "")),
    })
    results.append({
        "id": "DOC_RP_DISCLAIMER",
        "doc": "REPORT.md",
        "passed": (NVML_DISCLAIMER in docs.get("REPORT.md", "")) and ("Provenance Table" in docs.get("REPORT.md", "")),
    })
    return results


# ---------------------------------------------------------------------------
# 92 R5 / Closure Negative-Control Probes
# ---------------------------------------------------------------------------

def _make_synthetic_passing_outcomes(
    spec: dict[str, Any],
    spec_sha: str,
    *,
    n_ae: int = 40,
    n_ac: int = 12,
    wt2_tokens: float = 512.0,
    n_ae_4c: int | None = None,
    n_ac_4c: int | None = None,
    total_tokens: int = 1_000_000,
) -> tuple[dict[str, Any], dict[str, Any]]:
    ae_4c = n_ae if n_ae_4c is None else int(n_ae_4c)
    ac_4c = n_ac if n_ac_4c is None else int(n_ac_4c)
    suites = ["arc_easy"] * n_ae + ["arc_challenge"] * n_ac
    item_ids = [f"ae_{i}" for i in range(n_ae)] + [f"ac_{i}" for i in range(n_ac)]

    def _mk_vec(n_ones_ae: int, n_ones_ac: int) -> dict[str, list[Any]]:
        s_ae = round(n_ones_ae * n_ae / 40)
        s_ac = round(n_ones_ac * n_ac / 12)
        an = [1 if i < s_ae else 0 for i in range(n_ae)] + [1 if i < s_ac else 0 for i in range(n_ac)]
        return {
            "acc_norm": an,
            "acc_01": list(an),
            "ans_acc_tok": list(an),
            "L_ans": [-2.5 if x else -3.0 for x in an],
        }

    eval_arms: dict[str, Any] = {
        "K1_FROZEN": _mk_vec(28, 5),
        "K2_FROZEN": _mk_vec(28, 5),
        "K2_LQ_ONLY": _mk_vec(29, 5),
    }
    choice_eval: dict[str, Any] = {
        "K1_FROZEN": {"arc_easy_choice_acc": 0.72, "arc_easy_choice_kl_to_k1": 0.0, "arc_easy_choice_ent": 0.45, "arc_chal_choice_acc": 0.45, "n_arc_easy_4c": ae_4c, "n_arc_chal_4c": ac_4c},
        "K2_FROZEN": {"arc_easy_choice_acc": 0.69, "arc_easy_choice_kl_to_k1": 0.14, "arc_easy_choice_ent": 0.58, "arc_chal_choice_acc": 0.42, "n_arc_easy_4c": ae_4c, "n_arc_chal_4c": ac_4c},
        "K2_LQ_ONLY": {"arc_easy_choice_acc": 0.70, "arc_easy_choice_kl_to_k1": 0.11, "arc_easy_choice_ent": 0.54, "arc_chal_choice_acc": 0.43, "n_arc_easy_4c": ae_4c, "n_arc_chal_4c": ac_4c},
    }
    wt2_eval: dict[str, Any] = {
        "K1_FROZEN": {"wt2_nll": math.log(25.2), "wt2_ppl": 25.2, "wt2_tokens": float(wt2_tokens)},
        "K2_FROZEN": {"wt2_nll": math.log(25.7), "wt2_ppl": 25.7, "wt2_tokens": float(wt2_tokens)},
        "K2_LQ_ONLY": {"wt2_nll": math.log(25.8), "wt2_ppl": 25.8, "wt2_tokens": float(wt2_tokens)},
    }
    train_stats: dict[str, Any] = {}
    fam_ones = {
        "LF_QA_CHOICE_KL": (34, 6, 25.55, 0.011, True, 0.74, 0.04),
        "LF_QA_CHOICE_ENT": (33, 6, 25.60, 0.012, True, 0.73, 0.07),
        "LF_QA_CHOICE_KL_WT2": (35, 7, 25.35, 0.010, True, 0.75, 0.03),
        "SUP_L_ANS": (36, 7, 25.75, 0.012, False, 0.76, 0.09),
        "R5_QA_SHUF_LABELS": (31, 6, 25.65, 0.012, False, 0.70, 0.12),
        "R5_NOISE_CHOICE": (18, 3, 35.0, 0.013, True, 0.25, 2.40),
        "R5_K1_QA_ENT": (28, 5, 25.25, 0.011, True, 0.72, 0.02),
    }
    for fam, (o_ae, o_ac, ppl, qbias, zlbl, c_acc, c_kl) in fam_ones.items():
        for s in SEEDS_3:
            rn = f"{fam}_seed{s}"
            eval_arms[rn] = _mk_vec(o_ae, o_ac)
            choice_eval[rn] = {
                "arc_easy_choice_acc": c_acc,
                "arc_easy_choice_kl_to_k1": c_kl,
                "arc_easy_choice_ent": 0.42,
                "arc_chal_choice_acc": 0.44,
                "n_arc_easy_4c": ae_4c,
                "n_arc_chal_4c": ac_4c,
            }
            wt2_eval[rn] = {"wt2_nll": math.log(ppl), "wt2_ppl": ppl, "wt2_tokens": float(wt2_tokens)}
            train_stats[rn] = {
                "arm_name": rn,
                "seed_id": s,
                "zero_task_labels": zlbl,
                "runtime_label_guard_checked": zlbl,
                "n_steps": 16,
                "accepted_steps": 12,
                "best_val_step": 12,
                "best_theta_norm": 3.5,
                "final_theta_norm": 3.5,
                "best_lm_head_norm": 1.1,
                "pooled_split_half_snr": 2.4,
                "qrge_abs_diag_bias": qbias,
                "cal_val_step0": {"sel_score": -0.15},
                "cal_val_best": {"sel_score": -0.08},
            }

    lq_layers = {
        f"L{int(li)}": {
            "lctc_k1": {"bytes": 100000},
            "lctc_k2": {"bytes": 72032},
            "linears": {
                "q_proj": {"func_mse_cut_pct": 50.0},
                "o_proj": {"func_mse_cut_pct": 75.0},
            },
        }
        for li in spec["loop_config"]["middle_band"]
    }
    cldc_b = 145408
    lctc_b = sum(v["lctc_k1"]["bytes"] + v["lctc_k2"]["bytes"] for v in lq_layers.values())
    tot_lq_b = cldc_b + lctc_b
    dur = 100.0
    avg_w = 70.0
    ej = avg_w * dur
    toks = int(total_tokens)
    outcomes = {
        "schema": SCHEMA_OUTCOMES,
        "study_slug": STUDY_SLUG,
        "spec_sha256": spec_sha,
        "eval_item_ids": item_ids,
        "eval_suites": suites,
        "eval_arms": eval_arms,
        "choice_eval": choice_eval,
        "wt2_eval": wt2_eval,
        "train_stats": train_stats,
        "step0_diagnostics": {
            "k_diag": 12.0,
            "step0_mean_qa_kl_nats": 0.145,
            "step0_mean_qa_ent_nats": 0.580,
            "zobolt_qa_kl_matched_fd_var": 0.05,
            "zobolt_qa_kl_mismatched_fd_var": 25.0,
            "zobolt_var_cut_ratio": 500.0,
            "qrge1_mean_u1u1_over_d": 1.071,
            "qrge2_mean_u1u2_over_d": 1.012,
            "qrge1_abs_diag_bias": 0.071,
            "qrge2_abs_diag_bias": 0.012,
            "step0_snr_qa_choice_kl": 2.8,
            "step0_snr_qa_choice_ent": 2.4,
            "step0_snr_qa_choice_kl_wt2": 3.1,
        },
        "loopquant_diagnostics": {
            "layers": lq_layers,
            "cldc_fp16_bytes": cldc_b,
            "lctc_fp16_bytes": lctc_b,
            "total_overhead_bytes": tot_lq_b,
            "min_func_mse_cut_pct": 50.0,
            "max_func_mse_cut_pct": 75.0,
            "mean_func_mse_cut_pct": 62.5,
            "cal_h15_base_cos_drift": 0.01,
            "cal_h15_lq_cos_drift": 0.0075,
            "cal_h15_drift_cut_pct": 25.0,
            "overhead_bpw": (float(tot_lq_b) * 8.0) / float(QWEN2_TOTAL_PARAMS),
        },
        "sanity_checks": {"sanity_nll": 2.5},
        "nvml_telemetry": {
            "provenance_tag": "UNCONTROLLED_LAPTOP_NOT_CLAIMED",
            "disclaimer": NVML_DISCLAIMER,
            "duration_s": dur,
            "tokens_processed": toks,
            "nvml_samples": 9800,
            "nvml_hz": 98.0,
            "nvml_avg_power_w": avg_w,
            "energy_j_total": ej,
            "energy_j_per_tok": ej / float(toks),
            "energy_tok_per_j": float(toks) / ej,
            "energy_wh_run": ej / 3600.0,
            "gpu_temp_c": 75.0,
            "gpu_temp_mean_c": 71.0,
            "throttle_reasons_mask": 0x404,
            "unknown_throttle_bits": 0,
            "power_getter_fails": 0,
            "temp_getter_fails": 0,
            "throttle_getter_fails": 0,
            "telemetry_complete": True,
        },
        "runtime_stats": {
            "peak_vram_gib": 4.8,
            "backprop_bytes": 0,
            "cuda_alloc_after_bytes": 0,
            "total_tokens_processed": toks,
            "rot_mode": int(spec["immutable_anchors"]["slqw_rot_mode"]),
        },
    }
    hyg = {
        "bare_assert_count": 0,
        "ast_dup_def_count": 0,
        "backprop_ast_calls": 0,
        "backprop_raw_hits": 0,
        "lf_isolation_ast_violations": 0,
        "python_home_leaks": 0,
        "python_cr_bytes": 0,
        "study_cr_files": 0,
        "study_home_leaks": 0,
        "internal_id_hits": 0,
        "pycache_count": 0,
        "weight_file_count": 0,
        "unlisted_file_count": 0,
    }
    return outcomes, hyg


def run_r5_closure_checks(spec: dict[str, Any], spec_sha: str) -> dict[str, Any]:
    """Execute 92 adversarial R5 closure checks proving fail-closed behavior on every contract boundary."""
    blocked: list[str] = []

    def _expect_raises(fn: Any, exc_types: tuple[type[Exception], ...], tag: str) -> None:
        try:
            fn()
        except exc_types:
            blocked.append(tag)
            return
        raise StudyVerificationError("R5_DID_NOT_REJECT", f"R5 closure check failed to reject hostile input: {tag}")

    # 1-7: Strict JSON, type, and BOS contract checks
    _expect_raises(lambda: parse_json_bytes_strict(b'{"a":1,"a":2}', "p1"), (StudyVerificationError,), "r5_01_dup_json_key")
    _expect_raises(lambda: parse_json_bytes_strict(b'{"a":1}\r\n', "p2"), (HygieneError,), "r5_02_cr_byte")
    _expect_raises(lambda: parse_json_bytes_strict(b'{"a":NaN}', "p3"), (StudyVerificationError,), "r5_03_nan_json")
    _expect_raises(lambda: parse_json_bytes_strict(b'{"a":' + b"9" * 80 + b"}", "p4"), (StudyVerificationError,), "r5_04_int_digit_overflow")
    _expect_raises(lambda: _require_strict_int(True, "bool_as_int"), (StudyVerificationError,), "r5_05_bool_as_int")
    require_ok(not _strict_json_eq(True, 1) and not _strict_json_eq(False, 0), "R5_JSON_EQ", "strict_json_eq bool/int failed")
    blocked.append("r5_06_strict_json_eq_bool_vs_int")
    _expect_raises(lambda: validate_bos_guard([1, 2, 3], bos_id=QWEN2_BOS_TOKEN_ID, label="p7"), (BosContractError,), "r5_07_bos_missing")

    # 8-11: AST backprop & duplicate-def detection checks
    bw_tok, ag_tok = _backprop_call_tokens()
    bad_bw = f"def f(x):\n    x.{bw_tok}()\n".encode("utf-8")
    require_ok(scan_python_ast_source(bad_bw, "bad_bw")["backprop_ast_calls"] >= 1, "R5_AST_BW", "Failed to detect direct backprop call")
    blocked.append("r5_08_ast_direct_backprop_detected")

    bad_getattr = f"def f(x):\n    getattr(x, '{bw_tok[:4]}' + '{bw_tok[4:]}')()\n".encode("utf-8")
    require_ok(scan_python_ast_source(bad_getattr, "bad_ga")["backprop_ast_calls"] >= 1, "R5_AST_GA", "Failed to detect folded getattr backprop")
    blocked.append("r5_09_ast_folded_getattr_backprop_detected")

    bad_ag = f"def f(x):\n    torch.{ag_tok}.grad(x, x)\n".encode("utf-8")
    require_ok(scan_python_ast_source(bad_ag, "bad_ag")["backprop_ast_calls"] >= 1, "R5_AST_AG", "Failed to detect ag-grad call")
    blocked.append("r5_10_ast_ag_grad_detected")

    bad_dup = b"def dup():\n    return 1\ndef dup():\n    return 2\n"
    require_ok(scan_python_ast_source(bad_dup, "bad_dup")["ast_dup_def_count"] == 1, "R5_AST_DUP", "Failed to detect AST_DUP_DEF")
    blocked.append("r5_11_ast_dup_def_detected")

    # 12: Symlink traversal rejection check
    with tempfile.TemporaryDirectory() as td:
        real_f = Path(td) / "real.txt"
        real_f.write_bytes(b"ok\n")
        link_f = Path(td) / "link.txt"
        os.symlink(str(real_f), str(link_f))
        _expect_raises(lambda: read_regular_bytes_nofollow(link_f), (OSError, HygieneError), "r5_12_symlink_leaf_rejected")

    # 13-14: Pure-Q exact math checks
    eq_qrge = prove_quzo_qrge_bias_exact_q()
    require_ok(eq_qrge["qrge2_exact_unbiased"] and eq_qrge["qrge1_strictly_biased"], "R5_EXACT_QRGE", "Q-RGE2 exact Q failed")
    blocked.append("r5_13_exact_q_qrge2_unbiased_vs_qrge1")
    eq_bolt = prove_zobolt_inv_mu2_cancellation_exact_q()
    require_ok(eq_bolt["matched_var_zero"], "R5_EXACT_BOLT", "ZO-BOLT exact Q failed")
    blocked.append("r5_14_exact_q_zobolt_inv_mu2_cancel")

    # 15-92: Gate, AST evasion, JSON/anchor/NVML/bounds, & label-isolation checks
    dummy_r5 = {"passed_count": 92, "all_passed": True, "checks": []}
    fast_spec = json.loads(json.dumps(spec))
    for gname in ("G1_label_free_efficacy", "G2_mechanistic_capture", "G3_zero_backprop_isolation"):
        fast_spec["falsification_gates"][gname]["n_perm"] = 500
    base_out, base_hyg = _make_synthetic_passing_outcomes(fast_spec, spec_sha)

    def _clone() -> tuple[dict[str, Any], dict[str, Any]]:
        return json.loads(json.dumps(base_out)), dict(base_hyg)

    v_ok = derive_verdict_from_outcomes(fast_spec, spec_sha, base_out, "0" * 64, base_hyg, dummy_r5, enforce_full_eval_count=False)
    require_ok(v_ok["overall_pass"] is True and v_ok["decision"] == "ALL_GATES_PASSED", "R5_SYNTH_BASE", "Synthetic passing baseline did not pass")

    o15, h15 = _clone()
    o15["spec_sha256"] = "f" * 64
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o15, "0" * 64, h15, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_15_spec_sha_tamper")

    o16, h16 = _clone()
    o16["runtime_stats"]["peak_vram_gib"] = 0.0
    require_ok(not derive_verdict_from_outcomes(fast_spec, spec_sha, o16, "0" * 64, h16, dummy_r5, enforce_full_eval_count=False)["gates"]["G4_hardware_telemetry_probes"]["pass"], "R5_VRAM0", "0.0 GiB VRAM must fail G4")
    blocked.append("r5_16_zero_vram_rejected")

    o17, h17 = _clone()
    o17["runtime_stats"]["peak_vram_gib"] = 6.6
    require_ok(not derive_verdict_from_outcomes(fast_spec, spec_sha, o17, "0" * 64, h17, dummy_r5, enforce_full_eval_count=False)["gates"]["G4_hardware_telemetry_probes"]["pass"], "R5_VRAM_HI", ">6.5 GiB VRAM must fail G4")
    blocked.append("r5_17_excess_vram_rejected")

    o18, h18 = _clone()
    o18["runtime_stats"]["cuda_alloc_after_bytes"] = 512
    require_ok(not derive_verdict_from_outcomes(fast_spec, spec_sha, o18, "0" * 64, h18, dummy_r5, enforce_full_eval_count=False)["gates"]["G4_hardware_telemetry_probes"]["pass"], "R5_ALLOC", "Non-zero teardown must fail G4")
    blocked.append("r5_18_nonzero_teardown_alloc")

    o19, h19 = _clone()
    o19["runtime_stats"]["backprop_bytes"] = 1
    v19 = derive_verdict_from_outcomes(fast_spec, spec_sha, o19, "0" * 64, h19, dummy_r5, enforce_full_eval_count=False)
    require_ok(not v19["gates"]["G3_zero_backprop_isolation"]["pass"] and not v19["gates"]["G4_hardware_telemetry_probes"]["pass"], "R5_BP_BYTES", "backprop_bytes>0 must fail G3 & G4")
    blocked.append("r5_19_nonzero_backprop_bytes")

    o20, h20 = _clone()
    o20["nvml_telemetry"]["disclaimer"] = "tampered"
    require_ok(not derive_verdict_from_outcomes(fast_spec, spec_sha, o20, "0" * 64, h20, dummy_r5, enforce_full_eval_count=False)["gates"]["G4_hardware_telemetry_probes"]["pass"], "R5_NVML_DISC", "Tampered disclaimer must fail G4")
    blocked.append("r5_20_nvml_disclaimer_tamper")

    o21, h21 = _clone()
    o21["nvml_telemetry"]["throttle_reasons_mask"] = (1 << 20)
    o21["nvml_telemetry"]["unknown_throttle_bits"] = (1 << 20)
    require_ok(not derive_verdict_from_outcomes(fast_spec, spec_sha, o21, "0" * 64, h21, dummy_r5, enforce_full_eval_count=False)["gates"]["G4_hardware_telemetry_probes"]["pass"], "R5_NVML_TH", "Unknown throttle bits must fail G4")
    blocked.append("r5_21_nvml_unknown_throttle_bits")

    o22, h22 = _clone()
    o22["nvml_telemetry"]["nvml_hz"] = 12.0
    require_ok(not derive_verdict_from_outcomes(fast_spec, spec_sha, o22, "0" * 64, h22, dummy_r5, enforce_full_eval_count=False)["gates"]["G4_hardware_telemetry_probes"]["pass"], "R5_NVML_HZ", "Low NVML Hz must fail G4")
    blocked.append("r5_22_nvml_low_hz")

    o23, h23 = _clone()
    for fam in LABEL_FREE_FAMILIES:
        for s in SEEDS_3:
            o23["wt2_eval"][f"{fam}_seed{s}"]["wt2_ppl"] = 26.2
            o23["wt2_eval"][f"{fam}_seed{s}"]["wt2_nll"] = math.log(26.2)
    require_ok(not derive_verdict_from_outcomes(fast_spec, spec_sha, o23, "0" * 64, h23, dummy_r5, enforce_full_eval_count=False)["gates"]["G1_label_free_efficacy"]["pass"], "R5_WT2_DEG", "WT2 degradation > +0.15 must fail G1")
    blocked.append("r5_23_g1_wt2_degradation")

    o24, h24 = _clone()
    for s in SEEDS_3:
        o24["train_stats"][f"R5_NOISE_CHOICE_seed{s}"]["best_theta_norm"] = 0.0
        o24["train_stats"][f"R5_NOISE_CHOICE_seed{s}"]["best_lm_head_norm"] = 0.0
    require_ok(not derive_verdict_from_outcomes(fast_spec, spec_sha, o24, "0" * 64, h24, dummy_r5, enforce_full_eval_count=False)["gates"]["G2_mechanistic_capture"]["pass"], "R5_NOISE_NORM", "Zero-norm R5_NOISE_CHOICE must fail G2")
    blocked.append("r5_24_g2_zero_norm_r5_noise")

    o25, h25 = _clone()
    for s in SEEDS_3:
        o25["train_stats"][f"R5_QA_SHUF_LABELS_seed{s}"]["best_theta_norm"] = 0.0
        o25["train_stats"][f"R5_QA_SHUF_LABELS_seed{s}"]["best_lm_head_norm"] = 0.0
    require_ok(not derive_verdict_from_outcomes(fast_spec, spec_sha, o25, "0" * 64, h25, dummy_r5, enforce_full_eval_count=False)["gates"]["G2_mechanistic_capture"]["pass"], "R5_SHUF_NORM", "Zero-norm R5_QA_SHUF_LABELS must fail G2")
    blocked.append("r5_25_g2_zero_norm_r5_shuf")

    o26, h26 = _clone()
    for s in SEEDS_3:
        o26["train_stats"][f"R5_K1_QA_ENT_seed{s}"]["best_theta_norm"] = 0.0
        o26["train_stats"][f"R5_K1_QA_ENT_seed{s}"]["best_lm_head_norm"] = 0.0
    require_ok(not derive_verdict_from_outcomes(fast_spec, spec_sha, o26, "0" * 64, h26, dummy_r5, enforce_full_eval_count=False)["gates"]["G3_zero_backprop_isolation"]["pass"], "R5_K1_NORM", "Zero-norm R5_K1_QA_ENT must fail G3")
    blocked.append("r5_26_g3_zero_norm_r5_k1_ent")

    _expect_raises(lambda: parse_json_bytes_strict(b'{"x":1e999}', "p27"), (StudyVerificationError,), "r5_27_json_1e999_inf_rejected")
    require_ok(not _strict_json_eq({"x": float("inf")}, {"x": float("inf")}), "R5_EQ_INF", "strict_json_eq accepted inf")
    o28, h28 = _clone()
    o28["step0_diagnostics"]["step0_snr_qa_choice_kl"] = float("inf")
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o28, "0" * 64, h28, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_28_in_memory_inf_rejected")

    o29, h29 = _clone()
    o29["step0_diagnostics"]["zobolt_var_cut_ratio"] = 999.0
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o29, "0" * 64, h29, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_29_step0_ratio_tamper")

    o30, h30 = _clone()
    o30["loopquant_diagnostics"]["overhead_bpw"] = 99.0
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o30, "0" * 64, h30, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_30_lq_overhead_bpw_tamper")

    o31, h31 = _clone()
    o31["sanity_checks"]["sanity_nll"] = 999.0
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o31, "0" * 64, h31, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_31_sanity_nll_oob_tamper")

    o32, h32 = _clone()
    o32["runtime_stats"]["rot_mode"] = 99
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o32, "0" * 64, h32, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_32_rot_mode_mismatch")

    o33, h33 = _clone()
    o33["eval_item_ids"] = ["dup"] * len(o33["eval_item_ids"])
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o33, "0" * 64, h33, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_33_dup_eval_item_ids")

    o34, h34 = _clone()
    o34["runtime_stats"]["total_tokens_processed"] = 100
    o34["nvml_telemetry"]["tokens_processed"] = 100
    ej_34 = o34["nvml_telemetry"]["energy_j_total"]
    o34["nvml_telemetry"]["energy_j_per_tok"] = ej_34 / 100.0
    o34["nvml_telemetry"]["energy_tok_per_j"] = 100.0 / ej_34
    v34 = derive_verdict_from_outcomes(fast_spec, spec_sha, o34, "0" * 64, h34, dummy_r5, enforce_full_eval_count=False)
    require_ok(not v34["nvml_validation"]["pass"] and not v34["gates"]["G4_hardware_telemetry_probes"]["pass"], "R5_NVML_TOK", "tokens=100 must fail NVML & G4")
    blocked.append("r5_34_nvml_tokens_below_floor")

    o35, h35 = _clone()
    o35["eval_arms"]["K1_FROZEN"]["acc_01"] = [1]
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o35, "0" * 64, h35, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_35_trunc_eval_vec_and_nonbinary")

    o35b, h35b = _clone()
    o35b["eval_arms"]["K1_FROZEN"]["acc_01"] = [True] * len(o35b["eval_suites"])
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o35b, "0" * 64, h35b, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_35b_bool_as_binary_acc")

    o36, h36 = _clone()
    o36["wt2_eval"]["K1_FROZEN"]["wt2_ppl"] = 1.0
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o36, "0" * 64, h36, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_36_wt2_ppl_exp_nll_mismatch")

    o36b, h36b = _clone()
    o36b["wt2_eval"]["K1_FROZEN"]["wt2_tokens"] = -5
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o36b, "0" * 64, h36b, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_36b_neg_wt2_tokens")

    fstr_ga = f"def f(x):\n    getattr(x, f\"{{'{bw_tok[:4]}'}}{{'{bw_tok[4:]}'}}\")()\n".encode("utf-8")
    var_ga = f"def f(x):\n    nm = '{bw_tok[:4]}' + '{bw_tok[4:]}'\n    getattr(x, nm)()\n".encode("utf-8")
    join_ga = f"def f(x):\n    getattr(x, ''.join(['{bw_tok[:4]}', '{bw_tok[4:]}']))()\n".encode("utf-8")
    require_ok(
        scan_python_ast_source(fstr_ga, "fstr_ga")["backprop_ast_calls"] >= 1
        and scan_python_ast_source(var_ga, "var_ga")["backprop_ast_calls"] >= 1
        and scan_python_ast_source(join_ga, "join_ga")["backprop_ast_calls"] >= 1,
        "R5_AST_FSTR",
        "AST failed to detect f-string/var/join getattr evasion",
    )
    blocked.append("r5_37_ast_fstring_var_join_getattr")

    alias_bw = f"def f(x):\n    fn = x.{bw_tok}\n    fn()\n".encode("utf-8")
    ag_call = f"import operator\ndef f(x):\n    operator.attrgetter('{bw_tok}')(x)()\n".encode("utf-8")
    imp_ag = f"import importlib\ndef f():\n    return importlib.import_module('torch.{ag_tok}')\n".encode("utf-8")
    nested_dup = b"def f():\n    if True:\n        def g(): return 1\n        def g(): return 2\n"
    require_ok(
        scan_python_ast_source(alias_bw, "alias_bw")["backprop_ast_calls"] >= 1
        and scan_python_ast_source(ag_call, "ag_call")["backprop_ast_calls"] >= 1
        and scan_python_ast_source(imp_ag, "imp_ag")["backprop_ast_calls"] >= 1
        and scan_python_ast_source(nested_dup, "nested_dup")["ast_dup_def_count"] == 1,
        "R5_AST_ALIAS",
        "AST failed to detect alias/attrgetter/importlib/nested dup-def",
    )
    blocked.append("r5_38_ast_alias_attrgetter_importlib_nested_dup")

    o39, h39 = _clone()
    o39["train_stats"]["SUP_L_ANS_seed101"]["zero_task_labels"] = True
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o39, "0" * 64, h39, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_39_train_stats_sup_zlbl_and_bounds")

    o39b, h39b = _clone()
    o39b["train_stats"]["LF_QA_CHOICE_KL_seed101"]["final_theta_norm"] = 999.0
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o39b, "0" * 64, h39b, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_39b_train_stats_final_norm_oob")

    o39c, h39c = _clone()
    o39c["train_stats"]["LF_QA_CHOICE_KL_seed101"]["best_val_step"] = 0
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o39c, "0" * 64, h39c, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_39c_step0_rollback_nonzero_norm")

    o40, h40 = _clone()
    o40["nvml_telemetry"]["gpu_temp_c"] = -50.0
    o40["nvml_telemetry"]["gpu_temp_mean_c"] = 100.0
    v40 = derive_verdict_from_outcomes(fast_spec, spec_sha, o40, "0" * 64, h40, dummy_r5, enforce_full_eval_count=False)
    require_ok(not v40["nvml_validation"]["pass"] and not v40["gates"]["G4_hardware_telemetry_probes"]["pass"], "R5_NVML_TEMP", "Inverted NVML temp must fail G4")
    o40b, h40b = _clone()
    o40b["nvml_telemetry"]["nvml_avg_power_w"] = 900.0
    o40b["nvml_telemetry"]["energy_j_total"] = 900.0 * o40b["nvml_telemetry"]["duration_s"]
    o40b["nvml_telemetry"]["energy_j_per_tok"] = o40b["nvml_telemetry"]["energy_j_total"] / float(o40b["nvml_telemetry"]["tokens_processed"])
    o40b["nvml_telemetry"]["energy_tok_per_j"] = float(o40b["nvml_telemetry"]["tokens_processed"]) / o40b["nvml_telemetry"]["energy_j_total"]
    o40b["nvml_telemetry"]["energy_wh_run"] = o40b["nvml_telemetry"]["energy_j_total"] / 3600.0
    v40b = derive_verdict_from_outcomes(fast_spec, spec_sha, o40b, "0" * 64, h40b, dummy_r5, enforce_full_eval_count=False)
    require_ok(not v40b["nvml_validation"]["pass"] and not v40b["gates"]["G4_hardware_telemetry_probes"]["pass"], "R5_NVML_PWR", "Power > 600W must fail G4")
    blocked.append("r5_40_nvml_temp_power_bounds")

    with tempfile.TemporaryDirectory() as td:
        td_p = Path(td)
        sub_d = td_p / "adir"
        sub_d.mkdir()
        _expect_raises(lambda: read_regular_bytes_nofollow(sub_d), (HygieneError,), "r5_41_dir_as_regular_file_rejected")

    p_reord = json.loads(json.dumps(fast_spec))
    p_reord["arms"]["all_eval_arms"] = list(reversed(p_reord["arms"]["all_eval_arms"]))
    v_reord = derive_verdict_from_outcomes(p_reord, spec_sha, base_out, "0" * 64, base_hyg, dummy_r5, enforce_full_eval_count=False)
    require_ok(v_reord["overall_pass"] is True, "R5_ARM_REORD", "Reordered spec arms should pass set equality")
    p_dup = json.loads(json.dumps(fast_spec))
    p_dup["arms"]["all_eval_arms"][-1] = p_dup["arms"]["all_eval_arms"][0]
    _expect_raises(lambda: derive_verdict_from_outcomes(p_dup, spec_sha, base_out, "0" * 64, base_hyg, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_42_spec_arm_set_enforced")

    lf_tok = _lf_forbidden_tokens()[0]
    ev_tok = _lf_forbidden_tokens()[2]
    bad_lf_ast = f"def train_lf_qa_zo_arm(x):\n    return x['{lf_tok}']\n".encode("utf-8")
    bad_ev_ast = f"def hoist_qa_choice_states({ev_tok}):\n    return {ev_tok}\n".encode("utf-8")
    require_ok(
        scan_python_ast_source(bad_lf_ast, "bad_lf")["lf_isolation_ast_violations"] >= 1
        and scan_python_ast_source(bad_ev_ast, "bad_ev")["lf_isolation_ast_violations"] >= 1,
        "R5_LF_AST",
        "AST label/eval isolation scanner failed to catch leak in LF function",
    )
    blocked.append("r5_43_ast_lf_label_and_eval_leak_detected")

    _expect_raises(
        lambda: assert_unlabeled_qa_item({"split": "cal", "options": ["a", "b", "c", "d"], lf_tok: 0}),
        (StudyVerificationError,),
        "r5_44_runtime_lf_gold_label_rejected",
    )

    o45, h45 = _clone()
    o45["step0_diagnostics"]["step0_snr_qa_choice_kl"] = 0.8
    o45["step0_diagnostics"]["step0_snr_qa_choice_ent"] = 0.7
    o45["step0_diagnostics"]["step0_snr_qa_choice_kl_wt2"] = 0.9
    require_ok(not derive_verdict_from_outcomes(fast_spec, spec_sha, o45, "0" * 64, h45, dummy_r5, enforce_full_eval_count=False)["gates"]["G1_label_free_efficacy"]["pass"], "R5_SNR_LO", "Step-0 SNR < 1.5 must fail G1")
    blocked.append("r5_45_g1_step0_snr_below_1p5_rejected")

    o46, h46 = _clone()
    for fam in LABEL_FREE_FAMILIES:
        o46["train_stats"][f"{fam}_seed101"]["best_val_step"] = 0
        o46["train_stats"][f"{fam}_seed101"]["best_theta_norm"] = 0.0
        o46["train_stats"][f"{fam}_seed101"]["best_lm_head_norm"] = 0.0
    require_ok(not derive_verdict_from_outcomes(fast_spec, spec_sha, o46, "0" * 64, h46, dummy_r5, enforce_full_eval_count=False)["gates"]["G1_label_free_efficacy"]["pass"], "R5_ROLLBACK", "Rollback best_val_step==0 must fail G1")
    blocked.append("r5_46_g1_rollback_step0_rejected")

    o47, h47 = _clone()
    for s in SEEDS_3:
        o47["eval_arms"][f"R5_NOISE_CHOICE_seed{s}"]["acc_norm"] = [1 if i < 29 else 0 for i in range(40)] + [1 if i < 5 else 0 for i in range(12)]
    require_ok(not derive_verdict_from_outcomes(fast_spec, spec_sha, o47, "0" * 64, h47, dummy_r5, enforce_full_eval_count=False)["gates"]["G2_mechanistic_capture"]["pass"], "R5_NOISE_NODEG", "Non-degrading R5_NOISE_CHOICE must fail G2")
    blocked.append("r5_47_g2_non_degrading_r5_noise_rejected")

    bad_evasions = (
        ("vars", f"def f(t):\n    vars(t)['{bw_tok[:4]}' + '{bw_tok[4:]}']()\n"),
        ("dunder_dict", f"def f(t):\n    t.__dict__['{bw_tok[:4]}' + '{bw_tok[4:]}']()\n"),
        ("builtins_sub", f"def f(t):\n    __builtins__['get' + 'attr'](t, '{bw_tok[:4]}' + '{bw_tok[4:]}')()\n"),
        ("setattr", "def f(t):\n    setattr(t, 'x', 1)\n"),
        ("delattr", "def f(t):\n    delattr(t, 'x')\n"),
        ("locals", "def f(t):\n    return locals()['t']\n"),
        ("globals", "def f(t):\n    return globals()['t']\n"),
        ("sys_modules", f"import sys\ndef f():\n    return sys.modules['torch.{ag_tok}']\n"),
        ("from_sys", "from sys import modules\n"),
        ("sys_sub", "import sys\ndef f():\n    return sys['modules']\n"),
        ("sys_alias", "import sys as s\ndef f():\n    return s.stdout\n"),
        ("dict_unpack_ga", f"def f(t):\n    d = {{**{{'k': '{bw_tok[:4]}' + '{bw_tok[4:]}'}}}}\n    return getattr(t, d['k'])()\n"),
        ("sub_bw", f"def f(d):\n    return d['{bw_tok[:4]}' + '{bw_tok[4:]}']()\n"),
        ("sub_eval_call", "def f(d):\n    return d['eval']('1')\n"),
        ("getattr_dict", "def f(t):\n    return getattr(t, '__dict__')\n"),
        ("scoped_shadow", f"def f1(x):\n    nm = '{bw_tok[:4]}' + '{bw_tok[4:]}'\n    return getattr(x, nm)()\ndef f2(x):\n    nm = 'ok'\n    return getattr(x, nm)\n"),
    )
    for ev_name, ev_src in bad_evasions:
        ev_res = scan_python_ast_source(ev_src.encode("utf-8"), f"ev_{ev_name}")
        require_ok(ev_res["backprop_ast_calls"] >= 1, "R5_AST_EVASION", f"AST evasion {ev_name} bypassed scan_python_ast_source")
    blocked.append("r5_48_ast_vars_dict_builtins_setattr_sys_evasion")

    lf_evasions = (
        ("concat_sub", "def train_lf_qa_zo_arm(x):\n    return x['gold' + '_idx']\n"),
        ("fstr_sub", "def train_lf_qa_zo_arm(x):\n    return x[f\"{'gold'}{'_idx'}\"]\n"),
        ("join_sub", "def train_lf_qa_zo_arm(x):\n    return x[''.join(['answer', 'Key'])]\n"),
        ("dict_unpack_sub", "def train_lf_qa_zo_arm(x):\n    d = {**{'k': 'eval' + '_items'}}\n    return x[d['k']]\n"),
        ("dict_unpack_merge", "def train_lf_qa_zo_arm(x):\n    return {**x, 'shuf' + '_labels': [0]}\n"),
        ("kwargs_unpack", "def hoist_qa_choice_states(fn):\n    return fn(**{f\"{'eval'}{'_tasks'}\": []})\n"),
        ("mod_dict_unpack", "_EXT = {'test-' + '00000': 1}\ndef eval_qa_choice_batch(fn):\n    return fn(**_EXT)\n"),
        ("sub_mut_fstr", "def eval_qa_choice_batch(x):\n    d = {'a': 'gold'}\n    d['b'] = '_idx'\n    return x[f\"{d['a']}{d['b']}\"]\n"),
        ("aug_assign", "def train_lf_qa_zo_arm(x):\n    k = 'gold'\n    k += '_idx'\n    return x[k]\n"),
    )
    for lf_name, lf_src in lf_evasions:
        lf_res = scan_python_ast_source(lf_src.encode("utf-8"), f"lf_{lf_name}")
        require_ok(lf_res["lf_isolation_ast_violations"] >= 1, "R5_LF_EVASION", f"LF evasion {lf_name} bypassed LABEL_FREE_GUARDED_FUNCS scan")
    blocked.append("r5_49_ast_lf_folded_keys_fstr_join_dict_unpack")

    _expect_raises(lambda: parse_json_bytes_strict(b'{"x":1e-999}', "p50a"), (StudyVerificationError,), "r5_50a_json_underflow_1e_999")
    _expect_raises(lambda: parse_json_bytes_strict(b'{"x":-5e-325}', "p50b"), (StudyVerificationError,), "r5_50b_json_underflow_neg")
    z_parsed = parse_json_bytes_strict(b'{"x":0.0,"y":-0.0,"z":0e-999}', "p50c")
    require_ok(z_parsed["x"] == 0.0 and z_parsed["z"] == 0.0, "R5_ZERO_PARSE", "Genuine JSON zeros must still parse")
    require_ok(not _strict_json_eq(0.0, -0.0), "R5_NEG_ZERO", "strict_json_eq must distinguish 0.0 and -0.0")
    require_ok(_strict_json_eq(0.0, 0.0) and _strict_json_eq(-0.0, -0.0), "R5_ID_ZERO", "strict_json_eq identical signed zeros failed")
    blocked.append("r5_50c_signed_zero_distinguished")

    for idx_ft, ftok in enumerate(_lf_forbidden_tokens()):
        _expect_raises(
            lambda ft=ftok: assert_unlabeled_qa_item({"split": "cal", "options": ["a", "b", "c", "d"], ft: 0}, label=f"ft_{idx_ft}"),
            (StudyVerificationError,),
            f"r5_51_tok_{idx_ft}",
        )
        _expect_raises(
            lambda ft=ftok: assert_unlabeled_qa_item({"split": "cal", "options": ["a", "b", "c", "d"], f"wrap_{ft}": 1}, label=f"sub_{idx_ft}"),
            (StudyVerificationError,),
            f"r5_51_sub_{idx_ft}",
        )

    anchor_tampers = (
        ("explicit_bos_token_id", 999),
        ("require_zero_backprop", False),
        ("require_cache_free_looping", False),
        ("require_slqw_exact_dequant", False),
        ("post_run_smi_max_mib", -1.0),
        ("min_r5_closure_probes", 999),
        ("prior_k2_k2_frozen_wt2_ppl", 0.5),
        ("prior_k2_k1_frozen_arc_easy", 1.5),
    )
    for ak, av in anchor_tampers:
        p_anc = json.loads(json.dumps(fast_spec))
        p_anc["immutable_anchors"][ak] = av
        _expect_raises(
            lambda pa=p_anc: derive_verdict_from_outcomes(pa, spec_sha, base_out, "0" * 64, base_hyg, dummy_r5, enforce_full_eval_count=False),
            (StudyVerificationError,),
            f"r5_52_anc_{ak}",
        )

    o53, h53 = _clone()
    for fam in LABEL_FREE_FAMILIES:
        for s in SEEDS_3:
            o53["wt2_eval"][f"{fam}_seed{s}"]["wt2_ppl"] = 25.90
            o53["wt2_eval"][f"{fam}_seed{s}"]["wt2_nll"] = math.log(25.90)
    v53 = derive_verdict_from_outcomes(fast_spec, spec_sha, o53, "0" * 64, h53, dummy_r5, enforce_full_eval_count=False)
    require_ok(v53["decision"] == "PARTIAL_UNLOCK" and v53["overall_pass"] is False, "R5_PARTIAL", f"Expected PARTIAL_UNLOCK, got {v53['decision']}")
    p53_tight_p1 = json.loads(json.dumps(fast_spec))
    p53_tight_p1["falsification_gates"]["G1_label_free_efficacy"]["p_threshold"] = 1e-9
    v53_f1 = derive_verdict_from_outcomes(p53_tight_p1, spec_sha, o53, "0" * 64, h53, dummy_r5, enforce_full_eval_count=False)
    require_ok(v53_f1["decision"] == "FALSIFIED", "R5_PARTIAL_G1", "PARTIAL_UNLOCK did not bind g1_cfg p_threshold dynamically")
    p53_tight_p2 = json.loads(json.dumps(fast_spec))
    p53_tight_p2["falsification_gates"]["G2_mechanistic_capture"]["p_vs_noise_threshold"] = 1e-9
    v53_f2 = derive_verdict_from_outcomes(p53_tight_p2, spec_sha, o53, "0" * 64, h53, dummy_r5, enforce_full_eval_count=False)
    require_ok(v53_f2["decision"] == "FALSIFIED", "R5_PARTIAL_G2", "PARTIAL_UNLOCK did not bind g2_cfg p_vs_noise_threshold dynamically")
    blocked.append("r5_53_partial_unlock_and_dynamic_thresholds")

    _expect_raises(
        lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, base_out, "0" * 64, base_hyg, dummy_r5, enforce_full_eval_count=True),
        (StudyVerificationError,),
        "r5_54a_full_eval_trunc_rejected",
    )
    o54_full, h54_full = _make_synthetic_passing_outcomes(
        fast_spec, spec_sha, n_ae=800, n_ac=300, wt2_tokens=4064.0, n_ae_4c=796, n_ac_4c=296, total_tokens=15_000_000,
    )
    v54_full = derive_verdict_from_outcomes(fast_spec, spec_sha, o54_full, "0" * 64, h54_full, dummy_r5, enforce_full_eval_count=True)
    require_ok(v54_full["overall_pass"] is True and v54_full["decision"] == "ALL_GATES_PASSED", "R5_FULL_PASS", "Full-count synthetic passing outcomes failed enforce_full_eval_count=True")

    def _clone_full() -> tuple[dict[str, Any], dict[str, Any]]:
        return json.loads(json.dumps(o54_full)), dict(h54_full)

    o54b, h54b = _clone_full()
    o54b["wt2_eval"]["K1_FROZEN"]["wt2_tokens"] = 512.0
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o54b, "0" * 64, h54b, dummy_r5, enforce_full_eval_count=True), (StudyVerificationError,), "r5_54b_full_wt2_tokens_mismatch")
    o54c, h54c = _clone_full()
    o54c["train_stats"]["LF_QA_CHOICE_KL_seed101"]["n_steps"] = 15
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o54c, "0" * 64, h54c, dummy_r5, enforce_full_eval_count=True), (StudyVerificationError,), "r5_54c_full_n_steps_mismatch")
    o54d, h54d = _clone_full()
    o54d["choice_eval"]["K1_FROZEN"]["n_arc_easy_4c"] = 100
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o54d, "0" * 64, h54d, dummy_r5, enforce_full_eval_count=True), (StudyVerificationError,), "r5_54d_full_4c_count_oob")
    o54e, h54e = _clone_full()
    o54e["step0_diagnostics"]["k_diag"] = 4.0
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o54e, "0" * 64, h54e, dummy_r5, enforce_full_eval_count=True), (StudyVerificationError,), "r5_54e_full_k_diag_mismatch")
    o54f, h54f = _clone_full()
    o54f["runtime_stats"]["total_tokens_processed"] = 500_000
    o54f["nvml_telemetry"]["tokens_processed"] = 500_000
    ej_54f = o54f["nvml_telemetry"]["energy_j_total"]
    o54f["nvml_telemetry"]["energy_j_per_tok"] = ej_54f / 500_000.0
    o54f["nvml_telemetry"]["energy_tok_per_j"] = 500_000.0 / ej_54f
    v54f = derive_verdict_from_outcomes(fast_spec, spec_sha, o54f, "0" * 64, h54f, dummy_r5, enforce_full_eval_count=True)
    require_ok(not v54f["nvml_validation"]["pass"] and not v54f["gates"]["G4_hardware_telemetry_probes"]["pass"], "R5_MIN_TOK", "Full min_tokens_floor must reject 500k tokens")
    blocked.append("r5_54f_full_min_tokens_floor")

    o55a, h55a = _clone()
    o55a["nvml_telemetry"]["nvml_samples"] = 60000
    o55a["nvml_telemetry"]["nvml_hz"] = 600.0
    v55a = derive_verdict_from_outcomes(fast_spec, spec_sha, o55a, "0" * 64, h55a, dummy_r5, enforce_full_eval_count=False)
    require_ok(not v55a["nvml_validation"]["pass"] and not v55a["gates"]["G4_hardware_telemetry_probes"]["pass"], "R5_HZ_HI", "nvml_hz > 500 must fail G4")
    blocked.append("r5_55a_nvml_hz_gt_500")

    o55b, h55b = _clone()
    dur_b = 90000.0
    ej_b = 70.0 * dur_b
    o55b["nvml_telemetry"]["duration_s"] = dur_b
    o55b["nvml_telemetry"]["nvml_samples"] = 9_000_000
    o55b["nvml_telemetry"]["nvml_hz"] = 100.0
    o55b["nvml_telemetry"]["energy_j_total"] = ej_b
    o55b["nvml_telemetry"]["energy_j_per_tok"] = ej_b / float(o55b["nvml_telemetry"]["tokens_processed"])
    o55b["nvml_telemetry"]["energy_tok_per_j"] = float(o55b["nvml_telemetry"]["tokens_processed"]) / ej_b
    o55b["nvml_telemetry"]["energy_wh_run"] = ej_b / 3600.0
    v55b = derive_verdict_from_outcomes(fast_spec, spec_sha, o55b, "0" * 64, h55b, dummy_r5, enforce_full_eval_count=False)
    require_ok(not v55b["nvml_validation"]["pass"] and not v55b["gates"]["G4_hardware_telemetry_probes"]["pass"], "R5_DUR_HI", "duration_s > 86400 must fail G4")
    blocked.append("r5_55b_nvml_dur_gt_86400")

    o55c, h55c = _clone()
    o55c["nvml_telemetry"]["gpu_temp_c"] = 120.0
    v55c = derive_verdict_from_outcomes(fast_spec, spec_sha, o55c, "0" * 64, h55c, dummy_r5, enforce_full_eval_count=False)
    require_ok(not v55c["nvml_validation"]["pass"] and not v55c["gates"]["G4_hardware_telemetry_probes"]["pass"], "R5_TEMP_HI", "gpu_temp_c > 115 must fail G4")
    blocked.append("r5_55c_nvml_temp_gt_115")

    o55d, h55d = _clone()
    o55d["sanity_checks"]["sanity_nll"] = 0.1
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o55d, "0" * 64, h55d, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_55d_sanity_nll_le_0p2")

    o55e, h55e = _clone()
    o55e["train_stats"]["LF_QA_CHOICE_KL_seed101"]["best_lm_head_norm"] = 5.0
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o55e, "0" * 64, h55e, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_55e_head_norm_gt_best_norm")

    o55f, h55f = _clone()
    o55f["train_stats"]["LF_QA_CHOICE_KL_seed101"]["accepted_steps"] = 17
    _expect_raises(lambda: derive_verdict_from_outcomes(fast_spec, spec_sha, o55f, "0" * 64, h55f, dummy_r5, enforce_full_eval_count=False), (StudyVerificationError,), "r5_55f_accepted_steps_gt_n_steps")

    o56, h56 = _clone()
    for s in SEEDS_3:
        o56["eval_arms"][f"SUP_L_ANS_seed{s}"]["acc_norm"] = [1 if i < 36 else 0 for i in range(40)] + [1 if i < 2 else 0 for i in range(12)]
    v56 = derive_verdict_from_outcomes(fast_spec, spec_sha, o56, "0" * 64, h56, dummy_r5, enforce_full_eval_count=False)
    require_ok(v56["capture_fraction_arc_chal"] == 0.0 and v56["shuf_capture_fraction_arc_chal"] == 0.0, "R5_CAP_CLAMP", "Non-positive sup_ac_gain must clamp capture_fraction_arc_chal to 0.0")
    blocked.append("r5_56_capture_denom_nonpositive_ac_guard")

    class _MockNvmlLib:
        def __init__(self) -> None:
            self.shutdown_calls = 0

        def nvmlShutdown(self) -> int:
            self.shutdown_calls += 1
            return 0

    mon_pre = NvmlEnergyMonitor()
    _expect_raises(lambda: mon_pre.summary(100), (StudyVerificationError,), "r5_57a_nvml_summary_pre_exit")

    hung_gate = threading.Event()
    mon_hung = NvmlEnergyMonitor(join_timeout_s=0.03)
    mon_hung._lib = _MockNvmlLib()
    mon_hung._nvml_inited = True
    mon_hung.t_start = time.monotonic() - 1.0
    mon_hung.samples_mw = [70_000] * 100
    mon_hung.temps_c = [65] * 100
    mon_hung._thread = threading.Thread(target=lambda: hung_gate.wait(timeout=2.0), daemon=True)
    mon_hung._thread.start()
    try:
        mon_hung.__exit__(None, None, None)
        require_ok(mon_hung._lib.shutdown_calls == 0, "R5_NVML_HUNG", "Must NOT call nvmlShutdown while poll thread is alive")
        sum_hung = mon_hung.summary(100)
        require_ok(sum_hung["telemetry_complete"] is False, "R5_NVML_HUNG_FLAG", "Hung poll thread must force telemetry_complete=False")
        require_ok(not validate_nvml_telemetry(sum_hung, spec, 100, min_tokens=1)["pass"], "R5_NVML_HUNG_VAL", "validate_nvml_telemetry must reject hung NVML monitor")
    finally:
        hung_gate.set()
        mon_hung._thread.join(timeout=1.0)

    mon_retry = NvmlEnergyMonitor(join_timeout_s=0.03)
    mon_retry._lib = _MockNvmlLib()
    mon_retry._nvml_inited = True
    mon_retry.t_start = time.monotonic() - 1.0
    mon_retry.samples_mw = [70_000] * 100
    mon_retry.temps_c = [65] * 100
    mon_retry._thread = threading.Thread(target=lambda: time.sleep(0.045), daemon=True)
    mon_retry._thread.start()
    mon_retry.__exit__(None, None, None)
    require_ok(mon_retry._lib.shutdown_calls == 1, "R5_NVML_RETRY", "Retry join must complete nvmlShutdown once thread exits")
    require_ok(mon_retry.summary(100)["telemetry_complete"] is True, "R5_NVML_RETRY_FLAG", "Completed retry join must restore telemetry_complete=True")
    blocked.append("r5_57b_nvml_exit_hung_thread_and_retry")

    require_ok(len(blocked) == 92, "R5_COUNT", f"Expected 92 R5 closure checks, got {len(blocked)}")
    return {"passed_count": len(blocked), "all_passed": True, "checks": blocked}


# ---------------------------------------------------------------------------
# Verdict Sealing, Doc Cross-Check Integration, & CLI
# ---------------------------------------------------------------------------

def build_verdict(
    *,
    spec_path: Path = SCRIPT_DIR / SPEC_FILENAME,
    outcomes_path: Path = SCRIPT_DIR / OUTCOMES_FILENAME,
    readme_path: Path = SCRIPT_DIR / README_FILENAME,
    report_path: Path = SCRIPT_DIR / REPORT_FILENAME,
    check_doc_crosschecks: bool = True,
) -> dict[str, Any]:
    spec, spec_sha = load_spec_strict(spec_path)
    require_ok(spec_sha == PINNED_SPEC_SHA256, "SPEC_SHA_MISMATCH", f"spec SHA mismatch: {spec_sha} != {PINNED_SPEC_SHA256}")

    hyg_self = scan_python_ast_and_hygiene(Path(__file__).resolve())
    hyg_dir = scan_study_hygiene(SCRIPT_DIR, check_unlisted=True)
    hyg_all = {**hyg_self, **hyg_dir}

    r5_res = run_r5_closure_checks(spec, spec_sha)

    outcomes_raw = read_regular_bytes_nofollow(outcomes_path, max_bytes=MAX_JSON_BYTES)
    outcomes_sha = sha256_bytes(outcomes_raw)
    outcomes = parse_json_bytes_strict(outcomes_raw, outcomes_path.name)

    core = derive_verdict_from_outcomes(spec, spec_sha, outcomes, outcomes_sha, hyg_all, r5_res, enforce_full_eval_count=True)
    if check_doc_crosschecks:
        docs = {
            "README.md": read_strict_utf8_text(readme_path),
            "REPORT.md": read_strict_utf8_text(report_path),
        }
        doc_checks = evaluate_doc_crosschecks(core, docs)
        for dc in doc_checks:
            require_ok(dc["passed"], dc["id"], f"Document cross-check failed for {dc['doc']} ({dc['id']})")
        core["doc_crosschecks"] = doc_checks

    payload_sha = sha256_bytes(canonical_json_bytes(core))
    sealed = dict(core)
    sealed["payload_sha256"] = payload_sha
    sealed["certificate_sha256"] = sha256_bytes(canonical_json_bytes(sealed))
    return sealed


def validate_verdict_obj(
    verdict: Any,
    *,
    spec_path: Path = SCRIPT_DIR / SPEC_FILENAME,
    outcomes_path: Path = SCRIPT_DIR / OUTCOMES_FILENAME,
    readme_path: Path = SCRIPT_DIR / README_FILENAME,
    report_path: Path = SCRIPT_DIR / REPORT_FILENAME,
) -> dict[str, Any]:
    require_ok(isinstance(verdict, dict), "VERDICT_TYPE", "Verdict must be a JSON object")
    require_ok(verdict.get("schema") == SCHEMA_VERDICT, "VERDICT_SCHEMA", "Verdict schema mismatch")
    require_ok(verdict.get("decision") == "FALSIFIED" and verdict.get("overall_pass") is False, "VERDICT_DECISION", "Honest FALSIFIED verdict mismatch")

    payload_sha = verdict.get("payload_sha256")
    cert_sha = verdict.get("certificate_sha256")
    require_ok(is_hex64(payload_sha), "VERDICT_PAYLOAD_HEX", "payload_sha256 must be 64-hex")
    require_ok(is_hex64(cert_sha), "VERDICT_CERT_HEX", "certificate_sha256 must be 64-hex")

    unsigned = {k: v for k, v in verdict.items() if k not in ("payload_sha256", "certificate_sha256")}
    require_ok(payload_sha == sha256_bytes(canonical_json_bytes(unsigned)), "VERDICT_PAYLOAD_SHA", "payload_sha256 mismatch")
    with_p = dict(unsigned)
    with_p["payload_sha256"] = payload_sha
    require_ok(cert_sha == sha256_bytes(canonical_json_bytes(with_p)), "VERDICT_CERT_SHA", "certificate_sha256 mismatch")

    recomputed = build_verdict(
        spec_path=spec_path,
        outcomes_path=outcomes_path,
        readme_path=readme_path,
        report_path=report_path,
        check_doc_crosschecks=True,
    )
    require_ok(
        _strict_json_eq(verdict, recomputed) and canonical_json_bytes(verdict) == canonical_json_bytes(recomputed),
        "VERDICT_DRIFT",
        "On-disk verdict diverges from fresh deterministic recomputation",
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
    raw = read_regular_bytes_nofollow(verdict_path, max_bytes=MAX_JSON_BYTES)
    txt = read_strict_utf8_text(verdict_path, max_bytes=MAX_JSON_BYTES)
    loaded = parse_json_bytes_strict(raw, verdict_path.name)
    recomputed = validate_verdict_obj(
        loaded,
        spec_path=spec_path,
        outcomes_path=outcomes_path,
        readme_path=readme_path,
        report_path=report_path,
    )
    require_ok(txt == pretty_json_text(recomputed), "VERDICT_FORMAT", "Verdict JSON formatting is not canonical")
    return recomputed


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Offline verifier for studies/qa-selfdistill-zobolt-falsification.")
    mode = ap.add_mutually_exclusive_group(required=False)
    mode.add_argument("--check", action="store_true", help="Re-derive verdict, run R5 closure checks, cross-check docs, and verify sealed JSON.")
    mode.add_argument("--write", action="store_true", help="Recompute and atomically write canonical qa_selfdistill_verdict.json.")
    mode.add_argument("--json", action="store_true", help="Print full canonical verdict JSON to stdout.")
    ap.add_argument("--spec-path", type=Path, default=SCRIPT_DIR / SPEC_FILENAME)
    ap.add_argument("--outcomes-path", type=Path, default=SCRIPT_DIR / OUTCOMES_FILENAME)
    ap.add_argument("--verdict-path", type=Path, default=SCRIPT_DIR / VERDICT_FILENAME)
    ap.add_argument("--readme-path", type=Path, default=SCRIPT_DIR / README_FILENAME)
    ap.add_argument("--report-path", type=Path, default=SCRIPT_DIR / REPORT_FILENAME)
    args = ap.parse_args(argv)

    try:
        if args.write:
            verdict = build_verdict(
                spec_path=args.spec_path,
                outcomes_path=args.outcomes_path,
                readme_path=args.readme_path,
                report_path=args.report_path,
                check_doc_crosschecks=True,
            )
            atomic_write_bytes(args.verdict_path, pretty_json_text(verdict).encode("utf-8"))
            sys.stdout.write(f"WROTE {args.verdict_path.name} certificate_sha256={verdict['certificate_sha256']}\n")
            return 0
        if args.json:
            verdict = build_verdict(
                spec_path=args.spec_path,
                outcomes_path=args.outcomes_path,
                readme_path=args.readme_path,
                report_path=args.report_path,
                check_doc_crosschecks=True,
            )
            sys.stdout.write(pretty_json_text(verdict))
            return 0
        verdict = check_verdict_file(
            args.verdict_path,
            spec_path=args.spec_path,
            outcomes_path=args.outcomes_path,
            readme_path=args.readme_path,
            report_path=args.report_path,
        )
        verdict_raw = read_regular_bytes_nofollow(args.verdict_path, max_bytes=MAX_JSON_BYTES)
        summary = {
            "status": "CHECK_PASS",
            "study_slug": verdict["study_slug"],
            "decision": verdict["decision"],
            "overall_pass": verdict["overall_pass"],
            "best_lf_arm": verdict["best_lf_arm"],
            "capture_fraction": round(verdict["capture_fraction"], 4),
            "shuf_capture_fraction": round(verdict["shuf_capture_fraction"], 4),
            "gates": {k: verdict["gates"][k]["pass"] for k in sorted(verdict["gates"])},
            "r5_closure_checks": verdict["r5_closure_probes"]["passed_count"],
            "doc_crosschecks": len(verdict["doc_crosschecks"]),
            "spec_sha256": verdict["spec_sha256"],
            "outcomes_sha256": verdict["paired_outcomes_sha256"],
            "verdict_sha256": sha256_bytes(verdict_raw),
            "certificate_sha256": verdict["certificate_sha256"],
        }
        sys.stdout.write(json.dumps(summary, sort_keys=True, indent=2) + "\n")
        return 0
    except StudyVerificationError as exc:
        sys.stderr.write(f"FAIL {exc.code}: {exc.message}\n")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
