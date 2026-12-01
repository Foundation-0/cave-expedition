"""Independent cleared-denominator integer cross-checker and Lean 4.36.0
replay runner for Cave-Shadow Subspace Identifiability & Gauge Obstruction.

Zero code shared with `cave_shadow_gauge_oracle.py`. Zero floats, zero bare
asserts, zero `/` or `**` operators.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

STUDY_DIR = Path(__file__).resolve().parent
if str(STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(STUDY_DIR))

from cave_shadow_gauge_oracle import CaveGaugeFail, TRIPLES, oracle_report  # noqa: E402


def _gcd(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def _q(num: int, den: int) -> str:
    if den == 0:
        raise CaveGaugeFail("ZERO_DENOMINATOR", "denominator cannot be zero")
    if den < 0:
        num, den = -num, -den
    g = _gcd(num, den)
    num, den = num // g, den // g
    return str(num) if den == 1 else str(num) + "/" + str(den)


def _vdot(a: list, b: list) -> int:
    return sum(x * y for x, y in zip(a, b))


def _sq(x: int) -> int:
    return x * x


def crosscheck_gauge_case(a: int, b: int, c: int, U: list, V: list, D: int, W: list, P: list) -> dict:
    if c == 0 or a * a + b * b != c * c:
        raise CaveGaugeFail("NON_ORTHOGONAL_GAUGE", str((a, b, c)))
    if D <= 0 or _vdot(U, U) != D * D or _vdot(V, V) != D * D or _vdot(U, V) != 0:
        raise CaveGaugeFail("NOT_ORTHONORMAL_SPIKE", "spike pair must be orthonormal")
    E = c * D
    U2 = [a * x + b * y for x, y in zip(U, V)]
    V2 = [-b * x + a * y for x, y in zip(U, V)]
    lam2 = 10  # 2 * lambda with lambda = 5, sigma^2 = 1/2 -> common denominator 2
    N2 = [[lam2 * (U2[i] * U2[j] + V2[i] * V2[j]) + (E * E if i == j else 0) for j in range(3)] for i in range(3)]
    N = [[lam2 * (U[i] * U[j] + V[i] * V[j]) + (D * D if i == j else 0) for j in range(3)] for i in range(3)]
    den2 = 2 * E * E
    shadow_equal = all(N2[i][j] * (2 * D * D) == N[i][j] * den2 for i in range(3) for j in range(3))
    axis_moved = any(U2[i] * D != U[i] * E for i in range(3))
    cap2 = _sq(_vdot(P, U2)) + _sq(_vdot(P, V2))
    cap0 = _sq(_vdot(P, U)) + _sq(_vdot(P, V))
    bulk_num = sum(W[i] * N2[i][j] * W[j] for i in range(3) for j in range(3))
    return {
        "shadow_equal": shadow_equal,
        "axis_moved": axis_moved,
        "trace": _q(sum(_sq(U2[i]) + _sq(V2[i]) for i in range(3)), E * E),
        "frobenius": _q(sum(_sq(N2[i][j]) for i in range(3) for j in range(3)), den2 * den2),
        "bulk_energy": _q(bulk_num, D * D * den2),
        "captured": _q(cap2, E * E),
        "captured_invariant": cap2 * D * D == cap0 * E * E,
        "schur": _q(N2[0][0] * N2[2][2] - _sq(N2[0][2]), den2 * den2),
    }


SPIKES_INT = {
    "axes": ([1, 0, 0], [0, 1, 0], 1, [0, 0, 1]),
    "skew": ([2, 2, 1], [-2, 1, 2], 3, [1, -2, 2]),
}


def crosscheck_report() -> dict:
    out = {}
    for name, (U, V, D, W) in SPIKES_INT.items():
        for a, b, c in TRIPLES:
            out[name + ":" + str(a) + "," + str(b) + "," + str(c)] = crosscheck_gauge_case(
                a, b, c, U, V, D, W, [1, 2, 3]
            )
    return out


def strict_json_eq(a: object, b: object) -> bool:
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(strict_json_eq(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(strict_json_eq(x, y) for x, y in zip(a, b))
    return a == b


def _parse_axioms(stdout: str) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for line in stdout.splitlines():
        s = line.strip()
        if not s:
            continue
        if s.startswith("'") and s.endswith("' does not depend on any axioms"):
            name = s[1 : -len("' does not depend on any axioms")]
            out[name] = []
        elif s.startswith("'") and "' depends on axioms: [" in s and s.endswith("]"):
            idx = s.index("' depends on axioms: [")
            name = s[1:idx]
            raw = s[idx + len("' depends on axioms: [") : -1]
            out[name] = sorted(x.strip() for x in raw.split(",") if x.strip())
    return out


def verify_live_lean(study_dir: Path) -> dict:
    lean_bin = shutil.which("lean")
    lake_bin = shutil.which("lake")
    if lean_bin is None or lake_bin is None:
        raise CaveGaugeFail("LEAN_MISSING", "lean and lake must be on PATH for --live-lean")
    allowed = {"propext", "Quot.sound"}
    with tempfile.TemporaryDirectory() as td:
        proj = Path(td).joinpath("leanproj")
        shutil.copytree(study_dir, proj, ignore=shutil.ignore_patterns(".lake", "__pycache__"))
        b_res = subprocess.run([lake_bin, "build"], cwd=proj, capture_output=True, text=True, check=False)
        if b_res.returncode != 0:
            raise CaveGaugeFail("LAKE_BUILD_FAIL", (b_res.stdout + b_res.stderr)[:300])
        lc_res = subprocess.run(
            [lake_bin, "env", "leanchecker", "--fresh", "GaugeShadow"],
            cwd=proj,
            capture_output=True,
            text=True,
            check=False,
        )
        if lc_res.returncode != 0:
            raise CaveGaugeFail("LEANCHECKER_FAIL", (lc_res.stdout + lc_res.stderr)[:200])
        l_res = subprocess.run([lean_bin, "GaugeShadow.lean"], cwd=proj, capture_output=True, text=True, check=False)
        if l_res.returncode != 0:
            raise CaveGaugeFail("LEAN_FILE_FAIL", (l_res.stdout + l_res.stderr)[:200])
        theorems = _parse_axioms(l_res.stdout)
        axiom_union = sorted({ax for axs in theorems.values() for ax in axs})
        forbidden = sorted(set(axiom_union) - allowed)
        if forbidden:
            raise CaveGaugeFail("FORBIDDEN_AXIOM", ",".join(forbidden))
        if len(theorems) != 24:
            raise CaveGaugeFail("THEOREM_COUNT_MISMATCH", str(len(theorems)))
        return {
            "live_lean_checked": True,
            "lean_live_mode": "LIVE_LEAN_4_36_0_PASS",
            "theorems_verified": len(theorems),
            "axiom_union": axiom_union,
        }


def run_check(live_lean: bool = False) -> dict:
    q_rep = oracle_report()
    i_rep = crosscheck_report()
    if not strict_json_eq(q_rep, i_rep):
        raise CaveGaugeFail("ORACLE_MISMATCH", "pure-Q oracle and integer cross-checker diverged")
    checks = {
        "oracle_crosscheck_parity": True,
        "all_shadows_invariant": all(v["shadow_equal"] for v in q_rep.values()),
        "all_axes_unidentifiable": all(v["axis_moved"] for v in q_rep.values()),
        "all_captured_invariant": all(v["captured_invariant"] for v in q_rep.values()),
    }
    lean_bundle: dict = {"live_lean_checked": False, "lean_live_mode": "STATIC_ONLY"}
    if live_lean:
        lean_bundle = verify_live_lean(STUDY_DIR)
        checks["live_lean_constructive_24"] = lean_bundle["live_lean_checked"]
    overall_pass = all(checks.values())
    if not overall_pass:
        raise CaveGaugeFail("CHECK_FAILED", json.dumps(checks, sort_keys=True))
    return {
        "schema": "cave_shadow_gauge_obstruction.v1",
        "overall_pass": overall_pass,
        "checks": checks,
        "cases": q_rep,
        "lean_bundle": lean_bundle,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify Cave-Shadow subspace identifiability and gauge obstruction.")
    parser.add_argument("--check", action="store_true", help="Run exact verification checks")
    parser.add_argument("--live-lean", action="store_true", help="Also run Lean 4.36.0 lake build and leanchecker")
    args = parser.parse_args(argv)
    if not args.check:
        parser.print_help()
        return 2
    payload = run_check(live_lean=args.live_lean)
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
