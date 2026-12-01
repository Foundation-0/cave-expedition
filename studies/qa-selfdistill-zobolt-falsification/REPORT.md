# Zero-Label QA 4-Choice `head_logprobs` Self-Distillation Falsification & `ZO-BOLT` / `Q-RGE2` Report

- **Model:** `SiliQwen 2.0` (`siliqwen_2.0_u1_mxfp8.slqw`, `rot_mode=1`, `4.7304 bpw`, SHA-256 `b3746ebdf3a2bc68...`) | Base: `Qwen/Qwen2.5-1.5B-Instruct` (`989aa7980e4c...`)
- **spec_sha256:** `6c029051c08e65f3e823aea2c04b59bf0cfded479068ecb6d22c9af1696e1295` | **paired_outcomes_sha256:** `97dad0092782e498595a6d6ffb82c0f79157e2160d24965a898bf5846c240125`
- **Decision:** `FALSIFIED` (`overall_pass=False`)
- **Gate Summary:** `G1=False` (`G1_label_free_efficacy`), `G2=False` (`G2_mechanistic_capture`), `G3=False` (`G3_zero_backprop_isolation`), `G4=True` (`G4_hardware_telemetry_probes`)
- **Best Zero-Label QA Arm:** `LF_QA_CHOICE_KL_WT2` (`ARC-Easy=75.08% +/- 0.26%`, `dK2=-0.42 pp`, `p=0.85891`, `WT2=24.875`, capture=`-100.0%` of `SUP_L_ANS` gain `+0.42 pp`; `R5_QA_SHUF_LABELS` capture=`-10.0%` [`-0.04 pp`]).
- **Data Isolation & Middle-Band `LoopQuant (L12..L15)`:** Calibrated on `WT2_cal` only (`+0.00432 bpw`, `833,536 B`, functional MSE cut `41.7-71.5%` [mean `48.72%`], cal `H15` drift cut `+16.92%`); `d=856` readout bases and all `LF_QA_*` arms consumed strictly **`192+64` unlabeled 4-choice `ARC-Easy` calibration prompts (`ZERO` ground-truth labels, `ZERO` test-split access, `lf_isolation_ast_violations=0`)**.

---

## 1. Held-Out Evaluation Summary (Primary `ARC-Easy N=800`, Secondary `ARC-Chal N=300`, `4-Choice Letter N=796`, `WT2_eval 32x128`)

| Arm / 3-Seed Family | Labels | `ARC-Easy` | `d vs K2_FRZ` | `p(vs K2)` | `ARC-Chal` | `4c-Letter` | `4c-KL(K1)` | `WT2 PPL` | `dWT2(K2)` | `Best ||theta||` | `Step-0 SNR` | `Best Step` | `QRGE Bias` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `K1_FROZEN` | `0` | `74.38%` | `-1.12 pp` | `—` | `43.00%` | `89.07%` | `0.0000` | `25.177` | `-0.502` | `0.000` | `—` | `—` | `—` |
| `K2_FROZEN` | `0` | `75.50%` | `+0.00 pp` | `—` | `43.33%` | `88.57%` | `0.0488` | `25.680` | `+0.000` | `0.000` | `—` | `—` | `—` |
| `K2_LQ_ONLY` | `0` | `75.00%` | `-0.50 pp` | `—` | `43.33%` | `88.82%` | `0.0581` | `25.605` | `-0.075` | `0.000` | `—` | `—` | `—` |
| `LF_QA_CHOICE_KL` | `0` | `74.87% +/- 0.12%` | `-0.63 pp` | `0.94111` | `43.89%` | `88.57%` | `0.0576` | `25.557` | `-0.123` | `1.531` | `0.000` | `8/16/16` | `0.0007` |
| `LF_QA_CHOICE_ENT` | `0` | `74.83% +/- 0.40%` | `-0.67 pp` | `0.95270` | `44.11%` | `88.74%` | `0.0578` | `25.608` | `-0.072` | `1.350` | `0.705` | `8/16/16` | `0.0008` |
| **`LF_QA_CHOICE_KL_WT2`** | `0` | `75.08% +/- 0.26%` | `-0.42 pp` | `0.85891` | `43.78%` | `88.69%` | `0.0566` | `24.875` | `-0.805` | `1.138` | `0.535` | `16/4/16` | `0.0007` |
| `SUP_L_ANS` | `cal` | `75.92% +/- 0.31%` | `+0.42 pp` | `0.26007` | `44.44%` | `88.82%` | `0.0580` | `26.051` | `+0.371` | `3.859` | `—` | `8/16/16` | `0.0008` |
| `R5_QA_SHUF_LABELS` | `shuf` | `75.46% +/- 0.29%` | `-0.04 pp` | `0.55624` | `44.56%` | `88.82%` | `0.0568` | `25.906` | `+0.226` | `4.375` | `—` | `8/12/16` | `0.0009` |
| `R5_NOISE_CHOICE` | `0` | `75.29% +/- 0.29%` | `-0.21 pp` | `0.68693` | `43.89%` | `88.23%` | `0.0559` | `26.679` | `+0.999` | `6.000` | `—` | `16/16/16` | `0.0009` |
| `R5_K1_QA_ENT` | `0` | `74.38% +/- 0.00%` | `-1.12 pp` | `0.91411` | `43.00%` | `89.07%` | `0.0000` | `25.177` | `-0.502` | `0.000` | `—` | `0/0/0` | `0.0011` |

