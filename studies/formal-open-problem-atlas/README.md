# Formal Open-Problem Atlas (`FormalAtlas`)

Pure-`Init` Lean `4.36.0` formalization and zero-float Python verifier for biconnected open-problem atlas invariants and fail-closed epistemic retraction propagation.

## Contents

- `lean/FormalAtlas/Challenge.lean`: Problem specifications (`canonEdge`, `UndirReach`, `isBridge`, `twoEdgeConnectedOn`, `EpistemicStatus`, `NoveltyTier`, `TransDep`, `allDepsVerified`).
- `lean/FormalAtlas/AtlasGraph.lean`: Formal proofs of canonical alias-dedup idempotence, reachability preservation, bridge disconnection, 2-edge-connectivity of triangles, and non-vacuity witnesses (`[propext, Quot.sound]` only, zero `Classical.choice`).
- `lean/FormalAtlas/AtlasTaxonomy.lean`: Formal proofs of epistemic status monotonicity, novelty tier ordering, and transitive retraction propagation (`[propext, Quot.sound]` only).
- `lean/VerifyAxioms.lean`: Kernel `#print axioms` check across all 15 exported theorems.
- `verify_atlas.py` & `test_formal_open_problem_atlas.py`: Pure-stdlib, zero-float verifier and unit/must-fail test suite.

## Verification

```bash
cd studies/formal-open-problem-atlas/lean && lake build && lake env lean VerifyAxioms.lean
cd studies/formal-open-problem-atlas && python3 -I -B verify_atlas.py
cd studies/formal-open-problem-atlas && python3 -I -B test_formal_open_problem_atlas.py
```
