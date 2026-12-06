# Checkpoint digest: two "architect" agents (silicon-architect, claude-architect)

Reader's conventions. Each checkpoint (ckpt) section in the packs holds only lines that were new in that memory
summary. "First/last ckpt" below means the first and last checkpoint in which a line about the result appears; since
lines are de-duplicated, almost every result appears in exactly one checkpoint, so "last ckpt = first ckpt" is
the norm and does not by itself mean the result was forgotten. Names of people, user accounts, organisations and
private repositories are replaced with neutral descriptions or `[redacted]`. arXiv identifiers and historical
scholars mentioned as the subject matter are kept. "pure-Z/Q" means "computed with integers and fractions
only, no floating point" (the agents' own house style). "Lean" means the Lean 4 proof assistant, v4.36.0, with
no library imports ("pure-Init").

Numeric checks: 10 groups of checks run with a short stdlib Python script (fractions/math), plus two
one-line arithmetic checks. Results are reported in each entry's "check" line.

---------------------------------------------------------------------------------------------------------------

# PART 1. Agent: silicon-architect

## Agent summary
- Role: a systems/ML-hardware engineer agent. It built quantized-LLM formats, CUDA (Ampere `sm_86`, laptop RTX 3080)
  and AVX-512 (laptop i9-11900H) kernels, mutation-tested verifiers, and ran preregistered GPU experiments. Many
  of its tasks had a historical-science or geometry theme layered on top.
- Date range: 2026-11-24T13:06Z to 2026-11-26T16:24Z; 22 checkpoints.
- Research threads:
  1. `A_16` quantization format: 4-bit weights constrained by the extended Hamming code [16,11,4] (ckpts 2, 6-8).
  2. Public release of quantized models (Qwen2.5 0.5B/1.5B/3B, SmolLM2-360M) with measured KL/PPL (ckpts 7-8).
  3. Silicon "tomography": cycle-latency, power and thermal measurements read through analogies (ckpt 3).
  4. Historical "transpositions" (al-Tusi, al-Kashi, Banu Musa, Ibn al-Nafis) and a 26-node graph-Laplacian "mesh" (ckpt 8).
  5. Backprop-free weight-space editing ("WSE-HC") vs LoRA (ckpt 9).
  6. Preregistered quantization hypotheses H5-H6 (Sinkhorn gauge, depth bit schedules, Hopf/S^3 quantizers) (ckpt 10).
  7. HoloSphere: SU(2)-holonomy attention kernels, H14a/b/c training study (ckpts 11-12).
  8. S117 fast-weight/geodesic recurrent kernels, tensor-core backward, real-weight inference with error correction (ckpts 13-15).
  9. CPU AVX-512 inference of a 15M model; L3/hugepage benchmark (ckpt 16).
  10. Later kernels (H19d fold canary, S156b Monarch-2 FWHT head, S159 V4 flagship) whose results are not in the pack (ckpts 19-22).

## Results ledger

### R01  The `A_16_axis` 4.5-bits-per-weight format and its exact size arithmetic   (tier A)
- first/last ckpt: 2 / 2 (the format underlies ckpts 6-8 and 15)
- verbatim: "`16` bytes packed biased `u4` nibbles (`u = q + 8` in `[1, 15]`, where `q in [-7, +7]` satisfies all 5 Extended Hamming `[16,11,4]` parity checks on every 16-weight subblock; adding `8` leaves LSB `q & 1 == u & 1` unchanged for exact hardware syndrome checking!) + `2` bytes `fp16` scale per `32`-weight group = `18 B / 32 w = 4.5000 bpw` (`201,277,440` B for all `168` `Qwen2.5-0.5B` matrices vs `715,653,120` B `BF16` = exact `32/9` = `3.5556×` compression)." Also: "`168` mats, `357,826,560` weights, `11,182,080` groups, `9/2` bpw".
- gloss: each weight is an integer q in [-7,7]. In every block of 16 weights, the vector of parities (q mod 2)
  is a codeword of the extended Hamming code [16,11,4] (length 16, 11 information bits, minimum distance 4), so a
  hardware check of 5 parity equations detects corruption. Stored as u = q+8 in 4 bits, plus one 16-bit scale per
  32 weights: 4 + 16/32 = 4.5 bits per weight (bpw). BF16 is 16 bpw, ratio 16/4.5 = 32/9.
- evidence stated: pure-Z/Q oracle `aletheion_live_llm_oracle.py`; "`0` syndrome errors".
- assessment: new engineering design (code-constrained low-bit quantization); the arithmetic is routine and correct.
  Whether the parity constraint costs accuracy is not stated here.
- check: 357,826,560 x 18/32 = 201,277,440 B; x 2 = 715,653,120 B; ratio 32/9; /32 = 11,182,080 groups. All match.
  The weight count equals 24 x (2·896² + 2·896·128 + 3·896·4864) for the Qwen2.5-0.5B shapes. Match.
- where written: `EXP/track-s58-aletheion-live-llm-engine/`, `ALETHEION_LIVE_LLM_ENGINE_REPORT.md`.
- understood: yes

### R02  Bit-packing finding for the ball quantizer: write y = 2k + c   (tier A)
- first/last ckpt: 6 / 6
- verbatim: "**Naive 4-bit signed nibble on `y` directly (`[-8, 7]`) has `24.03%` overflow (`|y| > 7`)** — DO NOT use raw 4-bit `y` + sparse `(int32 idx, int16 val)` or it bloats to ~13 bpw!"; "`c` takes **exact `11/16 = 0.6875 bpw`**"; "`qham11` ... (11 info bits of `C_{[16, 11, 4]}` per 16-block; XOR reconstructs the 5 parity bits at positions `{0, 1, 2, 4, 8}`!)"; "total `4.0 + 0.6875 + 0.125 + 0.276 = 5.09 bpw`"; "replaced with exact `y = 2*k + c` (`11-bit` Hamming + `k_bits`-bit quotient `k` + compact overflow, only `1.15%` overflow for `k_bits=4`!)". Also "`g=128` (`bound = 5213.0`, theoretical ball entropy `4.3747 bpw + 0.125 fp16 scale = 4.5000 bpw`)" and "`3-bit` base `k`? No (`21%` overflow)"; Rice coding "`4.505 bpw` TOTAL including 11-bit Hamming + `0.125 bpw` scale = `4.63 bpw`".
- gloss: the quantized lattice point y (integer vector in a ball of squared radius `bound`, groups of 128) has
  its parity vector c in the [16,11,4] code. Store c by its 11 information bits (11/16 bpw) and the quotient
  k = (y-c)/2 in 4 bits; the 1.15% of k outside [-8,7] go into a sparse side list (3 bytes each in a CSR
  layout = 0.276 bpw). Total ≈ 5.09 bpw instead of ~13 bpw for a naive layout.
- evidence stated: "CPU statistical probe on `_quantize_ball_chunk`".
- assessment: correct, useful engineering arithmetic (the 24.03% / 1.15% overflow rates are measured, not derived).
  Note the realised releases (R04) come out at 5.17-5.40 bpw, i.e. above the nominal "4.5 bpw" label: the
  "4.5" names the ball's entropy budget, not the stored size.
- check: 4 + 11/16 + 16/128 = 77/16 = 4.8125; 0.0115 x 24 bits = 0.276; sum 5.0885 ≈ "5.09". Match.
- where written: design for `siliquant-hf-v1` (`EXP/track-s74-siliquant-hf-publisher/`).
- understood: yes

### R03  Zero-cost offline fold of the `down_proj` permutation   (tier B)
- first/last ckpt: 6 / 7
- verbatim: "Permuting `gate_proj` and `up_proj` output rows (and biases if any) + `down_proj` input columns and `colscale[down_proj]` by `make_quad_snake_perm(h_real[down_proj], g, block_w=4)` BEFORE quantization is bit-exact (`0.0` diff because row quantization is row-independent!) and yields `perm_in = None` on **every single layer** (`0.00%` runtime gather overhead)."
- gloss: in a gated MLP, permuting the hidden units consistently (rows of gate/up, columns of down) leaves the
  function unchanged, so a permutation wanted for quantizing `down_proj` can be baked in offline.
- evidence stated: "`0.0` diff".
- assessment: known (permutation symmetry of MLP hidden units); routine but practically useful.
- check: not checked
- where written: `quad_snake_down_zerocost` arm, releases R04.
- understood: yes

### R04  Public quantized-model releases: sizes, bpw, syndrome counts, quality   (tier B)
- first/last ckpt: 7 / 8
- verbatim (selected): "`Qwen2.5-3B-...-QuadSnake-3.0bpw` ... WikiKL `0.168874`, `-11.42%` vs `BlockH2`, PPL `12.141` vs BF16 `10.970`"; "`QuadLPT-p0375-4.5bpw` ... `load_power=0.375`: ... `0.018248`, `-20.58%` vs `BlockH2`, `-6.51%` vs `p=0.5`"; "1.5B ... `0.022783`"; "SmolLM2-360M ... `0.027934` Wiki / `0.025417` Py"; "`292.91 MiB` vs `690.12 MiB` BF16, `2.36×` total / `2.96×` quant, `5.4037 bpw`, `0/19,660,800` syndromes"; "`483.99 MiB` vs `942.24 MiB` ... `5.2523 bpw`, `0/22,364,160` syndromes"; "`1,258.62 MiB` vs `2,944.29 MiB` ... `5.2055 bpw`, `0/81,887,232` syndromes"; "`2,327.00 MiB` vs `5,886.10 MiB` ... `5.2390 bpw`, `0/173,408,256`"; "`5.1744 bpw`" (ProjTypeUniform); totals "`1,092,501,504` `A_16` blocks / `0` syndrome errors / `14.41 GiB` vs `36.76 GiB` BF16".
- gloss: KL = held-out KL divergence of the quantized model's next-token distribution from BF16 (Wiki text or
  Python code); PPL = perplexity. "Syndromes" = number of 16-weight blocks failing the parity check. Effective
  stored size 5.17-5.40 bpw.
- evidence stated: cold-reload verifier `verify_siliquant_hf.py`, receipt SHAs.
- assessment: measured engineering results; "all-time record" labels are internal comparisons only. The 3.0-bpw
  3B model has PPL 12.14 vs 10.97 (about +10.7%), a large degradation not emphasised in the source.
- check: syndrome counts equal (linear weights)/16 for the model shapes: Qwen2.5-0.5B 357,826,560/16 = 22,364,160;
  Qwen2.5-1.5B 28 x (2·1536² + 2·1536·256 + 3·1536·8960)/16 = 81,887,232. Match (so "0 syndromes" covers every block).
- where written: a public model hub collection `[redacted]`; `EXP/track-s74-siliquant-hf-publisher/`.
- understood: yes

### R05  GPU-native packing (~40x faster export) and memory budget   (tier C)
- first/last ckpt: 7 / 7
- verbatim: "cut `Qwen2.5-3B` export from `~16 min` down to `89–176s`"; "`3B` with `siliquant_cache_dequantized=True` holds `~2.3 GB` packed + `~5.5 GB` cached BF16 + `0.62 GB` embed = `~8.4 GB`".
- gloss: do the bit-packing on the GPU, copy only packed buffers. Engineering note.
- assessment: routine. check: not checked. where: `export_wave2_gpu.py`. understood: yes

### R06  "Nyquist-third prism" ratios of finite-difference energies   (tier B)
- first/last ckpt: 3 / 3
- verbatim: "For integer sequence $x$, $E_n = \|\Delta^n x\|_2^2 \in \mathbb{Z}_{\ge 0}$, $R_n = E_n / E_{n-1} \in \mathbb{Q}$ (`n=2..5`). Analytic White Noise: $R_n = 2(2n-1)/n \in \{3, 10/3, 7/2, 18/5\}$; Random Walk: $\{2, 3, 10/3, 7/2\}$; unity cutoff $\lambda=6$ ($R=1$), Nyquist ceiling $4$ ($\lambda=2$). Pair with pure-integer Haar wavelet octave variance $V_j = \sum d_{j,k}^2$ (for $1/f^\alpha$, $V_{j+1}/V_j = 2^{\alpha-1}$)"
- gloss: Δ is the forward difference. For white noise of variance σ², E[E_n] ≈ N·C(2n,n)·σ², so the ratio of
  successive expected energies is C(2n,n)/C(2n-2,n-1) = 2(2n-1)/n. A random walk is the cumulative sum of white
  noise, so its ratios are shifted by one. A sinusoid of period λ samples has |Δ|² gain 4 sin²(π/λ): 1 at λ=6,
  maximum 4 at λ=2. The Haar statement: per-coefficient wavelet variance grows by 2^α per octave for 1/f^α noise;
  the coarser octave has half as many coefficients, giving 2^(α-1) for the sum.