---

## 2. Per-Seed Breakdown (`101 / 202 / 303` on Held-Out `ARC-Easy`, `4c-Letter`, & `WT2_eval`)

| Run | `ARC-Easy` | `d vs K2_FRZ` | `ARC-Chal` | `4c-Letter` | `WT2 PPL` | `dWT2(K2)` | `Accepted` | `Best Step` | `Best ||theta||` | `Train SNR` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `LF_QA_CHOICE_KL_seed101` | `74.88%` | `-0.62 pp` | `43.33%` | `88.57%` | `25.567` | `-0.113` | `6/16` | `8` | `0.065` | `0.00` |
| `LF_QA_CHOICE_KL_seed202` | `75.00%` | `-0.50 pp` | `44.33%` | `88.44%` | `25.531` | `-0.149` | `9/16` | `16` | `0.764` | `0.00` |
| `LF_QA_CHOICE_KL_seed303` | `74.75%` | `-0.75 pp` | `44.00%` | `88.69%` | `25.572` | `-0.108` | `11/16` | `16` | `3.764` | `0.07` |
| `LF_QA_CHOICE_ENT_seed101` | `75.12%` | `-0.38 pp` | `43.67%` | `88.69%` | `25.730` | `+0.050` | `8/16` | `8` | `0.596` | `0.42` |
| `LF_QA_CHOICE_ENT_seed202` | `75.00%` | `-0.50 pp` | `43.33%` | `88.69%` | `25.626` | `-0.053` | `10/16` | `16` | `1.241` | `0.21` |
| `LF_QA_CHOICE_ENT_seed303` | `74.38%` | `-1.12 pp` | `45.33%` | `88.82%` | `25.468` | `-0.212` | `9/16` | `16` | `2.215` | `0.00` |
| `LF_QA_CHOICE_KL_WT2_seed101` | `75.00%` | `-0.50 pp` | `44.00%` | `88.57%` | `24.852` | `-0.828` | `9/16` | `16` | `1.002` | `0.34` |
| `LF_QA_CHOICE_KL_WT2_seed202` | `74.88%` | `-0.62 pp` | `44.33%` | `88.69%` | `24.959` | `-0.721` | `13/16` | `4` | `1.271` | `0.00` |
| `LF_QA_CHOICE_KL_WT2_seed303` | `75.38%` | `-0.12 pp` | `43.00%` | `88.82%` | `24.813` | `-0.867` | `10/16` | `16` | `1.141` | `0.13` |
| `SUP_L_ANS_seed101` | `75.62%` | `+0.12 pp` | `45.67%` | `89.07%` | `25.863` | `+0.183` | `15/16` | `8` | `3.384` | `2.12` |
| `SUP_L_ANS_seed202` | `75.88%` | `+0.38 pp` | `43.33%` | `88.69%` | `26.153` | `+0.473` | `12/16` | `16` | `2.191` | `1.94` |
| `SUP_L_ANS_seed303` | `76.25%` | `+0.75 pp` | `44.33%` | `88.69%` | `26.137` | `+0.457` | `15/16` | `16` | `6.000` | `1.44` |
| `R5_QA_SHUF_LABELS_seed101` | `75.12%` | `-0.38 pp` | `45.33%` | `88.94%` | `25.830` | `+0.150` | `14/16` | `8` | `3.459` | `0.86` |
| `R5_QA_SHUF_LABELS_seed202` | `75.62%` | `+0.12 pp` | `44.33%` | `88.94%` | `25.727` | `+0.047` | `14/16` | `12` | `4.469` | `1.93` |
| `R5_QA_SHUF_LABELS_seed303` | `75.62%` | `+0.12 pp` | `44.00%` | `88.57%` | `26.162` | `+0.482` | `14/16` | `16` | `5.197` | `1.42` |
| `R5_NOISE_CHOICE_seed101` | `75.12%` | `-0.38 pp` | `43.67%` | `88.19%` | `26.287` | `+0.608` | `16/16` | `16` | `6.000` | `2.67` |
| `R5_NOISE_CHOICE_seed202` | `75.12%` | `-0.38 pp` | `45.33%` | `88.69%` | `27.655` | `+1.975` | `16/16` | `16` | `6.000` | `2.21` |
| `R5_NOISE_CHOICE_seed303` | `75.62%` | `+0.12 pp` | `42.67%` | `87.81%` | `26.093` | `+0.414` | `16/16` | `16` | `6.000` | `1.09` |
| `R5_K1_QA_ENT_seed101` | `74.38%` | `-1.12 pp` | `43.00%` | `89.07%` | `25.177` | `-0.502` | `16/16` | `0` | `0.000` | `0.00` |
| `R5_K1_QA_ENT_seed202` | `74.38%` | `-1.12 pp` | `43.00%` | `89.07%` | `25.177` | `-0.502` | `14/16` | `0` | `0.000` | `0.00` |
| `R5_K1_QA_ENT_seed303` | `74.38%` | `-1.12 pp` | `43.00%` | `89.07%` | `25.177` | `-0.502` | `16/16` | `0` | `0.000` | `0.03` |

