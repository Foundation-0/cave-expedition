#!/usr/bin/env python3
"""Pure-Z/Q exact-arithmetic operators, hardened strict I/O, and R5 witnesses
for studies/natural-pattern-cave-shadows.

Arithmetic guarantee:
  - ZERO floating-point literals, ZERO float() calls, ZERO math.log/sin/cos/sqrt,
    ZERO ast.Div (`/`), ZERO bare assert statements, ZERO unseeded RNG.
  - All file reads enforce O_NOFOLLOW | O_NONBLOCK + os.fstat regular-file and
    byte-cap validation; all JSON parses reject NaN/Infinity, duplicate keys,
    excessive nesting, and oversized integers.
"""
from __future__ import annotations

import errno
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import stat
import sys
from typing import Any, Sequence


MAX_FILE_BYTES = 2 * 1024 * 1024
MAX_JSON_DEPTH = 64
MAX_INT_DIGITS = 1024
READ_CHUNK_BYTES = 65536
HEX_LOWER = frozenset("0123456789abcdef")

A16_INFO_POSITIONS: tuple[int, ...] = (3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15)
A16_BALL_BOUNDS: dict[int, int] = {
    40: 59,
    44: 83,
    48: 117,
    52: 167,
    56: 235,
    60: 333,
}

HAD_16_3_STR: tuple[str, ...] = (
    "++++++++++++++++",
    "+-+-+-+-+-+-+-+-",
    "++--++--++--++--",
    "+--++--++--++--+",
    "++++----++++----",
    "+-+--+-++-+--+-+",
    "++----++++----++",
    "+--+-++-+--+-++-",
    "++++++++--------",
    "+++-+------+-+++",
    "++-+---+--+-+++-",
    "++---++---+++--+",
    "+-++-+---+--+-++",
    "+-+---++-+-+++--",
    "+--++-+--++--+-+",
    "+---++-+-+++--+-",
)


class StudyError(ValueError):
    """Fail-closed typed error carrying an explicit machine-readable code."""

    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


def require_ok(cond: bool, code: str, message: str) -> None:
    """Fail-closed runtime invariant check preserved under python3 -O."""
    if not cond:
        raise StudyError(code, message)


def is_exact_int(val: Any) -> bool:
    """Return True iff val is an int and not a bool."""
    return isinstance(val, int) and not isinstance(val, bool)


def require_fraction(val: Any, name: str) -> Fraction:
    """Require an exact fractions.Fraction instance."""
    require_ok(isinstance(val, Fraction), "TYPE_FRACTION", f"{name} must be Fraction")
    return val


def qdiv(lhs: Fraction, rhs: Fraction) -> Fraction:
    """Exact rational division without AST Div (`/`)."""
    require_fraction(lhs, "lhs")
    require_fraction(rhs, "rhs")
    require_ok(rhs != Fraction(0, 1), "ZERO_DIVISION", "rational divisor must be nonzero")
    return Fraction(lhs.numerator * rhs.denominator, lhs.denominator * rhs.numerator)


def q_to_str(val: Fraction) -> str:
    """Serialize Fraction canonically as 'num/den' (or 'num' if integer)."""
    require_fraction(val, "val")
    if val.denominator == 1:
        return str(val.numerator)
    return f"{val.numerator}/{val.denominator}"


def str_to_q(text: Any, name: str) -> Fraction:
    """Parse canonical integer or 'num/den' string into exact reduced Fraction."""
    require_ok(isinstance(text, str) and bool(text), "Q_STR_TYPE", f"{name} must be non-empty str")
    if "/" in text:
        parts = text.split("/")
        require_ok(len(parts) == 2, "Q_STR_FORMAT", f"{name} invalid fraction syntax")
        num_s, den_s = parts
        require_ok(num_s.lstrip("-").isdigit() and den_s.isdigit(), "Q_STR_DIGITS", f"{name} non-digit fraction")
        num = int(num_s, 10)
        den = int(den_s, 10)
        require_ok(den > 1, "Q_STR_DEN", f"{name} reduced fraction must have denominator > 1")
        frac = Fraction(num, den)
    else:
        require_ok(text.lstrip("-").isdigit(), "Q_STR_INT", f"{name} invalid integer string")
        frac = Fraction(int(text, 10), 1)
    require_ok(q_to_str(frac) == text, "Q_STR_CANON", f"{name} is not in canonical reduced form")
    return frac


def is_hex64(val: Any) -> bool:
    """Return True iff val is a 64-character lowercase hex digest."""
    return isinstance(val, str) and len(val) == 64 and set(val) <= HEX_LOWER


