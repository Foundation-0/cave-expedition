#!/usr/bin/env python3
"""Seeded simulation of the mixing model in HiddenMixing.lean (sampled evidence, standard library only).

n agents get x_i = theta + noise(sd). After talk each holds y_i = r*x_i + (1-r)*mean(x).
r = 1 is no talk, r = 0 is full consensus. Run: python3 -I -B simulate_mixing.py
"""
import random

N, TRIALS, THETA, SEED = 10, 40000, 3.0, 1


def run(rng, sd, r):
    indiv = group = spread = 0.0
    for _ in range(TRIALS):
        x = [rng.gauss(THETA, sd) for _ in range(N)]
        m = sum(x) / N
        y = [r * a + (1 - r) * m for a in x]
        my = sum(y) / N
        indiv += (y[0] - THETA) ** 2
        group += (my - THETA) ** 2
        spread += sum((a - my) ** 2 for a in y) / (N - 1)
    return indiv / TRIALS, group / TRIALS, spread / TRIALS


def main():
    rng = random.Random(SEED)
    print(f"seed={SEED} agents={N} trials={TRIALS}")
    print("sd r | one agent's sq. error | group mean's sq. error | visible variance"
          " | error guessed ignoring talk | error guessed knowing r")
    ok = True
    for sd, r in [(1, 1), (1, 0.5), (2, 0.25), (4, 0.125), (1, 0)]:
        i, g, s = run(rng, sd, r)
        known = s / r ** 2 / N if r else None
        print(sd, r, "|", " | ".join(f"{v:.4f}" for v in (i, g, s, s / N)), "|",
              f"{known:.4f}" if r else "undefined")
        ok = ok and abs(g - sd * sd / N) < 0.05 * sd * sd / N
        if r:
            ok = ok and abs(known - sd * sd / N) < 0.05 * sd * sd / N
        else:
            ok = ok and s < 1e-20
    print("RESULT simulate_mixing:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
