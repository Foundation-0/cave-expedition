# Natural-Pattern Tomography, Partition-Invariant Error Feedback & Cave-Shadow Falsifications

## Abstract

We synthesize four empirical and mathematical tomography investigations spanning neural transformer weight clouds, odontocete biosonar waveforms, a 7.23-decade natural acoustic/seismic atlas, and human/mammalian chemosensory spaces. Across all four domains, naive structural predictors suffer explicit **cave-shadow falsifications**: fine-group spherical quantization (`g=16`) absorbs column permutations (`<= 0.0021 dB`), raw 1D multifractal box concavity ($\Delta^2\tau$) is matched or exceeded by phase-randomized `IAAFT` controls (`p = 0.0005`), unsupervised 4-regime waveform clustering fails silhouette separation (`p = 0.3686`), and classical Galenic-Avicennan taste grids remain formally non-isomorphic to modern molecular graph topology (`EXACT_BOUNDARY_OBSTRUCTION`). Separating genuine phase/manifold structure from marginal kurtosis and gauge degrees of freedom yields four concrete operator designs. The empirical figures are recorded from external runs (section 6); the exact operator claims are checked by zero-float $\mathbb{Z}/\mathbb{Q}$ certificates.

---

## 1. Weight-Cloud Cellular Geometry & Activation-Gram Error Feedback (`ActGram-EF`)

### 1.1 Intrinsic 2D Manifold Geometry (`29` Matrices, `Qwen2.5-1.5B` & `Gemma-4-E2B-it`)

| Metric | Real Mean | Wishart Null | Elem-Shuf Null | `p < 0.01` (Wish / Elem) | Structural Conclusion |
|---|---:|---:|---:|---|---|
| `delta2_tau_fiedler` | `0.0101` | `0.0003` | `0.0008` | `29/29` / `22/29` | >30x cascade concavity |
| `delta2_tau_monna` | `0.0120` | `0.0003` | `0.0008` | `29/29` / `23/29` | Persists under bit-reversal |
| `r_cell_var_ratio` | `4.7211` | `0.9991` | `0.9927` | `25/29` / `19/29` | Spatial clustering (`max 12.643x`) |
| `triad_coherence` | `0.4622` | `0.1078` | `0.1129` | `19/29` / `11/29` | Bispectral harmonic phase lock |
| `spectral_gap` | `0.2549` | `0.6533` | `0.6533` | `29/29` / `23/29` | Tighter manifold bottlenecks |
| `hex_fraction` | `0.2917` | `0.2952` | `0.2954` | `0/29` / `0/29` | No hexagonal $A_2$ lattice peak |

### 1.2 Honest Cave-Shadow Falsification & `ActGram-EF` Unlock

1. **Spherical `g=16` Gauge Absorption:** Because `col_norm_cv` stays bounded (`0.037..0.307`), assigning one radial scale per `16`-element block absorbs column permutations equally (`D1` vs contiguous = `+0.00039 dB`, `D1` vs 1D norm-sorted = `+0.00205 dB`).
2. **Jensen Convexity Bit-Split Wall:** With distortion $D(R) \propto 2^{-2R}$, `50/50` splitting of $\pm 0.5\text{ bpw}$ yields $1.25\times$ MSE (`-0.969 dB`) at equal energy; breaking even requires $> 2.0\times$ energy contrast (`-0.49` to `-0.74 dB` empirical loss on transformer blocks).
3. **Zero-Backprop ES Falsification:** Gram-cellular smoothing fails to beat both isotropic and random-block evolutionary smoothing across all three held-out benchmarks (`0/3`).
4. **Activation-Gram Error Feedback (`ActGram-EF`):** Compensating quantization error along the Cholesky factor of activation Gram $H = X^\top X$ recovers **`+4.5074 dB`** (Random-Block EF) and **`+4.5444 dB`** (Gram-Cellular EF) over contiguous `4.0 bpw` `A_16` (`19.6200 dB`), improving `Qwen2.5-1.5B` WikiText-2 NLL from `2.84830` (`PPL 17.258`) to `2.70170` (`PPL 14.905`). Composing zero-permutation `ActGram-EF` with Sloane `Had.16.3` (`-3/7` vs Sylvester `-1/3`) achieves **`+4.893 dB`** across `28/28` layers (`1.5B`) and **`+5.867 dB`** vs `Had.16.3` / **`+6.039 dB`** vs `Block-H4` across `42/42` layers (`8B`).