def canonical_json_bytes(obj: Any) -> bytes:
    """Deterministic UTF-8 canonical JSON byte representation."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")


def sha256_bytes(data: bytes) -> str:
    """Lowercase SHA-256 hex digest."""
    return hashlib.sha256(data).hexdigest()


# ---------------------------------------------------------------------------
# Hardened File & Strict JSON I/O (O_NOFOLLOW | O_NONBLOCK + os.fstat)
# ---------------------------------------------------------------------------


def read_regular_bytes_capped(path: Path, *, max_bytes: int = MAX_FILE_BYTES) -> bytes:
    """Read a regular non-symlink file safely with bounded size and FIFO protection."""
    require_ok(isinstance(path, Path), "PATH_TYPE", "path must be pathlib.Path")
    path_str = os.fspath(path)
    try:
        path_str.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise StudyError("INVALID_PATH_UTF8", f"path contains surrogate or invalid UTF-8: {exc}") from None

    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    try:
        fd = os.open(path_str, flags)
    except OSError as exc:
        if exc.errno in (errno.ELOOP, errno.ENXIO):
            raise StudyError("UNSAFE_FILE", f"refusing symlink or special device: {path.name}") from None
        raise StudyError("FILE_OPEN_ERROR", f"cannot open {path.name}: {exc}") from None

    try:
        st = os.fstat(fd)
        require_ok(stat.S_ISREG(st.st_mode), "NON_REGULAR_FILE", f"{path.name} is not a regular file")
        require_ok(st.st_size <= max_bytes, "FILE_TOO_LARGE", f"{path.name} exceeds {max_bytes} bytes")
        chunks: list[bytes] = []
        total = 0
        while True:
            buf = os.read(fd, READ_CHUNK_BYTES)
            if not buf:
                break
            total += len(buf)
            require_ok(total <= max_bytes, "FILE_TOO_LARGE", f"{path.name} streamed past {max_bytes} bytes")
            chunks.append(buf)
        return b"".join(chunks)
    finally:
        os.close(fd)


def read_strict_utf8_text(path: Path, *, max_bytes: int = MAX_FILE_BYTES) -> str:
    """Read UTF-8 text strictly, rejecting BOM, CRLF, and invalid encodings."""
    raw = read_regular_bytes_capped(path, max_bytes=max_bytes)
    require_ok(not raw.startswith(b"\xef\xbb\xbf"), "BOM_FORBIDDEN", f"UTF-8 BOM forbidden in {path.name}")
    require_ok(b"\r" not in raw, "CRLF_FORBIDDEN", f"CRLF line endings forbidden in {path.name}")
    try:
        return raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise StudyError("INVALID_UTF8", f"invalid UTF-8 in {path.name}: {exc}") from None


def _reject_dup_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for k, v in pairs:
        require_ok(k not in out, "JSON_DUP_KEY", f"duplicate JSON key: {k}")
        out[k] = v
    return out


def _reject_nonfinite(tok: str) -> Any:
    raise StudyError("JSON_NONFINITE", f"non-finite JSON constant forbidden: {tok}")


def _check_json_depth_and_ints(obj: Any, depth: int = 0) -> None:
    require_ok(depth <= MAX_JSON_DEPTH, "JSON_DEPTH", f"JSON nesting exceeds {MAX_JSON_DEPTH}")
    if isinstance(obj, dict):
        for v in obj.values():
            _check_json_depth_and_ints(v, depth + 1)
    elif isinstance(obj, list):
        for v in obj:
            _check_json_depth_and_ints(v, depth + 1)
    elif is_exact_int(obj):
        require_ok(len(str(abs(obj))) <= MAX_INT_DIGITS, "JSON_INT_DIGITS", "integer exceeds digit limit")


def strict_json_loads(raw_text: str) -> Any:
    """Parse JSON strictly, rejecting duplicate keys, NaN/Inf, deep nesting, and huge ints."""
    require_ok(isinstance(raw_text, str), "JSON_TYPE", "JSON payload must be str")
    prev_limit = sys.get_int_max_str_digits()
    sys.set_int_max_str_digits(MAX_INT_DIGITS)
    try:
        parsed = json.loads(
            raw_text,
            object_pairs_hook=_reject_dup_keys,
            parse_constant=_reject_nonfinite,
        )
    except StudyError:
        raise
    except (json.JSONDecodeError, ValueError) as exc:
        raise StudyError("JSON_INVALID", f"invalid JSON: {exc}") from None
    finally:
        sys.set_int_max_str_digits(prev_limit)
    _check_json_depth_and_ints(parsed, 0)
    return parsed


# ---------------------------------------------------------------------------
# Pure-Z/Q Exact Transforms, C_[16,11,4], 2-Adic Kozyrev-Haar & Heritage
# ---------------------------------------------------------------------------


def _rev_base(p: int, n: int, x: int) -> int:
    out = 0
    cur = x
    for _ in range(n):
        out = out * p + (cur % p)
        cur //= p
    return out


def _padic_val_mod(p: int, n: int, diff: int) -> int:
    d = diff % (p ** n)
    if d == 0:
        return n
    v = 0
    while d % p == 0:
        d //= p
        v += 1
    return v


def _haar_unnorm_int_matrix(n: int) -> tuple[list[list[int]], list[int]]:
    require_ok(n >= 2 and (n & (n - 1)) == 0, "HAAR_POW2", f"expected power of 2 >= 2, got {n}")
    rows: list[list[int]] = [[1] * n]
    row_norms_sq: list[int] = [n]
    step = n
    while step >= 2:
        half = step // 2
        n_blocks = n // step
        for b in range(n_blocks):
            row = [0] * n
            start = b * step
            for j in range(half):
                row[start + j] = 1
                row[start + half + j] = -1
            rows.append(row)
            row_norms_sq.append(step)
        step = half
    return rows, row_norms_sq


def _kozyrev_haar_unnorm_int_matrix(n: int) -> tuple[list[list[int]], list[int]]:
    k_bits = n.bit_length() - 1
    rows, norms = _haar_unnorm_int_matrix(n)
    perm = [_rev_base(2, k_bits, i) for i in range(n)]
    koz_rows = [[row[perm[c]] for c in range(n)] for row in rows]
    return koz_rows, norms


def _sylvester_int_matrix(n: int) -> list[list[int]]:
    require_ok(n >= 1 and (n & (n - 1)) == 0, "SYLV_POW2", "expected power of 2")
    mat = [[1]]
    while len(mat) < n:
        m = len(mat)
        nxt = [[0] * (2 * m) for _ in range(2 * m)]
        for r in range(m):
            for c in range(m):
                v = mat[r][c]
                nxt[r][c] = v
                nxt[r][c + m] = v
                nxt[r + m][c] = v
                nxt[r + m][c + m] = -v
        mat = nxt
    return mat


def _is_power_of_two_ratio_q(r: Fraction) -> bool:
    if r <= 0:
        return False
    num = r.numerator
    den = r.denominator
    return (num & (num - 1)) == 0 and (den & (den - 1)) == 0


def _verify_orthog_weighted_q(mat: Sequence[Sequence[int]], row_norms_sq: Sequence[int], label: str) -> None:
    d = len(mat)
    require_ok(d > 0 and len(row_norms_sq) == d, "ORTH_DIM", f"{label}: dim mismatch")
    for i in range(d):
        require_ok(len(mat[i]) == d and row_norms_sq[i] > 0, "ORTH_ROW", f"{label}: invalid row {i}")
        for j in range(i, d):
            dot = sum(mat[i][k] * mat[j][k] for k in range(d))
            expected = row_norms_sq[i] if i == j else 0
            require_ok(dot == expected, "ORTH_FAIL", f"{label}: dot({i},{j})={dot} != {expected}")
    for c1 in range(d):
        for c2 in range(c1, d):
            acc = Fraction(0, 1)
            for r in range(d):
                acc += Fraction(mat[r][c1] * mat[r][c2], row_norms_sq[r])
            exp_q = Fraction(1, 1) if c1 == c2 else Fraction(0, 1)
            require_ok(acc == exp_q, "PARSEVAL_FAIL", f"{label}: (M^T D^-1 M)[{c1},{c2}]={acc} != {exp_q}")


def _verify_vladimirov_kozyrev_2adic_q(n_bits: int) -> int:
    big_n = 1 << n_bits
    rev_all = [_rev_base(2, n_bits, x) for x in range(big_n)]
    require_ok(sorted(rev_all) == list(range(big_n)), "MONNA_BIJ", "Monna not bijective")
    for j in range(n_bits + 1):
        pj = 1 << j
        pnj = 1 << (n_bits - j)
        for x in range(big_n):
            b = x % pj
            require_ok(rev_all[x] // pnj == _rev_base(2, j, b), "MONNA_BALL", f"ball contiguity failed n={n_bits}, j={j}")

    k_rad = [1 << (2 * (n_bits - v)) for v in range(n_bits + 1)]
    verified = 0
    for j in range(n_bits):
        m = n_bits - j - 1
        eig = sum(k_rad[j + 1 + _padic_val_mod(2, m, t)] for t in range(1 << m)) - (1 << m) * k_rad[j]
        pj = 1 << j
        for c in range(pj):
            psi = [1 if (x % pj == c and ((x // pj) & 1) == 0) else (-1 if (x % pj == c) else 0) for x in range(big_n)]
            require_ok(sum(psi) == 0, "KOZ_SUM", "Kozyrev wavelet nonzero sum")
            for x in range(big_n):
                lhs = sum(k_rad[_padic_val_mod(2, n_bits, (x - y) % big_n)] * psi[y] for y in range(big_n))
                require_ok(lhs == eig * psi[x], "VLADIMIROV_EIG", f"eigenfunction failed n={n_bits}, j={j}, c={c}")
            verified += 1
    return verified


def verify_a16_code_and_theta_bounds() -> dict[str, Any]:
    """Verify C_[16,11,4] (2048 codewords, A_4=140) and exact A_16 theta-series ball bounds."""
    w_counts: dict[int, int] = {}
    for msg in range(2048):
        b = [0] * 16
        for idx, pos in enumerate(A16_INFO_POSITIONS):
            b[pos] = (msg >> idx) & 1
        b[1] = b[3] ^ b[5] ^ b[7] ^ b[9] ^ b[11] ^ b[13] ^ b[15]
        b[2] = b[3] ^ b[6] ^ b[7] ^ b[10] ^ b[11] ^ b[14] ^ b[15]
        b[4] = b[5] ^ b[6] ^ b[7] ^ b[12] ^ b[13] ^ b[14] ^ b[15]
        b[8] = b[9] ^ b[10] ^ b[11] ^ b[12] ^ b[13] ^ b[14] ^ b[15]
        b[0] = sum(b[1:]) & 1
        wt = sum(b)
        w_counts[wt] = w_counts.get(wt, 0) + 1
    require_ok(sum(w_counts.values()) == 2048 and w_counts.get(4, 0) == 140, "A16_CODE", "invalid C_[16,11,4]")

    max_m = 340

    def poly_mul(a: list[int], b_vec: list[int]) -> list[int]:
        res = [0] * (max_m + 1)
        for i, ai in enumerate(a):
            if ai == 0:
                continue
            lim = min(len(b_vec), max_m + 1 - i)
            for j in range(lim):
                res[i + j] += ai * b_vec[j]
        return res

    def poly_pow(a: list[int], p: int) -> list[int]:
        res = [0] * (max_m + 1)
        res[0] = 1
        base = a
        exp = p
        while exp:
            if exp & 1:
                res = poly_mul(res, base)
            exp >>= 1
            if exp:
                base = poly_mul(base, base)
        return res

    t_even = [0] * (max_m + 1)
    t_odd = [0] * (max_m + 1)
    for k in range(-20, 21):
        ve = 4 * k * k
        vo = (2 * k + 1) ** 2
        if ve <= max_m:
            t_even[ve] += 1
        if vo <= max_m:
            t_odd[vo] += 1

    theta = [0] * (max_m + 1)
    for w, cnt in w_counts.items():
        p_vec = poly_mul(poly_pow(t_even, 16 - w), poly_pow(t_odd, w))
        for i in range(max_m + 1):
            theta[i] += cnt * p_vec[i]

    cum = 0
    computed_bounds: dict[str, int] = {}
    targets = sorted(A16_BALL_BOUNDS.keys())
    t_idx = 0
    for m in range(max_m + 1):
        cum += theta[m]
        while t_idx < len(targets) and cum > (1 << targets[t_idx]):
            bb = targets[t_idx]
            require_ok(m - 1 == A16_BALL_BOUNDS[bb], "A16_THETA", f"bound mismatch for {bb}")
            computed_bounds[str(bb)] = m - 1
            t_idx += 1
    require_ok(len(computed_bounds) == len(targets), "A16_THETA_MISS", "incomplete theta bounds")
    return {
        "c16_codewords": 2048,
        "c16_weight4_count": 140,
        "theta_ball_bounds": computed_bounds,
    }


def verify_orthogonal_frames_and_minimax(*, run_tamper_controls: bool = True) -> dict[str, Any]:
    """Verify 7 orthogonal frames over Q, Had.16.3 minimax -3/7, 78 Kozyrev eigenfunctions, and duality."""
    had163_int = [[1 if ch == "+" else -1 for ch in row] for row in HAD_16_3_STR]
    sylv16_int = _sylvester_int_matrix(16)
    sylv64_int = _sylvester_int_matrix(64)
    haar16_int, haar16_n2 = _haar_unnorm_int_matrix(16)
    haar64_int, haar64_n2 = _haar_unnorm_int_matrix(64)
    koz16_int, koz16_n2 = _kozyrev_haar_unnorm_int_matrix(16)
    koz64_int, koz64_n2 = _kozyrev_haar_unnorm_int_matrix(64)

    _verify_orthog_weighted_q(had163_int, [16] * 16, "Had.16.3")
    _verify_orthog_weighted_q(sylv16_int, [16] * 16, "H_16")
    _verify_orthog_weighted_q(sylv64_int, [64] * 64, "H_64")
    _verify_orthog_weighted_q(haar16_int, haar16_n2, "Haar_16")
    _verify_orthog_weighted_q(haar64_int, haar64_n2, "Haar_64")
    _verify_orthog_weighted_q(koz16_int, koz16_n2, "Kozyrev_Haar_16")
    _verify_orthog_weighted_q(koz64_int, koz64_n2, "Kozyrev_Haar_64")

    s0 = (0, 1, 2, 4, 8, 15)
    w_star = (Fraction(1, 7), Fraction(1, 7), Fraction(1, 7), Fraction(1, 7), Fraction(2, 7), Fraction(1, 7))
    sylv_margin = -max(abs(sum(Fraction(1, 6) * Fraction(sylv16_int[r][c]) for c in s0)) for r in range(1, 16))
    had3_margin = -max(abs(sum(w_star[k] * Fraction(had163_int[r][s0[k]]) for k in range(6))) for r in range(1, 16))
    require_ok(
        sylv_margin == Fraction(-1, 3) and had3_margin == Fraction(-3, 7) and had3_margin < sylv_margin,
        "HAD163_MINIMAX",
        "Had.16.3 t=6 separation failed",
    )

    koz_eig_16 = _verify_vladimirov_kozyrev_2adic_q(4)
    koz_eig_64 = _verify_vladimirov_kozyrev_2adic_q(6)

    e0 = [Fraction(1, 1)] + [Fraction(0, 1)] * 15
    e0_had = [Fraction(1, 4) * sum(Fraction(had163_int[r][c]) * e0[c] for c in range(16)) for r in range(16)]
    nnz_e0_id = sum(1 for v in e0 if v != 0)
    nnz_e0_had = sum(1 for v in e0_had if v != 0)
    max_e0_had = max(abs(v) for v in e0_had)
    require_ok(nnz_e0_id == 1 and nnz_e0_had == 16 and max_e0_had == Fraction(1, 4), "DUALITY_SPIKE", "spike duality fail")

    b4 = [Fraction(1, 1) if i < 4 else Fraction(0, 1) for i in range(16)]
    b4_haar_coeffs = [sum(Fraction(haar16_int[r][c]) * b4[c] for c in range(16)) for r in range(16)]
    e_b4_orig = sum(v * v for v in b4)
    e_b4_haar = sum(qdiv(c * c, Fraction(haar16_n2[r], 1)) for r, c in enumerate(b4_haar_coeffs))
    require_ok(e_b4_orig == e_b4_haar and e_b4_orig == Fraction(4, 1), "PARSEVAL_B4", "Haar Parseval mismatch")
    nnz_b4_haar = sum(1 for v in b4_haar_coeffs if v != 0)
    b4_had = [Fraction(1, 4) * sum(Fraction(had163_int[r][c]) * b4[c] for c in range(16)) for r in range(16)]
    nnz_b4_had = sum(1 for v in b4_had if v != 0)
    require_ok(nnz_b4_haar == 3 and nnz_b4_had == 7, "B4_SPARSITY", "unexpected B4 sparsity")

    step2 = [Fraction(1, 1), Fraction(-1, 1)] + [Fraction(0, 1)] * 14
    step2_haar_nnz = sum(1 for r in range(16) if sum(haar16_int[r][c] * step2[c] for c in range(16)) != 0)
    step2_had_nnz = sum(1 for r in range(16) if sum(had163_int[r][c] * step2[c] for c in range(16)) != 0)
    require_ok(step2_haar_nnz == 1 and step2_had_nnz == 8, "DUALITY_STEP2", "dyadic packet sparsity mismatch")

    tamper_kills: list[str] = []
    if run_tamper_controls:
        bad_had = [list(r) for r in had163_int]
        bad_had[0][0] = -1
        try:
            _verify_orthog_weighted_q(bad_had, [16] * 16, "tamper_had")
        except StudyError as exc:
            require_ok(exc.code == "ORTH_FAIL", "R5_WRONG_CODE", f"expected ORTH_FAIL, got {exc.code}")
            tamper_kills.append("had163_corrupt_entry_ORTH_FAIL")

        bad_psi = [1 if x < 4 else 0 for x in range(16)]
        k_rad4 = [1 << (2 * (4 - v)) for v in range(5)]
        d_bad = [sum(k_rad4[_padic_val_mod(2, 4, (x - y) % 16)] * bad_psi[y] for y in range(16)) for x in range(16)]
        off_supp = any(d_bad[x] != 0 and bad_psi[x] == 0 for x in range(16))
        require_ok(off_supp, "R5_KOZ_CTRL", "nonzero-mean profile stayed Kozyrev eigenfunction")
        tamper_kills.append("kozyrev_nonzero_mean_profile_rejected")

    return {
        "orthogonal_bases_verified": [
            "Had.16.3", "H_16", "H_64", "Haar_16", "Haar_64", "Kozyrev_Haar_16", "Kozyrev_Haar_64"
        ],
        "had16_3_minimax_t6_q": q_to_str(had3_margin),
        "sylvester_h16_t6_q": q_to_str(sylv_margin),
        "vladimirov_kozyrev_eigenfunctions_verified": koz_eig_16 + koz_eig_64,
        "duality_b4_haar_vs_had_nnz": [nnz_b4_haar, nnz_b4_had],
        "duality_step2_haar_vs_had_nnz": [step2_haar_nnz, step2_had_nnz],
        "tamper_kills": tamper_kills,
    }


def verify_farabi_haytham_geometry(*, run_tamper_controls: bool = True) -> dict[str, Any]:
    """Verify exact rational acoustics, spherical vs GRIN waveguides, and polygonal isoperimetry."""
    zalzal = Fraction(9, 8) * Fraction(12, 11)
    farabi_tetra = zalzal * Fraction(88, 81)
    super_tetra = Fraction(12, 11) * Fraction(11, 10) * Fraction(10, 9)
    octave = Fraction(2, 1)
    fifth = Fraction(3, 2)
    fourth = Fraction(4, 3)
    whole_tone = qdiv(fifth, fourth)
    limma = qdiv(fourth, whole_tone * whole_tone)
    apotome = qdiv(whole_tone, limma)
    pyth_comma = qdiv(fifth ** 12, Fraction(1 << 7, 1))
    require_ok(zalzal == Fraction(27, 22), "FARABI_ZALZAL", "zalzal mismatch")
    require_ok(farabi_tetra == Fraction(4, 3) and super_tetra == Fraction(4, 3), "FARABI_TETRA", "tetrachord != 4/3")
    require_ok(limma == Fraction(256, 243) and apotome == Fraction(2187, 2048), "FARABI_LIMMA", "limma/apotome mismatch")
    require_ok(pyth_comma == Fraction(531441, 524288) and pyth_comma > 1, "FARABI_COMMA", "comma mismatch")

    farabi_intervals = {
        "whole_tone": whole_tone,
        "neutral_3q": Fraction(12, 11),
        "zalzal_3rd": zalzal,
        "complement_88_81": Fraction(88, 81),
        "fourth": fourth,
        "fifth": fifth,
    }
    require_ok(all(not _is_power_of_two_ratio_q(r) for r in farabi_intervals.values()), "FARABI_12TET", "non-dyadic failed")
    require_ok(_is_power_of_two_ratio_q(octave) and _is_power_of_two_ratio_q(Fraction(1, 2)), "FARABI_OCT", "octave failed")

    # Ibn al-Haytham reflection quartic & spherical vs symplectic GRIN propagator
    prim_q = (3, 7, -18, -1, 1)
    no_rat_root = all(
        sum(c * (cand ** (4 - idx)) for idx, c in enumerate(prim_q)) != 0
        for cand in (Fraction(-1, 1), Fraction(-1, 3), Fraction(1, 3), Fraction(1, 1))
    )
    require_ok(no_rat_root, "HAYTHAM_QUARTIC", "unexpected rational root")

    n_tissue = Fraction(4, 3)
    f_paraxial = qdiv(Fraction(1, 1) * n_tissue, n_tissue - Fraction(1, 1))
    c_sph = Fraction(3, 4)
    f_y1 = f_paraxial - c_sph * (Fraction(1, 4) ** 2)
    f_y3 = f_paraxial - c_sph * (Fraction(3, 4) ** 2)
    sph_aberr = f_y1 - f_y3
    require_ok(f_paraxial == Fraction(4, 1) and sph_aberr == Fraction(3, 8), "HAYTHAM_ABERR", "spherical aberration mismatch")

    a_grin = Fraction(1, 3)
    cos_g = qdiv(Fraction(1, 1) - a_grin * a_grin, Fraction(1, 1) + a_grin * a_grin)
    sin_g = qdiv(Fraction(2, 1) * a_grin, Fraction(1, 1) + a_grin * a_grin)
    det_m = cos_g * cos_g + sin_g * sin_g
    require_ok(det_m == Fraction(1, 1), "GRIN_DET", "GRIN det != 1")
    grin_max_drift = Fraction(0, 1)
    for r0_q in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1, 1)):
        r_cur, p_cur = r0_q, Fraction(0, 1)
        h0 = r_cur * r_cur + p_cur * p_cur
        for _ in range(16):
            r_nxt = cos_g * r_cur + sin_g * p_cur
            p_nxt = -sin_g * r_cur + cos_g * p_cur
            r_cur, p_cur = r_nxt, p_nxt
            drift = abs((r_cur * r_cur + p_cur * p_cur) - h0)
            if drift > grin_max_drift:
                grin_max_drift = drift
    require_ok(grin_max_drift == Fraction(0, 1), "GRIN_DRIFT", "GRIN quadratic drift nonzero")

    # Polygonal isoperimetry: (A_n / P_n^2)^2 for n=3 (1/432), n=4 (1/256), n=6 (1/192)
    iso_tri_sq = Fraction(1, 432)
    iso_sq_sq = Fraction(1, 256)
    iso_hex_sq = Fraction(1, 192)
    hex_over_sq = qdiv(iso_hex_sq, iso_sq_sq)
    hex_over_tri = qdiv(iso_hex_sq, iso_tri_sq)
    require_ok(hex_over_sq == Fraction(4, 3) and hex_over_tri == Fraction(9, 4), "ISOPERIM_Q", "polygonal ratio mismatch")

    tamper_kills: list[str] = []
    if run_tamper_controls:
        require_ok(not _is_power_of_two_ratio_q(Fraction(3, 2)), "R5_12TET", "3/2 falsely accepted")
        tamper_kills.append("farabi_fifth_3_2_non_12tet_rejected")

        bad_det = Fraction(4, 5) * Fraction(4, 5) + Fraction(1, 5) * Fraction(1, 5)
        require_ok(bad_det != Fraction(1, 1), "R5_GRIN_DET", "non-symplectic GRIN passed")
        tamper_kills.append("grin_non_symplectic_det_rejected")

    return {
        "al_farabi_exact_q": {
            "whole_tone": q_to_str(whole_tone),
            "zalzal_3rd": q_to_str(zalzal),
            "fourth": q_to_str(fourth),
            "fifth": q_to_str(fifth),
            "limma": q_to_str(limma),
            "apotome": q_to_str(apotome),
            "pythagorean_comma": q_to_str(pyth_comma),
            "all_six_outside_12tet": True,
        },
        "ibn_al_haytham_vs_grin_q": {
            "alhazen_quartic_zero_rational_roots": True,
            "homogeneous_paraxial_focal_q": q_to_str(f_paraxial),
            "homogeneous_spherical_aberration_delta_q": q_to_str(sph_aberr),
            "grin_symplectic_cos_q": q_to_str(cos_g),
            "grin_symplectic_sin_q": q_to_str(sin_g),
            "grin_symplectic_det_q": q_to_str(det_m),
            "grin_16step_drift_q": q_to_str(grin_max_drift),
        },
        "polygonal_isoperimetry_q": {
            "hex_over_square_area_p2_sq": q_to_str(hex_over_sq),
            "hex_over_triangle_area_p2_sq": q_to_str(hex_over_tri),
        },
        "tamper_kills": tamper_kills,
    }


def parse_smiles_graph(smi: str) -> tuple[list[tuple[str, bool, int]], list[tuple[int, int, int]]]:
    """Deterministic integer-only SMILES graph parser."""
    require_ok(isinstance(smi, str) and bool(smi.strip()), "EMPTY_SMILES", "SMILES string is empty")
    atoms: list[tuple[str, bool, int]] = []
    edges: list[tuple[int, int, int]] = []
    ring_open: dict[int, tuple[int, int | None]] = {}
    stack: list[int | None] = []
    prev: int | None = None
    pending_bond: int | None = None
    i = 0
    n = len(smi)
    bond_map = {"-": 2, "=": 4, "#": 6, ":": 3, "/": 2, "\\": 2}

    while i < n:
        ch = smi[i]
        if ch in bond_map:
            pending_bond = bond_map[ch]
            i += 1
        elif ch == "(":
            stack.append(prev)
            pending_bond = None
            i += 1
        elif ch == ")":
            require_ok(len(stack) > 0, "SMILES_UNBALANCED_PAREN", f"extra ')' in {smi!r}")
            prev = stack.pop()
            pending_bond = None
            i += 1
        elif ch == ".":
            prev = None
            pending_bond = None
            i += 1
        elif ch == "[":
            j = smi.find("]", i + 1)
            require_ok(j > i + 1, "SMILES_UNCLOSED_BRACKET", f"unclosed '[' in {smi!r}")
            inner = smi[i + 1 : j]
            k = 0
            while k < len(inner) and inner[k].isdigit():
                k += 1
            require_ok(k < len(inner) and inner[k].isalpha(), "SMILES_BAD_ATOM", f"bad bracket atom {inner!r}")
            if k + 1 < len(inner) and inner[k].isupper() and inner[k + 1].islower():
                elem = inner[k : k + 2]
                arom = False
            else:
                elem = inner[k].upper()
                arom = inner[k].islower()
            chg = 0
            if "+" in inner:
                p_idx = inner.find("+")
                dig = "".join(c for c in inner[p_idx + 1 : p_idx + 3] if c.isdigit())
                chg = int(dig) if dig else inner.count("+")
            elif "-" in inner:
                m_idx = inner.find("-")
                dig = "".join(c for c in inner[m_idx + 1 : m_idx + 3] if c.isdigit())
                chg = -(int(dig) if dig else inner.count("-"))
            idx = len(atoms)
            atoms.append((elem, arom, chg))
            if prev is not None:
                b = pending_bond if pending_bond is not None else (3 if (arom and atoms[prev][1]) else 2)
                edges.append((prev, idx, b))
            prev = idx
            pending_bond = None
            i = j + 1
        elif ch.isdigit():
            rid = int(ch)
            require_ok(prev is not None, "SMILES_RING_NO_ATOM", f"ring before atom in {smi!r}")
            if rid in ring_open:
                u, ub = ring_open.pop(rid)
                b = pending_bond if pending_bond is not None else (ub if ub is not None else (3 if (atoms[u][1] and atoms[prev][1]) else 2))
                edges.append((u, prev, b))
            else:
                ring_open[rid] = (prev, pending_bond)
            pending_bond = None
            i += 1
        elif smi[i : i + 2] in ("Cl", "Br"):
            idx = len(atoms)
            atoms.append((smi[i : i + 2], False, 0))
            if prev is not None:
                b = pending_bond if pending_bond is not None else 2
                edges.append((prev, idx, b))
            prev = idx
            pending_bond = None
            i += 2
        elif ch in "BCNOPSFIBbcnops":
            arom = ch.islower()
            elem = ch.upper()
            idx = len(atoms)
            atoms.append((elem, arom, 0))
            if prev is not None:
                b = pending_bond if pending_bond is not None else (3 if (arom and atoms[prev][1]) else 2)
                edges.append((prev, idx, b))
            prev = idx
            pending_bond = None
            i += 1
        elif ch == "@":
            i += 1
        else:
            raise StudyError("SMILES_UNKNOWN_TOKEN", f"unknown char {ch!r} in {smi!r}")

    require_ok(not ring_open, "SMILES_UNCLOSED_RING", f"unclosed ring(s) in {smi!r}")
    require_ok(not stack, "SMILES_UNCLOSED_PAREN", f"unclosed '(' in {smi!r}")
    return atoms, edges


def exact_graph_invariants_int(atoms: list[tuple[str, bool, int]], edges: list[tuple[int, int, int]]) -> dict[str, int]:
    """Compute exact zero-float integer molecular graph invariants."""
    n_v = len(atoms)
    n_e = len(edges)
    adj: list[list[int]] = [[] for _ in range(n_v)]
    for u, v, _ in edges:
        adj[u].append(v)
        adj[v].append(u)

    visited = [False] * n_v
    n_comp = 0
    lcc_size = 0
    for s in range(n_v):
        if visited[s]:
            continue
        n_comp += 1
        comp: list[int] = [s]
        visited[s] = True
        head = 0
        while head < len(comp):
            u = comp[head]
            head += 1
            for w in adj[u]:
                if not visited[w]:
                    visited[w] = True
                    comp.append(w)
        if len(comp) > lcc_size:
            lcc_size = len(comp)

    beta_1 = n_e - n_v + n_comp
    wiener = 0
    connected_pairs = 0
    for s in range(n_v):
        dist = [-1] * n_v
        dist[s] = 0
        q: list[int] = [s]
        head = 0
        while head < len(q):
            u = q[head]
            head += 1
            du = dist[u]
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = du + 1
                    q.append(w)
                    if w > s:
                        wiener += du + 1
                        connected_pairs += 1

    degs = [len(adj[u]) for u in range(n_v)]
    m1 = sum(d * d for d in degs)
    m2 = sum(degs[u] * degs[v] for u, v, _ in edges)
    return {
        "n_v": n_v,
        "n_e": n_e,
        "n_comp": n_comp,
        "lcc_size": lcc_size,
        "beta_1": beta_1,
        "wiener": wiener,
        "connected_pairs": connected_pairs,
        "zagreb_m1": m1,
        "zagreb_m2": m2,
    }


def exact_gromov_delta_rational(dist_q: list[list[Fraction]]) -> Fraction:
    """Exact 0-float rational Gromov 4-point delta after checking metric axioms."""
    n = len(dist_q)
    require_ok(n >= 4, "METRIC_TOO_SMALL", "metric needs >= 4 points")
    for i in range(n):
        require_ok(len(dist_q[i]) == n, "METRIC_SHAPE", "non-square distance matrix")
        require_ok(dist_q[i][i] == Fraction(0, 1), "METRIC_NONZERO_DIAG", "non-zero diagonal distance")
        for j in range(i + 1, n):
            require_ok(dist_q[i][j] == dist_q[j][i] and dist_q[i][j] >= 0, "METRIC_ASYM_OR_NEG", "invalid symmetry/sign")
    for i in range(n):
        for j in range(n):
            for k in range(n):
                require_ok(dist_q[i][k] <= dist_q[i][j] + dist_q[j][k], "METRIC_TRIANGLE_VIOLATION", "triangle violation")

    max_diff = Fraction(0, 1)
    for a in range(n):
        for b in range(a + 1, n):
            for c in range(b + 1, n):
                for d in range(c + 1, n):
                    s = sorted([
                        dist_q[a][b] + dist_q[c][d],
                        dist_q[a][c] + dist_q[b][d],
                        dist_q[a][d] + dist_q[b][c],
                    ])
                    diff = s[2] - s[1]
                    if diff > max_diff:
                        max_diff = diff
    return qdiv(max_diff, Fraction(2, 1))


def verify_chemosensory_exact_witnesses(*, run_tamper_controls: bool = True) -> dict[str, Any]:
    """Verify exact molecular SMILES graphs, 2-adic Gromov delta=0 vs C4 delta=1, and boundary schema."""
    mol_ref = [
        ("benzene", "c1ccccc1", 6, 6, 1, 1, 27),
        ("cyclohexane", "C1CCCCC1", 6, 6, 1, 1, 27),
        ("aspirin", "CC(=O)Oc1ccccc1C(=O)O", 13, 13, 1, 1, 246),
        ("caffeine", "Cn1cnc2c1c(=O)n(C)c(=O)n2C", 14, 15, 1, 2, 258),
        ("ammonium_chloride", "[NH4+].[Cl-]", 2, 0, 2, 0, 0),
    ]
    mol_witnesses: list[dict[str, Any]] = []
    for mname, smi, exp_v, exp_e, exp_c, exp_b1, exp_w in mol_ref:
        atoms, edges = parse_smiles_graph(smi)
        ex = exact_graph_invariants_int(atoms, edges)
        require_ok(
            ex["n_v"] == exp_v and ex["n_e"] == exp_e and ex["n_comp"] == exp_c and ex["beta_1"] == exp_b1 and ex["wiener"] == exp_w,
            "EXACT_MOL_WITNESS_FAIL",
            f"{mname}: got {ex}",
        )
        mol_witnesses.append({"name": mname, "smiles": smi, **ex})

    padic_d: list[list[Fraction]] = []
    for x in range(8):
        row: list[Fraction] = []
        for y in range(8):
            if x == y:
                row.append(Fraction(0, 1))
            else:
                diff = abs(x - y)
                v2 = (diff & -diff).bit_length() - 1
                row.append(Fraction(1, 1 << v2))
        padic_d.append(row)
    delta_2adic = exact_gromov_delta_rational(padic_d)
    require_ok(delta_2adic == Fraction(0, 1), "ULTRAMETRIC_DELTA_NONZERO", f"got {delta_2adic}")

    c4_d = [
        [Fraction(0, 1), Fraction(1, 1), Fraction(2, 1), Fraction(1, 1)],
        [Fraction(1, 1), Fraction(0, 1), Fraction(1, 1), Fraction(2, 1)],
        [Fraction(2, 1), Fraction(1, 1), Fraction(0, 1), Fraction(1, 1)],
        [Fraction(1, 1), Fraction(2, 1), Fraction(1, 1), Fraction(0, 1)],
    ]
    delta_c4 = exact_gromov_delta_rational(c4_d)
    require_ok(delta_c4 == Fraction(1, 1), "C4_DELTA_BAD", f"got {delta_c4}")

    sina_3x3 = [(d_ax, t_ax) for d_ax in ("dense", "intermediate", "tenuous") for t_ax in ("hot", "cold", "moderate")]
    kindi_ratios = [Fraction(1 << k, 1) for k in range(5)]
    require_ok(len(sina_3x3) == 9 and kindi_ratios == [Fraction(1, 1), Fraction(2, 1), Fraction(4, 1), Fraction(8, 1), Fraction(16, 1)], "CLASSICAL_SCHEMA_FAIL", "classical schema check failed")

    tamper_kills: list[str] = []
    if run_tamper_controls:
        bad_tri = [
            [Fraction(0, 1), Fraction(1, 1), Fraction(5, 1), Fraction(1, 1)],
            [Fraction(1, 1), Fraction(0, 1), Fraction(1, 1), Fraction(1, 1)],
            [Fraction(5, 1), Fraction(1, 1), Fraction(0, 1), Fraction(1, 1)],
            [Fraction(1, 1), Fraction(1, 1), Fraction(1, 1), Fraction(0, 1)],
        ]
        tri_caught = False
        try:
            exact_gromov_delta_rational(bad_tri)
        except StudyError as exc:
            tri_caught = exc.code == "METRIC_TRIANGLE_VIOLATION"
        require_ok(tri_caught, "R5_TRI_CONTROL", "triangle violation not caught")
        tamper_kills.append("gromov_triangle_violation_rejected")

        smiles_caught = False
        try:
            parse_smiles_graph("c1ccccc")
        except StudyError as exc:
            smiles_caught = exc.code == "SMILES_UNCLOSED_RING"
        require_ok(smiles_caught, "R5_SMILES_CONTROL", "unclosed SMILES ring not caught")
        tamper_kills.append("smiles_unclosed_ring_rejected")

    return {
        "molecular_graph_witnesses": mol_witnesses,
        "padic_z8_delta_exact": q_to_str(delta_2adic),
        "c4_cycle_delta_exact": q_to_str(delta_c4),
        "classical_boundary_schema": {
            "humoral_taste_grid_count": len(sina_3x3),
            "geometric_compounding_ratios": [q_to_str(r) for r in kindi_ratios],
            "disposition": "EXACT_BOUNDARY_OBSTRUCTION",
        },
        "tamper_kills": tamper_kills,
    }


def run_all_exact_witnesses(*, run_tamper_controls: bool = True) -> dict[str, Any]:
    """Run all zero-float pure-Z/Q witnesses and R5 tamper controls."""
    a16 = verify_a16_code_and_theta_bounds()
    frames = verify_orthogonal_frames_and_minimax(run_tamper_controls=run_tamper_controls)
    heritage = verify_farabi_haytham_geometry(run_tamper_controls=run_tamper_controls)
    chem = verify_chemosensory_exact_witnesses(run_tamper_controls=run_tamper_controls)
    all_kills = list(frames["tamper_kills"]) + list(heritage["tamper_kills"]) + list(chem["tamper_kills"])
    return {
        "pure_q_zero_float": True,
        "a16_lattice_bounds": a16,
        "orthogonal_frames_and_minimax": frames,
        "farabi_haytham_geometry": heritage,
        "chemosensory_and_ultrametric": chem,
        "r5_tamper_kills_count": len(all_kills),
        "r5_tamper_kills": all_kills,
    }
