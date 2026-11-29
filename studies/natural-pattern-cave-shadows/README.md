# Natural-Pattern Tomography, Activation-Gram Error Feedback & Cave-Shadow Falsifications

Self-contained, CPU-only, pure-Python standard-library study and offline verifier that records four empirical tomography and cave-shadow falsification arcs alongside exact zero-float $\mathbb{Z}/\mathbb{Q}$ foundations (`WEIGHTS=0`, zero binary audio/parquet artifacts committed).

**What is replayed and what is recorded.** The exact `Z/Q` witnesses and three small synthetic checks (`ActGram-EF` with `Had.16.3`, the burst/chirp transform crossover, the Bayes-threshold sweep) are computed by `verify_study.py` on every run. The figures in the four arcs below come from external runs on real models and datasets. Their data and code are not in this tree, so the verifier does not replay them. It records them, recomputes every quantity derived from them (ratios, differences, `exp(NLL) = PPL`, decade span, counts, stress range), checks the stated polarity and threshold claims, and requires `README.md` and `STUDY_REPORT.md` to print the same figures as the recorded values. The receipt seal proves the receipt matches the code. It is no evidence that an arc figure is true. The provenance table is in `STUDY_REPORT.md`.

## Four Empirical & Falsification Arcs (recorded figures, not replayed)

1. **Weight-Cloud Cellular Geometry vs. `g=16` Gauge Absorption & Activation-Gram Error Feedback (`ActGram-EF`):**
   - **Real Cellular Geometry (`29` matrices across `Qwen2.5-1.5B` & `Gemma-4-E2B-it`):** Genuine 2D diffusion manifold clustering (`R_cell = 4.7211x` vs `0.9991` Wishart, max `12.643x`, `28/29` pure-2D label permutations `p <= 0.001`), multifractal box concavity (`Delta2_tau_fiedler = 0.0101` vs `0.0003` Wishart [`29/29` `p < 0.01`], `Delta2_tau_monna = 0.0120`), bispectral triad coherence (`C_triad = 0.4622` vs `0.1078`), tight spectral gap (`0.2549` vs `0.6533`), and zero hexagonal $A_2$ peak (`hex_fraction = 0.2917` vs `0.2952`).
   - **Honest Cave-Shadow Falsification:** Fine `g=16` spherical ball scales in $A_{16}$ absorb column permutations equally when `col_norm_cv <= 0.307` (`D1` vs best contiguous = `+0.00039 dB`, `D1` vs 1D norm-sorted = `+0.00205 dB`), `50/50` bit splitting loses `-0.49` to `-0.74 dB` via Jensen convexity ($D(R) \propto 2^{-2R}$), and zero-backprop cellular evolutionary smoothing yields `0/3` vs random-block and isotropic baselines.
   - **Partition-Invariant Error-Feedback Unlock (`ActGram-EF`):** Activation-Gram Cholesky error feedback eliminates column-permutation dependence and lifts `4.0 bpw` `A_16` Output SQNR by **`+4.5074 dB`** (Random-Block EF) / **`+4.5444 dB`** (Gram-Cellular EF) over contiguous `A_16` (`19.6200 dB`), cutting `Qwen2.5-1.5B` WikiText-2 NLL from `2.84830` (`PPL 17.258`) to `2.70170` (`PPL 14.905`). Composed with Sloane `Had.16.3`, zero-permutation `ActGram-EF` yields **`+4.893 dB`** (`1.5B`, `28/28` layers) and **`+5.867 dB`** vs `Had.16.3` / **`+6.039 dB`** vs `Block-H4` (`8B`, `42/42` layers).

2. **Odontocete Biosonar Tomography (`248` Held-Out Clips Across `20` Species):**
   - Across `DBD-research-group/beans_watkins` (`248` odontocetes, `54` mysticetes, `37` pinnipeds), `4/5` dimensionless invariants outperform `M=20` phase-randomized `IAAFT` surrogates at `p = 0.0001`: `I1_slepian_2wt_conc` (`0.71476` vs `0.63487`), `I2_hfm_cqt_vs_stft` (`1.66868` vs `1.33739`), `I3_ici_burst_B` (`0.19967` vs `0.08783`; vs Poisson `+0.31557`), and `I5_cross_pac_mod` (`0.14480` vs `0.06050`; bicoherence `0.35573` vs `0.17957`).
   - **Honest Cave-Shadow (`I4`):** Raw 1D multifractal concavity `Delta2_tau_raw` (`0.09584`) is matched or exceeded by `IAAFT` (`0.10355`, `p = 0.0005`), proving 1D `Delta2_tau` stems from marginal amplitude kurtosis and PSD rather than nonlinear phase locking.
   - **Transform Crossover & `EchoLock ICI`:** Localized `Slepian-Packet` beats `H_64` by `+2.959 dB` on sliding-window KV trajectories (`+2.728..+3.368 dB` for duty cycles $\alpha \le 0.50$, collapsing to `+0.013 dB` at $\alpha = 1.00$), while rank-1 sink `ActGram-EF` reverses in favor of global `H_64` (`23.027 dB` vs `18.006 dB` block-Cholesky obstruction). On clustered bursts, `EchoLock ICI` cuts MSE by `2.38x` (`0.000627` vs `0.001494`, `P99` `3.66x`: `0.00554` vs `0.02027`).