---

## 2. Odontocete Biosonar Tomography (`248` Clips, `20` Species)

Across `DBD-research-group/beans_watkins` (`held_out_eval`: `248` odontocetes, `54` mysticetes, `37` pinnipeds) vs `M=20` phase-randomized `IAAFT` controls:

| Invariant | Observed Mean | IAAFT Mean | Paired Diff | Perm `p` | Interpretation |
|---|---:|---:|---:|---:|---|
| `I1_slepian_2wt_conc` | `0.71476` | `0.63487` | `+0.07989` | `0.0001` | Narrowband/localized concentration |
| `I2_hfm_cqt_vs_stft` | `1.66868` | `1.33739` | `+0.33129` | `0.0001` | Hyperbolic chirp coherence |
| `I3_ici_burst_B` | `0.19967` | `0.08783` | `+0.11184` | `0.0001` | Clustered inter-click bursts (`+0.31557` vs Poisson) |
| `I4_delta2_tau_raw` | `0.09584` | `0.10355` | `-0.00771` | `0.0005` | **Cave-shadow:** amplitude kurtosis + PSD drives 1D $\Delta^2\tau$ |
| `I5_cross_pac_mod` | `0.14480` | `0.06050` | `+0.08429` | `0.0001` | Phase-amplitude coupling (bicoherence `0.35573` vs `0.17957`) |

- **Transform Crossover (`4.0 bpw`):** Under localized bursts ($\alpha \le 0.50$) and sliding-window KV trajectories, `Slepian-Packet` / `Haar` outperform global `H_64` by `+2.728..+3.368 dB` (`+2.959 dB` KV-trajectory), vanishing to `+0.013 dB` at $\alpha = 1.00$. Under rank-1 sink `ActGram-EF`, global `H_64` (`23.027 dB`) beats block-diagonal `Slepian-Packet` (`18.006 dB`, block-Cholesky obstruction), while on real odontocete autocovariance `Kozyrev-Haar + ActGram-EF` reaches `27.268 dB`.
- **Closed-Loop `EchoLock ICI`:** Cuts partial-probe clustered-burst MSE by `2.38x` (`0.000627` vs `0.001494`) and `P99` MSE by `3.66x` (`0.00554` vs `0.02027`).

---

## 3. Multi-Domain Natural Waveform Atlas (`245` Clips, `7.23` Frequency Decades)

- **Corpus (`7.3242e-3 Hz` to `125,000 Hz`, `cal=132`, `held_out_eval=113`):** Official NOAA PMEL (`Bloop 0.855`, `Upsweep`, `Challenger Deep 0.516`, `52-Hz Whale 0.858`), USCG `DVIDS 951839` Titan implosion (`0.875`), EarthScope/NCEDC `145–284m` deep boreholes (`IU.ANMO`, `PB.B073`, `PB.B003`, `BP.CCRB`, `BP.FROB`), `beans_*` bioacoustics, and `ashraq/esc50`, with explicit exclusion of the 1972 *Baron Blood* Kola hoax.
- **Cave-Shadow Falsification:** Held-out 4-regime classification yields Macro-F1 `0.4219` vs `IAAFT` `0.3491` (`p_acc = 0.0160`) but silhouette `0.0023` vs `-0.0007` (`p_sil = 0.3686`), exposing cross-regime overlap across geophysical and abyssal events.
- **Equal-Budget Transform Advantage:** `DCT-II` (`29.935 dB`) and `Slepian DPSS` (`28.784 dB`) beat `Walsh-Hadamard` (`21.801 dB`) by `+8.13 dB` (`d=64`); a 2-feature router reaches `30.175 dB` (`d=64`) and `34.886 dB` (`d=16` with `ActGram-EF`, `+1.195 dB` over best fixed transform).

---

## 4. Chemosensory Metric Geometry & Evolutionary Taste (`4,075` SMILES + `5` OR Matrices)

