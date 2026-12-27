#!/usr/bin/env python3
"""Exact rechecks of a few outside rulings, from the statements quoted in verification/outside/rulings.json.

Own code, standard library only, no clone of a sibling repository. Run: python3 -I -B recheck_rulings.py
"""
from fractions import Fraction as F

FAILED = []


def need(ok, text):
    print("ok  " if ok else "FAIL", text)
    if not ok:
        FAILED.append(text)


def zerolog_f3():
    u = (F(1), F(1), F(1), F(1024))  # error boxes of width zero: L = U = y
    need(all(a * c >= b * b for a, b, c in (u[0:3], u[1:4])), "zerolog/F3: y=(1,1,1,1024) is log-convex, so feasible")
    need(not u[0] ** 2 * u[2] ** 3 >= u[1] ** 4 * u[3], "zerolog/F3: printed inequality 1 rejects it")
    need(not u[0] * u[2] ** 4 >= u[1] ** 3 * u[3] ** 2, "zerolog/F3: printed inequality 2 rejects it")
    need(u[0] ** 2 * u[3] >= u[1] ** 3 and u[0] * u[3] ** 2 >= u[2] ** 3, "zerolog/F3: both repaired inequalities accept it")


def twoloop_f3():
    r, p = (F(3), F(4)), (F(1), F(2))
    c = sum(a * b for a, b in zip(r, p)) / sum(b * b for b in p)

    def change(k):
        return sum((a - k * c * b) ** 2 for a, b in zip(r, p)) - sum(a * a for a in r)
    need(change(0) == 0 and change(2) == 0, "twoloop-stack/F3: ratio 0 and ratio 2 are ties")
    need(change(1) < 0 < change(3), "twoloop-stack/F3: ratio 1 helps, ratio 3 hurts")


def leech_f3():
    # A = -I/2 in dimension 2: I + A = I/2 has positive symmetric part, but det(I + A) = 1/4 < 1.
    need(F(1, 2) > 0 and F(1, 2) ** 2 < 1, "leech-sheaf/F3: positive symmetric part of I+A does not give det(I+A) > 1")


def spectral_f2():
    # G = -I: q(x) = 1 + x has q(0) = 1 and q(-1) = 0, so the bound says 1 while no eigenvalue is positive.
    need(1 - (1 + F(-1)) ** 2 == 1, "spectral/F2: the advocate's counterexample G=-I to the evaluator's 'sharp version' holds")


def main():
    for f in (zerolog_f3, twoloop_f3, leech_f3, spectral_f2):
        f()
    print("RESULT recheck_rulings:", "FAIL" if FAILED else "PASS")
    return 1 if FAILED else 0


if __name__ == "__main__":
    raise SystemExit(main())
