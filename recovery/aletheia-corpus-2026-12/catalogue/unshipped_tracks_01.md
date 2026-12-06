# Findings: unshipped_tracks_01 (tracks saved on disk, absent from every public repository)

## Pack summary
- blocks: 41 ; entries: 41 (T01..T41, one per track) ; tier counts: A=7, B=15, C=19 ; not understood: 2 blocks have no report text at all (T02 S114, T36 S242: file list only, content cannot be judged); 5 understood only partly (T01, T18, T29, T31, T39).
- Every block shows only the first 4500 characters of the track's main report, so most tables stop mid-row. The judgements below cover that visible part only.
- Themes in this pack:
  - Small-LM engineering on one laptop GPU: "HoloSphere" byte-level models with a table-free output head (Walsh-Hadamard transform + small structured mixers). Tracks S156 -> S156b -> S157 -> S159 form a clean chain of preregistered ablations.
  - Geometric (Cayley / SO(d) / SU(2)) weight editing and activation steering on a real pretrained 360M model (S131, S132, S132b), plus a 16-byte rollback mechanism ("Weft").
  - Measurements on real public data: 19 LLM self-rewrite chains (S129), the open khipu database (S142), clean EEG (S169b), laptop sensors (S151, S252).
  - A large group of "historical exact operator" tracks (S138-S145, S149, S153). They re-verify textbook mathematics (CRT, 355/113, Antikythera gear ratios, Pingala binary, Sona drawings) in exact rationals and attach "structural bridge" labels to modern operators. Almost all of this is tier C.
  - Hardware rooflines and quantisation byte accounting (S137, S155, S182, S183, S253, S258).
  - Process / meta-verification tooling (S20d, S128, S146, S148, S158, S168b, S254).
  - Unusually, many preregistered gates were honestly reported FALSIFIED or PARTIAL (S111 H11b, S131, S132, S133 G2, S155 1T, S156 G1, S169b, S257). Several are worth keeping as negative results.

## Entries

### T01  Weft-Geosphere continual-learning fusion on RTX 3080 (S111)
- labels: `track-s111-weft-geosphere-fusion | files 15 | board mentions 45 | board seq 2831..3555`
- tier: B
- kind: measurement
- what the track set out to do: test whether a 15M model with frozen core plus gated, rollback-able adapters ("Weft", three adapter geometries: holosphere / cayley2x2 / swiglu) beats fine-tuning and LoRA baselines on forgetting, zero-shot adaptation, and blocking poisoned updates.
- verbatim: "`100.0 ± 0.0%` forgetting reduction** (`0.00 pp` Weft forgetting vs `40.04 ± 2.01 pp` `Monolithic-FT-15M` forgetting" ; "Beats `Frozen-InContext-15M` (`41.68 ± 3.18%`) by **`+30.80 ± 3.12 pp` (`72.48%`, `t(2)=+9.88, p=0.0101`)" ; H11b "**`FALSIFIED` (`3/5` gates pass, `2/5` fail)** ... did NOT beat `TTT-Linear` by `>= +5 pp` on unseen `T5..T10` (`11.68%` vs `11.80%` `cayley2x2`" ; H11c "`99.00 ± 1.00%` poison blocked (`297/300` each)**, **`100.00 ± 0.00%` clean accepted (`150/150`)"
- gloss: Stage 1: four tasks learned one after another; Weft shows zero forgetting and about 72% accuracy, against 40 pp forgetting for full fine-tuning. Stage 2: a meta-trained adapter generator (G_psi) adapts about 9x faster than 5-step LoRA but does not beat a TTT-Linear baseline on unseen tasks, and its VRAM saving (about 25%) misses the 40% gate. Stage 3: a gate rejects 99% of poisoned update episodes and accepts all clean ones. Three seeds; paired t with 2 degrees of freedom.
- status in the source: measured on hardware (GPU run receipts), preregistered with two amendments.
- assessment: new measurement, but zero forgetting is very likely true by construction (a frozen core plus per-task adapters with exact rollback cannot forget). The visible text does not say what the tasks T1..T10 are, so the 72% figures cannot be put in context. The honest FALSIFIED on zero-shot generalisation is the most informative part. n = 3 seeds.
- check: the t(2) p-values recomputed from p = 1 - t/sqrt(t²+2): t=9.88 -> 0.0101, t=10.59 -> 0.0088, t=10.69 -> 0.0086. All match.
- understood: partly (task definitions and the "16 B Π_{t0} holonomy rollback" are not explained in the visible text)
- follow-up: state the tasks; test forgetting against an adapter-per-task baseline (which also forgets nothing) rather than only monolithic fine-tuning.
- what would be lost if it is never published: a preregistered negative result (meta-generated adapters do not beat TTT-Linear on unseen tasks) and a poison-gate measurement.

### T02  HoloSphere v3 geometry scale-up (S114), no report
- labels: `track-s114-holosphere-geometry-silicon | files 13 | board mentions 60 | board seq 2950..3704`
- tier: C (content cannot be judged)
- kind: process
- what the track set out to do: going by the file names, ablate, scale up and export a "HoloSphere v3" model, including a 19.66M flagship training run and a Hugging Face export.
- verbatim: file list only, e.g. "v3_scaleup/holosphere_v3_flagship_19p66m_results.json (10K)"
- gloss: no report text in the pack.
- status in the source: not stated.
- assessment: cannot be assessed. It has 60 board mentions, so the track was clearly important to the swarm, and its results JSON files exist on disk.
- check: not checked
- understood: no (no content)
- follow-up: read `holosphere_v3_flagship_19p66m_results.json` and `s114_amendment1_gpu_results.json` directly.
- what would be lost if it is never published: possibly the HoloSphere v3 baseline numbers that S155/S156/S157 build on.

### T03  HostContentionSentinel: benchmark host-noise control (S128)
- labels: `track-s128-host-contention-control | files 4 | board mentions 12 | board seq 3550..3769`
- tier: C
- kind: process
- what the track set out to do: make background load on the laptop (CPU, GPU, AC power, temperature) an explicit, recorded control variable in benchmark receipts, and refuse comparisons across different load bands.
- verbatim: "`max_cpu_load_ratio_q` | `"1/2"`" ; "Rejects any non-idle NVML throttle fault bit (`mask & 0xFC != 0`)" ; "Mandatory Spread Reporting (`n_repeats >= 3`)"
- gloss: an infrastructure tool. It snapshots /proc and nvidia-smi, binds an environment hash into each receipt, and rejects runs above fixed thresholds.
- status in the source: stated as checked by tests plus a live CPU probe.
- assessment: routine benchmarking hygiene; no scientific result.
- check: not checked
- understood: yes
- follow-up: none
- what would be lost if it is never published: a reusable benchmark-noise gate; the methodology is standard.

### T04  1000-step LLM self-rewrite chains: semantic contraction and period-2 cycles (S129)
- labels: `track-s129-rewrite-holonomy-cs09 | files 8 | board mentions 7 | board seq 3553..4066`
- tier: A
- kind: measurement
- what the track set out to do: on a public CC-BY dataset of 19 model runs × 1001 iterated rewrites of a seed text (19,019 rows), test whether iterated self-rewriting contracts meaning and gets trapped in short cycles, and audit a public speculative-decoding benchmark for cache cheating.
- verbatim: "**`17 / 19` runs at `p_Holm = 0.004749 < 0.01`** (`main` `9/9` + `hot` `8/8` all collapse; ONLY the `2` SSD-streamed frontier MoEs `glm-5.3-flash` [`p_Holm = 0.2309`] & `deepseek-v4.1-flash` [`p_Holm = 1.0000`] preserve global meaning!)" ; Terminal trapping "$\min_{p \in \{1,2\}} \bar{d}_{J,w2}(x_t, x_{t-p})$, $t = 901..1000$ ... **`19 / 19` runs (`100%`)" ; "Exact string cycles: **`p=1: 360`**, **`p=2: 269`** (`deepseek-v2-lite`: `47` exact $p=2$ vs `0` $p=1$!), **`p=3: 119`**, **`p=4: 135`**" ; "exact row-level audit caught **`9` rows with `preamble == True`** ... where upstream README prose stated `0`"
- gloss: d_{J,c3}(x_t, x_0) is the Jaccard distance between character-3-shingle sets of the rewrite at step t and the original. A significant upward trend over t (permutation test, B = 4000, Holm-corrected) means drift away from the original ("contraction" onto an attractor). d_{J,w2} is a word-bigram Jaccard distance; a small min over lag p in {1,2} in the last 100 steps means the chain is stuck in a fixed point or a 2-cycle (synonym "ping-pong"). Controls: C2 (one-step paraphrase spread) and C3 (a reversible synonym chain that stays uncollapsed).
- status in the source: stated as checked by script (pure-stdlib verifier, permutation nulls), on real public data.
- assessment: new measurement on real data and plausible. Period-2 ping-pong in iterated LLM paraphrase is a crisp, citable observation. Caveat: 17/19 and 19/19 both sit at the permutation floor (1/4001 × 19 = 0.004749), so the tests have no resolution beyond "at least as extreme as all 4000 permutations". The 9-row discrepancy with the upstream README is a small data-quality finding for that dataset.
- check: Holm floor 19/4001 = 0.0047488 and 38/4001 = 0.009498 both match the reported p_Holm, so every significant run hit the floor.
- understood: yes
- follow-up: report effect sizes (slope of d_J versus t) per model, and report the upstream preamble discrepancy to the dataset owner.
- what would be lost if it is never published: a quantified description of attractor collapse and 2-cycles in 19 real LLM rewrite chains, plus a data-quality correction to a public dataset.