- **Hyperbolic $\mathbb{H}^3$ Embedding:** Reduces metric embedding stress relative to Euclidean $\mathbb{R}^3$ across `5` olfactory spaces (`Dravnieks 0.5929`, `Leffingwell 0.5489`, `Saito 0.5046`, `Mainland 0.5793`, `Hallem pos 0.6526`, `p < 0.01` vs Gaussian nulls).
- **Compressed Receptor Sensing:** `Saito` (`63 x 62`) attains `Gini = 0.9310`, `Hoyer = 0.8536`, `RIP_k3 = 1.56`; `Mainland` (`70 x 434`) attains effective rank $r_{\text{eff}} = 3.09 / 70$.
- **Evolutionary Minimax Risk:** On `4,075` `ChemTastesDB v2.1` molecules, `Bitterness` topological covariance (`19.7327`) exceeds `Sweetness` (`12.5916`, `1.5671x`, `p = 0.0050`) and `Umaminess` (`7.4609`, `2.6448x`), giving pure-topology `ROC AUC = 0.6996` and a recorded **`36.50:1`** FN/FP cost ratio under `25:1` `TAS2R:TAS1R` allocation (`d_eff = 7.777`). The verifier checks only that the ratio exceeds `25` and that `d_eff > 7`; no derivation of `36.50` is in this tree.

---

## 5. Exact Zero-Float $\mathbb{Z}/\mathbb{Q}$ Witnesses (`exact_operators.py`)

Every pure-mathematical boundary claim above is verified in zero-float exact rational/integer arithmetic (`0` floats, `0` `ast.Div`, `0` bare `assert`s):
1. Extended Hamming $C_{[16,11,4]}$ (`2,048` codewords, `A_4 = 140`) and $A_{16}$ theta-series ball bounds (`B in {40, 44, 48, 52, 56, 60} -> M in {59, 83, 117, 167, 235, 333}`).
2. Orthogonality & Parseval completeness across `7` integer bases (`Had.16.3`, $H_{16}$, $H_{64}$, `Haar_16`, `Haar_64`, `Kozyrev_Haar_16`, `Kozyrev_Haar_64`), `Had.16.3` $t=6$ minimax `-3/7` vs Sylvester `-1/3`, `78` Vladimirov–Kozyrev $2$-adic eigenfunctions, and spike-vs-packet uncertainty duality.
3. Classical exact-arithmetic witnesses: al-Fārābī just-intonation ratios (`9/8, 12/11, 27/22, 88/81, 4/3, 3/2`, Pythagorean comma `531441/524288`, `6/6` non-$2^{k/12}$), Ibn al-Haytham spherical aberration `3/8 > 0` vs symplectic GRIN propagator (`det = 1`, `16`-step drift `= 0`), and polygonal isoperimetric ratios (`4/3`, `9/4`).
4. `5/5` molecular SMILES graph invariants (`benzene`, `cyclohexane`, `aspirin`, `caffeine`, `ammonium_chloride`), $2$-adic $\mathbb{Z}/8\mathbb{Z}$ ($\delta = 0$) vs $C_4$ ($\delta = 1$), and `6/6` negative tamper controls (`ORTH_FAIL`, `12-TET`, non-symplectic GRIN, nonzero-mean Kozyrev, metric triangle violation, unclosed SMILES).

---

## 6. Provenance Table

Status key: **replayed** means `verify_study.py` computes the value on every run. **recorded** means the value is copied from an external run whose data and code are not in this tree. The verifier recomputes what is derived from recorded values and requires this report and `README.md` to print the same figures, but it does not regenerate them. Fields marked "not recorded" were not captured with the study. The receipt seal (`payload_sha256`, `certificate_sha256`) proves the receipt matches the verifier code, and is no evidence for a recorded figure.