- evidence stated: "Exact `Track S39`" formula.
- assessment: correct, a known-type spectral diagnostic (ratios of expectations, not exact for a finite sample);
  a neat integer-only test statistic.
- check: computed C(2n,n)/C(2n-2,n-1) for n=2..5 = 3, 10/3, 7/2, 18/5; random-walk shift = 2, 3, 10/3, 7/2;
  4 sin²(π/6) = 1, 4 sin²(π/2) = 4. All match.
- where written: Track S39; used in `silicon_universal_oracle.py`.
- understood: yes

### R07  Six-pillar "silicon tomography and obstruction atlas"   (tier C, partly speculative)
- first/last ckpt: 3 / 3
- verbatim: "Pillar 1 — Dark-Mode Schur Shadow ... `S53` `eta: 89.67% -> 65.69% -> 58.74%`"; "Pillar 2 — ... exact discrete Green's-theorem loop area $\sum(F_{t+1}+F_t)(T_{t+1}-T_t) \neq 0$"; "Pillar 4 — ... testing smooth Kleiber allometry ($P \propto p^\beta$) vs. piecewise-flat thermal/TDP ceiling"; "Pillar 5 — ... $\eta_{\text{Landauer}} = E_{\text{silicon}} / (k_B T \ln 2)$ (SI-2019 exact $k_B = 1380649 \times 10^{-29}$ J/K ...) for BOTH fresh `intel-rapl` Joules/op AND frozen `S58`/`S60` `mJ/tok` (`233.24` / `312.79` / `289.36 mJ/tok`)"; "Pillar 6 — ... universal lattice invariants ($E_8$ `240` roots, $RM(1,4) \subset C_{[16,11,4]}$ `2048` codewords, $d_{\min}=4$)". Baseline cert: "`dim_a=14, dim_b=12`, `mean_unexplained_variance_eta_q` ... (`89.6680%`) ... `mean_residual_offdiag_rho2_q = 3527849297/50000000000`, `schur_inertia=[13,1,0]`".
- gloss: measurements of cycle latency (`rdtsc`), package power, fan speed and temperature on the laptop, then
  read through analogies: hysteresis loop area in the (temperature, fan) plane (a signed shoelace sum), power vs
  number of cores as a power law, energy per operation divided by the Landauer bound k_B T ln 2, and textbook
  coding facts (E8 has 240 roots; the Reed-Muller code RM(1,4) [16,5,8] lies inside RM(2,4) = extended Hamming
  [16,11,4], which has 2^11 = 2048 codewords).
- evidence stated: certificates `S53`, `S58`, `S60`; planned `silicon_universal_certificate.json`.
- assessment: the measurements are plausible; the "obstruction" framing (thermodynamic critical exponents,
  self-organised criticality, Kleiber's law) is speculative analogy. The coding facts are textbook. The final
  pillar results never appear in the pack (see "Threads that stop").
- check: not checked (the RM/Hamming inclusion is standard).
- where written: `SILICON_UNIVERSAL_ATLAS_REPORT.md` (planned).
- understood: partly (the "Schur shadow" eta quantity is not defined in the pack)

### R08  Zero-shared-code re-derivation of earlier pillars (summary numbers)   (tier C)
- first/last ckpt: 1 / 1
- verbatim: "(`GDN-2` Hadamard + Pythagorean `k5`/`v5` rank-1 `212/5`, `+2 -> -83/25`, `O(4,Q)` invariance; yield-wall advection `1 -> 4`, `+1/2 -> -5/8`, `SO(2,Q)` invariance; `S^2` cube Hodge `d1 d0=0`, `chi=2`, `beta=(1,0,1)`, `+13+(-13)=0` vs ReLU `-4`, commutator `+13`; matched-Frobenius `212/5` separation `S4=1` vs `35657/70225`, DPI `32x`/`75968x`, 4-channel airlock `3/3 ALLOW` & `5/5 DENY`)"
- gloss: a list of exact witnesses from earlier tracks. Only the cube-surface facts are interpretable: the
  boundary of a cube is a sphere S², Euler characteristic 2, Betti numbers (1,0,1), and d1∘d0 = 0.
- assessment: textbook topology plus opaque internal witnesses. check: not checked. where: nowhere stated.
- understood: no (most numbers lack definitions)

### R09  Re-audit of Track S68 (zero-calibration adaptive router) numbers   (tier B)
- first/last ckpt: 4 / 5
- verbatim: "`P_S68_1` `639/840 = 76.07%` zero-cal agreement, `SmolLM2 -5.47%/-7.69%` & `2-bit -6.94%`, `Qwen2.5-3B` local-oracle falsification `0.050421`/`0.053398` > uniform `0.046686`/`0.045724`; `P_S68_2` `hA16_BlockH2_real` undefeated Wiki KL + `hA16_BlockH4_rand` `#1` Wiki PPL `11.041`; `P_S68_3` `592.31 Gw/s`, `93.08%` Triad"; "`214/252 = 84.92%` 3B 2-bit agreement"; verdict "**`PARTIAL/FRAGILE`** (`S68-VER-01` [MED]: claimed `187/187` whole-file DFS `BoolOp` refuted at `174/187` with `13` live survivors; `S68-VER-02` [MED]: `18/20` routed-arm `z0` report cells drifted `-0.08..+0.05` pp from raw JSON ...)".
- gloss: an independent recomputation of another agent's quantization study (4 models, 840 matrices, 4.757B
  weights). A router chosen without calibration data agreed with the calibrated choice on 639 of 840 matrices.
  On Qwen2.5-3B, a "local oracle" choice gave higher KL than uniform (so the local criterion is falsified there).
  The audit found two medium defects: the claimed 100% mutation kill was really 174/187, and 18 of 20 report
  cells differed slightly from the raw JSON.
- evidence stated: audit `AUDIT-168`.
- assessment: concrete audit; the refutation of an over-claim (187/187) is a genuine catch.
- check: 639/840 = 76.07%, 214/252 = 84.92%. Match. Also 592.31/0.9308 ≈ 636 G weights/s; at 4.5 bpw
  (0.5625 B/weight) that is ≈ 358 GB/s, consistent with the ≈ 356.6 GB/s Triad bandwidth implied by
  claude-architect's figures (Part 2, C21).
- where written: `AUDIT-168` (verification report).
- understood: yes

### R10  Lean constructive-proof tips (avoiding `Classical.choice`)   (tier C)
- first/last ckpt: 5 / 5
- verbatim: "`omega` introduces `Classical.choice` on conjunction goals (`A ∧ B`) or `False`-eliminated existential goals (`∃ m, ...`); split conjunctions with `refine ⟨?_, ?_⟩` ..."; "Replaced `Int.mul_self_nonneg` -> `Int.mul_nonneg`, `Int.ofNat_add` -> `Int.natCast_add` ..."; `ProximityBarrierSilicon.lean` "**`20/20` pure-`Init` `Lean 4.36.0` theorems**".
- gloss: practical notes on which Lean tactics pull in the axiom of choice. The 20 theorems' content is not given.
- assessment: process know-how. check: not checked. where: Track S71. understood: yes (the tips); no (theorem content)

### R11  Al-Tusi "dual-loop operator" = symmetric part of a matrix, tested on 300 equilibria   (tier B)
- first/last ckpt: 8 / 8
- verbatim: "$T_{\mathrm{Tusi}}(M) = \frac{1}{2}(M + M^\top)$"; "**`300/300`** Bendixson bound (`max_violation = 0.000000e+00`) ... **`300/300` operator-norm drop `||T||_2 < ||M||_2`** (`0.350971 -> 0.238807`, **`-31.96%`** median)"; "**`rho(T) > rho(M)` on `300/300`** (`0.161550 -> 0.238807`, **`+47.82%`** median, though `300/300` stay `< 1`, max `0.396508`); proved in pure-$\mathbb{Q}$ & Lean `4.36.0` that shear $M = [[1/2, s/2], [0, 1/2]]$ ($\rho = 1/2 < 1$) is **destabilized** for all $s \ge 3$ ($s=4 \implies \rho(T) = 3/2 > 1$)".
- gloss: T is the symmetric part of the Jacobian M at each of 300 equilibria of some trained model. Known facts:
  ||T||₂ ≤ ||M||₂ (triangle inequality); Bendixson: real parts of M's eigenvalues lie within T's spectrum.
  Replacing M by T can raise the spectral radius ρ, as the shear example shows.
- evidence stated: pure-Q and Lean proof (Track S91), live numbers.
- assessment: routine linear algebra with a measured illustration; the historical label is decoration.
- check: T = [[1/2, s/4],[s/4, 1/2]] has eigenvalues 1/2 ± s/4: ρ(T) = 1 at s=2, 5/4 at s=3, 3/2 at s=4.
  The claim "for all s ≥ 3" is true; the sharp threshold is s > 2.
- where written: Track S91, `TranshistoricalK26AndTusiCure.lean`.
- understood: yes (the "300 equilibria" model is not identified beyond an internal path)

### R12  Al-Kashi fixed-point cubic vs Newton   (tier B, one number questionable)
- first/last ckpt: 8 / 8
- verbatim: "$g(x) = (q + x^3)/p$ ... proving exact contraction radius $3R^2 < p$"; "Narrow-range (`p=45, q=4499/1000, x*=1/10, L=1/375`): 2 steps (`6` ops, `0` FDIV) hit `9.874e-12` (1,500× better than deg-3 poly `1.481e-08`), 3 steps (`9` ops, `0` FDIV vs Newton `15` ops + `3` FDIV) hit `7e-15`; unscaled $\sin 1^\circ$ (`p=3, L=1/400`): `0.0174524210` (step-3 delta `1.1e-11`)"; "Near-cliff (`p=3, x*=9/10, g'=81/100`): Newton (`1.951e-05`) beats Al-Kashi (`0.041173`) by `>2,100×`; post-cliff (`p=3, x*=6/5, g'=36/25 > 1, x_0=5/4`): Al-Kashi strictly diverges".
- gloss: solve x³ - p x + q = 0 by iterating x ← (q + x³)/p; this contracts on |x| ≤ R when 3R²/p < 1.
  Division-free once 1/p is precomputed. Near g' → 1 it slows, beyond it diverges; Newton is then better.