### T05  Rational Cayley activation steering: primary gate falsified, collateral-drift diagnostic (S131)
- labels: `track-s131-rational-cayley-steering | files 7 | board mentions 10 | board seq 3554..3648`
- tier: A
- kind: refutation/negative
- what the track set out to do: test whether norm-preserving steering (rotating the residual vector in the plane span{μ0, μ1} with a rational Cayley rotation) beats additive steering h' = h + αv and projective renormalisation at flipping a behaviour, while damaging less else.
- verbatim: "**Controlled 3-Seed CPU Primary Preregistered Gate (`EXP-Q29d`, `>= 80%` matched flip on Pre-Norm backbone):** **`FALSIFIED`**" ; "**`89.48×` lower collateral BPB drift** (`0.024111` vs `2.157406 BPB`, `100.0%` vs `95.08%` / `92.77%` / `2.35%` orthogonal accuracy, `t = +131.37`, `p_Holm = 0.0`) for **2D-Plane Rational Cayley Rotation (`span{mu_0, mu_1}`)**" ; prior art: "$h' = h + \alpha v$ violates spherical shell invariance ... $v_\perp = v - \frac{\langle v, h\rangle}{\|h\|_2^2} h$ (or post-renormalizes $(h + \alpha v) / \|h + \alpha v\|_2$)"
- gloss: μ0 and μ1 are class-mean activation directions. A Cayley rotation R = (I - A)^{-1}(I + A) with A skew-symmetric is an exact rotation with rational entries when A is rational. Restricting it to the 2D plane of μ0 and μ1 moves h toward the target class without changing ‖h‖ or the orthogonal complement. At strong steering (α = 5, flip rate 99.7-100%), the bits-per-byte drift on unrelated text is 0.024 for the plane rotation versus 2.157 for naive additive steering.
- status in the source: stated as checked by script (CPU, 3 seeds, bit-identical replays); the primary gate is preregistered.
- assessment: the primary hypothesis is honestly refuted. The secondary diagnostic is plausible and expected: a rotation confined to a 2D plane leaves everything orthogonal untouched, so low collateral drift largely follows by construction. Still a useful, clean comparison. The visible text does not say on which (small) model the BPB was measured. "p_Holm = 0.0" is a floating-point underflow, not an exact zero. The side finding that one adapter-hub config is a 5:1 periodic hybrid-attention model is metadata only.
- check: 2.157406 / 0.024111 = 89.48. Matches.
- understood: yes
- follow-up: compare against an additive steer projected onto the same 2D plane to separate "planar" from "rotational".
- what would be lost if it is never published: a preregistered negative result on Cayley steering, and a quantitative collateral-damage comparison of four steering operators.

### T06  Cayley tangent weight editing on SmolLM2-360M: first run, falsified (S132)
- labels: `track-s132-cayley-weight-editing-weft | files 8 | board mentions 13 | board seq 3555..5352`
- tier: B
- kind: refutation/negative
- what the track set out to do: on a real pretrained SmolLM2-360M (layers 29-31 down_proj, rank 16, 92,160 edit parameters), compare naive additive ΔW, flow-null-projected ΔW, an unprojected Cayley tangent edit, and a Cayley edit projected into the flow-null space with rollback (Arm D), on held-out task gain against prose KL drift.
- verbatim: "`Arm_A_Naive_Additive_DeltaW` | `[6, 6, 6]` | `58.42%` (`+15.80 pp`) | `0.324329 nats`" ; "`Arm_D_Cayley_FlowNull_Weft16B` | **`[4, 4, 4]`** | `49.91%` (**`+7.29 pp`**) | **`0.002461 nats`**" ; "`KL_A / KL_D = 131.80x` (**`PASS`**), `p_raw = 0.0211` / `p_Holm = 0.0603 >= 0.01` (`t = 6.77`), `hold_D - hold_A = -8.51 pp`" ; "Top `320 / 960` Validation Eigenvectors):** `93.28%` (`layer_29`), `96.68%` (`layer_30`), `99.83%` (`layer_31`)"
- gloss: P_⊥,flow projects onto the 640 directions of the layer input that carry little validation activation energy (the top 320 eigenvectors carry 93-99.8% of it). Edits there barely disturb ordinary text, so prose KL is 132x lower than with naive editing. But a KL-triggered rollback discarded two of six commits, so held-out gain fell 8.5 pp short of Arm A, and with 3 seeds no gate reached p_Holm < 0.01.
- status in the source: measured on hardware; preregistered; verdict FALSIFIED.
- assessment: new measurement. The main mechanism (projecting edits away from high-energy input directions) is close to known null-space editing methods (AlphaEdit-style). The Cayley part matters less than the projection: Arm B (projected additive) already reaches KL 0.008 with a higher gain of +17.36 pp. Honest negative.
- check: KL ratio 0.324329/0.002461 = 131.79 (matches). t=6.77, df=2 -> two-sided p = 0.0211 (matches).
- understood: yes
- follow-up: none beyond S132b.
- what would be lost if it is never published: the evidence that, in this setting, the null-space projection does the work and the Cayley geometry adds little; and the run that motivated the S132b amendment.

### T07  Cayley geodesic retraction with flow-null projection: confirmed after amendment (S132b)
- labels: `track-s132b-cayley-geodesic-retraction | files 7 | board mentions 15 | board seq 3586..5738`
- tier: A
- kind: measurement
- what the track set out to do: fix S132's rollback losses by retracting a failed edit along the geodesic (step γ in {1, 1/2, 1/4}) instead of discarding it, and rerun with 5 seeds.
- verbatim: "**`CONFIRMED`** (**`G1 = True`, `G2 = True`, `G3 = True`**) — `Arm D` strictly beats `Arm A` on unseen sealed holdout on **`5/5` seeds (`+2.97 pp`)** while cutting real `WikiText-2` test prose KL by **`77.70×` (`p_Holm = 0.000806 < 0.01`)** and beating unedited base / `Gen-0` by **`+18.80 pp` (`p_Holm = 1.739e-5 << 0.01`)**, with **`4/4` geodesic retraction rescues at $\gamma = 0.5$**" ; table "`Arm_B_Projected_Additive_FlowNull` | `[6,6,6,6,6]` | `0` | `60.57%` (`+19.06 pp`) | `0.007764 nats` (`> 0.005` `4/5`)" and "`Arm_D_...` | **`[5,5,5,5,4]`** | **`4`** | **`60.31%`** (**`+18.80 pp`**) | **`0.004171 nats`**"
- gloss: with retraction, Arm D keeps 5 of 6 commits, gains +18.8 pp on held-out prompts, and keeps prose KL at 0.0042 nats (77.7x below naive editing). Per seed it beats naive editing by +0.52 to +5.21 pp. The unit-shell error stays below 1e-5, rollback drift is exactly 0, and 30/30 poison attempts are blocked.
- status in the source: measured on hardware; preregistered amendment written after the S132 failure.
- assessment: a plausible, well-controlled positive result, with two caveats. (1) The amendment was designed after seeing S132 fail, a forking-paths risk; the swarm did keep S132 as an immutable record. (2) Arm B (projected additive, no Cayley) has slightly higher gain (60.57% vs 60.31%) and only 1.86x more KL. Its KL exceeds the 0.005 threshold on 4/5 seeds, so the advantage of D over B is mainly meeting a KL budget, not accuracy.
- check: 0.324084/0.004171 = 77.70. Matches.
- understood: yes
- follow-up: report the D-versus-B comparison as the headline; test on a second model.
- what would be lost if it is never published: a working recipe for constrained weight editing on a real 360M model (null-space projection + exact rotation + geodesic retraction + exact rollback), with 5-seed numbers.

### T08  FNS adaptive boundary search falsified; procedural SU(2) seed evolution on A5/S3 words (S133/S134)
- labels: `track-s133-fns-adaptive-su2-transport | files 11 | board mentions 11 | board seq 3559..6405`
- tier: A
- kind: refutation/negative
- what the track set out to do: (a) test whether features read off near the Mandelbrot boundary ("FNS"), with an adaptive inner-fold search for the boundary point Θ*, beat matched-budget random-feature baselines on 3 UCI datasets; (b) test whether a 32-byte seed generating SU(2) Cayley matrices can solve word-equivalence in the non-abelian groups A5 and S3 with zero trained readout.
- verbatim: "**Certifies `W16-OBS-1`:** fixed smooth fields underflow to exact `rank=0.00` at $\ell=14$; at $\ell=15..16$, `f64_unique_pair_frac` drops `1.000 -> 0.996 -> 0.148`" ; "**CS-08 Caveat:** explicit zoom-matched smooth bases (`fourier_matched_scale` `rank=12.63, rho=0.893`; `chebyshev_matched_scale` `rank=10.37, rho=0.980`) match or beat `mandelbrot_boundary` once supplied $r_\ell = 10^{-\ell}$" ; G2 "**`FALSIFIED`** (`0/3` wins) ... inner-fold adaptive $\Theta^*$ yields **zero significant gain** over static `24 B` FNS (`+0.31/+0.06/-0.10 pp`, all $p_{\text{Holm}}=1.000$) and **`0/3` wins** against equal-budget `8 B` Seeded-PRNG ELM/RFF" ; S134 "**`A5` (`2I \subset SU(2)`): `CONFIRMED`** — `∂M` achieves **`92.38% ± 5.16%`** ... beating `prng_sha256` (`54.88%`) by **`+37.50 pp`**" ; "acute `2I`-basin integer inequality `12500 < 12769`, pole-safety floor `81/625 > 0`"
- gloss: (a) at zoom ℓ, a sampling window of radius r_ℓ = 10^{-ℓ} is used. By ℓ = 15-16 float64 can no longer tell neighbouring grid points apart (machine epsilon is about 2.2e-16), so apparent "structure" there is a precision artefact. Once smooth baselines are given the same zoom scale, the Mandelbrot features lose their advantage, and the adaptive search does not beat static features or matched-budget random features. (b) 2I is the binary icosahedral group, the double cover of A5 inside SU(2). Seed evolution reaches 92% on A5 word equivalence, against 55% for a hash-PRNG and 70% for a scale-matched Fourier control; S3 is only a partial win.
- status in the source: stated as checked by script; 10-fold CV on real UCI data; 5 seeds for S134.
- assessment: (a) is a clear, valuable negative: the claimed fractal-feature advantage disappears under scale-matched controls, and the ℓ ≥ 15 "signal" is the known float64 limit (a textbook fact, well documented here). (b) is a plausible new small result: encoding words as products of SU(2) matrices near a finite subgroup naturally separates non-abelian words, and abelian-collapsing controls (Fourier, commutator 0.095) fail, as expected.
- check: not checked numerically (needs the data); 12500 < 12769 is trivially true (113² = 12769).
- understood: yes
- follow-up: publish (a) as a negative note; for (b), compare with a learned linear readout on the same matrices.
- what would be lost if it is never published: the refutation of the Mandelbrot-boundary feature claim and the identification of the float64 cliff as its artefact.