---

## 3. Pre-Specified Falsification Gates (`G1..G4`) & Mechanistic Capture Analysis

- **`G1_label_free_efficacy` (`False`):** `LF_QA_CHOICE_KL=False` (Step-0 SNR=`0.000`, Step-0 KL=`0.0452` nat), `LF_QA_CHOICE_ENT=False` (Step-0 SNR=`0.705`, Step-0 H=`0.1617` nat), `LF_QA_CHOICE_KL_WT2=False` (Step-0 SNR=`0.535`). All three zero-label QA `head_logprobs` arms fail both the Step-0 SNR (`>= 1.5`) and `ARC-Easy` gain (`>= +0.75 pp`, `p < 0.05`) criteria.
- **`G2_mechanistic_capture` (`False`):** `ARC-Easy` capture of `SUP_L_ANS` (`+0.42 pp`): `LF_QA_CHOICE_KL_WT2`=`-100.00%` (`-0.42 pp`), `R5_QA_SHUF_LABELS`=`-10.00%` (`-0.04 pp`); `LF_QA_CHOICE_KL_WT2` vs `R5_NOISE_CHOICE`: `-0.21 pp` (`p=0.71353`), `R5_NOISE_CHOICE` `dK2=-0.21 pp` (`||theta||=6.000`); `LF_QA_CHOICE_KL_WT2` vs `R5_QA_SHUF_LABELS`: `-0.37 pp` (`p=0.78372`). Thus zero-label QA `head_logprobs` self-distillation does not recover the `SUP_L_ANS` gain on held-out `ARC-Easy` (`N=800`) and fails to beat the degrading `R5_NOISE_CHOICE` negative control.
- **`G3_zero_backprop_isolation` (`False`):** Pure-`Q` mathematical invariants (`Had.16.3` `max_off_diag=0`, `Q-RGE2` `0` bias vs `Q-RGE1` `38/11025`, `ZO-BOLT` paired `Var=0` vs mismatched `625/2`) and runtime hardware/isolation invariants (`backprop_bytes=0`, `0` AST/raw backprop hits, `lf_isolation_ast_violations=0`, Step-0 `ZO-BOLT` var cut=`144.5x`, live `Q-RGE2` bias=`0.0064` vs `Q-RGE1` `0.0330`) all pass; however, `R5_K1_QA_ENT` rolled back to step `0` (`||theta||=0.000 < 0.05`), failing `r5_k1_qa_ent_non_vacuous`. `2x2` loop interaction (`LF_QA_CHOICE_ENT` vs `R5_K1_QA_ENT`): `-0.67 pp` (`p=0.95200`); `LF_QA_CHOICE_KL_WT2` vs `R5_K1_QA_ENT`: `-0.42 pp` (`p=0.85721`).
- **`G4_hardware_telemetry_probes` (`True`):** `peak_vram_gib=5.786` (bounds `[0.1, 6.5]`), `cuda_alloc_after_bytes=0`, `r5_closure_checks=92` (`all_passed=True`), `nvml_complete=True`, zero hygiene/internal-ID defects.

