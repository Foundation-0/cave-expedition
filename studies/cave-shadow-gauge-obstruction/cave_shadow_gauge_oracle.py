"""Pure-Q exact oracle for Cave-Shadow Subspace Identifiability and
Orthogonal Gauge Non-Identifiability Obstruction.

Zero floats, zero bare asserts, zero `/` or `**` operators; safe under
`-I -B`, `-I -O -B`, and `-I -B -W error`.
"""
from __future__ import annotations

from fractions import Fraction


class CaveGaugeFail(Exception):
    """Exact-arithmetic refusal with a stable semantic code."""

    def __init__(self, code: str, detail: str) -> None:
        super().__init__(code + ": " + detail)
        self.code = code
        self.detail = detail


def dot(u: list, v: list) -> Fraction:
    return sum((Fraction(x) * y for x, y in zip(u, v)), Fraction(0))


def outer_sum(pairs: list) -> list:
    d = len(pairs[0][0])
    return [[sum((Fraction(p[i]) * q[j] for p, q in pairs), Fraction(0)) for j in range(d)] for i in range(d)]


def shadow(lam: Fraction, sigma2: Fraction, u: list, v: list) -> list:
    spike = outer_sum([(u, u), (v, v)])
    d = len(u)
    return [[lam * spike[i][j] + (sigma2 if i == j else 0) for j in range(d)] for i in range(d)]


def quad(M: list, w: list) -> Fraction:
    return dot(w, [dot(row, w) for row in M])


def gauge_rotate(a: int, b: int, c: int, u: list, v: list) -> tuple:
    """Exact Pythagorean gauge R(a/c, b/c) on span{u, v}; refuses non-orthogonal gauges."""
    if c == 0 or a * a + b * b != c * c:
        raise CaveGaugeFail("NON_ORTHOGONAL_GAUGE", str((a, b, c)))
    ca = Fraction(a, c)
    sa = Fraction(b, c)
    u2 = [ca * x + sa * y for x, y in zip(u, v)]
    v2 = [-sa * x + ca * y for x, y in zip(u, v)]
    return u2, v2


def require_orthonormal(u: list, v: list) -> None:
    if dot(u, u) != 1 or dot(v, v) != 1 or dot(u, v) != 0:
        raise CaveGaugeFail("NOT_ORTHONORMAL_SPIKE", "spike pair must be orthonormal")


def evaluate_gauge_case(
    a: int,
    b: int,
    c: int,
    u: list,
    v: list,
    lam: Fraction,
    sigma2: Fraction,
    bulk: list,
    probe: list,
) -> dict:
    """Compute subspace invariants and individual-axis non-identifiability witness."""
    require_orthonormal(u, v)
    u2, v2 = gauge_rotate(a, b, c, u, v)
    M = shadow(lam, sigma2, u, v)
    M2 = shadow(lam, sigma2, u2, v2)
    P2 = outer_sum([(u2, u2), (v2, v2)])
    frob = sum((x * x for row in M2 for x in row), Fraction(0))
    captured = dot(probe, u2) * dot(probe, u2) + dot(probe, v2) * dot(probe, v2)
    captured0 = dot(probe, u) * dot(probe, u) + dot(probe, v) * dot(probe, v)
    schur = M2[0][0] * M2[2][2] - M2[0][2] * M2[0][2]
    return {
        "shadow_equal": M2 == M,
        "axis_moved": u2 != u,
        "trace": str(P2[0][0] + P2[1][1] + P2[2][2]),
        "frobenius": str(frob),
        "bulk_energy": str(quad(M2, bulk)),
        "captured": str(captured),
        "captured_invariant": captured == captured0,
        "schur": str(schur),
    }


THIRD = Fraction(1, 3)
SPIKES_Q = {
    "axes": ([1, 0, 0], [0, 1, 0], [0, 0, 1]),
    "skew": ([2 * THIRD, 2 * THIRD, THIRD], [-2 * THIRD, THIRD, 2 * THIRD], [THIRD, -2 * THIRD, 2 * THIRD]),
}
TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (20, 21, 29)]


def oracle_report() -> dict:
    lam = Fraction(5)
    sigma2 = Fraction(1, 2)
    probe = [1, 2, 3]
    out = {}
    for name, (u, v, w) in SPIKES_Q.items():
        for a, b, c in TRIPLES:
            out[name + ":" + str(a) + "," + str(b) + "," + str(c)] = evaluate_gauge_case(
                a, b, c, u, v, lam, sigma2, w, probe
            )
    return out
