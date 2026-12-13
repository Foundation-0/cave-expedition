# Hinged Spectral-Floor `ANNA + max(0, H_min - S_epi)^2` Falsification & Collapse Audit

Self-contained, CPU-only, pure Python standard-library empirical falsification study and offline verifier (`WEIGHTS=0`, zero binary or checkpoint artifacts committed).

**What is replayed offline vs. what is recorded.** Every pure-rational ($\mathbb{Z}/\mathbb{Q}$) proof (chordal $S^3$ Dirichlet identity, exact rank-1 antipodal collapse $L_{\text{ANNA}}=0$, Gram determinants, $r_{\text{floor}} \in \{2,3\}$ strict entropy-rank counterexamples, $r_{\text{floor}}=4$ equality boundary, $\phi''(t) > 1/14$ on $(0, 1]$, inflection root $1531/1000 < t^* < 1532/1000$, unconditional $r_{\text{floor}} \in \{6,10\}$ bounds + 131-spectrum sweep, supercritical bifurcation $4\ln 2 < 14/5$, and $k$-NN schedule monotonicity), every mean/std/reduction/speedup and exact Student-$t$ ($df=2$) paired test, NVML energy/step/sample/Hz arithmetic, AST structural allowlist & hygiene checks, `84` adversarial R5 closure probes, and whole-token label-keyed headline/table checks on `README.md` and `REPORT.md` are **replayed offline** by [`verify_hinged_anna_offline.py`](verify_hinged_anna_offline.py) on every run. The underlying GPU training trajectories (Probe 0 `256x32` direct & 2-layer MLP rank-1 collapse dynamics, Task 1 `(a + b) mod 97` grokking across 3 seeds, Task 2 continuous Torus/Sphere manifold autoencoding, peak VRAM / zero-allocation teardown, and `98.4 Hz` live NVML telemetry) are **recorded** from an external single-GPU RTX 3080 execution in [`outcomes.json`](outcomes.json); PyTorch/CUDA GPU training is not re-executed on CPU-only CI. See the provenance table in [`REPORT.md`](REPORT.md).

## Honest Empirical Verdict (`FALSIFIED`)

- **Decision:** **`FALSIFIED`** (`overall_pass=False`; pre-specified gates `G1=True`, `G2=False`, `G3=False`, `G4=True`).
- **Probe 0 (`R5_RANK1_COLLAPSE_INJECT`, 3 seeds `101/202/303`, `G1` collapse immunity):**
  - `ANNA_ORIG` collapses completely (`r_eff = 1.000`, `collapse_frac = 1.0000`, `L_ANNA = 0.00000`), and `R5_WRONG_SIGN_HINGE` also collapses (`r_eff = 1.000`, `collapse_frac = 1.0000`).
  - `ANNA_HINGED_FLOOR` (`r_floor = 6`) escapes rank-1 collapse cleanly (`r_eff = 8.181`, `collapse_frac = 0.0000`, `S_epi_cov = 4.231 bits`), while `ANNA_EPI_UNCONSTRAINED` inflates to `r_eff = 31.622` (`6.260 bits`).
- **Task 1 (Modular Addition `(a + b) mod 97`, `50/50` split, 3 seeds, `G2` FAIL):**
  - `ANNA_HINGED_FLOOR` groks `3/3` in `2216.7` mean effective steps vs `BASELINE_STD` `2616.7` (`1.180x`, `p = 0.07520`), **but fails `G2`** because seed `101` ends at `67.95%` final validation accuracy (`< 99.5%` per-seed gate).
  - By contrast, `ANNA_HINGED_MOD` (`r_floor = 10`, `cf = 0.0000`) reaches `100.00%` min seed val acc across all 3 seeds in `2250.0` mean steps (`1.16x` faster than baseline), while `R5_SHUFFLED_LABELS` stays at chance (`1.17%` max).
