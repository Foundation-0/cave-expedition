# Cave-Shadow Subspace Identifiability & Orthogonal Gauge Non-Identifiability Obstruction

Self-contained, CPU-only study (`studies/cave-shadow-gauge-obstruction/`) formalizing why equal-spike rank-2 Gram shadows $M = \lambda(uu^\top + vv^\top) + \sigma^2 I$ identify the two-dimensional subspace $\mathrm{span}\{u, v\}$ and all gauge-invariant observables, while provably failing to identify the individual axes $(u, v)$ under any nontrivial orthogonal Pythagorean gauge rotation.

## Epistemic Scope (`VERIFIED (exact Z/Q + Lean 4.36.0 pure-Init)`)

- **Constructive Lean 4.36.0 formalization ([`GaugeShadow.lean`](GaugeShadow.lean), `24` theorems, `[propext, Quot.sound]`):**
  - Exact invariance of the rank-2 shadow matrix, projector trace, Frobenius norm, captured subspace energy, bulk orthogonal energy, and Schur complement under arbitrary Pythagorean gauge rotations $a^2 + b^2 = c^2$.
  - Explicit non-identifiability theorem (`theoremB_axis_unidentifiable`) and infinite Pythagorean Euclidean family (`euclid_gauge_family`) demonstrating distinct rotated axes producing the identical Gram shadow, with constructive non-vacuity witnesses.
- **Independent pure-$\mathbb{Q}$ oracle & cleared-denominator cross-checker:**
  - [`cave_shadow_gauge_oracle.py`](cave_shadow_gauge_oracle.py) evaluates exact rational linear algebra (`fractions.Fraction` / `int` only; zero floats).
  - [`cave_shadow_gauge_crosscheck.py`](cave_shadow_gauge_crosscheck.py) independently recomputes every witness with cleared-denominator integers and cross-checks exact equality.
  - [`test_cave_shadow_gauge.py`](test_cave_shadow_gauge.py) verifies invariants, cross-oracle parity, refusal controls, and strict AST/CRLF/hygiene constraints with zero stdout bytes on pass.

## Reproduction

```bash
cd studies/cave-shadow-gauge-obstruction
for flags in "-I -B" "-I -O -B" "-I -B -W error"; do
  CUDA_VISIBLE_DEVICES="" PYTHONDONTWRITEBYTECODE=1 python3 ${flags} cave_shadow_gauge_crosscheck.py --check
  CUDA_VISIBLE_DEVICES="" PYTHONDONTWRITEBYTECODE=1 python3 ${flags} test_cave_shadow_gauge.py
done
# With Lean 4.36.0 (`lean` and `lake` on PATH):
PYTHONDONTWRITEBYTECODE=1 python3 -I -B cave_shadow_gauge_crosscheck.py --check --live-lean
```