3. **Multi-Domain Natural Waveform Atlas (`245` Clips Across `7.23` Decades, `7.32 mHz`–`125 kHz`):**
   - Spans `7` public domains (`cal=132`, `held_out_eval=113`): USCG `DVIDS 951839` Titan implosion (`0.875`), NOAA PMEL Bloop (`0.855`), Upsweep, Challenger Deep (`0.516`), 52-Hz Whale (`0.858`), EarthScope/NCEDC `145–284m` boreholes (`IU.ANMO`, `PB.B073`, `PB.B003`, `BP.CCRB`, `BP.FROB`), `beans_*`, and `ashraq/esc50` (explicitly excluding the 1972 *Baron Blood* Kola hoax).
   - **Honest Cave-Shadow Falsification:** Held-out 4-regime Macro-F1 `0.4219` vs `IAAFT` `0.3491` (`p_acc = 0.0160`), silhouette `0.0023` vs `-0.0007` (`p_sil = 0.3686`), while `DCT-II` (`29.935 dB`) and `Slepian DPSS` (`28.784 dB`) exceed `Walsh-Hadamard` (`21.801 dB`) by `+8.13 dB` (`d=64`, 2-feature router `30.175 dB`; `d=16` `ActGram-EF` router `34.886 dB`, `+1.195 dB` over best fixed).

4. **Chemosensory Metric Geometry & Evolutionary Taste (`4,075` `ChemTastesDB v2.1` Molecules + `5` OR Matrices):**
   - Hyperbolic $\mathbb{H}^3$ embedding achieves `0.5046–0.6526` stress ratio vs $\mathbb{R}^3$ across human and mammalian odor spaces (`Dravnieks`, `Leffingwell`, `Saito`, `Mainland`, `Hallem`).
   - Mammalian OR matrices exhibit compressed-sensing sparsity (`Saito` `Gini = 0.9310`, `Hoyer = 0.8536`, `RIP_k3 = 1.56`; `Mainland` $r_{\text{eff}} = 3.09 / 70$).
   - `Bitterness` topological covariance (`19.7327`) exceeds `Sweetness` (`12.5916`, `1.5671x`, `p = 0.0050`) and `Umaminess` (`7.4609`, `2.6448x`), giving pure-topology `ROC AUC = 0.6996` and a recorded `36.50:1` FN/FP cost ratio under `25:1` `TAS2R:TAS1R` (`d_eff = 7.777`). The verifier checks that this ratio exceeds `25` and that `d_eff > 7`. No derivation of `36.50` is in this tree.

## Contents & Verification

| File | Role |
|---|---|
| [`exact_operators.py`](exact_operators.py) | Pure-$\mathbb{Z}/\mathbb{Q}$ (`0` floats, `0` `ast.Div`) verifier for $C_{[16,11,4]}$, $A_{16}$ theta bounds, `7` orthogonal frames, `Had.16.3` `-3/7`, `78` Kozyrev eigenfunctions, al-Fārābī / Ibn al-Haytham / polygonal isoperimetry, `5` SMILES graphs, Gromov $\delta$, and hardened `O_NOFOLLOW` I/O |
| [`verify_study.py`](verify_study.py) | Deterministic offline verifier executing exact $\mathbb{Q}$ checks, live `ActGram-EF` and transform-crossover checks on synthetic fixtures, a Bayes-threshold sweep, recorded-figure consistency checks (derived values and README/STUDY_REPORT agreement), and byte-exact receipt validation |
| [`natural_pattern_cave_shadows_receipt.json`](natural_pattern_cave_shadows_receipt.json) | Canonical sealed JSON receipt (`payload_sha256` & `certificate_sha256`) |
| [`test_natural_pattern_cave_shadows.py`](test_natural_pattern_cave_shadows.py) | Assertion-free unit, AST-hygiene, leak-scan, and R5 tamper-refusal suite (`0` stdout bytes on pass) |
| [`STUDY_REPORT.md`](STUDY_REPORT.md) | Full technical study report and provenance table (source, status, and guarding check for every figure group) |

```bash
cd studies/natural-pattern-cave-shadows
for flags in "-I -B" "-I -O -B" "-I -B -W error"; do
  CUDA_VISIBLE_DEVICES="" PYTHONDONTWRITEBYTECODE=1 python3 ${flags} verify_study.py --check
  CUDA_VISIBLE_DEVICES="" PYTHONDONTWRITEBYTECODE=1 python3 ${flags} test_natural_pattern_cave_shadows.py
done
```