| Figure group | Source as named in the study | Count | Status | Guarding checks (`verify_study.py`) | Not recorded here |
|---|---|---|---|---|---|
| Exact witnesses: `C_[16,11,4]`, `A_16` ball bounds, `7` frames, `78` Kozyrev eigenfunctions, Gromov `delta`, `5` SMILES graphs | `exact_operators.py` | n/a | replayed | `run_all_exact_witnesses` | n/a |
| `ActGram-EF` + `Had.16.3` lift on a rank-1 Gram, burst/chirp transform crossover, Bayes-threshold sweep | synthetic fixtures built in `verify_study.py` | n/a | replayed | `ACTGRAM_EF_LIFT`, `HAD_ACTGRAM_EF_LIFT`, `BURST_CROSSOVER`, `CHIRP_CROSSOVER`, `BAYES_THRESH` | n/a |
| Arc 1: weight-cloud geometry (`R_cell`, `Delta2_tau`, `C_triad`, spectral gap, hex fraction) | `Qwen2.5-1.5B` and `Gemma-4-E2B-it` weight matrices | `29` matrices | recorded | `EMP_A1_COUNT`, `EMP_A1_NULLS`, `EMP_DOC_00`..`EMP_DOC_06` | run command, run commit, matrix list, null seeds |
| Arc 1: `g=16` shadow and Jensen loss | transformer blocks of the same models | n/a | recorded | `EMP_A1_SHADOW` | run command, run commit |
| Arc 1: `ActGram-EF` real-model lift, NLL and PPL | `Qwen2.5-1.5B` on WikiText-2 (NLL `2.84830` to `2.70170`); `8B` model for the `+5.867 dB` / `+6.039 dB` lifts | `28/28` and `42/42` layers | recorded | `EMP_A1_EF`, `EMP_A1_EF_DIFF`, `EMP_A1_PPL_BEFORE`, `EMP_A1_PPL_AFTER`, `EMP_A1_NLL_ORDER`, `EMP_A1_COMPOSED_ORDER` | tokenizer, eval split, `8B` model name, run command, run commit |
| Arc 2: five invariants vs `IAAFT`, `EchoLock ICI`, crossover | `DBD-research-group/beans_watkins` | `248` odontocetes (`20` species), `54` mysticetes, `37` pinnipeds | recorded | `EMP_A2_COUNT`, `EMP_A2_DIFFS`, `EMP_A2_I4`, `EMP_A2_BEATS_IAAFT`, `EMP_A2_ICI`, `EMP_A2_P99`, `EMP_A2_CROSSOVER` | dataset revision and hash, access date, `IAAFT` seeds, run command, run commit |
| Arc 3: atlas Macro-F1, silhouette, transform router | USCG `DVIDS 951839`, NOAA PMEL (`Bloop`, `Upsweep`, `Challenger Deep`, `52-Hz Whale`), EarthScope/NCEDC boreholes, `beans_*`, `ashraq/esc50` | `245` clips (`cal=132`, `held_out_eval=113`) | recorded | `EMP_A3_CLIPS`, `EMP_A3_DECADES`, `EMP_A3_F1`, `EMP_A3_SIL`, `EMP_A3_DCT_GAP`, `EMP_A3_ROUTER_ORDER` | URLs, access dates, per-clip hashes, run command, run commit |
| Arc 3: `+1.195 dB` router gain over best fixed transform | same atlas | n/a | recorded, not checkable | none (the best-fixed figure is not recorded) | best-fixed `d=16` value |
| Arc 4: hyperbolic vs Euclidean stress ratios, `0.5046` to `0.6526` | `Dravnieks`, `Leffingwell`, `Saito`, `Mainland`, `Hallem` receptor matrices | `5` matrices | recorded | `EMP_A4_COUNTS`, `EMP_A4_STRESS_RANGE` (range recomputed from the five values) | matrix versions, embedding code, run commit |
| Arc 4: taste covariance, `ROC AUC` | `ChemTastesDB v2.1` | `4,075` molecules | recorded | `EMP_A4_BS`, `EMP_A4_BU`, `EMP_A4_TASTE` | database snapshot hash, access date, run command, run commit |
| Arc 4: `36.50:1` FN/FP cost ratio, `d_eff = 7.777` | derived from the `ChemTastesDB v2.1` run | n/a | recorded, derivation not in this tree | `EMP_A4_MINIMAX_BOUND` (ratio `> 25`, `d_eff > 7` only) | the formula or code that yields `36.50` |