- **Task 2 (Continuous Torus/Sphere Manifold AE, 3 seeds, `G3` FAIL):**
  - `ANNA_HINGED_FLOOR` beats `ANNA_EPI_UNCONSTRAINED` on both held-out MSE (`0.00254` vs `0.00392`, `35.03%` lower, `p = 0.00277`) and intrinsic Dirichlet energy (`0.0828` vs `0.2536`, `67.37%` lower `E_Dir`, `p = 0.00011`) while keeping `r_hinged / r_uncon = 0.231 < 0.6` (`p = 0.00009`).
  - **However, `G3` fails** because `ANNA_HINGED_FLOOR` MSE (`0.00254`) is **`-5.96%`** (`5.96%` higher, `p = 0.89446`) relative to `ANNA_ORIG` (`0.00240`), and all regularized arms share a `~0.0025` MSE floor above `BASELINE_STD` (`0.00020`, `E_Dir = 0.0905`) induced by `anna_unit_grad = True` global unit-gradient normalization across steps `1..2500`.
- **Exact-$\mathbb{Q}$ Scope & Edge Cases (`G4` PASS):**
  - For unit-norm rows ($\operatorname{tr}(\operatorname{Cov}(Z))=1$), $S_{\text{epi}}(Z) \ge H_{\min}(r_{\text{floor}}, \eta) \implies \operatorname{rank}(\operatorname{Cov}(Z)) \ge r_{\text{floor}}$ holds unconditionally for all $r_{\text{floor}} \ge 1$.
  - For entropy-rank $r_{\text{eff}} = \exp(H)$, global concavity fails at small floors because $\phi''(t) > 1/14 > 0$ on $(0, 1]$ with inflection $1531/1000 < t^* < 1532/1000$ ($r^* \approx 4.6241$): explicit $\mathbb{Q}$ counterexamples exist at $r_{\text{floor}} = 2$ ($\det = 28519/729 > 36$) and $r_{\text{floor}} = 3$ ($\det = 21141/256 > 2197/27$), with exact equality boundary $r_{\text{eff}} = 4$ at $r_{\text{floor}} = 4$ ($\det = 19683/128$). Both pre-specified floors $r_{\text{floor}} \in \{6, 10\}$ are proved unconditionally ($\det_{r6} = 262144/729$, `0/39` counterexamples in 131-spectrum sweep; $\det_{r10} = 1024$).
- **Hardware & Live NVML Telemetry (`UNCONTROLLED_LAPTOP_NOT_CLAIMED`):**
  - `peak_vram_gib = 0.0699`, `cuda_alloc_after_bytes = 0`, `84` R5 closure probes passed.
  - Live NVML (`82,700` samples @ `98.4 Hz`): `39.44 W` average power, `33146.86 J` total energy (`9.207460 Wh`), peak `68.0 C`, `throttle_mask = 0x400`, `unknown_bits = 0x0`.
  - **Disclaimer:** Energy readings are not guaranteed to be consistent due to uncontrollable variables (thermal state, ambient temperature, fan curve, and dynamic power limits).

## Contents & Reproduction

| File | Role |
|---|---|
| [`hinged_anna_spec.json`](hinged_anna_spec.json) | Locked study specification (`seeds`, operator constants, task hyperparameters, `G1..G4` falsification gates) |
| [`outcomes.json`](outcomes.json) | Recorded single-GPU RTX 3080 Probe 0, Task 1, Task 2, VRAM, and `98.4 Hz` NVML measurements bound to `spec_sha256` |
| [`verify_hinged_anna_offline.py`](verify_hinged_anna_offline.py) | Pure-stdlib offline verifier (exact-$\mathbb{Q}$ proofs, Student-$t$ re-derivation, NVML checks, AST allowlist, `84` R5 probes, doc checks) |
| [`test_hinged_anna_r5.py`](test_hinged_anna_r5.py) | Assertion-free `unittest` R5 suite (`0` stdout bytes on pass) including doc-tamper and 3-mode `-I` parity checks |
| [`hinged_anna_verdict.json`](hinged_anna_verdict.json) | Canonical sealed verdict JSON (`payload_sha256` + `certificate_sha256`) |
| [`REPORT.md`](REPORT.md) | Full quantitative report and replayed-vs-recorded provenance table |

```bash
python3 -I -B ../../verification/check_tracked_private_paths.py
for flags in "-I -B" "-I -O -B" "-I -B -W error"; do
  CUDA_VISIBLE_DEVICES="" PYTHONDONTWRITEBYTECODE=1 python3 $flags verify_hinged_anna_offline.py --check
  CUDA_VISIBLE_DEVICES="" PYTHONDONTWRITEBYTECODE=1 python3 $flags test_hinged_anna_r5.py
done
```