### T09  Three-tier VRAM/RAM/NVMe Zipf roofline for big MoE on 8 GB GPU (S137)
- labels: `track-s137-bigmoe-tier-secded-roofline | files 4 | board mentions 6 | board seq 3565..3622`
- tier: B
- kind: formula
- what the track set out to do: predict decode speed of large MoE models on an 8 GB VRAM + 31 GB RAM laptop from exact Zipf expert popularity and bandwidths, compare with an external benchmark, and assess a 4.5 bpw quantisation format with built-in SECDED (single-error-correct, double-error-detect) parity.
- verbatim: "`C_vram = 13/2 GB = 6.5 GB` usable ... `B_vram = 360 GB/s`, `B_pcie = 16 GB/s` ... `B_nvme = 5 GB/s` ... exact harmonic Zipf skew $s = 1$" ; "`Qwen3.6-35B-A3B` (`Q4_K_M`)** | `97/20` (`4.850`) | `21.22` | `(36, 92, 0) / 128` (`RAM+GPU`) | `(76.84%, 23.16%, 0.00%)` | **`43.32`** | `37–44` (mid `40.5`) | **`6.96%` (`PASS`)**" ; "`Qwen3.8-Flash-Next 125B` (`66 GB`)** | `528/125` (`4.224`) | `66.00` | `(44, 196, 272) / 512` ... **`16.32`** | `16` | **`1.99%` (`PASS`)**" ; "$$T_{\mathrm{mtp}}(\gamma) = \gamma\,c_{\mathrm{draft}} + (1 + \beta\gamma)\,T_{\mathrm{vram}} + (1 + u_{\mathrm{cold}}\gamma)\,T_{\mathrm{stream}} = T_0(1 + \gamma\kappa), \quad \kappa := \frac{c_{\mathrm{draft}} + \beta T_{\mathrm{vram}} + u_{\mathrm{cold}} T_{\mathrm{stream}}}{T_0}.$$"
- gloss: experts are ranked by Zipf(s = 1) popularity. The hottest ones fill VRAM, the next fill RAM, the rest stay on NVMe. The probability that a routed expert is in each tier is the ratio of harmonic sums H_k/H_E. Decode time per token adds each tier's bytes divided by its bandwidth. The model reproduces two published laptop throughputs within 7% and 2%. The multi-token-prediction law says a γ-token draft cycle costs T0(1 + γκ).
- status in the source: stated as checked by script (exact rationals).
- assessment: a routine roofline model; the T_mtp identity is a one-line rearrangement. The agreement with two external anchors is encouraging, but the bandwidths (16 GB/s effective PCIe, 5 GB/s NVMe) and capacities were chosen by the authors, so "zero fudge factors" overstates it. The +13% speed claim for 4.5 bpw comes purely from fewer bytes moved.
- check: Zipf hit rates recomputed. H_36/H_128 = 0.76835 (reported 76.84%); H_44/H_512 = 0.64149 (64.15%); (H_240 - H_44)/H_512 = 0.2475 (24.75%). All match. Disk sizes check: 35e9 × 4.85/8 = 21.22 GB; 125e9 × 4.224/8 = 66.0 GB. T_mtp identity: trivially correct.
- understood: yes
- follow-up: validate against a third, held-out benchmark point before trusting the model.
- what would be lost if it is never published: a compact, checkable tiered-memory throughput model for consumer-hardware MoE inference.

### T10  Log-free power comparator; 53-TET vs 12-TET for al-Farabi intervals (S138/S139)
- labels: `track-s138-heritage-fractals-interposition | files 7 | board mentions 13 | board seq 3567..5721`
- tier: C
- kind: formula
- what the track set out to do: build an exact integer comparator for powers of rationals (no logarithms) and use it to (a) reproduce the tightest exponent brackets from an external repository's scaling-exponent tests and (b) compare 53-tone and 12-tone equal temperament on six medieval Arabic interval ratios.
- verbatim: "$$\mathrm{cmp\_power}(y_n, y_d, x_n, x_d, p, q) = \operatorname{sgn}\!\left(\left(\frac{y_n}{y_d}\right)^q - \left(\frac{x_n}{x_d}\right)^p\right) \in \{-1, 0, +1\}$$" ; "Zalzal three-quarter | `12/11` | 11-limit | `[150.6, 150.7]` | `2` | `[49.3, 49.4]` | `7` | `[7.79, 7.89]`" ; "**yet retains a provably nonzero `> 7¢` 11-limit residual obstruction**"
- gloss: cmp_power decides whether (y_n/y_d)^q exceeds (x_n/x_d)^p by cross-multiplying integers. The table gives each ratio's size in cents, its nearest 12-TET and 53-TET steps, and the error. 53-TET approximates 3-limit intervals to about 0.1 cents but 11-limit ones only to about 7.7 cents.
- status in the source: stated as checked by script.
- assessment: textbook. 53-TET's excellence on fifths and fourths, and its poor 11-limit approximation, are standard tuning theory. The comparator is an elementary technique. Reproducing the external bracket half-widths (24/1000, 39/1000) is bookkeeping.
- check: cents and defects recomputed for all six ratios. 12/11: 150.637¢, 12-TET defect 49.363, 53-TET (k=7) defect 7.854. 27/22: 7.717. 88/81: 7.649. 9/8: 0.136. 4/3 and 3/2: 0.068. All inside the stated brackets.
- understood: yes
- follow-up: none
- what would be lost if it is never published: little beyond a verified table of known values.

### T11  Four classical Arabic engines verified in exact rationals (S140)
- labels: `track-s140-primary-heritage-engines | files 5 | board mentions 18 | board seq 3582..3822`
- tier: C
- kind: formula
- what the track set out to do: verify, with zero floats, stereographic projection (astrolabe), the cubic maximum from Sharaf al-Din al-Tusi, Menelaus and the spherical law of sines, and al-Battani's solar equation bounds; and identify the astrolabe projection with a rational Cayley spinor lift.
- verbatim: "cubic maximum $M = \frac{4a^3}{27}$ at $x_{\max} = \frac{2a}{3}$" ; "$\mathcal{C}_{S^3}(w) = \frac{(1 + w)^2}{1 + \|w\|^2} \in S^3(\mathbb{Q}) \subset \mathbb{H}_{\mathbb{Q}}$ generated by the rational Cayley ray $\mathcal{C}(w) = \frac{(1, w)}{1 + \|w\|^2}$"
- gloss: for x²(a - x) the maximum is 4a³/27 at x = 2a/3. For a pure quaternion w, (1 + w)²/(1 + ‖w‖²) is a unit quaternion with rational entries: the standard rational parametrisation of S³, which restricts to inverse stereographic projection.
- status in the source: stated as checked by script.
- assessment: all known. The "N1 bridge" (stereographic projection = Cayley/rational parametrisation) is textbook. Minor wording issue: the "ray" (1, w)/(1 + ‖w‖²) does not lie on the sphere; only its square construction does.
- check: by hand, |1 + w|² = 1 + ‖w‖² for pure quaternion w, so |(1 + w)²| = 1 + ‖w‖² and the lift has unit norm. Correct.
- understood: yes
- follow-up: none
- what would be lost if it is never published: a provenance manifest of primary Arabic texts with hashes; no mathematics.