---

## 4. Live NVML Energy Telemetry & Provenance Table

- **Live NVML (`UNCONTROLLED_LAPTOP_NOT_CLAIMED`):** `nvml_avg_power_w=78.17 W`, `energy_j_per_tok=0.008256 J/tok`, `energy_tok_per_j=121.12 tok/J`, `energy_wh_run=18.589585 Wh`, `peak=76.0 C` (`mean=74.53 C`), `samples=84347` @ `98.5 Hz` (`duration_s=856.10 s`, `tokens=8105651`), `throttle_mask=0x404`, `unknown_bits=0x0`.
- **Disclaimer:** Energy readings are not guaranteed to be consistent due to uncontrollable variables (thermal state, ambient temperature, fan curve, and dynamic power limits).

### Provenance Table

Status key: **replayed** means [`verify_qa_selfdistill_offline.py`](verify_qa_selfdistill_offline.py) executes or re-derives the value from first principles or from item-level vectors on every run. **recorded** means the measurement comes from external GPU execution stored in [`paired_outcomes.json`](paired_outcomes.json) (whose weights/parquet datasets are not in this repository, so GPU inference is not re-executed here).

| Figure Group | Source / Artifact | Count / Scope | Status | Guarding Checks (`verify_qa_selfdistill_offline.py`) | External / Not Re-Executed Here |
|---|---|---|---|---|---|
| Exact-$\mathbb{Q}$ proofs (`Had.16.3`, `Q-RGE2` vs `Q-RGE1`, `ZO-BOLT` $\pm\mu$ $1/\mu^2$ cancellation) | Pure `Fraction` math inside `verify_qa_selfdistill_offline.py` | `3` proofs | replayed | `prove_had163_ortho_exact_q`, `prove_quzo_qrge_bias_exact_q`, `prove_zobolt_inv_mu2_cancellation_exact_q` | n/a |
| `10,000`-perm paired sign-flip `p`-values, arm means/stds, capture fractions, `2x2` interactions, `G1..G4` verdicts | Item-level vectors in `paired_outcomes.json` (`24` arms $\times$ `1,100` items) + `qa_selfdistill_spec.json` | `24` arms, `1,100` items | replayed (derived from recorded item vectors) | `derive_verdict_from_outcomes`, `paired_sign_flip_p`, `validate_verdict_obj` | Forward-pass GPU logits producing item vectors |
| AST backprop ban, label-isolation scanner, `O_NOFOLLOW` I/O, internal-ID hygiene, `92` R5 closure checks | `verify_qa_selfdistill_offline.py` + `test_qa_selfdistill_r5.py` | `92` closure checks + R5 suite | replayed | `scan_python_ast_source`, `scan_study_hygiene`, `run_r5_closure_checks` | n/a |
| Whole-token label-keyed prose parity (`README.md` & `REPORT.md`) | `README.md`, `REPORT.md` | `100+` line-keyed checks | replayed | `evaluate_doc_crosschecks`, `line_has_whole_token` | n/a |
| `SiliQwen 2.0` (`Qwen2.5-1.5B-Instruct`, `4.7304 bpw`) `LoopQuant (L12..L15)` & `21`-run `ZO-BOLT` forward trajectories | External GPU run (`paired_outcomes.json`) | `8,105,651` tokens | recorded | `LoopQuant` byte/bpw/MSE/H15 algebra, `exp(wt2_nll)==wt2_ppl`, `train_stats` bounds | Model `.slqw` / `.safetensors` weights & HF parquet evaluation |
| Step-0 FD variance (`144.5x`), `Q-RGE2` (`0.0064`) vs `Q-RGE1` (`0.0330`), `peak_vram_gib=5.786`, `cuda_alloc_after_bytes=0`, `backprop_bytes=0` | External GPU run (`paired_outcomes.json`) | `12` diag dirs | recorded | `step0` ratio/bias algebraic identity checks, VRAM & teardown bounds | Live CUDA execution |
| Live `100 Hz` NVML power/energy (`78.17 W`, `0.008256 J/tok`, `UNCONTROLLED_LAPTOP_NOT_CLAIMED`) | External GPU NVML sampler (`paired_outcomes.json`) | `84,347` samples | recorded | `validate_nvml_telemetry` (`15` consistency/bound checks + disclaimer check) + `NvmlEnergyMonitor` thread-stop probes | Live laptop NVML hardware telemetry |
