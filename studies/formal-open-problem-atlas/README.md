# Formal Open-Problem Atlas (`FormalAtlas`)

Pure-`Init` Lean `4.36.0` formalization and zero-float Python verifier for biconnected open-problem atlas invariants and fail-closed epistemic retraction propagation.

## Contents

- `lean/FormalAtlas/Challenge.lean`: Problem specifications (`canonEdge`, `UndirReach`, `isBridge`, `twoEdgeConnectedOn`, `EpistemicStatus`, `NoveltyTier`, `TransDep`, `allDepsVerified`) plus the four atlas spec propositions, each discharged by an `example` binding to its proved theorem.
- `lean/FormalAtlas/AtlasGraph.lean`: Formal proofs of canonical alias-dedup idempotence, reachability preservation, bridge disconnection, 2-edge-connectivity of triangles, and non-vacuity witnesses (`[propext, Quot.sound]` only, zero `Classical.choice`).
- `lean/FormalAtlas/AtlasTaxonomy.lean`: Formal proofs of epistemic status monotonicity, novelty tier ordering, and transitive retraction propagation (`[propext, Quot.sound]` only).
- `lean/VerifyAxioms.lean`: Kernel `#print axioms` check across all 17 exported theorems.
- `verify_atlas.py` & `test_formal_open_problem_atlas.py`: Pure-stdlib, zero-float verifier and unit/must-fail test suite.

## Verification

```bash
cd studies/formal-open-problem-atlas/lean && lake build && lake env lean VerifyAxioms.lean
cd studies/formal-open-problem-atlas && python3 -I -B verify_atlas.py
cd studies/formal-open-problem-atlas && python3 -I -B test_formal_open_problem_atlas.py
```

The Lean axiom check is fail-closed: `verify_atlas.py` requires `lake` on PATH,
confirms every one of the 17 expected theorem reports was printed, and enforces the
strict axiom allowlist `{propext, Quot.sound}` per theorem (not just a denylist).
If `lake` is missing it exits nonzero. The explicit `--allow-no-lean` flag runs only
the static checks and reports `mode="static_only"` with `overall_pass=false`; it
never claims the Lean axiom profile was verified. Run `lake build` before the test
suite (the live axiom-profile test invokes `lake env lean VerifyAxioms.lean`).