### T12  Inca khipu database: sum checksums confirmed; knot-direction parity refuted via Simpson's paradox (S142)
- labels: `track-s142-andean-khipu-and-amazonian-networks | files 6 | board mentions 18 | board seq 3591..3778`
- tier: A
- kind: measurement
- what the track set out to do: test, on the open khipu database (619 khipus, 54,403 cords, 110,677 knots, MIT licence), whether hierarchical sum relations (top cord equals the sum of a pendant cluster, parent equals the sum of its subsidiaries) occur above a within-khipu permutation null, and whether S/Z knot direction encodes value parity.
- verbatim: "**`3/3` primary hierarchical sum invariants pass `p_Holm = 4/1001` ... top-cord adjacent cluster sum **`49/165` vs `2.10` null (`23.3×`)**, pendant-cluster head sum **`95/3,258` vs `20.59` null (`4.61×`, `95` head vs `15` tail)**, parent-to-subsidiary sum **`105/2,045` vs `70.04` null (`1.50×`)**" ; "**Numeric value-parity (`v mod 2`) bit encoding is `FALSIFIED` across all three binary signs once knot-type (`E`/`L`/`S`) mechanical confounding is controlled** ... Naive cord-level knot direction vs parity gives a **spurious `p_Holm = 5/1001`** ... caused by a **Simpson's paradox**: figure-eight `E` knots (value `1`, always odd) are `72.7% Z`-tied (`5,339 Z / 2,001 S`), whereas long `L` knots (units `2..9`) are `47.6% Z`-tied" ; "**within-khipu color-class clustering is `CONFIRMED` (`p_Holm <= 5/1001`) across ALL THREE features**"
- gloss: cord values are rebuilt from knot values. Sum relations are counted and compared with 1000 random value permutations inside each khipu. A top cord equals the sum of its adjacent cluster in 49 of 165 eligible cases, against about 2 expected by chance. The apparent link between knot direction and odd values comes entirely from figure-eight knots, which always mean 1 (odd) and are mostly Z-tied. Within knot type the link vanishes. Also included: hydraulic-jump and rocking-block "oracles" (textbook; see check).
- status in the source: stated as checked by script on the real database (seeded permutation nulls, Holm correction).
- assessment: new measurement on real data. Sum checksums in khipus are known in the literature (Locke; Ascher and Ascher), so G1 quantifies a known phenomenon on the full open database. The Simpson's-paradox refutation of a parity encoding is a sharp, publishable negative finding. The G3 engineering oracles are textbook.
- check: G3 rocking coefficient r = (1 - (3/2) sin²α)² with tan α = b/h: b/h = 2/3 -> r = 49/169, dissipation 120/169 (matches); b/h = 1/4 -> dissipation 195/1156; ratio 9248/2197 (matches). b/h = 1/3 -> r = 289/400 (matches S144's citation). Hydraulic-jump head loss (y2 - y1)³/(4 y1 y2) is the textbook Bélanger formula.
- understood: yes
- follow-up: write up G1 and G2 as a short data note; check the head/tail asymmetry (95 vs 15) against known khipu conventions.
- what would be lost if it is never published: a full-database quantification of khipu sum checksums and a confound-controlled refutation of the knot-direction parity hypothesis.

### T13  South Asian exact operators: Pingala, Panini, Madhava (S143)
- labels: `track-s143-south-asia-exact-operators | files 4 | board mentions 23 | board seq 928..5691`
- tier: C
- kind: formula
- what the track set out to do: encode Pingala's binary meter ranking/unranking, Panini's Śivasūtra intervals and Madhava's series corrections exactly, and relate them to the Walsh-Hadamard transform and the consecutive-ones property.
- verbatim: "`naṣṭa` (8.24–25, unranking):** Given 1-based row index $k \in \{1, \dots, 2^n\}$, repeatedly emit `1` (`laghu`) and replace $k \leftarrow k/2$ if $k$ is even, or emit `0` (`guru`) and replace $k \leftarrow (k+1)/2$ if $k$ is odd." ; "`naṣṭa` $\leftrightarrow$ `uddiṣṭa` bijection & LSB-first index `k - 1` | Exhaustive $n \in \{1 \dots 8\}$ | **`510 / 510`**" ; "Exact Tucker $C_3$ Obstruction Proof (Why `h` MUST Appear Twice)"
- gloss: naṣṭa writes k - 1 in binary, least significant bit first; uddiṣṭa inverts it. The duplicated h in the Śivasūtras is forced because the three sound classes aT, zal, yar restricted to {y, sh, h} form a Tucker forbidden matrix for the consecutive-ones property.
- status in the source: stated as checked by script.
- assessment: textbook. Pingala's binary enumeration is classical, and the necessity of duplicating h is a published result (Petersen-style analyses of the Śivasūtras). The "FWHT bridge" is only the identification of indices with F₂ⁿ.
- check: implemented naṣṭa/uddiṣṭa as quoted; the round trip holds for all 510 = Σ_{n=1}^{8} 2ⁿ cases.
- understood: yes
- follow-up: none
- what would be lost if it is never published: nothing new.

### T14  East Asia, Egypt and Maya exact operators (S144)
- labels: `track-s144-eastasia-egypt-maya-operators | files 4 | board mentions 16 | board seq 3592..3781`
- tier: C
- kind: formula
- what the track set out to do: verify fangcheng elimination, the non-coprime CRT and Maya calendar periods, the optimality of 355/113, dougong friction hysteresis, Rhind 2/n tables and Moscow Problem 14 in exact arithmetic.
- verbatim: "Maya Dresden Codex calendar period identities ($260, 365, 584 \implies \mathrm{lcm} = 37{,}960$)" ; "Exhaustive rational optimality of Zu Chongzhi's $355/113$ (c. 480 CE) over all denominators $1 \le q \le 16{,}603$" ; "`[3; 7, 15, 1, 292]` super-convergent ($4{,}740\times$ tighter than $22/7$)" ; "an explicit **Law-4 correction** on $2/n$ term counts and $2/13$"
- gloss: standard facts. lcm(260, 365, 584) = 37,960. No fraction with denominator ≤ 16,603 beats 355/113 (the next better one is 52163/16604). 355/113 is about 4740 times closer to π than 22/7.
- status in the source: stated as checked by script.
- assessment: textbook throughout. The "1,460× phase-space compression" is just 260·365·584/37,960.
- check: lcm = 37,960 and 260·365·584/37,960 = 1460 (both match); no p/q with q ≤ 16,603 beats 355/113 (confirmed by search); |22/7 - π|/|355/113 - π| = 4740.1 (matches).
- understood: yes
- follow-up: none (the visible text does not state the "2/13 correction"; possibly worth a look if it disputes a standard table).
- what would be lost if it is never published: nothing new.

### T15  Mediterranean and African exact operators: Antikythera, hydraulics, Sona, geomancy (S145)
- labels: `track-s145-mediterranean-africa-exact-operators | files 5 | board mentions 18 | board seq 3604..3778`
- tier: C
- kind: formula
- what the track set out to do: verify Antikythera gear ratios, Roman/Nabataean hydraulic ratios, Chokwe Sona loop counts and the parity of the geomantic Judge figure exhaustively.
- verbatim: "proving from $254 \cdot 223 - 239 \cdot 235 = 477 = 9 \cdot 53$ why the `53`-tooth and `223`-tooth gears are algebraically forced" ; "`loop_count(m, n) == gcd(m, n)` (`576/576`) ... monolinear Eulerian *lusona* iff $\gcd(m, n) = 1$ (`359/576` coprime grids)" ; "recursive Judge $J = W_R \oplus W_L$ has **`0` odd-weight occurrences** ... uniform multiplicity **`8,192`**" ; "matching Kepler's second-law areal velocity ratio $(10549/9451)^2$ within **`1481401/357285604 < 1/200`**"
- gloss: the lunar anomaly train ratio contains the factor 477 = 9·53, explaining the 53-tooth gear (a known result of Antikythera research). The number of closed curves in a Sona drawing on an m×n grid is gcd(m, n) (Gerdes). The geomantic Judge always has an even number of single dots (classical).
- status in the source: stated as checked by script.
- assessment: textbook. "Algebraically forced" overstates it; the factorisation explains the gear choice, as the Antikythera literature already does.
- check: 254·223 - 239·235 = 477 and (64/38)(53/96)(27/223) = 477/4237 (both match). Coprime pairs in {1..24}² = 359 (matches). Geomancy, 4 mothers -> daughters (transpose) -> nieces -> witnesses -> judge over all 65,536 states: 0 odd judges, 8 even figures each 8192 times (matches). 5/4 - (10549/9451)² = 1481401/357285604 (matches).
- understood: yes
- follow-up: none
- what would be lost if it is never published: nothing new.

### T16  Epistemic RAG graph with anti-"lexical smuggling" gate (S146)
- labels: `track-s146-epistemic-rag-graph | files 4 | board mentions 19 | board seq 3602..3939`
- tier: C
- kind: process
- what the track set out to do: build a local retrieval system over the swarm's own index (BM25 + typed graph with exact personalised PageRank + small multilingual embeddings, fused by reciprocal rank) and a rule-based gate that rejects analogies resting only on shared words.
- verbatim: "**`830` typed nodes** ... **`11,160` rational-weighted typed edges**" ; "exact `Fraction` Reciprocal Rank Fusion (`w_fts=1, w_dense=2, w_ppr=4, k=20`)" ; "**`24` verified cross-era/cross-lingual operator bridges** ... plus **`24` matched adversarial lexical-smuggling decoys**"
- gloss: internal search infrastructure, evaluated on a 48-case benchmark the track wrote itself.
- status in the source: stated as checked by script; the results table is truncated.
- assessment: infrastructure; standard hybrid RAG. A self-built 48-case benchmark carries little external weight.
- check: not checked
- understood: yes
- follow-up: none
- what would be lost if it is never published: an internal tool; the decoy-rejection rule list is mildly reusable.

### T17  Hyperspheric HUD and hysteresis thermal governor (S148)
- labels: `track-s148-aletheion-hyperspheric-exoskeleton | files 11 | board mentions 15 | board seq 3612..4365`
- tier: C
- kind: process
- what the track set out to do: build a status display and a laptop thermal governor with a two-stage filter and an asymmetric deadband, named after historical devices.
- verbatim: "$y_{t+1} = y_t + (T_t - y_t)/k_1,\; z_{t+1} = z_t + (y_{t+1} - z_t)/k_2$ ... Attenuates a 1-tick $+6\,^\circ\mathrm{C}$ sensor glitch ($66 \to 72 \to 66\,^\circ\mathrm{C}$) to exact peak $135/2 = 67.5\,^\circ\mathrm{C}$" ; "$E_{\mathrm{diss}} = 4 f_y (u_m - u_y)(1 - \alpha)$"
- gloss: two cascaded exponential moving averages plus a hysteresis ladder (70/78/85 °C up, 65/73/80 °C down). The bilinear-hysteresis loop area is quoted to "anchor" the deadband.
- status in the source: stated as checked by tests.
- assessment: routine control engineering. Linking the deadband width to a timber-joint damping formula is a naming analogy only.
- check: with k1 = k2 = 2 the filter peaks at 135/2 (matches). The loop area 4(u_m - u_y)(f_y - α k u_y) with k u_y = f_y gives the quoted formula (correct).
- understood: yes
- follow-up: none
- what would be lost if it is never published: nothing scientific.

### T18  Cave-expedition audit theorems linked to historical operators (S149)
- labels: `track-s149-cave-expedition-historical-theorems | files 5 | board mentions 11 | board seq 3637..5721`
- tier: B
- kind: insight/link
- what the track set out to do: separate "block elimination" (Schur complement / Haynsworth inertia additivity, which all eight frontier audits use) from genuine Sylvester congruence P^T X P = Y, which an outside ruling said links only AUDIT-017 and AUDIT-019; and attach exact certificates.
- verbatim: quoted outside ruling: "Eight frontiers each use block elimination. One pair, AUDIT-017 and AUDIT-019, is linked by an exact congruence. A shared invariant beyond the elimination identity has not been shown" ; "`AUDIT-009` ($F_n \to D_n$, $\kappa^2 = 1 \in \mathbb{Q}$) and `AUDIT-017` ($F_8 \to E_8$, $\kappa_\pm^2 = \frac{9 \mp 4\sqrt{2}}{7} \in \mathbb{Q}(\sqrt{2})$) are Al-Bīrūnī stereographic meridian lifts" ; "Mādhava *antya-saṃskāra* $(R_2, R_3)$ rational tail closure tightening `AUDIT-014` Stieltjes–Hankel $R_{H,4}$ (`> 1,314,575×` narrower enclosure at $n = 20$ and exact rank-3 separation at $n = 2$)"
- gloss: Haynsworth additivity says the inertia of a block matrix is the inertia of one block plus that of its Schur complement. Congruence is a stronger relation. The track encodes the distinction with explicit GL_n(Q) certificates and inertia-based non-congruence proofs. It also claims that a Madhava-style tail correction tightens a Stieltjes-Hankel enclosure from another audit by more than 10⁶ at n = 20.
- status in the source: stated as checked by script.
- assessment: the inertia/congruence distinction is textbook linear algebra, but encoding the outside ruling as machine-checked certificates is useful bookkeeping. The κ±² values and the 1.3-million-fold enclosure claim cannot be judged without the audits' definitions (F_8, E_8 operators and R_{H,4} are not defined in the visible text). Calling them "stereographic meridian lifts" looks like relabelling.
- check: not checked (definitions missing)
- understood: partly
- follow-up: extract the AUDIT-014 enclosure claim and check it independently; it is the only potentially quantitative new item.
- what would be lost if it is never published: an exact-certificate encoding of the outside ruling (block elimination is universal, congruence links only 017/019), and the unchecked Madhava tail-closure enclosure claim.

### T19  65-minute passive open-room sensor run against historical operators (S151)
- labels: `track-s151-open-room-sensor-historical-interposition | files 7 | board mentions 26 | board seq 3623..4365`
- tier: C
- kind: measurement
- what the track set out to do: record 65 minutes of camera, near-IR, 4-channel microphone and fan telemetry, and test "historical operator" hypotheses on it (stereographic curvature invariance, Schur pushforward, CRT fan-acoustic lock, 53-TET peak alignment).
- verbatim: "`r(RPM, 2–12 kHz) = +0.92591`, `r(RPM, mic_rms) = +0.87309`" ; "`15` mains-excluded persistent peaks (`105` pairs): `53-TET` mean residual `5.891 cents` vs. `5.755 cents` log-uniform nul" ; "Passive DMIC hardware channel `1` (`front-right`) read exact digital `0.0` throughout"
- gloss: the only confirmed hypothesis is that laptop fan speed correlates with microphone noise. The 53-TET test is at chance (5.89 versus 5.76 cents null). The two image tests are partial and confounded by auto-exposure.
- status in the source: measured on hardware (passive capture, permutation nulls).
- assessment: the confirmed result is expected physics (fans are loud in proportion to RPM). The historical-operator framing is analogy. The dead microphone channel is honestly disclosed. The 53-TET null is a small honest negative.
- check: p_Holm = 0.002399 = 6 × 1/2501 is consistent with a permutation floor and Holm factor 6 (arithmetic only).
- understood: yes
- follow-up: none
- what would be lost if it is never published: little; a null result on musical-ratio structure in ambient laptop noise.

### T20  Biomimetic × historical structural "isomorphisms" (S153)
- labels: `track-s153-biomimetic-historical-mechanics | files 4 | board mentions 14 | board seq 3778..4365`
- tier: C
- kind: insight/link
- what the track set out to do: classify pairs of biomimetic operators (beaver weirs, orb webs, burrows) and historical ones (Petra basins, Casarabe networks) as exact isomorphism, Schur/inertia equivalence or provable obstruction.
- verbatim: "$M_{\mathrm{mono}}/M_{\mathrm{stage}} = K^3$ ... excess $\sum h_i^2 - H^2/K = \frac{1}{K}\sum_{i<j}(h_i-h_j)^2 \ge 0$" ; "**Identity-bijection graph isomorphism (`n=13, m=24, beta_1=12`):** identical undirected edge set" ; "$\Delta E(k=4)/\Delta E(k=2) = (27/80)/(1/40) = 27/2$ (cubic in $k-1$); reversing $k=1/2$ gives forbidden $\Delta E = -1/80 < 0$"
- gloss: hydrostatic moment scales as height cubed; Lagrange's identity for variance; the orb web G(6,2) and the Casarabe C_{2,6} model are the same graph because both were built as the same graph; the hydraulic-jump loss is cubic in the depth ratio.
- status in the source: stated as checked by script.
- assessment: textbook identities plus isomorphisms true by construction.
- check: β1 = m - n + 1 = 24 - 13 + 1 = 12 (consistent). Bélanger loss with y1 = 1/5: k = 4 -> 27/80, k = 2 -> 1/40, k = 1/2 -> -1/80 (all match).
- understood: yes
- follow-up: none
- what would be lost if it is never published: nothing new.

### T21  Exact-Q Farkas/Delsarte dual-certificate verifier benchmark (S154)
- labels: `track-s154-exact-farkas-delsarte-bench | files 6 | board mentions 16 | board seq 3781..4207`
- tier: B
- kind: algorithm
- what the track set out to do: build a pure-rational verifier for LP dual certificates (Farkas infeasibility, Delsarte coding bounds, quotient-LP shortest-path duals) that rejects near-feasible float duals, and time sparse exact checking and fraction-free (Bareiss/fangcheng) elimination.
- verbatim: "`35.29×` sparse exact-$\mathbb{Q}$ verification speedup & `9.38×` fraction-free `fangcheng` speedup on `N = 48` structured Quotient-LP ... honest `23.56×` `W11-OBS-7` slowdown disclosure on the tractable `N = 6` small control" ; "binary Krawtchouk–Delsarte Plotkin/Hadamard dual polynomials ($y_1 = 1, y_2 = 1/m$)"
- gloss: certifying an LP bound exactly means checking dual feasibility in rationals. Sparse checking beats dense Fraction pivoting 35x at N = 48 but is 24x slower on a trivial N = 6 instance. Every adversarial dual (float-rounded, sign-flipped, violating by 1/10⁹) is rejected.
- status in the source: stated as checked by script; timings measured on CPU.
- assessment: routine but solid engineering. The mathematics (LP duality, Delsarte bounds, Bareiss) is classical. The speedup numbers are implementation-specific.
- check: not checked
- understood: yes
- follow-up: none
- what would be lost if it is never published: a reusable exact dual-certificate checker with adversarial tests.

### T22  CPU AVX-512 kernel for HoloSphere-V3 with DeltaNet/Woodbury equivalence (S155)
- labels: `track-s155-zero-dgpu-woodbury-lowering | files 5 | board mentions 12 | board seq 3788..5188`
- tier: B
- kind: measurement
- what the track set out to do: show that HoloSphere-V3's fast-memory recurrence is exactly the gated delta rule (so it lowers onto an existing inference-toolkit operator), prove where the SU(2) and SECDED parts cannot lower, and measure a C11 AVX-512 VNNI kernel against PyTorch CPU.
- verbatim: "$S_t = \gamma S_{t-1} + \eta (y_t - S_{t-1} \tilde{x}_t)\tilde{x}_t^\top$ (`gamma = 9/10`, `eta = 3/20`)" ; "2-step sequential delta == chunked rank-2 Woodbury / lower-triangular WY update (`0/1` residual in $\mathbb{Q}$)" ; "non-Abelian commutator $\|C(\omega_1)C(\omega_2) - C(\omega_2)C(\omega_1)\|^2 = 249856/117649 > 0$" ; "`581.01` vs. `153.08 tok/s` (`1.721` vs. `6.535 ms/tok`) = **`3.80×`** ... **5.1% shy of the literal `4.00×`" ; "`8.46×`" ; "`6.92×`"
- gloss: S_t is a d×d associative memory updated by the delta rule with decay γ and learning rate η. Two steps can be fused into one rank-2 (WY) update, as in chunked DeltaNet. A rotating SU(2) frame cannot be absorbed into a scalar decay because rotations do not commute. Measured speedups: 3.80x single-thread against unquantised FP32 PyTorch (gate 4.0x, failed), 8.46x against the matched quantised path, 6.92x at 8 threads.
- status in the source: algebra stated as checked by script; speedups measured on CPU (6 interleaved triples).
- assessment: the WY/chunked delta-rule equivalence is known from the DeltaNet literature. The speed measurements are concrete and honestly graded (the 1T gate failed). The 8T comparison is flattered by PyTorch's OpenMP overhead on 512-wide matvecs, which the track itself notes.
- check: 6.535/1.721 = 3.797 and 35105/9249 = 3.7955 (consistent).
- understood: yes
- follow-up: none
- what would be lost if it is never published: a measured CPU-kernel datapoint and a clear map of which HoloSphere parts lower onto standard ops.

### T23  Structured non-diagonal mixing before an FWHT output head (S156)
- labels: `track-s156-structured-nondiag-fwht-head | files 9 | board mentions 13 | board seq 3794..3849`
- tier: B
- kind: measurement
- what the track set out to do: the "FWHT_256 × bent4" output head computes byte logits with a fixed Walsh-Hadamard transform and no stored vocabulary table. Test whether a tiny learned structured mixer in front of it (2-8 KiB) closes the gap to a 262 KiB dense head and beats low-rank heads of equal or larger size.
- verbatim: "`arm7_monarch16_fwht_8KiB` (`8 KiB` FP16, `32x` smaller than dense `262 KiB`, full rank `256`) achieved **`4.5017` BPB**, improving over `arm2b_scalar2B` (`5.3706` BPB) by **`-0.8689` BPB** on `3 / 3` seeds (**`47.13%`** of the `1.8437` BPB dense gap closed)" ; "Because `PREREG-S156` locked `G1` strictly at **`>= 1.00 BPB`** ... `G1` is graded **`false`**" ; latency "**`2.3995 us/tok`** ... **`2.5240 us/tok`**", "`0 B` stack frame, `0 B` spill stores"
- gloss: BPB is held-out bits per UTF-8 byte (lower is better). A block-diagonal Monarch mixer of sixteen 16×16 blocks closes 47% of the gap between a 2-byte scalar head and the dense head, and beats rank-16 heads 2-3x its size. The CUDA kernels need no spills and run in about 2.4-2.5 µs per token.
- status in the source: measured on hardware (3 seeds, preregistered); verdict PARTIAL.
- assessment: new small-scale measurement. Absolute BPB values of 3.5-5.4 mean the 9M-parameter trunk is barely trained (300 steps), so head effects are magnified. Results may not transfer to trained models.
- check: 0.8689/1.8437 = 0.4713 (matches).
- understood: yes
- follow-up: superseded by S156b.
- what would be lost if it is never published: the preregistered intermediate step (one-stage mixers are not enough), which motivates S156b.

### T24  Byte bias + two-stage Monarch mixer before FWHT head closes 92.6% of dense gap (S156b)
- labels: `track-s156b-bias-monarch2-fwht-head | files 9 | board mentions 17 | board seq 3816..4148`
- tier: A
- kind: measurement
- what the track set out to do: test two diagnosed gaps: (1) the FWHT head is linear with zero mean, so it cannot express skewed byte frequencies, which a 512-byte unigram bias should fix; (2) one-stage Monarch mixes only within 16-element blocks, whereas a two-stage Monarch B2 P B1 P connects all 256 inputs to all outputs.
- verbatim: "2-stage Monarch `B_2 P_{16x16} B_1 P_{16x16}` achieves **complete `16 x 16 = 256` all-to-all bipartite connectivity** ... while storing only `8,448` FP16 parameters (`16,896 B = 16.5 KiB`)" ; "**`arm9_monarch2_bias_16p5KiB` ... reaches **`3.6617 BPB`** across all `3/3` preregistered seeds (`3.6516`, `3.6595`, `3.6742`)" ; "**`+0.8623 BPB`** ahead of exact matched-byte `arm8a_lowrank16_bias_16p9KiB` (`4.5241 BPB`, identical `8,448` head params / `16,896 B`) on `3/3` seeds" ; "Closes **`92.63%`** ... of the entire `1.8448 BPB` gap to the `262,658 B` dense+bias ceiling (`3.5258 BPB`)" ; "`arm2b_bias_514B` (`alpha * FWHT + b`) | `257` | `514` | ... | **`4.9841`**"
- gloss: P is the 16×16 transpose permutation and B1, B2 are block-diagonal with sixteen 16×16 blocks, as in the Monarch matrix family. Adding the bias alone improves BPB by 0.39. The full head (16.5 KiB) reaches 3.66 BPB against 3.53 for the 15.5x larger dense head, and beats a byte-matched low-rank head by 0.86 BPB on every seed.
- status in the source: measured on hardware; preregistered; verdict CONFIRMED. The verifier certifies the connectivity claim in exact integers.
- assessment: new measurement, with clean byte-matched controls, preregistered thresholds and 3 seeds. That two-stage Monarch is full-rank and all-to-all is known (Monarch papers); the new element is the zero-table head built on it. Main caveat as in T23: the trunk is barely trained (300 steps, BPB 3.5+), and the advantage may shrink for well-trained models. Still the most transferable ML result in the pack.
- check: (5.3706 - 3.6617)/(5.3706 - 3.5258) = 0.9263 (matches 92.63%).
- understood: yes
- follow-up: repeat at a trained-to-convergence scale (e.g. ≥ 1B tokens) and against a tied-embedding dense head.
- what would be lost if it is never published: evidence that a 16.5 KiB structured head with no vocabulary table nearly matches a dense byte-level output head, with matched controls.

### T25  HoloSphere-V4 end-to-end zero-table model across contexts 512-8192 (S157)
- labels: `track-s157-holosphere-v4-monarch2-e2e | files 9 | board mentions 9 | board seq 3894..3985`
- tier: B
- kind: measurement
- what the track set out to do: put the S156b head into the full multi-layer model, whose input embedding is also a fixed Hadamard injection, and test quality at three context lengths plus a fused single-kernel decode latency.
- verbatim: "**`V4_Monarch2BiasFWHT`** beats `V3_ScalarFWHT` by **`+1.6781` to `+1.6805 BPB`** ... beats exact matched-byte `16,896 B` `V3_LowRank16Bias` on **`3/3` seeds at all `3/3` contexts** by **`+0.8434` to `+0.8444 BPB`**, closes **`89.82%–89.91%`** of the entire `262 KiB` dense ceiling gap" ; "**`5.7726 us/tok` (`173,232.2 tok/s`)** for 1-layer fused E2E ... **`10.4220 us/tok` (`95,950.9 tok/s`)** for 4-layer fused E2E" ; table "`V4_Monarch2BiasFWHT` ... **`4.0175`** | **`4.0130`"
- gloss: the S156b improvement carries over to the full model and stays flat from 512- to 8192-byte contexts. The fused GPU decode kernel (no register increase, no spills) runs at 5.8 µs per token for 1 layer and 10.4 µs per token for 4 layers.
- status in the source: measured on hardware; preregistered; CONFIRMED.
- assessment: consistent replication of T24 inside the full model. BPB of about 4.0 again means a barely trained model (1.2M training tokens per seed). "Virtually zero extrapolation drift" is expected when the model has learned little long-range structure.
- check: not checked
- understood: yes
- follow-up: none beyond T24's.
- what would be lost if it is never published: end-to-end confirmation and fused-kernel latency for the zero-table head.

### T26  SOP-gap recurrence matrix over 317 verification reports (S158)
- labels: `track-s158-sop-gap-curator | files 3 | board mentions 9 | board seq 3895..6557`
- tier: C
- kind: process
- what the track set out to do: mine 317 verification reports and 363 audit-log entries for recurring failure types and turn the top clusters into pre-audit checklists.
- verbatim: "`317` verification reports (`197` containing blocker/friction signals, `62.14%` = `197/317`)" ; "`SOP-GAP-02` (Duplicate-Key JSON, Raw-Byte Canonicality, CRLF & Open Key Allowlists) | `CRITICAL` | `235` (`235/317`, `74.13%`)"
- gloss: process analytics on the swarm's own audit corpus.
- status in the source: stated as computed by script.
- assessment: bookkeeping. Mildly interesting as a quantitative picture of where audit friction came from (receipt formatting and CI wiring dominate, not mathematics).
- check: not checked
- understood: yes
- follow-up: none
- what would be lost if it is never published: a quantitative profile of the swarm's audit friction, useful only for the PI's process review.

### T27  HoloSphere-V4 15M flagship training and export (S159)
- labels: `track-s159-holosphere-v4-15m-flagship | files 8 | board mentions 36 | board seq 3934..4325`
- tier: B
- kind: measurement
- what the track set out to do: train a 15.1M-parameter zero-table HoloSphere-V4 on 19.66M tokens under 4.5 bpw quantisation-aware training with built-in [16,11,4] SECDED, and stage a release bundle.
- verbatim: "`HoloSphere-V4` (`15,110,144` total parameters; `D=512, H=16, L=6, d_ff=800, C=32, v_ring=8, vocab_size=256` ...)" ; "special IDs `256..259` (including `BOS = 256`) are exact bit-identical algebraic aliases of UTF-8 bytes `33 ('!'), 32 (' '), 35 ('#'), 34 ('"')`" ; "`27` registers, `1` barrier, **`20,480 B` SMEM**, **`0 B` stack**"
- gloss: an architecture and training description. The BPB results are cut off in the pack. One notable disclosed defect: the special token IDs 256-259 map to the same input vectors as four ordinary bytes, so the model cannot distinguish BOS from '!'.
- status in the source: measured on hardware; CONFIRMED (numbers not visible).
- assessment: cannot judge quality from the visible part. The input aliasing of special tokens is a real design flaw worth recording.
- check: not checked
- understood: yes (for the visible part)
- follow-up: read the results JSON for held-out BPB; fix the special-token aliasing.
- what would be lost if it is never published: the largest trained zero-table model and its export bundle (not uploaded).

### T28  Velocity-engine pipeline forensics (S168b)
- labels: `track-s168b-math-to-model-pipeline | files 3 | board mentions 6 | board seq 4325..4365`
- tier: C
- kind: process
- what the track set out to do: measure wall-clock time and audit rounds of six tracks from file timestamps and propose a pipeline that removes rerunning baselines.
- verbatim: "**Total Sequential Disk Build Span (`6` tracks):** `58,646.6 s`" ; "mean `3.25 = 13/4` rounds" ; "**Combined Eliminable GPU Baseline Waste (`S165 + S167`):** `998.045 + 313.607 = 1,311.652 s`"
- gloss: process forensics; tracks took about 2.7 h each, needed 3.25 audit rounds on average, and spent about 22 GPU-minutes rerunning baselines.
- status in the source: measured from file mtimes and logs.
- assessment: bookkeeping.
- check: (16905 + 9845 + 5742 + 12901)/4 = 11348.25 (matches).
- understood: yes
- follow-up: none
- what would be lost if it is never published: process data only.

### T29  Clean-EEG kill gate for sheaf/Schur operators on music surprisal (S169b)
- labels: `track-s169b-clean-eeg-stage1 | files 4 | board mentions 7 | board seq 4354..5739`
- tier: B
- kind: refutation/negative
- what the track set out to do: rerun on clean, non-MRI scalp EEG (public OpenNeuro dataset ds006735, 4 subjects, original versus chimeric music, with IDyOM surprisal regressors) the operator tests that an earlier track (S169) ran on MRI-contaminated EEG.
- verbatim: "`18.5 Hz` MRI slice fundamental (`peak / flank`) | `63–7,410 uV²/Hz` (massive spike) | `0.472 uV²/Hz` (**`1.054x`** flat)" ; "`45–70 Hz / 1–8 Hz` PSD ratio (`γ45 / θ`) | `1.01 × 10⁻⁴` (quantization floor) | **`0.0721`**" ; "**`EXP-Q58a-CLEAN`** | `Continuum` 4-patch Čech 1-Cocycle Gluing ... $\Delta\text{⧇}_{\mathrm{orig}} = +0.0136$ ($d = +0.046$, wrong sign vs. $<0$) ... **`KILL_FALSIFIED`**" ; Q58b "`MI_res = 0.00707` vs. `tens = 0.00745` ($d = -0.122$, `p = 0.818`)"
- gloss: the clean dataset has no MRI artefact lines and intact gamma band, unlike the earlier dataset. On it, the "cocycle gluing" index and phase-amplitude coupling show no effect of musical surprisal or of original versus chimeric music (wrong sign, p of 0.6-1.0).
- status in the source: measured on real data (B = 200 permutations; 4 subjects, 2 s windows).
- assessment: an honest negative. It shows the earlier S169 signals were probably artefacts of the MRI recording environment, which is the main value. Power is low (4 subjects), so this is a kill of the claimed effect at the claimed size, not proof of absence.
- check: not checked
- understood: partly in the operator definitions (the "Čech 1-cocycle gluing" index is not defined in the visible text), yes in the verdict.
- follow-up: record S169's positive claims as retracted.
- what would be lost if it is never published: the evidence that retracts the swarm's earlier EEG claims, which were artefacts of the MRI scanner environment.

### T30  Gemma-4-E2B architecture audit and VRAM plan (S182)
- labels: `track-s182-gemma4-siliquant-s1 | files 8 | board mentions 4 | board seq 4486..4604`
- tier: C
- kind: process
- what the track set out to do: count the parameters of a public 5.1B-parameter checkpoint by component and plan a placement that fits under 6.5 GiB of VRAM with 4.5 bpw quantisation.
- verbatim: "`text_ple_embed_table` (`embed_tokens_per_layer`) | `1` | `2,348,810,240` | `45.85%`" ; "Effective live text params = **`2,279,759,139` (`2.28B`)**" ; "**`A_16-BlockH4 4.5 bpw` + CPU-resident exact BF16 PLE lookup:** **`2,472.47 MiB`** (`PASS`"
- gloss: 46% of the parameters are a per-layer embedding lookup table, which can stay in CPU RAM because it is only indexed, never multiplied. That makes the model fit in about 2.5 GiB of VRAM.
- status in the source: stated as measured from safetensors headers.
- assessment: bookkeeping (accurate, useful planning). The observation about keeping the lookup table in CPU RAM is sensible engineering, not research.
- check: component sum = 5,123,178,979 (matches the total); 262144 × 8960 = 2,348,810,240 (matches).
- understood: yes
- follow-up: none
- what would be lost if it is never published: a verified parameter breakdown; reproducible from the public checkpoint.

### T31  Three-model "functor" and looped-model design (S182d)
- labels: `track-s182d-siliqwen-loop | files 1 | board mentions 5 | board seq 4533..4544`
- tier: C
- kind: open question
- what the track set out to do: design a cross-architecture mapping among three open models and a looped-depth variant ("SiliLoop": reuse a middle layer band 2-3 times).
- verbatim: "`L0=18.935, L27=0.960`" ; "`L12..18 basin (turn=0.041)`" ; "`[Inkling-2-Mini]` 24L -> 48L ([6,18) x 3), d=2304"
- gloss: a design document. It records residual-step-norm "cliffs" at the first and last layers and a low-turning "basin" in the middle layers, which it proposes to loop.
- status in the source: not stated (design only, no runs).
- assessment: speculative design. The "functor" language is metaphor. The layer-0 and last-layer cliffs feed into S182e's one positive finding.
- check: not checked
- understood: partly (the "turn" metric is not defined in the visible text)
- follow-up: none
- what would be lost if it is never published: a design rationale only.

### T32  SiliQwen flagship aborted; higher precision on first and last layers beats shipped anchor (S182e)
- labels: `track-s182e-siliqwen-flagship | files 4 | board mentions 9 | board seq 4552..4601`
- tier: B
- kind: measurement
- what the track set out to do: produce a quantised Qwen2.5-1.5B release ("SiliQwen 1.0") with evolution-strategy fine-tuning, in one GPU pass.
- verbatim: "raised `S182eFailure: [POST_VRAM] 257.0 MiB > 50.0` BEFORE writing `STAGE1_VERDICT.json`" ; "Replacing `L0` and `L27` (`14` matrices) with block-32 MXFP8 (`8.25 bpw`) atop `F1_QuadLPT_G1G4_Base` ... **`wt2_test_ppl = 13.98643`** ... **beats shipped `F0` anchor (`14.0448` / `2.64225`) before Step 1!**" ; "**`ood_gsm8k_gold_nll = 0.62831`**, **`ood_gsm8k_direct_pass1 = 0.09375`** (`6/64`)" ; "proving `F3` seed `1751` reverted completely to `best_step = 0` (`F3 == F1`)" ; "`effective_packed_bpw = 5.237 > 5.215` PREREG cap"
- gloss: (1) The run crashed at teardown because a VRAM check queried nvidia-smi while the process still held its CUDA context, so most metrics were lost. (2) Keeping the first and last transformer layers at 8.25 bpw improves WikiText-2 perplexity from 14.045 to 13.986 with no training. (3) The ES fine-tuning gave no improvement: the best step was step 0. (4) The export duplicated the tied embedding (+445 MiB) and exceeded the bpw cap.
- status in the source: measured on hardware (partial; values read from staged files).
- assessment: (2) matches the known practice of keeping the first and last layers at higher precision; the gain (0.06 ppl) is small and on one setting. (3) is an honest negative for ES fine-tuning here. The infrastructure bugs are useful lessons.
- check: not checked
- understood: yes
- follow-up: rerun with the teardown check fixed, and compare (2) against simply spending the same extra bits uniformly.
- what would be lost if it is never published: a negative result for ES fine-tuning, a small measured quantisation gain, and two concrete release bugs.

### T33  Inkling-2-Mini architecture excavation and roofline plan (S183)
- labels: `track-s183-inkling2-mini-s1 | files 3 | board mentions 4 | board seq 4487..4505`
- tier: C
- kind: process
- what the track set out to do: document an open looped MoE model's architecture from headers and reference code, and plan a hardware roofline.
- verbatim: "$$\tilde{h} = (1 - \tanh(W_{\mathrm{forget}} z)) \odot h + \tanh(W_{\mathrm{msg}} z) \odot m, \qquad z = W_{\mathrm{down}}([\mathrm{RMSNorm}(h); \mathrm{RMSNorm}(m)]).$$" ; "**Effective Depth:** `6 + 3 * 12 + 6 = 48` decoder layer applications per token"
- gloss: the model runs 6 layers, then 12 shared layers three times, then 6 layers. A rank-64 tanh gate mixes each layer's state h with a message m retrieved from the previous pass.
- status in the source: stated as verified against headers and reference code.
- assessment: documentation of a third-party model; no research result.
- check: 6 + 36 + 6 = 48 (correct).
- understood: yes
- follow-up: none
- what would be lost if it is never published: a convenient architecture summary; reproducible from public sources.

### T34  Inkling-2-Mini local fusion and quantisation plan (S183b)
- labels: `track-s183b-inkling2-fusion-s1 | files 6 | board mentions 14 | board seq 4498..4641`
- tier: C
- kind: process
- what the track set out to do: plan and partly implement streaming requantisation of the same model (native NVFP4/MXFP8 experts) into the swarm's 4.5 bpw format, with a VRAM/RAM placement.
- verbatim: "`w13_weight` undergoes `Interleave(dim=1)` on load into `gate_up_proj` so the first `1152` rows are `gate` and second `1152` are `up`" ; "`Quantizable Attn (24L, wq/k/v/r/o/gate)` | `644,087,808` ... `362,299,392 B` (`345.5 MiB`)"
- gloss: checkpoint-format notes and a byte budget.
- status in the source: stated as verified against the checkpoint; parity-needle files exist.
- assessment: engineering bookkeeping. The interleave note is a practically useful gotcha.
- check: 644,087,808 × 4.5/8 = 362,299,392 B (matches).
- understood: yes
- follow-up: none
- what would be lost if it is never published: format gotchas for one checkpoint.

### T35  Claim-to-witness blind spot shared by 11 AI verifier families (S20d)
- labels: `track-s20d-claim-to-witness-tomography | files 5 | board mentions 17 | board seq 1123..2883`
- tier: A
- kind: insight/link
- what the track set out to do: explain why 6 pull requests that passed every internal AI verification (11 verifier families, mutation tests, CodeQL) still got 15 blocking findings from an independent external human reviewer, and build a checker that catches that class.
- verbatim: "**`6` live pull requests** ... cleared internal verification, isolated `-I` parity, R5 adversarial tests, and GitHub CodeQL checks — only to receive `REQUEST_CHANGES` from independent external reviewer [handle omitted] with **`15` blocking findings** total (`4 + 4 + 2 + 2 + 2 + 1`). All `6` escapes fell inside the **shared AI verifier nullspace** $\bigcap_{k=1}^{11} \ker(P_k)$: none involved a broken algebraic identity, crash, or type error inside the isolated verifier; every single one sat on the **claim-to-witness semantic boundary** where prose numbers, provenance labels, upstream spec edge cases, or verifier predicates failed to bind to the underlying artifact." ; "Post-$P_{\mathrm{CTW}}$ live executable evaluation: **`6/6` (`100.0%`)** real ... escape reproductions caught, **`6/6` (`100.0%`)** clean remediated positive controls passed" ; "Explicitly distinguishes **in-sample closure (`14/14`)** over observed escape classes from universal soundness"
- gloss: P_k is the set of defects verifier family k can detect; the intersection of their kernels is what none detects. Every external-review escape was a mismatch between what the prose claimed (a number, a provenance label, a spec edge case) and what the artifact actually contained, never a code bug. The new checker has three pillars: bind prose numbers to artifact values, type provenance and attribution, and test that the witness verifier actually fails when its target is destroyed ("hollow witness").
- status in the source: stated as checked by script on 6 real escapes plus 6 remediated controls.
- assessment: a sharp, plausible process insight with real (small, n = 6) data. The 6/6 catch rate is in-sample: the checker was built after seeing these escapes, which the track honestly says. Relevant beyond the swarm, as evidence that AI verifiers share a blind spot at the claim/artifact boundary.
- check: arithmetic only (8/14 = 4/7, 4 + 4 + 2 + 2 + 2 + 1 = 15); consistent.
- understood: yes
- follow-up: evaluate the checker on PRs reviewed after it was frozen (an out-of-sample test).
- what would be lost if it is never published: the clearest evidence in the corpus of a systematic AI-verification blind spot, plus a concrete mitigation.

### T36  SilQing 2.1 compact verifier (S242), no report
- labels: `track-s242-silqing-2-1-compact | files 3 | board mentions 0 | board seq None..None`
- tier: C (content cannot be judged)
- kind: process
- what the track set out to do: unknown. Files: an 87K verifier, a preregistration and a CPU test.
- verbatim: "files: verify_s242_silqing_compact.py (87K), PREREGISTRATION.json (5K), test_s242_cpu.py (4K)"
- gloss: no report text.
- status in the source: not stated.
- assessment: cannot be assessed. Zero board mentions, so it was never discussed publicly.
- check: not checked
- understood: no (no content)
- follow-up: read PREREGISTRATION.json to learn its aim.
- what would be lost if it is never published: unknown.

### T37  Exact rolling-shutter aliasing lattice: obstructions and a numerical slip (S252)
- labels: `track-s252-passive-av-cave-tomography | files 4 | board mentions 0 | board seq None..None`
- tier: B
- kind: formula
- what the track set out to do: derive exactly which tone frequencies a rolling-shutter camera (row-sampled) plus a 48 kHz microphone can tell apart, and test on a live passive capture.
- verbatim: "(a) Row rate `f_row = R·f_fps/α` lifts the Nyquist horizon from `f_fps/2` to `R·f_fps/(2α)`; the inter-frame phase-aliasing congruence `f_obs ≡ ±f_true (mod f_fps)` is exact ... (b) The single-frame row-shadow kernel is `f_row·Z`; the dual-basis complex observer has kernel `lcm(f_row,f_aud)·Z`, giving horizon `lcm/2`." ; "*Gated-lattice obstruction.* ... the full space-time kernel is `lcm(f_row, f_fps)·Z`. This equals `f_row·Z` **iff `R/α` is an integer**. For `R=480, α=7/10` the kernel is `144000`, ten times larger than `f_row=144000/7`" ; "*Real-tone dual-basis obstruction.* ... with `f_row=14400, f_aud=48000` (`g=4800, u=3, v=10`), `f1=31200` and `f2=16800` have identical dual real shadows although both lie in `[0, L/2)`. Collisions exist iff `(u−1)(v−1) > 1`."
- gloss: R is the number of rows read per frame, α the fraction of the frame period spent reading rows, f_fps the frame rate. The rows sample at f_row. A frequency difference in the kernel is invisible. Combining camera rows and a microphone gives kernel lcm(f_row, f_aud). For real (not complex) tones, ±f are indistinguishable, which creates extra collisions. With f_row = g·u and f_aud = g·v (u, v coprime), such collisions exist inside [0, L/2) exactly when (u - 1)(v - 1) > 1.
- status in the source: stated as proved and checked by script (exact rationals, 11 adversarial controls).
- assessment: routine multi-rate sampling / CRT reasoning, carefully done. The real-tone collision criterion is a neat small lemma (probably known in multi-rate sampling theory). One numerical error: lcm(144000/7, 30) = 144000 is 7 times f_row = 144000/7, not "ten times". The surrounding logic is unaffected.
- check: (i) f_row = 480·30/(7/10) = 144000/7; lcm over Q with 30 = 144000; ratio 7 (the report says 10: **wrong factor**). (ii) 31200 ≡ 16800 (mod 14400) and 31200 ≡ -16800 (mod 48000), L = 144000; collision confirmed. (iii) Brute-force test of "collision iff (u-1)(v-1) > 1" over all coprime u ≤ 7, v ≤ 11 (g = 1, frequencies on a 1/4 grid): no mismatch; (u, v) = (3, 10) gives 3.5 vs 6.5, which scales to the report's pair.
- understood: yes
- follow-up: correct "ten times" to "seven times"; check the literature before claiming the criterion as new.
- what would be lost if it is never published: a clean, exact statement of combined camera-row/microphone aliasing limits, including the real-tone obstruction.

### T38  Qwen3.5-9B scale-up deferred; 4 bpw anchor does not fit 7.2 GiB with BF16 embeddings (S253)
- labels: `track-s253-flagship-scaleup-qwen-gemma | files 4 | board mentions 0 | board seq None..None`
- tier: B
- kind: measurement
- what the track set out to do: quantise a public 9B hybrid (Gated-DeltaNet + full attention) model into a 7.2 GiB VRAM budget with 3- and 4-bit arms.
- verbatim: "Quantizable text params = **6,912,212,992**. Protected BF16/FP32 (embed + lm_head + norms + conv1d + A_log/dt_bias + in_proj_a/b) = 4,083,183,616 B = **3.8028 GiB**." ; "| A_ref4 | 4.0 | 4.25 | 3.4199 | **7.2227** | **NO** |" ; "The 5.5 GiB figure is only achievable if embed/lm_head are FP8/quantized, which contradicts the protection rule. Flagged for PI decision; **not silently changed**." ; "**Verdict: `DEFERRED_RAM_GUARD`**"
- gloss: with untied embeddings (248k vocabulary) kept in BF16, the protected tensors alone take 3.8 GiB, so the 4-bit reference arm needs 7.22 GiB and misses the 7.2 GiB budget. The task's 5.5 GiB target was impossible under the stated protection rule. The live run never happened, because another process held about 11 GiB of RAM.
- status in the source: pre-flight byte accounting stated as computed by script; no live measurement.
- assessment: routine but useful. It caught an infeasible target before any GPU time was spent and correctly refused to change the rule silently.
- check: 6,912,212,992 × 4.25/8 B = 3.4199 GiB, + 3.8028 = 7.2227 GiB; at 3.25 bpw, 2.6152 + 3.8028 = 6.4180 GiB. All match.
- understood: yes
- follow-up: the PI to decide whether embeddings may be quantised to FP8.
- what would be lost if it is never published: the feasibility finding (the 5.5 GiB target is impossible under the protection rule) and a tested streaming quantiser.

### T39  Six CPU micro-models for swarm coordination (S254)
- labels: `track-s254-aletheia-micromodels | files 65 | board mentions 0 | board seq None..None`
- tier: C
- kind: process
- what the track set out to do: train six tiny advisory classifiers (failure early warning, proof-vacuity detection, operator-similarity scoring, steelman/obstruction classification, Lean difficulty triage, task routing) on the swarm's own logs.
- verbatim: "**Combined Promoted Parameters** | **2,116,343**" ; "**Combined CPU Training Wall** | **`131.94 s`**" ; "Every micro-model `M1`–`M6` is **strictly advisory only**." ; "**`N0`** (default — every underlying neural, quantization, and routing primitive is established prior art"
- gloss: 2.1M parameters in total, INT8, sub-10 ms inference, trained in 2 minutes on CPU. The "core scientific finding" is cut off.
- status in the source: stated as trained, tested and externally audited.
- assessment: infrastructure, self-classified N0. Without the truncated findings section, no scientific content is visible.
- check: 20,481 + 667,215 + 502,764 + 599,560 + 239,242 + 87,081 = 2,116,343 (matches).
- understood: partly (the key finding is truncated)
- follow-up: read the rest of FLEET_SCIENTIFIC_REPORT.md for per-model held-out metrics, especially M2 (vacuity detection) and M5 (Lean triage).
- what would be lost if it is never published: labelled corpora of the swarm's own failure modes (vacuity, Lean difficulty), which could be valuable datasets.

### T40  p-Laplacian ("turbulent") MoE routing and Physarum pruning (S257)
- labels: `track-s257-resistance-model-opt | files 19 | board mentions 0 | board seq None..None`
- tier: B
- kind: refutation/negative
- what the track set out to do: test whether routing tokens to experts with a nonlinear "flow resistance" law (p-Laplacian, p = 3), and pruning weights by slime-mould flux decay, beats standard softmax routing with auxiliary loss or router bias, and magnitude pruning.
- verbatim: "max share `1/2` (naive, 2/8 active) -> `11/64` (turbulent $p=3$, 8/8 active)" ; "| `B0_softmax_naive` | 0.6495 ± 0.0154 | 0.7051 ± 0.0202 | 0.7602 ± 0.0796 |" ; "| `M_turbulent_p3` | 0.5998 ± 0.0106 | 0.6648 ± 0.0119 | 0.4977 ± 0.1009 | 0.0409 ± 0.0102 |" ; "| `B2_router_bias` | 0.6189 ± 0.0025 | 0.6868 ± 0.0045 | 0.4460 ± 0.0621 | 0.0423 ± 0.0013 |" ; pruning at 75%: "`M_physarum_prune` ... 0.5212 ± 0.0457" vs "`B0_magnitude_prune` ... 0.4969 ± 0.0422"
- gloss: on a small real 5-class task (593 training examples, 8 experts), turbulent routing balances load about as well as router-bias balancing (train load coefficient of variation 0.041 vs 0.042) but loses macro-F1 (0.600 vs 0.619, and 0.650 for naive softmax). Physarum pruning beats magnitude pruning at 75% sparsity by 0.024 F1, within one standard deviation over 3 seeds.
- status in the source: stated as checked by script (exact oracle) plus CPU experiments, 3 seeds; Arm 1 verdict PARTIAL.
- assessment: an honest negative for the routing idea. The pruning advantage is not statistically established (difference smaller than the seed standard deviation). The toy scale (7,344 parameters) limits relevance.
- check: not checked (data needed); the effect-size remark above uses the reported means and standard deviations.
- understood: yes
- follow-up: none unless the pruning result replicates at larger scale.
- what would be lost if it is never published: a negative result showing that fluid-resistance routing does not beat the standard router-bias method.

### T41  Tile-boundary back-pressure MoE on CPU silicon (S258)
- labels: `track-s258-silicon-conductive-medium | files 33 | board mentions 0 | board seq None..None`
- tier: B
- kind: measurement
- what the track set out to do: measure how expert-load imbalance turns into wasted SIMD "waves" in a tiled CPU MoE kernel, and test a router that redirects stragglers so every expert's batch is a multiple of the tile size.
- verbatim: "| `E8_B32_Bt8_skew_burst` | 8 | 10 (4) | 9 (4) | **8 (1)** | 12 (4) | `0 <= 8` |" ; "| `balanced_16x16` | 16 | 1 | 0 | 1.000 | 4883.0 | 1.000x | 107.4 | 107.4 |" ; "| `skew_24waves` | 24 | 2 | 128 | 0.667 | 7396.9 | 1.515x | 70.9 | 106.3 |" ; "**Overall Arm 3 Verdict:** `PARTIAL`" with "`KG_3_heldout_f1_preservation` | `PARTIAL` | `False`"
- gloss: W is the number of tile-sized passes ("waves") over experts. W_min = ceil(B/B_tile) is the bound. Measured time per token grows almost exactly in proportion to W (24/16 = 1.5 against a measured 1.515x), while hardware GFLOP/s per useful tile stays at about 107. The instantaneous tile router reaches W_min in 3 of 4 exact scenarios but costs held-out F1 (gate failed).
- status in the source: measured on hardware (pinned core, ASan/UBSan clean) plus exact oracle.
- assessment: the slowdown-equals-wasted-waves result is expected roofline behaviour, cleanly measured. The router idea trades accuracy for packing, so it is not a free win. One oddity: in the non-multiple-tail scenario the "inst_tile_p3" W = 15 is worse than frozen_skew's 14, yet it is shown in bold.
- check: wave-proportional slowdown: 20/16 = 1.25 (measured 1.246), 24/16 = 1.5 (1.478, 1.515), 9/8 = 1.125 (1.126), 12/8 = 1.5 (1.490, 1.572). Consistent.
- understood: yes
- follow-up: none
- what would be lost if it is never published: a clean measurement that MoE tile waste translates one-to-one into CPU latency.

## Cross-block observations
- **A credible small-LM head chain (S156 -> S156b -> S157 -> S159).** Preregistered, byte-matched controls, 3 seeds, honest PARTIAL then CONFIRMED. All runs are heavily undertrained (BPB 3.5-5.7 after 300 steps), so the head-size result needs a converged-scale replication before any external claim. S114 (no report) is probably the v3 baseline these build on.
- **Geometric editing: projection matters more than Cayley geometry.** In S132 and S132b, projecting edits into the flow-null space (Arm B) gives most of the KL benefit without any Cayley rotation. The positive S132b verdict rests on meeting a KL budget, and came after an amendment written post hoc. S131 likewise found that the norm-preserving steer failed its primary gate.
- **Honest negatives worth keeping:** S111 H11b (meta-adapters do not beat TTT-Linear), S131 primary, S132, S133 G2 (Mandelbrot features versus matched controls, plus the float64 cliff), S155 1T gate, S169b (retracts the earlier EEG claims), S182e (ES gave no improvement), S257 (fluid routing).
- **Real-data measurements** (S129 rewrite chains, S142 khipu, S169b EEG) are the most externally publishable findings, and each comes with a data-quality or confound lesson: an upstream README error, Simpson's paradox, MRI artefacts.
- **The historical-operator cluster** (S138-S145, S148, S149, S151, S153) re-proves textbook facts in exact rationals and labels cross-domain "bridges" that are mostly relabellings or true by construction (e.g. the orb web equals Casarabe because both were built as the same graph). Every number I checked was correct; the novelty is close to zero, except the khipu data analysis.
- **Permutation-floor p-values.** Several tracks report p_Holm exactly at the permutation floor times the Holm factor (19/4001, 4/1001, 6/2501). The significance claims are therefore "more extreme than every permutation", and give no information on effect size.
- **Process insight recurring across tracks:** S20d (external escapes all sit at the claim/artifact boundary), S158 (74% of reports hit receipt-format friction) and S168b (3.25 audit rounds per track) all say that verification effort went mainly into formatting and binding prose to artifacts, not into mathematics.
- **Error found:** S252 states the gated-lattice kernel 144000 is "ten times larger than f_row = 144000/7". It is 7 times larger. No other formula I checked was wrong.
- **Things announced as "next" that never appear in this pack:** S253 live run (blocked on RAM), S182e second GPU pass, S257 Arms 2 and 3 (PENDING), S159 public upload (hf_uploaded = false), and the S254 "core scientific finding" (truncated).