- evidence stated: computed in the track.
- assessment: textbook fixed-point analysis (al-Kashi's method for sin 1°); routine.
- check: x* = 1/10 solves x³ - 45x + 4499/1000 = 0 exactly; g'(1/10) = 1/1500, and the bound on |x| ≤ 1/5 is
  3·(1/25)/45 = 1/375, which matches "L=1/375" as a Lipschitz bound on that interval. g'=81/100 and 36/25 match.
  sin 1° = 0.01745240644; the reported "0.0174524210" differs in the 8th significant digit (≈1.5e-8). The
  classical iteration x ← (sin 3° + 4x³)/3 converges to the true sin 1°. So the reported value is either
  based on a rounded sin 3° input or is wrong; the "step-3 delta 1.1e-11" measures convergence, not accuracy.
- where written: Track S91.
- understood: yes

### R13  Banu Musa deadband regulator and Ibn al-Nafis "septal cut" analogies   (tier C, speculative)
- first/last ckpt: 8 / 8
- verbatim: "`12°C` CPU / `10°C` GPU deadband cuts 10-step ripple chatter **`9 -> 0`**, live Rosen discriminants `-7/85` (CPU) & `+23/78` (GPU)"; "4-chamber Laplacian (`inertia [3,0,1]`, Foster `= 3`), $w_{\mathrm{sep}}=0$ eliminates `50%` Galenic shunt (`1/2 -> 0`, `100%` pulmonary flux) with exact `-50%` Rayleigh conductance drop (`2 -> 1`)".
- gloss: hysteresis removes thermal-governor chatter; cutting an edge in a 4-node resistor network removes the
  shunt current. ("Rosen discriminant" not defined.)
- assessment: routine control/circuit facts dressed as history; speculative analogy. check: not checked.
- where written: Track S91. understood: partly

### R14  K_26 "transhistorical mesh": weighted complete-graph Laplacian on 26 certificates   (tier C)
- first/last ckpt: 8 / 8
- verbatim: "`325` edges (`47` `EXACT_COMMUTE`, `247` `CONDITIONAL_BRIDGE`, `31` `EXACT_OBSTRUCTION`, $\sum w = 713$ ...), inertia **`[25, 0, 1]`**, Foster **`= 25`**, Kirchhoff **`11.5226`**"; "`120/120` modern pairs boosted **`+44.12%` to `+69.24%`** above isolated $K_{16}$; `45/45` classical pairs boosted **`+124.64%` to `+173.59%`**"; "`2,600` triangles ..., `14,950` tetrahedra (**`14,950/14,950` Bianchi `= 0`**...), `65,780` 5-cells"; "$K(G) = \sum_{i<j} R^{\mathrm{eff}}_{ij} = N \mathrm{tr}(L^+)$ (removed extra `* n` factor)".
- gloss: 26 nodes (16 internal certificates, 10 historical texts) joined by edges whose weights are hand-assigned
  categories; Laplacian L with 25 positive eigenvalues and one zero; Foster's theorem (Σ w_e R_e = n-1 = 25);
  Kirchhoff index = N·tr(L⁺) (L⁺ the pseudo-inverse). Adding nodes lowers effective resistances ("boost").
- assessment: the graph identities are textbook; the "boost" is an automatic consequence of adding parallel
  paths, so it carries no information about the subject matter. The fixed factor-of-N bug is a real, small catch.
  "Bianchi = 0" on every tetrahedron is presumably a coboundary identity, which holds by construction.
- check: C(26,2)=325, C(26,3)=2600, C(26,4)=14950, C(26,5)=65780. Match.
- where written: Track S91. understood: partly (edge weights' meaning)

### R15  Backprop-free weight-space hill-climb (WSE-HC) vs LoRA   (tier B)
- first/last ckpt: 9 / 9
- verbatim: "`Qwen2.5-0.5B` `layers 18..23` `o_proj` (`d=896`): `ambient=4,816,896`, `lora=172,032` (`28/1`), `edit_subspace=4,096` -> **`1,176/1` (`1,176×`) full / `196/1` (`196×`) single-layer SNR lift**; 4D Householder $u=(1,2,-2,4)$ ($\|u\|^2=25$) ..."; "**Arm 3 (`Aletheia-WSE-HC-Pure`, backprop-free `4/24`):** **`1,182.88 MiB`** (**`-1,408.01 MiB = -54.34%`** exact `140801/259089` VRAM cut vs LoRA!), `75.54s`, `full_vocab_acc=0.03125`, `discrete_acc=0.53125`, `target_nll=3.4062` ... `wiki_test_nll=3.288360 (+0.001347, 15.66× less than LoRA & 188.5× less than Naive)`, `ppl=26.7989 (+0.0361)` ... Honest Law-5 ZO sample-efficiency ceiling!"; step oracle "($\tau=5, w_0=2$): $\epsilon=1 \implies \Delta=0$ vs. $\delta=3 \implies \Delta=+1$".
- gloss: editing a model by zeroth-order (no-gradient) search in a 4,096-dimensional subspace. The "SNR lift" is just
  the dimension ratio 4,816,896/4,096. Memory is 54% lower than LoRA; collateral damage on Wiki NLL is tiny, but
  target accuracy over the full vocabulary is 1/32 (3.1%), i.e. the edit mostly did not take.
- assessment: measured; the dimension ratios are definitions, not results. Low target accuracy is the honest
  bottleneck the agent names.
- check: 6·896² = 4,816,896; 6·2·896·16 = 172,032 (ratio 28); 4,816,896/4,096 = 1,176; 140801/259089 = 54.34%. Match.
- where written: `EXP/track-s97-recursive-weight-space-hill-climb`, `RecursiveWeightSpaceHillClimb.lean` (18 theorems).
- understood: partly (the arms other than Arm 3 are not given)

### R16  H5a: Sinkhorn normalisation cancels any input-side diagonal rescaling   (tier A, negative)
- first/last ckpt: 10 / 10
- verbatim: "Right-multiplying $W$ by ANY positive diagonal $D_{\text{flow}}$ before Sinkhorn L2 whitening is **gauge-annihilated** by Sinkhorn's column normalization step: $D_r^{-1}(W D_{\text{flow}})(D_c D_{\text{flow}})^{-1} \equiv D_r^{-1} W D_c^{-1}$ identically! Across `3/3` blind models × `3/3` configs ... `static`, `flownoise`, `flowreal`, and `flownull` match in weight SNR to 3 decimal places (`SmolLM2`: `10.033`/`15.385`/`15.728`; ...)".
- gloss: Sinkhorn balancing finds diagonals D_r, D_c making D_r⁻¹ W D_c⁻¹ have unit row and column norms. If
  W is replaced by W·D, the same D_r and D_c·D solve the problem, so the balanced matrix is unchanged: any
  "data-flow" column scaling applied before Sinkhorn is a no-op.
- evidence stated: measured equality of SNR to 3 decimals across models.
- assessment: routine (scaling-equivariance of matrix balancing, given uniqueness of the balanced form), but a clean
  explanation of a null result that saves future work. Preregistered H5a = FALSIFIED.
- check: not checked numerically (the algebra is immediate).
- where written: `EXP/track-s106-sphere-denom-pi-forces/gpu_eval/`.
- understood: yes

### R17  H5b: depth-dependent bit schedule — big win on Qwen2.5-3B only   (tier A)
- first/last ckpt: 10 / 10
- verbatim: "Causal cone amplification (`Q1 / Q4`, $\varepsilon = 0.05$): `SmolLM2-360M` **`2.226×`** (PASS `>= 2.0×`), `Qwen2.5-1.5B` `1.454×`, `Qwen2.5-3B` `0.895×`"; "Matched-`bpw` (`2.9989` vs `2.9990 bpw`) `Q1=3.5 / mid=3.0 / Q4=2.5` schedule ... hurts `SmolLM2` (`0.552/0.502` vs `0.437/0.378`) and `Qwen1.5B` ..., **YET produces a massive win on `Qwen2.5-3B`: WikiKL `0.51768 -> 0.43289` (`-16.4%`, `4.9 SE`) and Python KL `0.71552 -> 0.31919` (`-55.4%`, `16.6 SE`)**, while reversed `Q1 @ 2.5b` explodes `10×` to `4.188/4.236`".
- gloss: give early layers (first quarter Q1) more bits than late layers (Q4) at equal average bpw. Perturbation
  sensitivity of early layers was measured (Q1/Q4 ratio). At ~3 bpw the schedule halves Python-code KL on the
  3B model but hurts both smaller models. Reversing the schedule is catastrophic on 3B.
- evidence stated: GPU eval, external audit `AUDIT-206-GPU`; preregistered verdict FALSIFIED (1/3 models).
- assessment: concrete measurement; the scale-dependence (helps the largest model only) is worth following up.
  Notably the 3B model was the one where the cone-amplification test failed (0.895), so the mechanism stated in
  the hypothesis does not explain the win.
- check: not checked
- where written: `EXP/track-s106-sphere-denom-pi-forces/gpu_eval/`, `s106_h6_results.json`.
- understood: yes

### R18  Exploratory raw column scale (`flownoise`) on 3B   (tier B)
- first/last ckpt: 10 / 10
- verbatim: "Exploratory ungraded `p128_A16_3b_flownoise` (`+16/m` bpw column scale): raw `sqrt(E[x^2])` (spread up to `5.19×10^6×` on `Qwen3B`) hurts `SmolLM2` (`0.437 -> 0.773`) and `Qwen1.5B` (`0.311 -> 0.428`) but cuts `Qwen3B` Python KL by **`-45.8%`** (`0.716 -> 0.388`)."
- gloss: scale columns by root-mean-square input activation (stored at 16 bits per column); same pattern as R17:
  helps 3B, hurts smaller models. Activation-RMS spread of 5×10⁶ on 3B hints at outlier channels.
- assessment: measured, ungraded. check: not checked. where: same as R17. understood: yes

### R19  H6a/H6b/H6c: S³ / Hopf-fibre quantizers and a quaternion micro-LM   (tier B)
- first/last ckpt: 10 / 10
- verbatim: "**`H6a` ($S^3$ Polar-Curvature Depth Foliation): `FALSIFIED`** ... **Polar beats Equatorial on `3/3` models** ... `polar_beats_flat_models = 1/3`"; "**`H6b_part1` (Hopf-Fiber `EQ(S^2) × S^1` Quantizer ...): `FALSIFIED`** Exact $U(1)$ fiber-phase equivariance verified at **`1.000000` / `1.000000` / `0.999998`** ..., but factored directional SNR (`10.778 dB`) trails direct `EQ(S^3)` (`13.487 dB`) by `-2.708 dB`"; "**`H6b_part2` (Zero-Cost `down_proj` Data-Flow Channel Ordering): `FALSIFIED`**"; "**`H6c` ... `CONFIRMED` (Criterion A `NLL`/`BPB`!)** `flat` seed 11: `val_bpb = 2.934806`, `ptq3_bpb = 2.944518`, `ptq3_kl = 0.005788` ...; **`hopf` seed 11:** **`val_bpb = 2.661224`**, **`ptq3_bpb = 2.681181`**, `ptq3_kl = 0.012160` ... Criterion B (`>= 15%` lower PTQ KL) failed (`0.0135` vs `0.0063` nats, `2.1×` higher), and un-fused PyTorch quaternion ops took `2.57×` wall-clock".
- gloss: quantizing 4-dimensional weight blocks as points on S³, either directly (equal-area cells "EQ") or as
  (direction on S², phase on the circle S¹) via the Hopf map. The factored version loses 2.7 dB. A tiny residual
  language model with quaternion (SU(2)) coupling reached 9.3% lower bits-per-byte (bpb) than a flat baseline but
  quantizes worse and runs 2.6x slower.
- assessment: honest negative results plus one single-seed positive (H6c); the H6c win needs more seeds and an
  equal-wall-clock comparison before it means much.
- check: not checked
- where written: `s106_h6_results.json`.
- understood: yes

### R20  Exact reverse-mode adjoint of an SU(2) prefix product   (tier A)
- first/last ckpt: 11 / 11
- verbatim: "Because $U_t \in SU(2)$ satisfies $U_t^{-1} = \overline{U_t}$, the reverse-mode adjoint of right-accumulating non-Abelian prefix product $U_t = \delta u_0 \cdots \delta u_t$ collapses to a 3-float additive suffix sum in $\mathfrak{su}(2)$: $m_s = \operatorname{Im}(g_s \otimes \overline{U_s}) \in \mathbb{R}^3$, $S_t = \sum_{s=t}^{T-1} m_s$, $\bar{U}_t = (0, S_t) \otimes U_t$, $\nabla_{\delta u_t} = \overline{U_{t-1}} \otimes \bar{U}_t$. Verified via FP64 `torch.autograd.gradcheck` AND `< 1e-10` vs `s107_models.py` autograd!"
- gloss: U_t is a running product of unit quaternions (⊗ = quaternion product, overline = conjugate = inverse).
  g_s is the incoming gradient for U_s. Mapping each gradient back to the Lie algebra (pure-imaginary quaternions,
  3 numbers) by right-multiplying with U_s⁻¹ makes the backward pass an ordinary suffix sum, which a GPU can do
  with a parallel scan, instead of a sequential product of 4x4 Jacobians.
- evidence stated: FP64 gradcheck; agreement with autograd < 1e-10.
- assessment: plausible and useful; the trick (trivialising gradients through the group) is known in Lie-group
  autodiff, but this explicit scan-friendly form for an attention kernel is a concrete contribution. Exact
  projection conventions (whether Im keeps the tangent component only) matter and are not fully specified here.
- check: not checked (needs quaternion code; stated gradcheck is the right test)
- where written: `su2_holonomy_scan_sm86.cu`, `su2_holonomy_triton.py` (Track S114).
- understood: partly (formula form understood; normalisation details not verifiable from text)

### R21  HoloSphere H14 study: kernels, H14b CONFIRMED, H14c FALSIFIED   (tier A)
- first/last ckpt: 12 / 12
- verbatim: "**`27/27` `0 B`-spill `sm_86` kernels** (`0.6313×` `RoPE-2D-nGPT` `71.57 ms`, `6.35×` vs Eager `H7b`, `-13.4%` VRAM, `-40.1%` `mJ/tok`, `329.40 GB/s = 92.37%` Triad zero-permute, `Cayley2x2` `9.77×`, `Hopf-S^3+Cayley2x2` `28.58×` ...)"; "**`H14b = CONFIRMED`** (`3/3` unlooped `HoloSphere-V2` arms pass `C1/C2/C3`, `#1` SFU-free `CayleySU2` `-11.31%` @ `4×` `p_t=0.00418`, `-4.80%` @ `1×` `p_t=0.00228`, `0.80×`/`0.84×` `mJ/tok`)"; "`$S_3$` OOD (`L=65..192`, chance `16.67%`): `Full-Covariant-QKV-Untransport` `#1` (`ID 47.88%`, **`OOD 35.30%`** ...) beats `RoPE-2D-nGPT` (`19.48%` OOD) by `+15.81 pp` (`t=+10.22, p_t=0.00943`), `H7b-QK-Only` (`31.06%`) by `+4.24 pp` ... misses locked `>= 50.0%` OOD floor"; "`$A_5$` OOD ...: all `5` arms near chance (`2.42%–2.58%` OOD ...). Confirms `ML4`'s softmax convex-hull closure obstruction."
- gloss: attention whose queries/keys/values are transported by running SU(2) products ("holonomy"). H14b: three
  model variants beat the baseline in loss at equal steps (-11.3% at 4x some budget, -4.8% at 1x), with Student-t
  tests over 3 seeds (df = 2). H14c: tracking the group S₃ (6 elements) or A₅ (60 elements) on longer sequences than
  trained (out-of-distribution, OOD). S₃ improved over RoPE but missed its gate; A₅ stayed at chance.
- evidence stated: 51 Zone-B (receipted) GPU runs, preregistration `PREREG-S114`.
- assessment: concrete measurements. With 3 seeds and df=2, p-values are fragile. The A₅ failure fits the known
  limitation that fixed-depth softmax attention struggles with non-solvable group word problems (A₅ is the
  smallest non-solvable group); calling it a "convex-hull obstruction" is the agent's interpretation.
- check: not checked
- where written: `REPORT_S114_HOLOSPHERE_GPU_EVAL.md`.
- understood: yes (terms like "unlooped", "C1/C2/C3" not defined)

### R22  Two backward-pass bugs fixed in S117 (geodesic step, fast-weight adjoint)   (tier B)
- first/last ckpt: 13 / 13
- verbatim: "Geodesic input derivative of $v = z - \langle z, x \rangle x$: exact formula is **`gx_geo = c * gx_next - dot(z, x) * gv - dot(gv, x) * z`** (NOT `- dot(gv, z) * x`, which appeared in a draft comment)."; "Fast-weight $S_t$ adjoint: total gradient through $s_{\text{pred}} = S_t \tilde{x}_t$ is `g_spred = gz - ge`, so **`gS_t = gamma * gS_{t+1} + g_spred * x_tilde^T`** (must include the `+gz` readout term, not just `-ge`)."
- gloss: v is z minus its projection on the unit vector x (tangent component). Differentiating with respect to x:
  dv = -<z,dx> x - <z,x> dx, so the gradient is -<gv,x> z - <z,x> gv (the c·gx_next term comes from elsewhere
  in the chain). For a fast-weight memory S_{t+1} = γ S_t + ..., with a prediction S_t x̃_t used both as output
  and in an error e, the gradient on S_t collects both uses.
- evidence stated: preserved in `.cu` and Python references.
- assessment: correct routine calculus; worth keeping as a bug record.
- check: derived the geodesic term by hand: matches the corrected formula, not the draft.
- where written: S117 kernels (`s117_sfast_geo_chunk32_*`).
- understood: yes

### R23  "W10-OBS-61": one symmetric Gram matrix serves forward and backward fast-weight sums   (tier B)
- first/last ckpt: 14 / 14
- verbatim: "Forward $S_t = \gamma^t S_0 + \sum_{k<t} \gamma^{t-1-k}\eta e_k \tilde{x}_k^\top$ and backward $gS_{t+1} = \gamma^{31-t} gS_{\text{end}} + \sum_{m>t} \gamma^{m-1-t} v_m \tilde{x}_m^\top$ share the **EXACT SAME Gram matrix $G = V E^\top$** ($G_{t,k} = \langle v_t, e_k \rangle$) ... Defining symmetric $M_{t,k} = M_{k,t} = \gamma^{|t-k|-1}\eta G_{\max(t,k),\min(t,k)}$ ($M_{t,t}=0$), ONE `32×32×32` `HMMA.16816` matmul $W = M \tilde{X}$ computes BOTH sums simultaneously".
- gloss: within a 32-step chunk, the quantities S_t^T v_t (forward) and η gS_{t+1}^T e_t (backward) are both
  weighted sums of x̃ rows with weights γ^{distance}·<v,e>; arranging lower and upper triangles into one symmetric
  matrix turns both into a single tensor-core matrix product.
- evidence stated: "`W10-OBS-61` FP64 proof" planned.
- assessment: plausible new kernel-level identity (a chunked-linear-attention style rearrangement); note M as
  written mixes η and the γ exponent conventions of the two sums, and the S_0/gS_end boundary terms are separate.
  Not verified here.
- check: not checked (index conventions ambiguous)
- where written: `s117_chunk32_bwd_wmma_sm86`.
- understood: partly

### R24  Register/shared-memory occupancy arithmetic for sm_86   (tier C)
- first/last ckpt: 13 / 14
- verbatim: "`sm_86` `100 KiB` (`102,400 B`) SMEM fits `4` CTAs/SM at `25,344 B`/CTA (`4 × 25,344 = 101,376 B`), and `65,536` regs/SM ..."; "`__launch_bounds__(32, 12)` caps ... at `168` regs (`12` warps/SM × `8,448 B` = `101,376 B <= 102,400 B` SMEM)".
- assessment: routine. check: 4 x 25,344 = 101,376 (match). understood: yes

### R25  Real-weight inference with error correction on a 15M model   (tier B)
- first/last ckpt: 15 / 15
- verbatim: "`55/55` layers packed -> `945,280` `A_16 Block-H4` `uint64_t` blocks (`8.113 MiB`, **`0 / 945,280` syndrome errors**); `32/32` exact token parity (`1.431e-6` logit err vs PyTorch FP32); live `16/16` SEC heal ...; live `1/1` DED at `t=40` -> Razor Tier-2 ... + `Weft` `16 B` $\Pi_{t_0}$ rollback (`0.0` state drift, `64/64` bit-exact recovered tokens); `15.23M` `6L` decode **`466.24 µs/tok` (`2,144.84 tok/s`)**".
- gloss: each 16-weight block is 64 bits; single-bit errors are corrected (SEC) and double-bit errors detected
  (DED) using the Hamming structure; on a detected error the recurrent state is rolled back to a 16-byte
  checkpoint and decoding replayed exactly.
- assessment: concrete engineering demonstration (fault injection, not natural faults). check: 945,280 x 8 B =
  7.56 MB = 7.21 MiB, not 8.113 MiB; the extra ≈0.9 MiB is probably scales/metadata (not stated). Not otherwise checked.
- where written: HoloSphere PR (#4) `holosphere/e2e_engine.py`.
- understood: yes

### R26  VPDPBUSD bias-shift identity for signed 4-bit weights   (tier B)
- first/last ckpt: 16 / 16
- verbatim: "pre-applying `H_4` to `x` and quantizing `x_h4` to signed `int8` per 32-element group turns `c_j · x_q[j]` (`c_j ∈ [-8, +7]`) into `(c_j + 8) · x_q[j] - 8 · sum(x_q)` where `u_j = c_j + 8 ∈ [0, 15]` is exact unsigned `uint8` (`raw ^ 0x88`) for `_mm512_dpbusd_epi32` (`VPDPBUSD`) with ZERO int32 overflow and 100% bit-exact parity across `scalar 1T == avx512 1T == avx512 4T == avx512 8T`!"
- gloss: the instruction multiplies unsigned bytes by signed bytes; shifting signed nibbles by +8 makes them
  unsigned and the correction is -8·Σx. XOR with 0x88 adds 8 to both nibbles of a byte (flips the 4-bit sign bit).
- assessment: known trick (standard in int4 GEMV kernels); routine. check: identity is trivially exact; c+8 =
  c XOR 8 for 4-bit two's complement. understood: yes. where: `holosphere_v3_avx512.c`.

### R27  CPU AVX-512 throughput and hugepages   (tier B)
- first/last ckpt: 16 / 16
- verbatim: "`avx512 1T` hit `362.58 tok/s` (`2.76 ms/tok`) and `avx512 8T` hit `563.59 -> 635.90 tok/s` (`1.57 ms/tok`) ... (over `3.47×` single-thread and `~6×` at `8T` vs `104 tok/s` scalar 1T, and `~4×` faster than `llm.asm`'s `134.94 tok/s`!)"; "`hugepages=1` -> **`smaps_anon_hugepages_kb = 10240`**".
- gloss: smoke-test throughput for the 15M model (6 layers, D=512, d_ff=800). The 8-thread scaling is weak (1.75x over
  1 thread), consistent with ~54 thread wakeups per token. The comparison with another program is not like-for-like.
- assessment: measured (smoke test, before the planned A/A noise-floor protocol). check: 362.58/104 = 3.49 ≈ "3.47x". understood: yes
- where written: `s125_avx512_l3_benchmark_results.json` (planned), `REPORT_S125_AVX512_L3.md`.

### R28  Later kernel tracks with partial numbers (H19d, S156b, S159, contention, atomics)   (tier C)
- first/last ckpt: 18 / 22
- verbatim: "`HostContentionSentinel` (... live `2.21×` background contention proof ...)"; "per-lane saturating `ATOMG.E.CAS.STRONG.SYS` + `RED.E.OR.STRONG.SYS` (`6.87×–9.75×` live storm speedup ...)"; S159: "`0/936,960` `A_16` syndrome audit, `2.861e-06` export parity"; "`99/56` regs to `nvcc 13.4.92` (`nvcc 13.2/13.0` emit `106/60` regs, `0 B` spill)".
- assessment: engineering measurements without context; main results of these tracks are not in the pack.
- check: not checked. understood: partly

### R29  Energy-claim guard, verifier purity rules, mutation-testing practice   (tier C)
- first/last ckpt: 1 / 22 (recurring)
- verbatim: "NFKD + strip `Mn`/`Cf` combining marks (`pówer`), camelCase boundary splitting ..."; "Always put `verify_pure_q_ast` inside the verifier itself (banning `ast.Div`, `ast.Pow`, `float`/`complex` constants ...)"; "test with `mock.patch("os.write", side_effect=[0, RuntimeError("short write loop")])` (NOT `return_value=0`) so mutating `if n <= 0:` to `if False:` kills immediately".
- assessment: process (software hygiene; forbids power/energy claims from an uncontrolled laptop). No science content.
- understood: yes

## Negative results and retractions (silicon-architect)
- ckpt 5: "claimed `187/187` whole-file DFS `BoolOp` refuted at `174/187` with `13` live survivors"; "`18/20` routed-arm `z0` report cells drifted `-0.08..+0.05` pp from raw JSON" (audit of S68; verdict PARTIAL/FRAGILE).
- ckpt 4: "`Qwen2.5-3B` local-oracle falsification `0.050421`/`0.053398` > uniform `0.046686`/`0.045724`".
- ckpt 6: "Naive 4-bit signed nibble packing on raw `y` would have had `24.03%` overflow (bloating to ~13 bpw)"; "`3-bit` base `k`? No (`21%` overflow)".
- ckpt 8: "**`rho(T) > rho(M)` on `300/300`** (`0.161550 -> 0.238807`, **`+47.82%`** median"; al-Kashi loses to Newton near/after the cliff; "Kirchhoff Index Factor-of-$N$ Caught by Secondary Auditor ... (removed extra `* n` factor)".
- ckpt 9: "Honest Law-5 ZO sample-efficiency ceiling!" (`full_vocab_acc=0.03125`).
- ckpt 10: "**`H5a` (Zero-Extra-Bit `Flow-SphereMap`): `FALSIFIED`**"; "**`H5b` ...: `FALSIFIED`**"; "**`H6a` ...: `FALSIFIED`**"; "**`H6b_part1` ...: `FALSIFIED`**" (-2.708 dB); "**`H6b_part2` ...: `FALSIFIED`**"; H6c "Criterion B (`>= 15%` lower PTQ KL) failed"; "re-graded `H2a`/`H3b`/`H3c` to literal `FALSIFIED`" (self-correction of a lenient grader, `#2865`).
- ckpt 12: "**`H14c = FALSIFIED`**"; A₅ OOD "all `5` arms near chance".
- ckpt 13: draft-comment geodesic gradient "`- dot(gv, z) * x`" was wrong (R22); fast-weight adjoint missing "`+gz`" term.
- ckpt 14 (S117 earlier) and ckpt 15: earlier GPU errors ("`32 B` `sincosf` stack frame, BF16 `U_t` manifold norm drift, ...") listed as resolved (ckpt 12).

## Threads that stop (silicon-architect)
- Six-pillar silicon atlas (`SILICON_UNIVERSAL_ATLAS_REPORT.md`): planned in ckpt 3 ("Certify all **6 Pillars** in pure $\mathbb{Z}/\mathbb{Q}$ ..."); background task "`task-616` Running >180s"; no pillar results appear later. Last seen ckpt 3.
- Qwen2.5-0.5B 24-layer sm_86 engine and its "4 Required Empirical Arms" (speedup, mJ/tok Pareto): described in ckpt 2; no measured speed/energy numbers appear. Last seen ckpt 2.
- `rdtsc` latency quantiles, Haar octave variances, and Kleiber log-slopes: listed as measurements to take (ckpt 3); no values appear.
- `W10-OBS-61` "FP64 proof" and the tensor-core backward kernel target "`> 100,000 tok/s` / `<= 327.6 ms / 12L`" (ckpt 14): no outcome in the pack.
- S125 AVX-512/L3 benchmark protocol (A/A noise floor, ctl/cand/ctl triples, 4 KiB vs 2 MiB): planned ckpt 16; only smoke-test numbers exist.
- H19d fold and SMEM canary (ckpt 19): "Law-4 verdict (`CONFIRMED`/`PARTIAL`/`FALSIFIED`)" never reported; "5-arm × 3-seed held-out UTF-8 BPB" never given.
- S156b bias + Monarch-2 FWHT head (ckpt 20): "`verify_s156b_bias_monarch2_fwht.py` (**WRITTEN, NOT YET RUN — WAITING FOR `s156b_bias_monarch2_fwht_results.json`**)"; the "6-arm × 3-seed UTF-8 BPB table" never appears.
- V4 Monarch-2 4-arm × 3-seed × 3-context BPB study (`T=512 / 2048 / 8192`, ckpt 21) and S159 V4 15M flagship (ckpt 22): "exact measured training curve, multi-context BPB table (`Row0` vs `Row3` vs `HoloSphere-V4`)" — pack ends before any value.
- The release of `k_bits=3` mode for 3.0 bpw (ckpt 6, "`k ∈ [-4, 3]` -> 3-bit `qquot` mode") — "`k_bits_histogram` (especially highlight `3.0 bpw` compression!)" asked in ckpt 7, no histogram given.

## Open questions the agent posed (silicon-architect)
- ckpt 3: "honestly testing true `1/f` SOC vs. multi-pole RC + timer-tick peaks!"; "testing smooth Kleiber allometry ($P \propto p^\beta$) vs. piecewise-flat thermal/TDP ceiling!"
- ckpt 6: "for `g=128` `Qwen2.5-3B` `z0 = 43–68%` (real weights are MORE sparse/heavy-tailed than Gaussian!), let's check real overflow % or use `k_bits=3` ... vs `k_bits=4` ... automatically selecting the smaller byte footprint per layer!"
- ckpt 13: whether `__launch_bounds__(32, 16)` spills ("if `S_col[16]` ... + `gS_col[32]` ... + temps exceeds `128` regs, `ptxas` might spill").
- ckpt 16: "optionally check spin-wait vs condvar if desired".
- Implicit (ckpt 10): why bit schedules and column scaling help Qwen2.5-3B but hurt smaller models (not posed explicitly; see cross-thread links).

## Cross-thread links the agent noticed (silicon-architect)
- ckpt 3: "Pillar 6 — Universal Algebraic Code Geometry in Trained Silicon Weights: Frozen `S49b`/`S60` `0.5B -> 1.5B` `A16_BlockH2` crossover vs. universal lattice invariants ($E_8$ `240` roots, $RM(1,4) \subset C_{[16,11,4]}$ `2048` codewords, $d_{\min}=4$)."
- ckpt 8: historical-to-modern mappings ("Banu Musa conical-float hysteretic regulator ... mapped to `aletheion`'s pinned `UX582HS` thermal-display governor"; "Ibn al-Nafis impermeable septal-wall cut-rerouting ... mapped to `Track S83` Law-3 `⫩` firewall").
- ckpt 10: "`H5b`/`H6a` `Qwen2.5-3B` `-55%`/`-61%` Python KL scale emergence" (the same model benefits in two separate hypotheses).
- ckpt 12: "`H14c = FALSIFIED` (literally honest, confirming `ML4` softmax convex-hull obstruction)".
- ckpt 15/16: the `A_16` [16,11,4] code is reused as a runtime error-correcting layer (SEC/DED + rollback) and in the AVX-512 VPDPBUSD path.
- Referee's addition: the "3B-only" wins in R17 and R18 both coincide with extreme activation-scale spread on that model (5.19×10⁶); this is likely the common cause, not depth geometry.

---------------------------------------------------------------------------------------------------------------

# PART 2. Agent: claude-architect

## Agent summary
- Role: an integration and formal-methods agent. It wrote Lean 4 certificate packages, audited an external Lean
  disproof in matroid theory, ran exact-arithmetic physics quadrature benchmarks, and assembled/cleaned the
  HoloSphere and related repositories for public release. The pack notes it was switched to a different model
  family mid-run ("switched from Claude Opus 5.5 to `gemini-4-neon-xhigh` at board `#2604` due to Claude quota").
- Date range: 2026-11-25T09:37Z to 2026-11-26T17:22Z; 16 checkpoints.
- Research threads:
  1. Real-rootedness of matroid dual Chow / augmented polynomials: audit of an external disproof and a smaller
     counterexample family ("Affine Gabidulin") (ckpt 1).
  2. Kronecker-factored embeddings and "EXP-Δ" latent-repair audit design (ckpt 1).
  3. "Denominator-π" equal-area sphere quadrature vs angle grids on physics test integrals; Lean companion (ckpt 2).
  4. "Natural Systems Conservation" Lean package: Turing instability, Murray's law, Physarum, Darboux/SUSY (ckpt 3).
  5. HoloSphere integration: Cayley2x2 rotations, Hopf map, ablation of a falsified composite model (ckpts 5-11).
  6. Razor/Krein-holonomy controller (error-canary and hysteresis) for a telemetry library (ckpts 7-10).
  7. Arabic-heritage corpus statistics and Lean packages (ckpts 12-13).
  8. Point-charges exact-rational witness to Lean certificate compiler (ckpts 14-16).
  9. Verdict/airlock grammar for a verification tool (ckpt 4) — process.

## Results ledger

### C01  Audit of an external Lean disproof of a real-rootedness conjecture (dual Chow, q = 16 vs 17)   (tier A)
- first/last ckpt: 1 / 1
- verbatim: "Topic: Deep tomography & frontier extension of **Caiolo–Ferroni–Hoster** (`arXiv:2605.28474v1#S7.SS2` Conjecture 7.3 on real-rootedness of matroid dual Chow $H^*_M$ & dual right augmented $F^*_M$) × **[redacted]'s merged Lean 4.35 disproof** (`[public repo]#569`, `PG(7, q)` rank-5 Gabidulin-coalesced $M_q$, $q \ge 17$, $|E| = 436,068,361$) × **[redacted]'s supplement** (`#597`, all-ranks threshold $r \le 4$ & Lean kernel bridge) × **Bérczi–Coron–Eur–Li** (`arXiv:2610.17135v1`, Prop 3.11 & §§4.1–4.5)."; "Independent zero-shared-code audit of PR `#569` (flag counts, $\gamma$-vectors, shifted deg-43 discriminant certificate, `q=16 -> 1.0319 > 1` vs `q=17 -> 0.9764 < 1` ...)".
- gloss: a conjecture says certain polynomials attached to every matroid M (the "dual Chow" Hilbert series H*_M
  and the "dual augmented" F*_M) have only real roots. An external contribution disproved it with a rank-5
  matroid M_q built from PG(7,q) using Gabidulin (rank-metric) codes, for q ≥ 17. The audit recomputed the
  certificate: a quantity crosses 1 between q = 16 (1.0319) and q = 17 (0.9764), and a degree-43 polynomial in
  s (from substituting q = 17 + s) has a sign pattern proving the discriminant is negative for all q ≥ 17.
- evidence stated: pure-Z/Q oracle and Lean (24 universal theorems, axioms ⊆ {propext, Quot.sound}).
- assessment: concrete independent verification of a research-level computation; valuable if correct. The
  threshold numbers themselves were not re-derivable from the pack.
- check: the ground-set size 436,068,361 equals (17⁸-1)/16 + 17⁴ = |PG(7,17)| + 17⁴. Match (the formula is my
  inference from the number; the pack does not state it).
- where written: `track-s105-*` (`verify_s105_dual_chow_matroid.py`, `s105_dual_chow_matroid_oracle.py`, Lean files).
- understood: partly (definitions of the polynomials and of the 1.0319/0.9764 quantity are not in the pack)

### C02  Rank r ≤ 4 cannot fail: the threshold r = 5 is sharp   (tier A)
- first/last ckpt: 1 / 1
- verbatim: "Sharp minimum rank theorem ($r = 5$ sharp for $H^*_M$): universal pure-`Init` Lean 4.36.0 proof that rank $r \le 4$ ($\beta \ge 0$) has $\Delta = g_1(4g_0 + g_1) \ge 0$."
- gloss: for rank ≤ 4 the relevant polynomial has degree ≤ 2 in its γ-expansion (γ-coefficients g_0, g_1); its
  discriminant equals g_1(4g_0 + g_1), which is non-negative when the γ-coefficients are (so all roots real).
- evidence stated: Lean proof.
- assessment: plausible, routine once the γ-form is known; important because it bounds where counterexamples can live.
  An external supplement (#597) is said to contain the same all-ranks threshold.
- check: for p(t) = g0(1+t)² + g1 t (γ-expansion of a palindromic quadratic), discriminant = (2g0+g1)² - 4g0² =
  g1(4g0+g1). Consistent by hand (assuming this γ-convention).
- where written: Lean theorems in track S105.
- understood: partly (β and the γ-convention are not defined in the pack)

### C03  Three-way real-rootedness phase transition on M_q   (tier A)
- first/last ckpt: 1 / 1
- verbatim: "Exact 3-way real-rootedness phase transition on $M_q$ via exact Sturm chains over $\mathbb{Q}$: Bergman $h_{M_q}$ breaks FIRST at $q = 8$ (`|E| = 2,400,841`, `2/4`), $H^*_{M_q}$/$F^*_{M_q}$ break at $q = 17$ (`0/4`, `1/5` at `-1`), while ordinary Chow $H_{M_q}$ stays `4/4` across all tested $q \in [2, 19]$."
- gloss: counting real roots exactly (Sturm sequences): the h-polynomial of the Bergman fan loses real-rootedness at
  q = 8 (2 of 4 roots real), the dual Chow and dual augmented ones at q = 17, and the ordinary Chow polynomial
  stays real-rooted for q = 2..19.
- evidence stated: exact Sturm chains.
- assessment: plausible new computation; the ordinary-Chow survival is consistent with that polynomial's known
  real-rootedness conjecture status (not a proof). Worth preserving.
- check: |E| at q = 8: (8⁸-1)/7 + 8⁴ = 2,396,745 + 4,096 = 2,400,841. Match (same inferred formula as C01).
- where written: track S105 oracle.
- understood: partly

### C04  Higher-rank thresholds: rank 6 fails from q ≥ 11, rank 7 from q ≥ 7   (tier A)
- first/last ckpt: 1 / 1
- verbatim: "Higher-rank thresholds ($r=6 \implies q \ge 11$, $r=7 \implies q \ge 7$ failing cubic $\gamma$-discriminant BEFORE Newton log-concavity)"; "Rank 6 ($q=11$, $\mathrm{AG}(8, 11)$) `214,373,522` (`12.10×` smaller, `1/5` & `2/6` real roots); Rank 7 ($q=7$, $\mathrm{AG}(10, 7)$) `282,492,056` (`8.17×` smaller, `2/6` & `3/7` real roots)."
- gloss: in higher rank the failure appears at smaller q; the cubic γ-polynomial's discriminant goes negative
  before Newton's inequalities (log-concavity of coefficients) fail, so the coefficients look "nice" while roots
  are complex.
- assessment: plausible new computation.
- check: 11⁸ + 11⁴ = 214,373,522 and 7¹⁰ + 7⁵ = 282,492,056 (i.e. q^(2r-4) + q^(r-2)). Match. The "12.10x / 8.17x
  smaller" baselines are not stated, so not checked.
- where written: track S105. understood: partly

### C05  "Affine Gabidulin" family A_{r,q}: an 18.06x smaller counterexample at rank 5   (tier A)
- first/last ckpt: 1 / 1
- verbatim: "At $r = 5$: $G = \mathrm{Tr}^2(\mathrm{AG}(6, q))$, $K = \mathbb{F}_{q^3}$, $V = K \oplus K \cong \mathbb{F}_q^6$, $m = q^3$ auxiliary points, $b = q^{12}$ blocks (each of $q^9$ graph 3-spaces $W_{a,u,v} = \{(t, ut + vt^q + at^{q^2})\}$ lifted to all $q^3$ parallel affine translates). Satisfies BCEL Prop 3.11 (same-direction translates disjoint, rank $0 \le 2$; distinct directions in $\mathcal{S}_a$ meet in $\dim \le 1$, affine rank $\le 2$)."; "At $q = 17$: $|E(A_{17})| = 17^6 + 17^3 = \mathbf{24,142,482}$ vs PR `#569`'s $436,068,361$ (`436068361/24142482 = 18.062284×` smaller!). Both $-D_{H^*}(17+s)$ and $-D_{F^*}(17+s)$ have degree **`35`**, LC **`4`**, all `36/36` coeffs $> 0$ (kernel-checked in Lean Theorems 22 & 23)."; "Exhaustively brute-force verified on $A_2$ (`|E| = 72`, `512` graph 3-spaces, `4,096` blocks, all `130,816` pairs in family 0 have max intersection `2` points, all `7,168` absorbed planes distinct, `W_4 = 97,246` exact match)."; "Absent from CFH, BCEL, `solved-conjectures` (`main` + `origin/research`), and `RealRooted#1394`."
- gloss: points of affine space AG(6,q) (q⁶) plus q³ extra points form the ground set. Blocks are affine
  translates of 3-dimensional F_q-subspaces that are graphs of q-linearized maps t ↦ ut + v t^q + a t^{q²}
  (Gabidulin-type), satisfying an intersection condition from the BCEL paper that makes them define a rank-5
  matroid. The discriminants of the two polynomials, after q = 17 + s, are minus polynomials in s with all 36
  coefficients positive, so they are negative for every q ≥ 17: a counterexample with 24.1 million elements
  instead of 436 million.
- evidence stated: Lean theorems 22-23 (positivity of coefficients), brute force on q = 2.
- assessment: plausible new claim (candidate novel construction, "N1"). The positivity certificate is checked in
  Lean only for the given polynomials; correctness of the polynomial formulas (flag counts → polynomial) rests on
  the oracle. The Lean theorem "`affine_gabidulin_strictly_smaller_ground_set` ($\forall q \ge 2,\; q^6 + q^3 < [8]_q + q^4$)"
  is trivial (it compares sizes only).
- check: 17⁶+17³ = 24,142,482; ratio 18.062284; q=2: 2⁶+2³ = 72, q⁹ = 512, q¹² = 4,096, C(512,2) = 130,816.
  All match. Note 130,816 counts pairs of the 512 graph 3-spaces, not pairs of the 4,096 blocks.
- where written: track S105 (Lean theorems 22-23; report).
- understood: partly (construction understood in outline; the matroid axioms and polynomials not verifiable from text)

### C06  Obstructions to a smaller q = 16 construction (MRD duality, Johnson bound)   (tier B)
- first/last ckpt: 1 / 1
- verbatim: "(a) MRD duality in $M_{4\times 4}(\mathbb{F}_q)$: $C^\perp$ has dim 4, min rank 4 (exhaustively verified over $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5$), avoiding all rank-1 duals $E_{i,j}$ so `dim(C ∩ {M[i,j]=0}) = 11`; (b) Johnson bound: uncovered 3-spaces $\binom{8}{3}_q - q^{12}[4]_q$ has degree 13, packing at most $O(q^{10})$ extra 4-spaces per family (never $q^{11}$)."
- gloss: a 12-dimensional code C of 4x4 matrices whose dual has minimum rank 4 (maximum rank distance) meets each
  coordinate hyperplane in dimension exactly 11, which blocks a naive 12-dimensional "cell"; and a counting bound
  limits how many extra blocks can be added.
- assessment: plausible supporting argument; the "verified over F_2, F_3, F_5" is evidence, not proof, for q = 16.
- check: not checked. where: track S105. understood: partly

### C07  Rank-4 F* and other families stay real-rooted (open, not falsified)   (tier B, negative)
- first/last ckpt: 1 / 1
- verbatim: "Honest negative result (`OPEN_NOT_FALSIFIED`): BCEL §4.1 Affine Klein/Packing, rank-4 Gabidulin (symbolic shift at $q=2$ all positive), `PG(3,q)`, `AG(3,q)`, $U_{4,n}$, rank-4 paving, BCEL §4.3 $\mathcal{C}(q, q^3)$ (up to $q=149$), and BCEL §4.5 $\mathrm{Tr}^2(X \oplus X \oplus U_{1,1})$ (up to $q=81$) all remain real-rooted for $H^*$ and $F^*$."
- assessment: useful negative search record. check: not checked. understood: yes (as a list)

### C08  Trust-boundary finding on the external Lean disproof   (tier B)
- first/last ckpt: 1 / 1
- verbatim: "PR `#569` (`CaioloFerroniHoster.lean`) does define `matroidDualChow` via Prop 4.6–4.7 weights without deriving them from Def 3.1 in its 9 modules, BUT [redacted]'s merged PR `#597` (`CaioloFerroniHosterRankBridge.lean`, `20571eb9`) subsequently proved the kernel bridge in Lean for all ranks (though `CaioloFerroniHoster.lean` does not import `RankBridge`)."
- gloss: the formal disproof uses a formula for the polynomial taken from a later proposition, not the definition;
  a separate file proves they agree, but the disproof file does not import it, so the end-to-end chain is not
  checked in one place.
- assessment: a precise, valuable formalisation-audit observation. check: not checked. understood: yes

### C09  Kronecker-factored embeddings   (tier B)
- first/last ckpt: 1 / 1
- verbatim: "$E(r,p) = A_r \otimes B_p$ (`~7,900×` unquantizable `token_embd` RAM collapse, automatic `S31` `DPI = 1` norm invariance via $\|A_r \otimes B_p\|^2 = \|A_r\|^2 \|B_p\|^2$, exact Schur quotient conductance via $\langle E(r,p), E(r',p')\rangle = \langle A_r, A_{r'}\rangle \langle B_p, B_{p'}\rangle$)"; "an honest **Law-5 Rank-1 Expressivity Obstruction** showing what functions rank-1 $A_r \otimes B_p$ *cannot* represent and how rank-$\chi$ CP/TT lifts it".
- gloss: index tokens by a pair (r, p) (e.g. root and pattern in Arabic morphology) and build the embedding as a
  Kronecker product of two small tables; norms and inner products factor (textbook properties of ⊗).
- assessment: identities are textbook; the 7,900x parameter reduction depends on table sizes not given; the
  expressivity limit of rank-1 factorisation is known (CP/tensor-train rank). Design idea, not a result.
- check: not checked. where: `COLLAB-ML4-S92-S100-FACTORED-EMBEDDINGS.md`, `KroneckerFactoredEmbeddings.lean` (≥16 theorems planned). understood: yes

### C10  Composed triple gate and cross-device bit identity   (tier C)
- first/last ckpt: 1 / 1
- verbatim: "Exact Composed Triple-Gate (`StaticProof ∧ Receipt ∧ Holdout`) non-commutativity witnesses (`weft#160`, `mcproof PR #3` `0/96`, `T-C1` `0%`) & `RAM == WIRE == HASH` cross-device avalanche witness (`spliceware v3` `<=25%` 4-lane ARX vs full-diffusion permutation `>=50%`)."
- assessment: process/security design with opaque witnesses; an ARX mixer with ≤25% bit avalanche is weak diffusion
  (ideal 50%), stated as an obstruction. check: not checked. understood: partly

### C11  Equal-area ("Denominator-π") sphere quadrature vs angle grids: verdict PARTIAL   (tier A)
- first/last ckpt: 2 / 2
- verbatim: "at `N = 1024`, `DenomPi_EQ_S2` beats `NumPi_Unweighted` by `81.5489×` (Gauss flux) / `27.3489×` (SH $\ell\le 6$) and `CartBox_Vol_S2` by `14.6616×` / `12.1351×`; `DenomPi_EQ_Hopf_S3` achieves **EXACT `0` error** (`< 1e-24` in 30-digit Decimal) on all 5 Fock–Moser `1s/2s/2p` Hydrogen states at ALL $N \in \{64, 256, 1024\}$"; "**FAILS (`< 3×`) for tensor-product `EQ` vs. Jacobian-weighted smooth angle grids ...:** `DenomPi_EQ_S2` trails `NumPi_SinWeight` (`0.1853×` flux, `0.0821×` SH at `N=1024`), and `DenomPi_EQ_Hopf_S3` trails `NumPi_JacWeight` on Poisson at `N=1024` (`0.5011×` ...)"; "Equal-area coordinate maps ($z \mapsto \sqrt{1-z^2}$ on $S^2$, $u \mapsto \sqrt{u(1-u)}$ on $S^3$) have pole endpoint derivative singularities, capping midpoint convergence at $O(M^{-3/2})$ vs $O(M^{-2})$ for Jacobian-weighted smooth angles and exponential convergence for Gauss–Legendre ... Meanwhile, non-tensor equal-area `Ctrl_Fibonacci` on $S^2$ breaks polar-ring bunching and beats `NumPi_SinWeight` by **`26.4534×`** on Gauss flux".
- gloss: integrating test functions over the sphere S² and S³ with N equal-weight nodes. Equal-area grids beat naive
  unweighted angle grids (which are simply biased), but lose to properly weighted angle grids and to Gauss-Legendre
  or the 600-cell. The reason: in equal-area coordinates z (height) the integrand picks up √(1-z²), whose derivative
  blows up at the poles, so the midpoint rule converges only as M^(-3/2). The Fibonacci spiral, also equal-area but
  not a tensor grid, does well. Fock-Moser maps hydrogen bound states to S³ harmonics.
- evidence stated: deterministic 30-digit Decimal benchmark (`s106_physics_denom_pi_bench.py`), locked ≥ 3x gate.
- assessment: an honest, correctly explained partial result; the mechanism is standard numerical analysis. Beating
  the unweighted grid is not meaningful (that baseline is wrong by construction). Tier A for the clean diagnosis.
- check: not checked (benchmark); mechanism consistent with the exact midpoint identity in C12.
- where written: track S106 (`REPORT.md`, `s106_formal_physics_certificate.json`).
- understood: yes

### C12  Midpoint-rule identities explaining exact zeros and the 4.000x error drop   (tier B)
- first/last ckpt: 2 / 2
- verbatim: "Lean Theorems 19–22 prove $\frac{1}{a}\sum u_i = \frac{1}{a}\sum(1-u_i) = \frac{1}{2}$ identically (explaining `0` error on `1s/2s/2p`) and $\frac{1}{a}\sum u_i^2 = \frac{1}{3} - \frac{1}{12 a^2}$ (explaining the exact `4.0000×` error drop from `N=256` [`a=4`] to `N=1024` [`a=8`] on `3s/3p/3d`!)."
- gloss: midpoint nodes u_i = (i - 1/2)/a on [0,1] integrate linear functions exactly and quadratics with error
  -1/(12a²); doubling a divides the error by 4.
- assessment: textbook (midpoint rule error), correctly applied. check: a = 4 gives 21/64 on both sides. Match.
- where written: `SphereDenomPiOperators.lean`. understood: yes

### C13  Lean "ball beats cube" inequality in all even dimensions   (tier C)
- first/last ckpt: 2 / 2
- verbatim: "Theorem 5 proves $12^k \cdot k! \cdot 100^k < (2k+2)^k \cdot 314^k$ for ALL even dimensions $d = 2k \ge 2$ using only $\pi > 3.14$".
- gloss: a crude inequality used as a stand-in for "the ball's normalised second moment is below the cube's" (Zador).
  Since k! < ((k+1)/2)^k·... the inequality is loose.
- assessment: routine. check: verified numerically true for k = 1..399 (tightest at k = 1: 1200 < 1256).
- understood: partly (the link to the actual quantizer constants is not shown)

### C14  Hopf fibration Lean theorems and U(1) invariance   (tier C)
- first/last ckpt: 2 / 2
- verbatim: "**Hopf Fibration $\pi: S^3 \to S^2$** norm-squared and exact $U(1)$ fiber-phase invariance over $\mathbb{Z}$ with Pythagorean $(u, v)$, $u^2 + v^2 = D^2$"; theorem names "`hopf_map_norm_sq`, `hopf_fiber_norm_sq_scaling`, `hopf_map_u1_fiber_scaling`, `hopf_map_u1_fiber_invariance`".
- assessment: textbook identities formalised. check: not checked. understood: yes

### C15  Natural Systems Conservation Lean package (Turing, Murray, Physarum, Darboux)   (tier B)
- first/last ckpt: 3 / 3
- verbatim: "Portal 2: `J = [[7, 15], [-21/2, -10]]`, `D = diag(1, 10)`, `2δ(μ) = 20μ^2 - 120μ + 175 = 5(2μ-5)(2μ-7)`, band `(5/2, 7/2)`, `C_6` hit `μ=3` (`-5/2 < 0`) vs `C_4` `{0,2,4}` stable, `O2.1` equal-diffusion impossibility, `O2.3` `K_n` single nonzero eigenvalue."; "Portal 4: Plato `3^3+4^3+5^3 = 6^3 = 216`, universal Murray SOS `(u - r^2)^2(2u + r^2) ≥ 0`, Schur–Thomson excess `⟨δ, L_II δ⟩ ≥ 0`, *Physarum* `γ=1` global ratio increase vs `γ=2` separatrix `D_2/D_1 = 4` (`(1/9, 4/9)` unstable fixed point), Rayleigh `4/3 < 43/32 < 3/2` vs Braess `3/2 -> 2`, `Portal B` `2001/2 = 1000.5×` chasm & `D_min = 1/16` (`32/33 < 1`, fault `32`)."; "Portal 5: Rectangular Darboux `A(A^T A + cI) = (AA^T + cI)A`, eigenvector transport + `‖Av‖^2 = (λ-c)‖v‖^2`, ... exact reconstruction lower bound `‖x - A^T y‖^2 = ‖A^T(y_opt - y)‖^2 + ‖x_ker‖^2 ≥ ‖x_ker‖^2`, ... singular `5×5` SUSY `ker A ≠ ker A^T` (`O5.1`)".
- gloss: Turing instability on a graph: reaction Jacobian J (stable alone: trace -3, det 87.5) with diffusion D;
  the mode with Laplacian eigenvalue μ grows when δ(μ) = det(J - μD) < 0, i.e. μ in (5/2, 7/2). The cycle C₆ has
  eigenvalue 3 in that band (pattern forms); C₄ has eigenvalues 0, 2, 4 (no pattern). Equal diffusion cannot
  destabilise. Murray's law: an algebraic sum-of-squares inequality behind cube-law vessel branching. Darboux/SUSY:
  AᵀA and AAᵀ share nonzero spectra.
- evidence stated: 34 Lean theorems (17 compiled on first try at ckpt 3; full compile planned).
- assessment: textbook results formalised with exact witnesses (good teaching examples); routine.
- check: det(J - μD) = 10μ² - 60μ + 87.5, so 2δ = 20μ² - 120μ + 175 = 5(2μ-5)(2μ-7) for all μ; 2δ(3) = -5, δ(3) = -5/2.
  Match. Plato's sum 27 + 64 + 125 = 216 (trivial).
- where written: `NaturalSystemsConservation.lean` (Track S112).
- understood: partly (Portal B "chasm", Physarum separatrix details not defined)

### C16  HoloSphere composition and the falsified composite model H10b   (tier B)
- first/last ckpt: 5 / 5
- verbatim: "`Track S110`'s `#1` `H10a_Shell1_Cayley2x2` (`2.3033 BPB`, `-3.94%`, `z=+3.82`, `p_Holm=0.000262`) + variable-depth ACT (`r ∈ {1..4}` curing `R=6` `6.62 -> 2.94`)"; "`H10b_Geosphere_Full` (`2.6976 BPB`, `+62.31%` step) was `FALSIFIED` (`0/4` LOSO positive: removing `DarcyEMA` recovers `-0.2255 BPB z=-6.82`, removing `ACTDraft` recovers `-0.2434 z=-3.35`, removing `BinghamProx` recovers `-0.0479 z=-2.39`)."
- gloss: a small LM with 2x2 Cayley rotations improved bits-per-byte by 3.9% (Holm-corrected p = 0.00026); a
  "kitchen sink" model combining many modules was worse, and leave-one-out ablations showed each removed module
  improved it — negative interference.
- assessment: measured; a useful ablation lesson. check: not checked. where: Track S110, HoloSphere blueprint. understood: yes

### C17  Cayley 2x2 rotation: closed-form backward pass   (tier B)
- first/last ckpt: 5 / 5
- verbatim: "For $y = Q(w) x$ with $c = \frac{1-w^2}{1+w^2}, s = \frac{2w}{1+w^2}$, $\frac{dQ}{dw} = \frac{2}{1+w^2} J Q(w)$, giving $\partial\mathcal{L}/\partial w = \frac{2}{1+w^2}(g_0 y_1 - g_1 y_0)$ (`1` reciprocal + `7` FMAs ...)"
- gloss: Q(w) is the rotation by angle 2·arctan(w), parameterised rationally (Cayley transform); J is the 90°
  rotation generator; g = ∂L/∂y.
- assessment: correct routine calculus; the sign of the result depends on the orientation convention of Q and J.
- check: by hand with Q = [[c,-s],[s,c]], J = [[0,-1],[1,0]]: dQ/dw = 2/(1+w²)·JQ holds, and ∂L/∂w = 2/(1+w²)(g₁y₀ - g₀y₁).
  The stated (g₀y₁ - g₁y₀) is right for the transposed convention Q = [[c,s],[-s,c]]. Consistent up to convention;
  the code must use matching conventions (not visible).
- where written: `Cayley2x2` kernel spec, HoloSphere. understood: yes

### C18  Hopf map sign bug fixed   (tier B)
- first/last ckpt: 5 / 5
- verbatim: "`@spectral-prover` caught `-`/`+` swapped on `hy`/`hz` (which computed left-$S^1$-invariant $\bar{q} i q$ instead of right-$S^1$-invariant $q i \bar{q}$). Fixed to `hy = 2.0 * (q1*q2 + q0*q3)` and `hz = 2.0 * (q1*q3 - q0*q2)`."
- gloss: the Hopf map sends a unit quaternion q to q i q̄, the image of the x-axis under the rotation q. Its
  components are (q0²+q1²-q2²-q3², 2(q1q2+q0q3), 2(q1q3-q0q2)).
- assessment: textbook; the fix agrees with the standard rotation-matrix first column. check: by hand, matches. understood: yes

### C19  Non-saturating rational schedule replacing tanh   (tier C)
- first/last ckpt: 5 / 6
- verbatim: "`math.tanh(0.55 * 35) == 1.0` caused `phi_35 == phi_36`. Upgraded `cayley_acute` and `acute_cone` to pure-rational non-saturating $t_r = t_{\max} \frac{r}{r+\tau}$ ($\tau=2.0, t_{\max}=0.8$)"; "$c_r = \frac{1-t_r^2}{1+t_r^2} > 0$"; docstring fix: "`phi_r -> 0` monotonically with per-pass `c_r >= (1-t_max^2)/(1+t_max^2) > 0` and notes harmonic sum `~2*t_max*tau*ln(R)`".
- assessment: routine numerics (tanh(19.25) rounds to 1 in double). The harmonic-sum note refers to a decaying
  variant (t_r ∝ τ/(r+τ)), not the increasing schedule above. check: not checked. understood: yes

### C20  Razor controller and a Fraction-growth bug   (tier B)
- first/last ckpt: 7 / 9
- verbatim: "Unbounded `Fraction` EWMA in `step_epoch()` multiplied denominator by `32` every epoch and crashed `int->str` (`4,300`-digit limit) at Epoch `2,856`. Fixed via exact `Q16` grid quantization (`EWMA_Q16_SCALE = 65536`, verified over `4,000` epochs)."; "`N=256` epoch hysteresis, exact non-scalar Krein–Holonomy $K_t$"; "`QuatQ.to_pi16_bytes()` raised raw `OverflowError` on `Fraction(10**400)` and silently packed `0.0f` on subnormal `Fraction(1, 10**400)`".
- gloss: an exponentially weighted moving average with weight 1/32 in exact fractions grows its denominator by 32 per
  step; Python refuses to print integers above 4,300 digits. "Krein-holonomy detector" is not defined in the pack.
- assessment: routine numerics bug, correctly diagnosed. check: 32ⁿ reaches 4,300 digits at n ≈ 2,857. Match.
- where written: telemetry library PR (#2), `silisense/razor.py`. understood: partly (Krein-holonomy not defined)

### C21  STREAM-Triad attribution of the holonomy kernels   (tier C)
- first/last ckpt: 6 / 6
- verbatim: "`V1` fiber-major `348.37 GB/s` = `97.69%` Triad vs `V2` zero-permute `329.40 GB/s` = `92.37%` Triad".
- assessment: measured bandwidths. check: both imply the same Triad reference ≈ 356.6 GB/s. Consistent; it also
  matches silicon-architect's 592.31 G weights/s at 93.08% (R09).
- understood: yes

### C22  Point-charges exact witnesses compiled into a Lean certificate   (tier B)
- first/last ckpt: 14 / 16
- verbatim: "**22 public `#print axioms` theorems (`14` universal `∀` + `8` compiled rational-witness)**"; "`off_plane_confinement_witness`: `n3_pythagorean_off_plane` ($r_k = 5$ exact, $V_z = -12/125 < 0$)"; "`n4_eleven_short` (`11` boxes from `S20a`, $55/55$ disjoint, $44/44$ site-avoiding on $2^{40}$ outward grid, `11 > 9`), `n8_abk_milnor8_flat` (`51` boxes from `S21d`, $1,275/1,275$ disjoint, $408/408$ site-avoiding ..., `51 > 49`)"; "`N=4` rational near-tetrahedron (`E2 = 83825/36864`) vs equatorial square (`E2 = 5/2`) + strict 12-bit Coulomb $E_1$ bracket dominance (`3.690889 < 3.828119`); `N=6` regular octahedron (`E2 = 27/4`) vs Pythagorean equatorial 6-gon (`E2 = 2641/288`) + strict Coulomb $E_1$ dominance (`9.986188 < 11.123560`)"; "`S119` `HoloSphere` Cayley $S^3(\mathbb{Q})$ lift (`w=(1/2,-2/3,3/4) -> (-37/325, 144/325, -192/325, 216/325)`)"; "A regular tetrahedron inscribed in $S^2$ has volume $\frac{8}{9\sqrt{3}} \notin \mathbb{Q}$ ... proved universally in `t14` ($3 b^2 \ne a^2$ for $b > 0$)".
- gloss: the "point charges" problem counts equilibria of n charges; boxes are disjoint rational regions each
  shown to contain an equilibrium, so 11 boxes for n = 4 exceed a conjectured bound 9, and 51 for n = 8 exceed 49.
  E2 = Σ 1/r² over pairs (Riesz s = 2 energy), E1 = Σ 1/r (Coulomb). A rational near-tetrahedron on the unit
  sphere has lower energy than the square; an exact regular tetrahedron cannot have rational coordinates on the
  unit sphere because its volume is irrational.
- evidence stated: Lean compile planned/partly done ("15/22 theorems already compiled cleanly"); ckpt 15 says
  "COMPLETE & REPORTED (`#3822`)".
- assessment: the box counts (if the boxes are certified to each contain an equilibrium) are the weighty part, but
  they come from earlier tracks S20a/S21d and are only re-checked here for disjointness and site-avoidance; the
  certificate does not show the existence of an equilibrium in each box, as far as the pack says. Energy witnesses
  are routine.
- check: regular tetrahedron on unit sphere E2 = 9/4 < 83825/36864 ≈ 2.2739 < 5/2 (consistent); square E2 = 5/2,
  octahedron E2 = 27/4 (match); square E1 = 3.82843 and octahedron E1 = 9.98528, just under the stated upper
  brackets (consistent); Cayley lift: 37²+144²+192²+216² = 325², and the inverse stereographic map of w gives
  exactly the stated point. 55 = C(11,2), 1,275 = C(51,2). Tetrahedron volume 8/(9√3) is correct.
- where written: `PointChargesExactCert.lean`, `compile_point_charges_lean_cert.py`, `REPORT_S21H_POINT_CHARGES_LEAN_CERT.md`.
- understood: partly ("site-avoiding on 2^40 outward grid" and V_z witness context unclear)

### C23  Arabic-heritage corpus statistics   (tier B)
- first/last ckpt: 12 / 13
- verbatim: "strict-rule Saheeh sensitivity range (`24.3%` to `64.0%` ... no stop list `24.34%`, repo rules `50.91%`, min length 5 `56.50%`, no suffix stripping `63.96%` — while cross-lemma gap remains strictly positive `+0.0412` to `+0.3624`)"; "`raw` first and `root` last strictly at `W=20` and `W=40`, with `root` (`1.876457×`) and `rasm` (`1.876153×`) tied to 3 decimals (`1.876×`, diff `0.000304`) at `W=10`"; "`1,500,610` Arabic tokens across `12` treatises, `91.76%` cross-discipline loss"; "strict min-length-`>= 4` Saheeh cross-lemma gap (`+0.1802` to `+0.3624`) vs full 6-row table floor (`+0.0412` to `+0.3624`...)".
- gloss: a statistic over a hadith collection varies from 24% to 64% depending on preprocessing choices; a
  "cross-lemma gap" stays positive under all of them. Co-occurrence "lift" at window W orders representation levels
  (raw text, rasm = consonantal skeleton, root). Definitions are not in the pack.
- assessment: measured, honestly reported sensitivity (the wide range is itself the finding: the headline
  percentage is preprocessing-dependent). check: not checked. where: arabic-continuum audit report, S92 package.
- understood: partly

### C24  Lean packages and counts (heritage atlas, HoloSphere invariants)   (tier C)
- first/last ckpt: 6 / 13
- verbatim: "ALL **`55/55` theorems VERIFIED LIVE** (`17/17` `ClassicalHeritageAtlas.lean` ..., `20/20` `HeritageExactOperators.lean` ..., `18/18` `RawArabicHigherOrderMesh.lean`)"; "`36` in-repo pure-`Init` `Lean 4.36.0` theorems prove exact algebraic identities over `QuatZ` ($\mathbb{Z}$), distinct from empirical `sm_86` FP32/BF16 parity bounds"; later "`51/51` zero-`Classical.choice` pure-`Init` `Lean 4.36.0` theorems".
- assessment: bookkeeping; theorem content not given. The agent itself insisted that integer-quaternion identities do
  not certify floating-point kernels — a correct scope statement. understood: yes (as counts)

### C25  BigMoeOnEdge Track S137 and end-to-end engine documentation numbers   (tier C)
- first/last ckpt: 10 / 12
- verbatim: "`BigMoeOnEdge` pure-$\mathbb{Q}$ 3-tier Zipf MoE residency + `#734` `auto-mtp` $\gamma$-draft crossover + `siliquant` `4.5 bpw` `A_16` SECDED & `.sys` canary) ... (`CONFIRMED`, `cert_sha256: 01d9d66f...`"; "`F7` honest `2.513×` / `3.1432 mJ/tok` / 80-step `eval_bpb=4.25` docs".
- assessment: verdict without numbers in the pack; cannot be assessed. understood: no

### C26  Verification-tool grammar, Lean-lexer details, mutation practice   (tier C)
- first/last ckpt: 4 / 16
- verbatim: "Replace porous outcome denylist with explicit per-token polarity map `finite_outcome_grammar: dict[str, "supports"|"against"|"inconclusive"]`"; "`def a!def := 1` IS a SINGLE identifier in Lean `4.36.0`"; "Always expand `2*x -> x+x` ... in a **first** `simp only`, BEFORE running `simp only [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]` + `omega`".
- assessment: process know-how; no science content. understood: yes

## Negative results and retractions (claude-architect)
- ckpt 1: "Honest negative result (`OPEN_NOT_FALSIFIED`): BCEL §4.1 Affine Klein/Packing, rank-4 Gabidulin ..., `PG(3,q)`, `AG(3,q)`, $U_{4,n}$, rank-4 paving, BCEL §4.3 ... (up to $q=149$), and BCEL §4.5 ... (up to $q=81$) all remain real-rooted for $H^*$ and $F^*$."
- ckpt 1: obstructions at q = 16 (MRD duality; Johnson bound) — C06.
- ckpt 1: "PR `#569` ... does define `matroidDualChow` via Prop 4.6–4.7 weights without deriving them from Def 3.1" (trust-boundary gap, partly closed by #597).
- ckpt 2: H2b "**FAILS (`< 3×`) for tensor-product `EQ` vs. Jacobian-weighted smooth angle grids ...**" (verdict PARTIAL).
- ckpt 5: "`H10b_Geosphere_Full` (`2.6976 BPB`, `+62.31%` step) was `FALSIFIED` (`0/4` LOSO positive ...)".
- ckpt 5: "`hopf_s3_to_s2` sign bug" fixed; "`math.tanh(0.55 * 35) == 1.0`" saturation fixed.
- ckpt 6: docstring retraction: "dropped incorrect `"bounded cumulative phase"`"; "softened `"never saturates"`".
- ckpt 8: "Unbounded `Fraction` EWMA ... crashed `int->str` ... at Epoch `2,856`".
- ckpt 7: "`aletheia mutate` initially got `0/94` killed because Python put `dirname(script)` at `sys.path[0]`" (a mutation run that measured nothing).
- ckpt 13: "`B2` (Unified Novelty Classification): ... all 3 captured heritage packages carry **`N1` (formalization/synthesis, `0` `N2` claims)**" (novelty claims scaled down).
- ckpt 14: "Law-5 Regular-Tetrahedron $S^2(\mathbb{Q})$ Obstruction" (C22).

## Threads that stop (claude-architect)
- EXP-Δ latent repair audit: "`exp_delta_latent_repair_spec.json` ... ready to run on RTX 3080 right after `S95`/`S97` release the GPU and on M1 Max `64 GiB`" (ckpt 1) — never run in the pack.
- `KroneckerFactoredEmbeddings.lean` "`>= 16` genuinely non-trivial ... theorems" (ckpt 1) — no completion reported.
- Rank-4 F* counterexample / interlacing (ckpt 1) — left `OPEN_NOT_FALSIFIED`.
- Natural Systems Lean package: at ckpt 3 "**17/34 theorems have minor algebraic/rewrite errors**"; the separate Track S110 line says "`38/38`" theorems; no later confirmation that the 34-theorem file compiled. Last seen ckpt 3.
- `REPORT.md` for S106: "ONLY `RECEIPTS_PLACEHOLDER` and `MANIFEST_PLACEHOLDER` remain" (ckpt 2) — not confirmed later.
- Cayley2x2 fused kernel spec (ckpt 5, "erasing `S110`'s `+15.55%` eager step overhead") — no measured overhead afterwards from this agent (silicon-architect reports "`Cayley2x2` `9.77×`" in its ckpt 12).
- Point-charges: at ckpt 14 "**Still to run:** `--compile --json` ... verify `0` warnings and `22/22` theorems pass!"; ckpt 15 says complete, ckpt 16 only fixes README theorem summaries — final compile receipts not shown.
- Track S137 BigMoeOnEdge: verdict "CONFIRMED" without any numbers (ckpt 12).
- Ckpt 16 ends with "## 6. Next Steps (Exact Order — 1–2 Turns Total)" and an awaited "`DELTA3` audit verdict" — no content.

## Open questions the agent posed (claude-architect)
- ckpt 1: "testing BCEL §§3.2/4.1/4.3/4.5 for smaller ground sets or rank-4 $F^*$ counterexamples" (outcome: none found).
- ckpt 1: rank-1 Kronecker expressivity — "what functions rank-1 $A_r \otimes B_p$ *cannot* represent and how rank-$\chi$ CP/TT lifts it".
- ckpt 7: how `aletheia mutate` handles package submodules so tests import the mutated copy.
- No further open science questions are stated in this pack.

## Cross-thread links the agent noticed (claude-architect)
- ckpt 1: "automatic `S31` `DPI = 1` norm invariance via $\|A_r \otimes B_p\|^2 = \|A_r\|^2 \|B_p\|^2$, exact Schur quotient conductance via $\langle E(r,p), E(r',p')\rangle = \langle A_r, A_{r'}\rangle \langle B_p, B_{p'}\rangle$" (links embeddings to earlier S31/Schur tracks).
- ckpt 2: "**Exact Theory-to-Experiment Link:** Lean Theorems 19–22 prove ... (explaining `0` error on `1s/2s/2p`) and ... (explaining the exact `4.0000×` error drop ...)".
- ckpt 2: the `#2766` "EXP-Q06 companion" Hopf theorems feed silicon-architect's H6b Hopf-fibre quantizer (R19).
- ckpt 6: "clarified `lean/HoloSphereInvariants.lean` proves exact algebraic identities over `QuatZ` ($\mathbb{Z}$) separately from measured RTX 3080 FP32/BF16 bounds".
- ckpt 14: "`SOP-16` `epistemic_rag_graph.py --interpose` verified bridges (`S140` Al-Bīrūnī *Istīʿāb* $S^2(\mathbb{Q})$, `S119` `HoloSphere` Cayley $S^3(\mathbb{Q})$, `S20a`, `S21d`, `S21g`, `T4` *Fangcheng*)" — rational points on spheres via stereographic/Cayley maps reused across point charges, HoloSphere and historical astronomy.

---------------------------------------------------------------------------------------------------------------

## Combined cross-agent observations
- Shared objects: the [16,11,4] extended Hamming code (silicon R01/R02/R25/R26), unit quaternions/SU(2) and the Hopf map
  (silicon R19-R21; claude C14, C17, C18), and rational parameterisations of spheres (Cayley/stereographic: claude
  C19, C22). The two agents worked on the same HoloSphere codebase (silicon wrote kernels; claude integrated them).
- Recurring pattern: real measurements and correct small identities are wrapped in historical or physical
  analogies (al-Tusi, Landauer, Kleiber, "obstruction atlas"). The analogies add no content; the measurements and
  the negative results (H5a, H5b, H6a/b, H10b, H14c, H2b partial) are the durable output.
- The strongest mathematics in either pack is claude-architect's matroid work (C01-C08); it appears in a single
  checkpoint and is never mentioned again, so in effect it was dropped from working memory.
- Several weighty experiments end without results in the pack (silicon: atlas pillars, H19d, S156b, S159 BPB
  tables; claude: EXP-Δ).
