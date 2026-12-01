# Zero-Label QA 4-Choice `head_logprobs` Self-Distillation Falsification & `ZO-BOLT` / `Q-RGE2` Audit

Self-contained, CPU-only, pure Python standard-library empirical falsification study and offline verifier (`WEIGHTS=0`, zero binary/parquet artifacts committed).

**What is replayed offline vs. what is recorded.** Every pure-rational ($\mathbb{Z}/\mathbb{Q}$) proof (`Had.16.3` orthogonality, `Q-RGE2` vs. `Q-RGE1` variance bias, `ZO-BOLT` $\pm \mu$ $1/\mu^2$ minibatch-noise cancellation), every paired `10,000`-permutation sign-flip `p`-value, every derived ratio/difference (`exp(NLL) = PPL`, capture fraction, `2x2` loop interaction, `LoopQuant` overhead algebra), all AST backprop/label-isolation guards, `92` R5 negative-control closure checks, and whole-token label-keyed checks on headline figures in `README.md` and `REPORT.md` are **replayed offline** by [`verify_qa_selfdistill_offline.py`](verify_qa_selfdistill_offline.py) on every run. The underlying `24`-arm forward-pass outcomes over `1,100` held-out QA items (`800` `ARC-Easy` + `300` `ARC-Challenge`) and `WikiText-2` (`32x128`) plus live `100 Hz` NVML energy samples are **recorded** from an external GPU execution in [`paired_outcomes.json`](paired_outcomes.json); model weights (`Qwen/Qwen2.5-1.5B-Instruct` quantized to `SiliQwen 2.0` `4.7304 bpw`, `rot_mode=1`) and dataset parquet files are not in this repository, so GPU inference is not re-executed here. The provenance table is in [`REPORT.md`](REPORT.md).

## Honest Empirical Verdict (`FALSIFIED`)

- **Decision:** **`FALSIFIED`** (`overall_pass=False`; pre-specified gates `G1=False`, `G2=False`, `G3=False`, `G4=True`).
- **Primary Falsification Result (`ARC-Easy`, `N=800`, 3 seeds `101/202/303`):** Zero-label `K=2` self-distillation on `192+64` unlabeled 4-choice `ARC-Easy` calibration prompts (`head_logprobs`, strictly zero ground-truth labels) fails to improve over the frozen `K=2` baseline `K2_FROZEN` (`75.50%`, `WT2 PPL 25.680`):
  - Best zero-label arm `LF_QA_CHOICE_KL_WT2` scores `75.08% +/- 0.26%` (`-0.42 pp` vs `K2_FROZEN`, paired `p=0.85891`, `WT2 PPL 24.875` [`-0.805`]), yielding **`-100.0%` capture** of supervised `SUP_L_ANS` gain (`75.92% +/- 0.31%`, `+0.42 pp` vs `K2_FROZEN`, `p=0.26007`).
  - Pure self-KL `LF_QA_CHOICE_KL` scores `74.87% +/- 0.12%` (`-0.63 pp`, `p=0.94111`, Step-0 `SNR=0.000`), and choice entropy minimization `LF_QA_CHOICE_ENT` scores `74.83% +/- 0.40%` (`-0.67 pp`, `p=0.95270`, Step-0 `SNR=0.705`).
  - Step-0 split-half gradient signal-to-noise remains below threshold across all label-free QA arms (`SNR < 0.71`: `0.000`, `0.705`, `0.535` vs `>= 1.5` gate).
  - Control arms: `R5_QA_SHUF_LABELS` captures `-10.0%` (`75.46% +/- 0.29%`, `-0.04 pp`, `p=0.55624`); `R5_NOISE_CHOICE` degrades as required (`75.29% +/- 0.29%`, `-0.21 pp`, `WT2 PPL 26.679`, `||theta||=6.000`), and `LF_QA_CHOICE_KL_WT2` fails to beat `R5_NOISE_CHOICE` (`-0.21 pp`, `p=0.71353`); `R5_K1_QA_ENT` (`K=1`) rolls back to step `0` across all 3 seeds (`||theta||=0.000`, `74.38%`), causing the `G3` non-vacuous loop-specificity control check to fail.
