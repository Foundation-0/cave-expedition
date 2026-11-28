# Natural-Pattern Tomography, Partition-Invariant Error Feedback & Cave-Shadow Falsifications

## Abstract

We synthesize four empirical and mathematical tomography investigations spanning neural transformer weight clouds, odontocete biosonar waveforms, a 7.23-decade natural acoustic/seismic atlas, and human/mammalian chemosensory spaces. Across all four domains, naive structural predictors suffer explicit **cave-shadow falsifications**: fine-group spherical quantization (`g=16`) absorbs column permutations (`<= 0.0021 dB`), raw 1D multifractal box concavity ($\Delta^2\tau$) is matched or exceeded by phase-randomized `IAAFT` controls (`p = 0.0005`), unsupervised 4-regime waveform clustering fails silhouette separation (`p = 0.3686`), and classical Galenic-Avicennan taste grids remain formally non-isomorphic to modern molecular graph topology (`EXACT_BOUNDARY_OBSTRUCTION`). Separating genuine phase/manifold structure from marginal kurtosis and gauge degrees of freedom yields four concrete operator designs verified both empirically and through zero-float $\mathbb{Z}/\mathbb{Q}$ certificates.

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
- **Evolutionary Minimax Risk:** On `4,075` `ChemTastesDB v2.1` molecules, `Bitterness` topological covariance (`19.7327`) exceeds `Sweetness` (`12.5916`, `1.5671x`, `p = 0.0050`) and `Umaminess` (`7.4609`, `2.6448x`), giving pure-topology `ROC AUC = 0.6996` and an implied **`36.50:1`** FN/FP Bayes minimax cost ratio under `25:1` `TAS2R:TAS1R` allocation (`d_eff = 7.777`).

---

## 5. Exact Zero-Float $\mathbb{Z}/\mathbb{Q}$ Witnesses (`exact_operators.py`)

Every pure-mathematical boundary claim above is verified in zero-float exact rational/integer arithmetic (`0` floats, `0` `ast.Div`, `0` bare `assert`s):
1. Extended Hamming $C_{[16,11,4]}$ (`2,048` codewords, `A_4 = 140`) and $A_{16}$ theta-series ball bounds (`B in {40, 44, 48, 52, 56, 60} -> M in {59, 83, 117, 167, 235, 333}`).
2. Orthogonality & Parseval completeness across `7` integer bases (`Had.16.3`, $H_{16}$, $H_{64}$, `Haar_16`, `Haar_64`, `Kozyrev_Haar_16`, `Kozyrev_Haar_64`), `Had.16.3` $t=6$ minimax `-3/7` vs Sylvester `-1/3`, `78` Vladimirov–Kozyrev $2$-adic eigenfunctions, and spike-vs-packet uncertainty duality.
3. Classical exact-arithmetic witnesses: al-Fārābī just-intonation ratios (`9/8, 12/11, 27/22, 88/81, 4/3, 3/2`, Pythagorean comma `531441/524288`, `6/6` non-$2^{k/12}$), Ibn al-Haytham spherical aberration `3/8 > 0` vs symplectic GRIN propagator (`det = 1`, `16`-step drift `= 0`), and polygonal isoperimetric ratios (`4/3`, `9/4`).
4. `5/5` molecular SMILES graph invariants (`benzene`, `cyclohexane`, `aspirin`, `caffeine`, `ammonium_chloride`), $2$-adic $\mathbb{Z}/8\mathbb{Z}$ ($\delta = 0$) vs $C_4$ ($\delta = 1$), and `6/6` negative tamper controls (`ORTH_FAIL`, `12-TET`, non-symplectic GRIN, nonzero-mean Kozyrev, metric triangle violation, unclosed SMILES).