- **Zero-Backprop `ZO-BOLT` & `Q-RGE2` Mechanics Verified (Both Exact-$\mathbb{Q}$ and Recorded GPU):**
  - `backprop_bytes=0` (`0` `.backward()` / `autograd.grad` calls across AST and raw scans) and `lf_isolation_ast_violations=0`.
  - **Paired-seed `ZO-BOLT` ($\pm \mu$ common random numbers):** Proved `Var = 0` vs mismatched `Var = 625/2` in exact `Fraction` arithmetic, and measured **`144.5x` Step-0 finite-difference variance cut** (`0.010696` vs `1.545221`) on GPU.
  - **`Q-RGE2` (independent perturbation seeds $u_1, u_2$):** Proved `0` bias vs `Q-RGE1` `38/11025` bias in exact `Fraction` arithmetic, and measured Step-0 diagonal bias **`0.0064`** (`mean 0.9936`) vs `Q-RGE1` **`0.0330`** (`mean 1.0330`) on GPU.
- **Hardware & Live NVML Telemetry (`UNCONTROLLED_LAPTOP_NOT_CLAIMED`):**
  - `peak_vram_gib=5.786`, `cuda_alloc_after_bytes=0`, `92` R5 closure checks passed.
  - Live NVML (`84,347` samples @ `98.5 Hz`, `856.10 s`, `8,105,651` tokens): `78.17 W` mean power, `0.008256 J/tok` (`121.12 tok/J`, `18.589585 Wh`, peak `76.0 C`, `throttle_mask=0x404`, `unknown_bits=0x0`).
  - **Disclaimer:** Energy readings are not guaranteed to be consistent due to uncontrollable variables (thermal state, ambient temperature, fan curve, and dynamic power limits).

## Contents & Verification

| File | Role |
|---|---|
| [`qa_selfdistill_spec.json`](qa_selfdistill_spec.json) | Locked study specification (`24` arms, dataset revisions/parquet SHA-256s, gate thresholds, `856`-param adapter & `LoopQuant` budgets) |
| [`paired_outcomes.json`](paired_outcomes.json) | Recorded per-item (`1,100` QA items $\times$ `24` arms) & per-seed GPU measurements + live NVML telemetry bound to `spec_sha256` |
| [`verify_qa_selfdistill_offline.py`](verify_qa_selfdistill_offline.py) | Pure-stdlib CPU-only verifier executing exact-$\mathbb{Q}$ proofs, `10,000`-perm paired stats, AST/isolation checks, `92` R5 closure checks, whole-token label-keyed doc checks, and SHA-256 verdict parity |
| [`qa_selfdistill_verdict.json`](qa_selfdistill_verdict.json) | Canonical sealed verdict JSON (`payload_sha256` & `certificate_sha256`) |
| [`test_qa_selfdistill_r5.py`](test_qa_selfdistill_r5.py) | Assertion-free unit, pure-$\mathbb{Q}$ AST-hygiene, leak/ID-scan, and real R5 tamper-refusal suite (`0` stdout bytes on pass) |
| [`REPORT.md`](REPORT.md) | Full quantitative report (`Table 1` 3-seed families, `Table 2` per-seed breakdown, gate audit, NVML telemetry, and Provenance Table) |

```bash
cd studies/qa-selfdistill-zobolt-falsification
for flags in "-I -B" "-I -O -B" "-I -B -W error"; do
  CUDA_VISIBLE_DEVICES="" PYTHONDONTWRITEBYTECODE=1 python3 ${flags} verify_qa_selfdistill_offline.py --check
  CUDA_VISIBLE_DEVICES="" PYTHONDONTWRITEBYTECODE=1 python3 ${flags} test_qa_selfdistill_r5.py
done
```
