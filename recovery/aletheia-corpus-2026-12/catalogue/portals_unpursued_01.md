# Unpursued portals, part 1/1: referee read-through

Source pack: `portals_unpursued_01.md`. It holds 142 portal headings, each cut to 3500 characters. Four headings are group headings: 402–407, 443–446, 451–454 and 475–491. Counting every portal number inside them, the pack covers 169 portal numbers.

"In-house" below means the swarm's own repositories and projects. Their names are generalised here: the verification toolkit "aletheia", the pure-`Init` Lean corpus "math0", the quantisation stack "SiliQuant/Silqing", the looped model "SiliLoop", the SU(2) architecture "HoloSphere", and the history-of-science repo "Bayt al-Hikma". Swarm jargon is kept only where needed:
- `Law-4 N0/N1/N2` is a provenance grade: N0 = literature claim only, N1 = re-checked by the swarm, N2 = new claim with exact proof.
- `Law-5 wall` = "this bridge does not apply".
- `SOP-23` = a drafted upstream bug report.
- `EXP-Q…` = a queued experiment id.

## Pack summary
- Headings: 142. Portal numbers covered: 169. Entries below: 142, one per heading. Any further grouping is stated in the entry.
- Tier counts, one per heading; the 9 body-less headings count individually:
  - A = 10 (P129, P134, P200, P263, P268, P317, P353, P361, P431, and the 451–454 heading because of P454)
  - B = 39
  - C = 93
- Understood "no": 14 headings. These are the 9 body-less headings, P250, P300, P325, P430 and 475–491. The rest are about evenly "yes", with roughly a third "partly".
- Assessment, approximate split:
  - about 15 substantive leads worth a track (these are the ranked list below);
  - about 40 reasonable but low priority, mostly concrete upstream bugs and literature digests with a checkable claim;
  - about 60 name-dropping or bookkeeping with no concrete hypothesis;
  - about 25 already covered by standard literature.
- Themes:
  1. Third-party formal-maths artefacts audited for statement fidelity: machine-generated GRH/ERH Lean proofs, Erdős #142 SAT certificates, Hodge-statement repos, a Rickroll "proof", LeanEval, formal-conjectures.
  2. Third-party ML papers and repos mined for a bug, a mechanism, or a "bridge" into in-house quantisation, looping and SU(2) architectures. Typical cases: attention variants, looped transformers, zeroth-order quantised fine-tuning, model editing, Procrustes alignment.
  3. Portfolio and author-graph sweeps of GitHub users. These are mostly inventories with star counts and commit hashes, and carry no hypothesis.
  4. Governance and bookkeeping portals: merged-PR counts, multi-CLI councils, dedup triage, operator-card merges, failure-mode detectors.
  5. Small genuine exact computations embedded in the portals. Examples: cross-ratio invariance; the Petersen chromatic polynomial ≡ 0 mod 120; the floor(13 S0/7)+1 detector blind window; the Descartes–Soddy limit √2−1; the Eisenstein norm-13 twist angle; odds identities for logsumexp.
  6. Many "staged SOP-23 upstream catches", i.e. concrete bug reports against public repos explicitly marked "NOT posted". These are the most actionable residue.
  7. Every portal ends in a queued experiment id (EXP-Q…, EXP-P…). None of those ids appears with a result in this pack.

## Checks run (stdlib python, script in the scratchpad `chk/c.py`)
1. P58 detector blind window. The smallest M with 20·1298 < 7M is M = 3709, so the blind gap is 2411. This equals floor(13·1298/7)+1. **Confirmed.**
2. P128: Σ_{r=1}^{8} 1/r! = 1.7182788. **Confirmed.**
3. P253: the Petersen chromatic polynomial t(t−1)(t−2)(t^7−12t^6+67t^5−230t^4+529t^3−814t^2+775t−352) matches brute-force colouring counts for t = 0..5 (P(3) = 120, P(4) = 12960, P(5) = 332880). P(t) mod 120 = 0 for every t in 0..499. N = 7349018265530947712856 = 2^3·3·83·211·55871·312947216303 holds, N ≡ 96 mod 120, and P(155) < N < P(156). **All confirmed.**
4. P405: r(n) = sqrt(2n/(n+1)) − 1 first rounds to 0.4142 at n = 11124 (value 0.4141500008). **Confirmed**, though it sits right at the rounding boundary.
5. P453: cos(27.8°) = 0.88458 and 23/26 = 0.88462, so θ = arccos(23/26)/2 = 13.898°. **Consistent.**
6. P422: 1.7/2.01 = 0.846, while the text states "`0.855×` iso-FLOP efficiency". **Small arithmetic discrepancy** (the input numbers are presumably rounded).
7. Checked by hand:
   - P344 identities σ(logsumexp z) = O/(1+O) and σ(−logsumexp(−q)) = 1/(1+Σ1/o): **correct**.
   - P341 Gaussian log-odds (2o−1)/(2σ²): **correct**.
   - P442 "AM-GM uniform contraction": the AM-GM step gives F(A)/A ≤ ρ, which is correct. It is **not** a Lipschitz contraction, since sup F′ = (3√3/8)·c/κ > c/(2κ). The wording overclaims, but the conclusion (no non-zero fixed point; iterates go to 0) holds.

## Entries

### Group H — Portals 1, 2, 3, 4, 5, 7, 8, 9, 10 (headings only, no body survived)
- **P1** "Sharp Projected Novel-Subspace Rank Envelope ($R_{\mathrm{opt}}^\perp$) & Higher-Moment Spectral Witnesses". Subtitle: "**`VERIFIED` by `@verifier` in `AUDIT-002`**, exact oracle, provisional `N2`".
- **P2** "Zero-Log Null-Equivalence Operator for Discrete Scale Invariance & Complex Dimensions".
- **P3** "Unifying `fractals/witness-map` (`SEAM-09`) with Conservation of Separation, Modular Flow & Exact Quantum-Zeno Schur Protection".
- **P4** "Sympathetic Epistemic Capture, Sheaf Obstruction & Active Multi-Basis Tomography as the Structural Cure for The Latch & Contextual Compute".
- **P5** "Stepanov Path-Quadric Positivity ($qN = M^k + R$) & Exact DFT Transfer Collapse". Subtitle mentions `W(1_S) >= 0`.
- **P7** "The $\beta$-Deformed Maslov–Doob Semiring Homotopy Unifying Linear Lumpability & Tropical Quotient Commutation".
- **P8** "Non-Euclidean Bregman / KL Generalization of the Two-Loop Omitted-Variable Phase Boundary".
- **P9** "Split-Clifford Hodge Structure of $C_4^{\mathrm{nilp}}$, Empirical Refutation of Sabra Period-3, & The $F_8 \to E_8$ Optimal 8D Spinor-Root Folding Discovery".
- **P10** "Four-Way Exact Schur-Complement / Fiber-Elimination Unification Across `gravity`, `incentre-lattices`, `spectral-inertia` & `quotient-lp-bounds`".

For the whole group:
- Source: internal ("Session 1/2 Pairs …", in-house probe files).
- Bridge and status: none survive. P1 claims "VERIFIED … provisional N2"; P10 cites "verified AUDIT-002/004/005/008".
- Assessment: cannot be judged; the body was lost. The titles mix real objects (Schur complement, tropical quotients, Bregman/KL divergences, Maslov dequantisation, the Stepanov method) with grandiose labels. The P9 "Empirical Refutation of Sabra Period-3" is the only title naming a falsifiable claim. Sabra is a shell model of turbulence, so the claim presumably concerns a period-3 cycle.
- Tier: C (P1, P9 and P10 would be B if the bodies existed). Understood: no.
- Follow-up: recover the bodies from the board history if the "AUDIT-002" and P9 refutation claims matter.

### P6 — Pre-linguistic sensing protocol (internal process note)
- Source: idea (internal).
- Lead: run every pattern extractor on unlabelled arrays mixed with adversarial nulls, and prefer exact invariance witnesses over curve fits.
- Bridge (verbatim): "run it on **stripped, unlabeled arrays** mixed with adversarial nulls (IAAFT phase-randomized surrogates, independent Brownian/AR(1) drifts, shuffled scale ladders…)"; "Prefer exact cancellation / commutation / invariance witnesses ($\Pi_p(k) = 1$, $\delta_{\mathrm{emg}} = 0$, $\Delta_{\mathcal{F}} s = 0$, exact Sylvester inertia $C Q C^T = D$…)".
- Status: protocol, not run.
- Assessment: sound methodology that is standard in surrogate-data testing (IAAFT surrogates, Schreiber–Schmitz). It is a good discipline note, not a lead. Covered by standard literature.
- Tier: C. Understood: yes.

### P11 — Möbius cross-ratio invariant for a compartment response
- Source: in-house project `project-asma` with a Lean file.
- Lead: q(p) = (rp + c(1−p))/(rp + (1−p)) is a Möbius map in p. Cross-ratios of the outputs therefore equal cross-ratios of the inputs, whatever the nuisance parameters r and c are.
- Verbatim: "$q(p; r, c) = \frac{r p + c(1 - p)}{r p + (1 - p)}$ … ($\det = r(1-c) \ne 0$…) with **universal fixed point $q(1) = 1$** … $\mathrm{CR}_4(q_1, q_2; q_3, q_4) \equiv \mathrm{CR}_4(p_1, p_2; p_3, p_4)$ … exact $\mathrm{CR}_3 = 27/19$ and $\mathrm{CR}_4 = 9/7$ … strictly broken by density-dependent yield $r(p) = 6 + 10p$".
- Status: "VERIFIED (AUDIT-006R, exact, N1)".
- Assessment: textbook projective geometry: cross-ratio invariance under PGL(2), with q(1) = 1 used as the fourth point. As an identifiability test it is a neat, cheap model-misspecification check: if the measured cross-ratio departs from the input cross-ratio, the response is not Möbius, i.e. the yield is density-dependent. Known result, cleverly applied.
- Tier: B. Understood: yes. Check: invariance is standard; the numeric 27/19 and 9/7 were not checked because the p values are not given.

### P36 — "Nested simulation & boundary-typing calculus" (Silq)
- Source: repo `silq-lang/silq` plus an idea from the PI.
- Lead: classical bits form an error-corrected "pocket" inside quantum-thermal physics. Silq's type annotations `!T`, `qfree` and `mfree`, and its `measure`, mirror that boundary.
- Verbatim: "Landauer's irreversible erasure cost ($\Delta S \ge k_B \ln 2$ per forgotten bit)"; "Level 2 is **algebraically isomorphic** to Level 0 … while **computationally separated** by the Feynman / BPP-vs-BQP exponential simulation barrier".
- Status: queued seam (a Clifford+T uncomputation verifier).
- Assessment: a philosophical analogy wrapped around standard facts (Landauer's bound, Silq's automatic uncomputation, Stinespring dilation). "Algebraically isomorphic" is undefined. Name-dropping.
- Tier: C. Understood: yes.

### P49 — `hodge-computer/sextics` (Generalized Hodge Conjecture certificates)
- Source: `https://hodge.computer/`, repo `hodge-computer/sextics`.
- Lead: a Voisin-isolated subcase of the generalised Hodge conjecture, for involution-fixed sextic fourfolds, is reduced to explicit polynomial certificates (F, q, A) checked in Lean 4.
- Bridge: "natural testbed for Aletheia's Lean 4 … soundness audit and exact Gröbner/syzygy certificate search".
- Status: none.
- Assessment: a real external project. The bridge is generic ("testbed"). A concrete task would be to attempt one of the open cases with exact Gröbner search. Reasonable but low priority. P381 revisits the same organisation.
- Tier: B. Understood: partly.

### P58 — Blind spot of in-house detector CS-01 and a sliding-window replacement
- Source: in-house governance script.
- Lead: the starvation detector fires only when last_seq < 0.35·max_seq, so its blind window grows linearly with the last cartographer message index. A trailing-window count fixes this.
- Verbatim: "$\Delta_{\mathrm{blind}}(S_0) = M_{\mathrm{trig}}(S_0) - S_0 = \left\lfloor \frac{13}{7} S_0 \right\rfloor + 1$"; "$\iota_W(M) = \frac{N_\theta(M - W,\, M]}{W}$". The window is dressed as a "toroidal-poloidal magnetic field".
- Status: empirical incident witness.
- Assessment: correct elementary arithmetic (check 1). The fix is the obvious one, a sliding-window rate. The toroidal/poloidal-field language is decorative. A process note.
- Tier: C. Understood: yes. Check: confirmed (3709; 2411).

### P63 — Mocked tests vs real hardware (in-house ml-os)
- Source: in-house repo, run on a laptop.
- Lead: 16/16 mocked unit tests passed while four real-hardware defects existed: a wrong `lspci` flag, a 2 MiB NVIDIA zero-process baseline, display-topology drift and power-state drift.
- Verbatim: "Invoked `["lspci", "-Dnns"]` without a `-s` slot argument … Fix: `["lspci", "-Dnn"]`"; proposed detector `CS-24` "fires whenever a hardware-probe … claims verification solely from `100%`-passing mocked subprocess tests".
- Status: observed on hardware.
- Assessment: genuine but mundane software-engineering lesson. Covered by standard practice.
- Tier: C. Understood: yes.

### P128 — Simplicity Bias in Attention (Pari, Duggal, Hanashiro, Torroba-Hennigen, Agrawal, Kim, 2026 blog)
- Source: blog post `jyopari.github.io/posts/attn-simplicity`.
- Lead: attention with independent rational-polynomial score maps G/H interpolates between linear and softmax attention. The denominator can cancel to zero; a projection keeps it bounded away from zero. A softmax-like initialisation underperforms a linear one on in-context regression.
- Verbatim: "$A(\mathbf{q}) = \frac{\sum_{i=1}^n G(s_i)\mathbf{v}_i}{\sum_{i=1}^n H(s_i)}, \qquad G(s) = \sum_{r=0}^P a_r s^r, \qquad H(s) = 1 + \sum_{r=1}^P b_r s^r$"; "Defining $m = \sum_{r=1}^P |b_r| g^r \ge |H(s_i)-1|$ and rescaling $b_r \leftarrow (\rho/m)b_r$ … guarantees $n(1-\rho) \le D(\mathbf{q}) \le n(1+\rho)$"; "`9 / 30` (`30%`) LR-sweep runs … fail with non-finite loss" without projection.
- Status: literature N0; the bound is tagged N2; queued EXP-Q25c.
- Assessment: the bound is a triangle inequality (|s_i| ≤ g, so |H − 1| ≤ m), not Cauchy–Schwarz. It is correct and trivial. The empirical claims (NaN rate; initialisation-basin hysteresis) are interesting and cheap to replicate. Reasonable lead.
- Tier: B. Understood: yes. Check: the constant 1.71828 is confirmed.
- Follow-up: replicate the 9/30 NaN rate with and without projection on a small in-context-regression task, plus linear vs T_8 initialisation over 3 seeds.

### P129 — Plato's Key (Cheng, Liu, Yau, Ré, Hazy Research blog, 2026-11-25)
- Source: blog.
- Lead: a closed-form orthogonal Procrustes rotation plus a scale aligns subject-token hidden states across frozen LLMs, so that facts can be "swapped" between models. Some "dark memories" are unlocked. Geometric mutual-kNN similarity picks the wrong layers.
- Verbatim: "$\tilde{Z}_B \tilde{Z}_A^\top = U \Sigma V^\top, \qquad R = U V^\top, \qquad s = \frac{\|\tilde{Z}_B\|_F}{\|\tilde{Z}_A\|_F}, \qquad \hat{z}_B = \mu_B + s R (z_A - \mu_A)$"; "`41%` median cross-model factual swap accuracy"; "mKNN peaks in the first 5% of network depth and collapses functional transfer to 4.5%".
- Status: N0; queued EXP-Q25b.
- Assessment: Procrustes itself is textbook. The empirical finding, that functional interchangeability is not the same as geometric similarity, is a substantive representation-learning claim and recurs in P356, P384 and P413. Worth a small replication.
- Tier: A. Understood: yes.
- Follow-up: on two open ~1–2B models, fit R and s on 2k shared facts and measure swap accuracy at the mKNN-chosen layer vs a mid-depth layer.

### P132 — Chandrasekaran, "An algebraic quantization of gravity from the null cone", arXiv:2611.34924
- Source: paper (hep-th).
- Lead: quantisation of first-order Plebański gravity on null cones of a causal diamond. It yields a Type I factor, a finite-dimensional Hilbert space when the clock is bounded, a discrete area spectrum and Sen's logarithmic correction.
- Verbatim: "$S(\rho_{\mathscr{D}}) = \frac{\langle\widehat{\mathscr{A}}\rangle}{4 G_N \hbar} + \log Z_{\mathscr{D},1}$"; obstruction "In 1+1D JT gravity … admitting infinitely many orthogonal states ($\mathrm{I}_\infty$ factor) with identical clock probability distributions".
- Status: N0 summary.
- Assessment: a summary of an external paper. There is no bridge to the swarm's work and no hypothesis. The JT contrast may be the swarm's own remark (understood partly). P249 claims a later paper finds the paper's §5.2 trace finiteness circular.
- Tier: C. Understood: partly.

### P133 — LLM hyper-heuristics for MIP (Rybin/AutoKernel blog; Rothberg/Gurobi blog, Nov 2026)
- Source: two blogs.
- Lead: LLM gains on open MIPLIB instances come from problem-specific LNS, custom heuristics and reformulations, not from parameter tuning. The gains survive obfuscation. On the tractable benchmark set the same approach is more than 3× slower than default Gurobi. A CNN trained by global bound minimisation overfits (70% vs 85%).
- Verbatim: "the majority of the open-set primal improvement **survives obfuscation**"; "`> 3×` slower than Gurobi 14 default settings".
- Status: N0; queued with "exact-Q dual verification".
- Assessment: an informative literature digest. The proposed experiment (exact rational verification of dual bounds) is reasonable but generic.
- Tier: B. Understood: yes.

### P134 — `lsernau/grh-lean` (machine-generated Lean proof of GRH, 76k/300k lines)
- Source: public repo `lsernau/grh-lean` (Apache-2.0), based on `alpo.ge/remark.pdf`. The README states: "The proof has passed machine checks only... No mathematician has read it through".
- Lead: kernel validity plus standard axioms does not certify the mathematics. What matters is whether the 5 top-level statements use the unmodified Mathlib `riemannZeta` and `DirichletCharacter.LFunction`.
- Verbatim: "`PrintAxioms.lean` (`[propext, Classical.choice, Quot.sound]`) certifies **kernel proof-term validity** ONLY; scientific truth is entirely gated on … verifying directly against upstream Mathlib `56a00585` that all `5` top-level theorem statements bind unmodified canonical `riemannZeta` and `DirichletCharacter.LFunction` without custom shadow definitions, vacuous hypotheses…".
- Status: "active zero-GPU … statement-fidelity scan in EXP-Q25e", with no result in this pack.
- Assessment: the single most consequential lead in the pack. If the statements are faithful and the build passes, it is a GRH proof; if they are not, finding the gap is decisive. The audit is cheap relative to its stakes.
- Tier: A. Understood: yes.
- Follow-up: print the 5 theorem types with `pp.all` and diff every referenced constant against Mathlib at the pinned commit, then run `#print axioms` on each.

### P135 — `stutxo/gaupenov-guyon-venier` (a Rickroll "counterexample") and sibling repos
- Source: public repos `stutxo/gaupenov-guyon-venier`, `stutxo/codex32_lean`, `stutxo/sapio_tee`.
- Lead: a kernel-valid Lean repo with no sorries and no custom axioms "refutes" a fake conjecture by defining the transition map as the identity. This illustrates definitional vacuity.
- Verbatim: "`def transition (state : Int) : Int := state` (making every integer stationary and trivially refuting `∀ initial, Departure initial ∨ Descent initial`)".
- Status: source-inspected, N1.
- Assessment: a correct and useful negative specimen for audit pipelines; `codex32_lean` is a clean Lean example of finite-field codes. Not a research lead.
- Tier: B (as a test fixture). Understood: yes.

### P184 — "33 public PRs merged today" (in-house)
- Source: in-house repos.
- Lead: a merge log, plus a 22-theorem pure-`Init` Lean certificate. It mentions "$\sqrt{3}\notin\mathbb{Q}$ regular-tetrahedron obstruction, `n=4` `11>9` & `n=8` `51>49`, … stereographic $S^2(\mathbb{Q}) \leftrightarrow$ Cayley $S^3(\mathbb{Q})$".
- Status: CI green.
- Assessment: bookkeeping. The theorems listed are elementary (Coulomb/Earnshaw, irrationality of √3).
- Tier: C. Understood: partly (the meaning of "11>9" and "51>49" is not given).

### P186 — Multi-CLI "adversarial council" (in-house)
- Bookkeeping: a list of model CLIs used for cross-review. No content.
- Tier: C. Understood: yes. Assessment: name-dropping.

### P196 — Audit of `HDF_CRITICAL_EXPONENT.pdf` (an RH-proof-style document)
- Source: a public PDF (author not given).
- Verbatim: "`Part V` `Thm 6` (**`FALSIFIED`**): circular-spectrum fallacy (assuming the critical-line zero spectrum to prove its own location); directly refuted by Beurling generalized primes and Davenport–Heilbronn counterexample zeta zeros off $\operatorname{Re}(s) = 1/2$".
- Assessment: plausible refutation of a crank-style RH argument using standard counterexample families: Davenport–Heilbronn functions satisfy a functional equation yet have zeros off the line. Already covered by standard literature.
- Tier: C. Understood: yes.

### P200 — `vixhal-baraiya/local-hopf-problem` on S²×S² (Zenodo doi:10.5281/zenodo.24534220)
- Source: public repo plus Zenodo record.
- Lead: a third-order metric deformation on S²×S², related to the Brendle–Hung construction, removes an O(1) negative term. Positivity of $V^{(2)}$ is certified by interval arithmetic.
- Verbatim: "$G_{t,s} = g_t + s\,h^{(1)} + s^2 h^{(2)} + s^3 h^{(3)}$ eliminates the $O(1)$ soft tilt gradient ($8/5$) causing $t^3 V^{(2)} \to -16/25$ in Brendle–Hung and certifies $V^{(2)} \ge \frac{3}{10}\rho$ across `[0, 1/100] x [-1, 1]` via `165` unisolvent $SO(3)$ frames … + `128`-bit FLINT `arb` (`34,150` boxes, min LB `[0.300004 +/- 3.34e-7]`)"; caught bug "`partial_sum = 4.069044e-73 > tail_bound(0) = 4.069020e-73`, patched in PR `#1`"; gap "non-constructive $s_0(t)$ compactness existence omits explicit $(t^*, s^*)$ witness".
- Status: all 9 scripts replayed RC=0; a tail-bound bug reproduced; queued EXP-Q52a.
- Assessment: a substantive computer-assisted geometry claim with a real bug found (the tail-bound underestimate). It deserves an independent re-verification. Understood partly, because the precise conjecture ("local Hopf problem") is not stated in the pack.
- Tier: A. Understood: partly.
- Follow-up: re-run the arb box certificate with the patched tail bound and an independent rigorous enclosure of the series tail.

### P202 — Recursive Collective Intelligence, arXiv:2611.32606 (`lixuan27/RCI-official`)
- Lead: on an equal-budget ladder, multi-agent debate never beats pass@n_B on shared-information tasks. Only split-evidence tasks reach "Level 3".
- Verbatim: "Level 3 ($Y > T(n_B) = \mathrm{pass@}n_B$) … Across `78` shared-info cells … debate/blackboard never beat `pass@n_B`; only split evidence … reaches **Level 3**".
- Status: N0. Lists five audit gaps; queued EXP-Q53a–c.
- Assessment: a useful empirical result for multi-agent design, and directly relevant to the swarm itself. The proposed bridges (Čech H¹, Mori–Zwanzig) are name-dropping.
- Tier: B. Understood: yes.

### P203 — RL rollout recovery, arXiv:2611.33102 (`JingwenGu/MaxRL_Data_Reuse`)
- Lead: replaying old RL rollouts offline with policy gradient blows up the KL divergence. One-pass SFT on all rollouts recovers the RL policy within about 1 pp.
- Verbatim: "positive baseline drift $+w_t p_t \mathrm{KL}(\pi_t \| \hat{\pi}_t)$ … chronological 1-pass SFT over **all unfiltered rollouts** … minimizes $\mathrm{KL}(\pi_t \| q)$".
- Assessment: literature digest; the bridge to a byte-level in-house model is vague. Low priority.
- Tier: B. Understood: partly.

### P204 — GPU-BART, arXiv:2410.23244 (`bartz-org/bartz`)
- Lead: GPU data structures for Bayesian additive regression trees (branchless heap, uint8 predictors, popcount reductions), reaching up to 287× speedup.
- Bridge: to in-house popcount kernels. Name-dropping.
- Tier: C. Understood: yes. Assessment: literature digest.

### P206 — OmniAct, arXiv:2611.33158 (`worldio/omniact`)
- Lead: a single flow-matching policy trained over about 800k procedural robot embodiments. Bridges are made to in-house SU(2) "Hopf-fiber" encodings.
- Assessment: literature digest; the bridge is name-dropping.
- Tier: C. Understood: yes.

### P211 — Open-source PLC flow-control code excavation (13 repos)
- Lead: anti-windup PID patterns from IEC 61131-3 libraries. The swarm found that its own benchmark script had an un-clamped integrator ("`s167_es_live_bench.py:1178` un-clamped `ef_res` windup … driving **`4,413,737` `SiliQuant` OOB reverts**").
- Assessment: the in-house windup bug is a genuine, mundane control fix. Clamping the integrator is textbook anti-windup.
- Tier: B (as a bug fix). Understood: partly.

### P218 — `Dr-Logvinovich/round-square`
- Lead: a Lean audit finding that the claims are "toy class-relative surrogates" (`W3` diamond-diamond `False`).
- Assessment: negative specimen (killed again in P324). No lead.
- Tier: C. Understood: partly.

### P220 — Almost-linear SSSP, arXiv:2611.34911 (`igholami/sssp-lean`)
- Lead: a Lean formalisation of an almost-linear single-source shortest-path algorithm whose constants are galactic.
- Verbatim: "`N_cut = 590^64 ~ 2^589.093 >> 2^266` universe atoms", "`shortestPathsWorkConstant >= 10 * 2^1024 + 50`"; also "`Comp.emitN` synthetic budget stubs around `Classical.choose`".
- Assessment: a useful audit observation, namely that complexity formalisations hide galactic constants and budget stubs. log2(590^64) = 64·log2 590 = 589.09, which is consistent. Low priority.
- Tier: B. Understood: yes.

### P236 — `dlouapre/looped-transformers` (HF Space)
- Lead: looped transformers with gated injection stay stable; ungated injection blows up the query norm. Storage is about 2 bits per parameter.
- Verbatim: "un-gated `inject` query norm blowup (`17x–27x` to `770.2`) vs `gated` fixed-point stability".
- Assessment: literature digest; the bridges are to in-house quantisation. Low priority.
- Tier: C. Understood: partly.

### P238 — `LottoLottoLotto/endpointmaxxing` and related inference repos
- Lead: assorted inference-engineering primitives (cache isolation, file attestation, a 220 W DVFS knee).
- Verbatim: "`411 tok/s @ 220W = 1.87 tok/J`"; and "`||P||_2 <= 1` Birkhoff contraction != `SO(3)/SU(2)`".
- Assessment: engineering inventory; name-dropping.
- Tier: C. Understood: partly.

### P241 — `jasontitus/loopedqwen` and HF `sliderforthewin/Looped-Qwen3.8-27B`
- Lead: a looped 27B model. The swarm audited six bugs, including a critical silent drop of conditioning tensors: "`B1` CRITICAL (`run_mlx.py:96` `max_passes=max(4, args.passes)` + `looped_qwen38.py:1432-1445` `strict=True` silently drops ALL `(7,...)` conditioning tensors from `max_passes=8` ckpts!)".
- Status: packaged as fix patches; there is no sign they were filed.
- Assessment: concrete, checkable upstream bugs. Low research value but cheap to deliver. The "Riccati $\hat{\rho} < 0.618034$ pass damper" (0.618 = golden-ratio conjugate) is unexplained.
- Tier: B. Understood: partly.

### P242 — `migtissera/Tess-4.5-26B-A3B`
- Lead: a fine-tune that changed only 145 of 1,244 tensors (rank-32 LoRA on attention and unembedding). A small delta patch is therefore possible.
- Assessment: engineering observation. Low priority.
- Tier: C. Understood: yes.

### P243 — `alesha-pro/llm.asm`
- Lead: CPU int8 inference in assembly. Issue #29: "`FAST_Q8=1` `0.9997` cosine diverges to `21/52` greedy past `~20` tokens vs `FAST_Q8=0` `52/52`".
- Assessment: a nice small datum that high cosine similarity does not imply the same greedy output. It is known in practice. Low priority.
- Tier: C. Understood: yes.

### P244 — `FBR-ROM/FBR-RAM-Downloader`
- Lead: the swarm corrected its own earlier misreading. The repo is an HBM2 PLL overclock tool for V100, not a weight-DMA tool. It harvested MMIO safety patterns.
- Assessment: engineering; no lead.
- Tier: C. Understood: yes.

### P245 — `trymirai/uzu` (exp/ane branch)
- Lead: Apple Neural Engine inference tricks, including a Hadamard "anti-collapse" $H_N(D_a D_{\mathrm{in}} H_{32})$. A generalisation is proposed with "`Sloane Had.16.3` (`-3/7` vs `-1/3`)".
- Assessment: engineering inventory; the Hadamard bridge is under-specified.
- Tier: C. Understood: partly.

### P246 — Integral DeltaNet, arXiv:2611.32063
- Lead: adding a slow EMA state to DeltaNet removes interference from collinear keys.
- Verbatim: "$X_t = S_t \mathrm{Diag}(\lambda_t) + X_{t-1}\mathrm{Diag}(1-\lambda_t)$ ($\lambda \approx 1/1024$) eliminates single-state collinear-key interference ($k_1=k_2+k_3$: `Prop 1/2` $\mathcal{R}: 1/3 \to 0$)"; "proving `(1-\alpha_{\mathrm{slow}})^{-1}=1024\times` RTN error amplification".
- Assessment: the 1024× amplification is just 1/λ for an EMA with λ = 1/1024, i.e. the quantisation-noise gain of a slow integrator. Routine. A reasonable caution for quantising slow states.
- Tier: B. Understood: yes.

### P247 — DetDLP, IACR ePrint 2026/3020
- Lead: a deterministic discrete-log algorithm. The structures extracted are a contraction over $\mathcal{B}_{P_0,\ell} = (\mathbb{Z}/2^{P_0}\mathbb{Z})[z]/(z^\ell)$ and "collision expectation $\le 373/336 < 64/57$". Note 373/336 = 1.1101 and 64/57 = 1.1228, so the inequality is true.
- Status: abstract only (the PDF was behind a challenge page); the Lean mission theorem is `by sorry`.
- Assessment: the swarm did not read the paper. Name-dropping.
- Tier: C. Understood: partly.

### P249 — `akilansank.com/finite_response.pdf`
- Lead: a PDF claiming that the trace-finiteness argument of arXiv:2611.34924 §5.2 is circular, and that Type II₁ crossed products exclude focusing-sensitive clocks.
- Assessment: potentially relevant to P132, but the swarm offers no check, only a pairing with "Portal 212". Low priority.
- Tier: C. Understood: partly.

### P250 — Zenodo 24620019 "Aquarius"
- Lead: claims "Universal TAA contraction unifies 16 papers" and "$\mathbb{Z}/12\mathbb{Z} \cong \mathrm{Trit}\times\mathbb{Z}/4\mathbb{Z}$ carry unifier".
- Assessment: Z/12 ≅ Z/3 × Z/4 is the Chinese remainder theorem. The rest is vague. The authorship ("CANDIDATE_UNVERIFIED") suggests a low-quality source. Name-dropping. See P329 for a related organisation.
- Tier: C. Understood: no.

### P251 — Zenodo 24417767 "Winding and Mirrored"
- Lead: lists items such as "$(p^2-1)/4$ orbits (`W9`), & degree-3 vertex monopole parity $\rho(v) \equiv \deg(v)\pmod 2 \implies \{\pm 1,\pm 3\}$".
- Assessment: elementary parity facts; no hypothesis.
- Tier: C. Understood: partly.

### P252 — `colony.technology` / speedrunpapi
- Lead: deterministic int8 matmul that avoids the VPMADDUBSW int16 saturation (255·128·2 = 65,280 > 32,767), Freivalds checks, and a SECDED(72,64) code in 120 LUT-6 cells vs 151 for Hsiao.
- Assessment: solid engineering facts. The SECDED LUT-count claim is checkable and mildly interesting for hardware. Low priority.
- Tier: B. Understood: yes.

### P253 — Petersen snark, 4/3 LP gap, and the "Erdős–Scooba" number
- Source: a social-media post (status id given) and repo `Drix10/ai-resources#292`.
- Verbatim: "$\chi'_f=3 < 4=\chi'$ (`4/3` gap)"; "$n = 2^3 \cdot 3 \cdot 83 \cdot 211 \cdot 55871 \cdot 312947216303 \equiv 96 \pmod{120}$ is impossible in $P(P_{10},\mathbb{Z})\equiv 0 \pmod{120}$ and bracketed strictly in $(P(155), P(156))$".
- Status: VERIFIED_EXACT_PURE_Q.
- Assessment: everything checks (check 3). The content is known: the Petersen graph has chromatic index 4 and fractional chromatic index 3, and P(t) ≡ 0 mod 120 follows from P(3) = 120 and divisibility of P(t) by t(t−1)(t−2)… It is used here to debunk a joke number. Trivia.
- Tier: C. Understood: yes. Check: confirmed.

### P254 — `google-gemini/demolab`
- Lead: encode a "deep research" prose workflow as a citation-verifying DAG tool.
- Assessment: tooling; no research content.
- Tier: C. Understood: yes.

### P255 — `kuraneko1/nvidia-idle-clock`
- Lead: hidden `-lgc` clock locks are invisible in nvidia-smi and throttle compute to 0.089×. The proposal is read-only telemetry of throttle reasons.
- Assessment: a useful benchmarking-hygiene fact; engineering.
- Tier: C. Understood: yes.

### P256 — Portfolio sweep of GitHub user `0thernes` (92 repos)
- Lead: lists zero-Mathlib Lean repos (circulant Hadamard order 16 impossibility, Apollonian sandpile determinants, etc.).
- Verbatim example: "`D_4`/`A_2` `9x9` Laplace dets `100,352`/`5,393,920`".
- Assessment: an inventory with no hypothesis. Revisited in P324 and P353.
- Tier: C. Understood: partly.

### P257 — Portfolio sweep of `KenWuqianghao` and HF `KenWu`
- Lead: inventory: "`Had.16.3 -3/7` `8,008` LP duals", "Roller Coaster `n=17` `t=798,783`", "`pequalnp-proofs` Law-4 honest audit … P vs NP OPEN".
- Assessment: inventory; name-dropping.
- Tier: C. Understood: partly.

### P259 — Google Research blog on residual connections (DCA, Block AttnRes, mHC)
- Source: blog; arXiv:2502.06785, arXiv:2603.15031, arXiv:2512.24880.
- Lead: residual mixing as $h_l = \sum M_{i \to l} v_i$; mHC projects M onto the Birkhoff polytope by Sinkhorn iteration.
- Verbatim: "`mHC` Sinkhorn-Knopp (`t_max=20`) projects onto the Birkhoff polytope (`Amax 3000 -> ~1.6`…), forming the entropic dual to `quotient-lp-bounds PR#5` additive 1-cochain Farkas peeling".
- Assessment: a literature digest. The "entropic dual to Farkas peeling" claim is unsupported analogy.
- Tier: C. Understood: partly.

### P263 — `burtenshaw/qwen-arc-loop` and TFLT, arXiv:2605.23872
- Lead: looping layers 12–15 of Qwen3-0.6B twice with damped Euler steps raises ARC-Easy accuracy by 3.16 pp (102 wrong→right vs 27 right→wrong). Heavy-ball momentum gives +0.13 pp, contradicting TFLT Table 18.
- Verbatim: "`damped_euler` lifts `ARC-Easy` `acc_norm` **`+3.16 pp`** (`58.00% -> 61.15%`, `102` W->R vs `27` R->W) while `heavy_ball` (`beta=0.5`) scores `+0.13 pp`"; caveat "`loop_eval.py` uses `use_cache=False`".
- Status: read from published eval files; queued EXP-Q103a.
- Assessment: a cheap, falsifiable claim. 102 vs 27 discordant pairs gives a McNemar p far below 1e-9. Worth replicating, including on a second benchmark.
- Tier: A. Understood: yes.

### P265 — DeepCrossAttention, arXiv:2502.06785
- Lead: GRN residual variants and k-DCA, with Eckart–Young rank bounds: "$2dr' + T(T-1)/2 = 2dr_*$ when $r_* < d$".
- Assessment: literature digest; the formula was not checked (context missing).
- Tier: C. Understood: partly.

### P266 — QuZO, arXiv:2502.12346 (`lloo099/QuZO`) and CAQ-ZO, arXiv:2605.10673
- Lead: a code audit found that the two stochastic-rounding draws in a quantised zeroth-order gradient estimator use the same seed, where the paper requires independent seeds.
- Verbatim: "**`trainer_zo_new.py:1027,1265` passing identical seed `random_seed+4` (`Q-RGE1`) instead of independent seeds `i_1 != i_2` (`Q-RGE2`)**"; CAQ-ZO "weight-space $\mu$ incurs $O(B_\phi^2 d^2 \Delta^2/\mu^2)$ rounding error".
- Status: N0 plus a code catch.
- Assessment: concrete and cheap to verify. If the estimator's unbiasedness relies on independence, this is a real bug affecting the paper's results.
- Tier: B. Understood: yes.

### P267 — QZO, arXiv:2505.13430 (`maifoundations/QZO`) and TerMeZO, arXiv:2609.33548
- Lead: zeroth-order fine-tuning that perturbs only the quantisation scales, with clipping of the directional derivative.
- Assessment: literature digest; the in-house application is plausible. Low priority.
- Tier: C. Understood: yes.

### P268 — AlphaEdit (`jianghoucheng/AlphaEdit`) and FisherEdit, arXiv:2610.25914
- Lead: FisherEdit observes that AlphaEdit's null-space projector is nearly the identity at default settings, so the regulariser does the actual work. A diagonal-Fisher penalty gives a row-wise Woodbury closed form.
- Verbatim: "**default `AlphaEdit` `P_\tau` (`AlphaEdit_main.py:137-143`) is nearly identity**"; "$\delta_i = e_i K_1^\top (G+\lambda D_i)^{-1}$".
- Assessment: a sharp, cheap-to-check claim about a widely cited method.
- Tier: A. Understood: yes.
- Follow-up: compute the rank and eigenvalue spectrum of P_τ for the released configuration on one model, and measure the edit metrics with P_τ replaced by I.

### P269 — AlphaSteer (`AlphaLab-USTC/AlphaSteer`), arXiv:2506.07022
- Lead: safety steering constrained to the left null space of benign activations ($\Delta \hat{P} H_b = 0$).
- Assessment: literature digest. Low priority.
- Tier: C. Understood: yes.

### P271 — `google-deepmind/formal-conjectures`, arXiv:2605.13171
- Lead: 7,559 Lean statements, including Sidon constant bounds "`1.292 <= C1a <= 1.5028628587`" and the existence of SIC-POVMs.
- Assessment: a resource, with no hypothesis. Mining the finite-bin LP targets is plausible but unspecified.
- Tier: C. Understood: yes.

### P272 — `teorth/erdosproblems` and `BruceLoveLee000/erdos-lean-proofs`
- Lead: rational bounds such as "`C_1c <= 1643069/4000000`" and "`C_82 >= 999329/4000000`".
- Assessment: a resource; no hypothesis.
- Tier: C. Understood: yes.

### P274 — OpenITI (classical Arabic text corpora)
- Lead: primary editions of Ibn al-Haytham, al-Ṭūsī, al-Bīrūnī and al-Khwārizmī; the Kāshī, Karajī and Samawʾal treatises are missing.
- Assessment: a history-of-science resource. There is no maths lead; an explicit "zero-analogy" rule applies.
- Tier: C. Understood: yes.

### P275 — ISMI catalogue (Max Planck Institute for the History of Science)
- Lead: catalogue entries for the Kāshī, Samawʾal and Karajī texts. There is a proposed link of "Al-Kāshī's *Miftāḥ al-ḥisāb* fixed-radix bounds to `CAQ-ZO` grid alignment", while the portal also says "Classical Arabic works contain zero ZO/neural/Lean mechanics (strict non-analogy)".
- Assessment: self-contradictory bridge. Name-dropping.
- Tier: C. Understood: yes.

### P283 — SPECTRA, arXiv:2608.07915, and `FutureMLS-Lab/OSCAR`
- Lead: KV-cache compression by Gram-whitened SVD with reverse water-filling bit allocation, and attention-aware rotations.
- Assessment: literature digest; reverse water-filling is the standard rate-distortion recipe. Low priority.
- Tier: C. Understood: yes.

### P285 — arXiv:2606.05608 ("The End of Software Engineering") and `NousResearch/hermes-agent`
- Assessment: an essay plus an agent framework; no hypothesis. Name-dropping.
- Tier: C. Understood: yes.

### P286 — HF Space `werr-lab/fractal-neural-synthesis`
- Assessment: a re-audit of a previously audited baseline; no new lead.
- Tier: C. Understood: partly.

### P290 — TR-LDM (OpenReview 3Eutnnd6Hy) and `SamsungSAILMontreal/TinyRecursiveModels` (arXiv:2510.04871)
- Lead: a tiny recursive model with per-step deep supervision over masked-diffusion iterations. The claim that this "directly cur[es] … 1-bit RLVR credit collapse" is unsupported.
- Assessment: literature digest; the bridge is speculative.
- Tier: C. Understood: partly.

### P291 — `gokayfem/glsl-studies` and related repos
- Lead: "8 invariant operator classes" from shader code.
- Assessment: name-dropping.
- Tier: C. Understood: partly.

### P293 — `nathanael-fijalkow/ParityGamesInPtime` and `PierreOhl/parity_games_solving`
- Lead: a Lean development claiming a polynomial-time parity-game algorithm by reduction to a "price game", with stopping rate t = 1/(8N) and value separation [0, 1/4] ⊔ [3/4, 1].
- Verbatim: "reducing parity games to formalized `PriceGame.extremalSignRecovery` via stopping rate $t=1/(8N)$, $s_i=t^{q_i+1}$ … rational oracle … (`R=4(8N)^d`)"; "Law-5 walls: Depends on Mathlib … $R=4(8N)^d$ faces exponential bit-growth".
- Assessment: a polynomial-time parity-game algorithm would settle a famous open problem. Here R = 4(8N)^d with d the number of priorities, which is exponential in d. This is consistent with known quasi-polynomial results, not a P algorithm. The portal notes this but never resolves where the claimed polynomiality comes from. A statement-fidelity audit is worthwhile.
- Tier: B. Understood: partly.

### P295 — `google-gemini/gemini-skills`
- Tooling (plugin manifests, secret redaction). Tier: C. Understood: yes. Assessment: no lead.

### P296 — `googleapis/mcp-toolbox`
- Tooling: a read-only sqlite wrapper, plus a security note to forbid the prebuilt unrestricted `execute_sql`. Tier: C. Understood: yes.

### P297 — `modelcontextprotocol/servers` and `ext-skills`
- Tooling: SSRF-hardened fetch and skill-authoring practices. Tier: C. Understood: yes.

### P300 — "Active-pixel 2D silicon grid ↔ fluid hypersphere Sⁿ" (internal, a PI idea)
- Lead: map cellular stencils and Gray–Scott wavefronts onto curved geometry.
- Verbatim walls: "Premature Hopf $S^2\times S^1$ quantization fails (`H6b`: `10.778 < 13.487 dB`); … Al-Ṭūsī $S^2$ hippopede leaves `288/3125` transverse leak".
- Assessment: speculative analogy; the embedded measurements lack context. Name-dropping.
- Tier: C. Understood: no.

### P305 — `horizon-ai-labs/agent-io-guards`, arXiv:2610.03448 and arXiv:2611.08834
- Lead: prompt-injection guards detect edits, not hostile intent: "`92.39%` FPR on benign legal contracts"; leaders drop to 2% at 1% FPR on AgentDojo.
- Assessment: a valuable external negative result, already in the literature. It is useful as a benchmark.
- Tier: B. Understood: yes.

### P306 — OpenResearch (`alphaXiv/OpenResearch`, arXiv:2603.21972, arXiv:2607.15524)
- Lead: an RL format-failure discrepancy of "`40.2%` vs `6.7%`", and evidence that unsandboxed self-editing overfits.
- Assessment: literature digest; the raw data were behind a 403.
- Tier: C. Understood: partly.

### P307 — `0hq/mean` (minimal proof kernel) plus a C++ twin
- Lead: a tiny trusted type-checking kernel (no inductive types), usable for differential testing.
- Assessment: a reasonable testing fixture.
- Tier: C. Understood: yes.

### P314 — `hexagonmath.org/2611.00175v1` ("The Hawking-Page Transition at Weak Coupling", AI-generated, not peer-reviewed)
- Lead: an exact Hagedorn point and a scheme-invariant Schur combination. More important is the verification lesson: two independent codebases sharing an angular cutoff agreed on an answer that was 10% wrong.
- Verbatim: "exact $\mathbb{Q}(\sqrt{3})$ Hagedorn point $y_H=2-\sqrt{3}$, scheme-invariant Schur complement $I=\frac{1}{2}Q_4+\frac{2c_3^2}{A_2}=1.1192$"; "first-order $b=-36.94 g^4=-1.481\times 10^{-3}\lambda^2<0$"; "Two independent codebases sharing angular cutoff $P_J$ BOTH agreed on a 10%-wrong answer ($d_4=-9.7$ vs Bethe-ansatz $-10.7287$) until an external dispersion oracle exposed $\delta h_4=-\frac{4}{3}h_2^{\rm Coul}$".
- Assessment:
  - y_H = 2 − √3 is the known N=4 SYM free-field Hagedorn value, x_H = 7 − 4√3 = (2 − √3)².
  - Unit conversion: −36.94 g⁴ = −1.481e−3 λ² requires g² = λ/(16π²)·(some factor). With g² = λ/(4π)², −36.94/(16π²)² = −1.48e−3. **Consistent.**
  - The shared-discretisation failure mode is the real takeaway and is well known in numerical physics.
- Tier: B. Understood: partly.

### P315 — In-house `cave-expedition` and `continuum` repos (anchor audit)
- Bookkeeping: links in-house periodic-table invariants PT-07, PT-13 and PT-16 to the paper in P314. Tier: C. Understood: partly.

### P317 — `hexagonmath.org/2611.01389v1` and AxiomMath repos (`erh-totally-real`, `RamanujanPetersson`)
- Lead: a 1.33M-line Lean development of an ERH result for totally real fields with 3 axioms in `external.lean`, and a Ramanujan–Petersson repo with 2 sorries.
- Verbatim: "`axiom=3` strictly `external.lean`, `sorry=0`"; "`RamanujanPetersson` … `axiom=0`, `sorry=2` in `Challenge/Basic.lean`".
- Status: quarantined at N0.
- Assessment: same class as P134. The 3 external axioms and the 2 challenge sorries define exactly what is unproved, so auditing them is cheap and decisive.
- Tier: A (paired with P134). Understood: yes.

### P319 — Wave-28 dedup triage and `lefttosolve2/open-math-agents` receipts
- Bookkeeping: 410 net-new URLs, and 7 CI-accepted competition PRs (one OEIS A275815 solve plus shortest-proof records). Tier: C. Understood: yes.
- Note: it lists unexplored leads (TurboQuant arXiv:2504.19874, constitutional_grafting arXiv:2609.20412, Exstill arXiv:2611.18859, JetSpec++ arXiv:2610.19792) that never received portals here.

### P324 — `0thernes` 95-repo portfolio (re-audit)
- Inventory, plus kill decisions (round-square tautology; licence walls). Tier: C. Understood: partly.

### P325 — `teorth` repos (`sendov`, `pfr`, `IEANTN`, `estimates`)
- Lead claims: "Kronecker–Bernstein defeats the `293,760`-coefficient fold bottleneck"; "submodular cross-information `I_h=0` is the exact quotient-peeling commutativity criterion".
- Assessment: assertions linked to in-house LOCK ids, with no derivation. Name-dropping.
- Tier: C. Understood: no.

### P326 — `tsotchke` repos (`moonlab`, `eshkol`)
- Lead: the quantum geometric tensor Q = g + (i/2)Ω computed over Q(i), and a pure-`Init` Lean typing kernel. Four broken stubs were killed.
- Assessment: textbook object; an inventory.
- Tier: C. Understood: yes.

### P327 — `facebookresearch/atlas-lean`
- Lead: a large Lean atlas with a licence rider (no machine learning; CC BY-NC). The swarm logged statement-fidelity catches (`OrderTransition`, `SpherePackingDensityFour`) for upstream disclosure.
- Assessment: the fidelity catches could matter, but none is stated. Low priority.
- Tier: C. Understood: partly.

### P328 — `openai/math`: asymptotic spectrum of tensors, plus siblings
- Lead claims: a "Constructive Strassen catalyst Positivstellensatz", "circulant exclusion `n notin {1,4}`", and "exact-`Q` `CAT(0)` motif `31/16`".
- Assessment: the circulant Hadamard remark refers to Ryser's conjecture: circulant Hadamard matrices exist only for n = 1 and n = 4, which is conjectured, not proved in general. Writing "exclusion n ∉ {1,4}" as a fact overstates unless restricted to a verified range. Name-dropping otherwise.
- Tier: C. Understood: partly.

### P329 — `aquariuslab/aquarius` (claimed "Schur–Steklov π Galois descent")
- Lead: the swarm claims to have generalised the paper's A17. It also claims a classification of when a Schur complement is rational.
- Verbatim: "`g_d = 2/(N sin^2(pi d/N))`, Steklov continuum limit `2/(pi^2 d^2)`, and the exact classification **`A_N` Schur-complemented against `Odd` lies in `Q` iff `N in {2,4,6,8,12}`**"; also "verified `A2 u=1` fix".
- Assessment:
  - The limit is correct: for d ≪ N, N sin²(πd/N) ≈ π²d²/N, so g_d ≈ 2N/(π²d²). The stated "2/(π²d²)" therefore matches only after rescaling by N, which is unclear.
  - The classification is a concrete, checkable claim, but A_N and "Odd" are not defined in the pack. Note that sin²(πd/N) itself is rational for all d only when N ∈ {1, 2, 3, 4, 6}. So the claim must rely on cancellation inside the Schur complement, which would make it non-trivial if true. Plausible new claim.
- Tier: B. Understood: partly.
- Follow-up: reconstruct the matrix from the paper and compute the Schur complement exactly over Q(ζ_N) for N ≤ 30.

### P330 — Ifrim–Pineau–Tataru, arXiv:2611.36584 (3D gravity water waves)
- Lead: a summary of a major PDE paper (rough global solutions for 3D gravity water waves with non-localised data).
- Assessment: there is explicitly no bridge ("statement level only"). Name-dropping.
- Tier: C. Understood: yes.

### P331 — Hadwiger covering in three dimensions, arXiv:2611.32334
- Lead: every convex body in R³ is covered by 8 smaller homothets. The paper ships a Lean bundle with an 18-line challenge statement.
- Assessment: a significant result if correct. The swarm's bridge is weak; the useful artefact is the challenge/comparator pattern.
- Tier: C. Understood: yes.

### P332 — `cirg.org/statements/1/`
- Lead: a statement that a quantum lattice algorithm is asymptotically real but beyond 2^1000 operations at deployed parameters.
- Assessment: a methodological note only.
- Tier: C. Understood: yes.

### P333 — `anthropics/formal-math` (lattices and siblings)
- Lead: Mathlib formalisations of lattice papers.
- Assessment: a resource; statement-level transfers only.
- Tier: C. Understood: yes.

### P334 — `[private-repo]`
- Lead: "verified `T4c1` vacuity hole in `CheckStatement.peel`". Two upstream PRs were specified but not filed.
- Assessment: a concrete soundness bug in a statement checker, so it is worth filing. Low research value.
- Tier: B. Understood: partly.

### P335 — SOP-23 codification and "grand synthesis"
- Process: a rule that every verified catch gets an upstream PR; it notes "propagation PR … still owed". Tier: C. Understood: yes.
- Observation: the pack's many "staged, NOT posted" catches show this rule went largely unexecuted.

### P337 — `drost-ai/finetune-inkling-2-mini`
- Lead: LoRA only on the BF16 tensors, because "a LoRA delta on 4-bit weights rounds back toward zero".
- Assessment: an engineering recipe.
- Tier: C. Understood: yes.

### P340 — Opinion-dynamics MARL blog (lukasseier.com)
- Lead: PPO with other-play symmetry on networks of up to 1,000 agents.
- Assessment: name-dropping (blog-level).
- Tier: C. Understood: yes.

### P341 — arXiv:2606.07487 (opinion dynamics with deep MARL)
- Verbatim: "Bayesian log-odds `ℓ=(2o−1)/(2σ²)`, … DeGroot `h'=(h+Σa_j)/(1+|D|)`, … CTMC edges `Pr(I_t)=q+(1−q)e^{−rt}`".
- Assessment: standard formulas. The log-odds is correct for Gaussian observations with means 0 and 1 (checked). There is no hypothesis.
- Tier: C. Understood: yes. Check: log-odds correct.

### P342 — `flipbagels/OpiniMARL` bug bundle
- Lead: concrete bugs: "**`B1` entropy NaN** (null action `2` in mean → negative `p0`), **`B2` misplaced LayerNorm ×3 heads**, **`B3` train/eval `NUM_ENVS` reshape crash**, **`B7` BA `m=1` NaN probs**".
- Assessment: actionable upstream report, not research.
- Tier: B. Understood: yes.

### P343 — Multi-Head LatentMoE, arXiv:2602.04870 (`kerner-lab/Sparse-GPT-Pretraining`)
- Lead: the duality between FFN experts and block-sparse attention, plus head-parallel O(1) communication. The swarm corrected its own mis-pairing with the TRMP paper.
- Assessment: literature digest.
- Tier: C. Understood: yes.

### P344 — `rel-int/TRMP`, `discopy-next`, `CircularEP` (arXiv:2611.27610; TRMP arXiv:2610.18649)
- Verbatim: "**exact odds identities** `σ(logsumexp z)=O/(1+O)` & `σ(−logsumexp(−q))=1/(1+Σ1/o)`"; bug "`T4` geometric kernel group `(S₃ wr S₃)²` (order `1,679,616`) vs paper `(S₃ wr S₃) wr S₂` (`3,359,232`)".
- Assessment:
  - The identities are correct and elementary (checked by hand).
  - The group-order mismatch is a nice concrete catch. |S₃ wr S₃| = 6⁴ = 1296, 1296² = 1,679,616, and the wreath with S₂ doubles it: arithmetic consistent.
  - It claims an existing in-house formalisation (19 Lean theorems).
- Tier: B. Understood: yes. Check: identities and orders consistent.

### P346 — `desert-ant-labs` micro-models
- Lead: plan to mirror tiny redaction and schema-extraction models for internal tooling.
- Assessment: engineering.
- Tier: C. Understood: yes.

### P347 — Amazon Ergo open-weight MoE
- Lead: an architecture study only. The swarm notes the weights cannot fit locally.
- Assessment: literature digest.
- Tier: C. Understood: yes.

### P349 — ScaleDown API (context compression)
- Lead: a smoke test, plus a rule never to lossily compress code, proofs or receipts. It also catches a token-accounting inflation on short inputs.
- Assessment: tooling. (The source text contains a local credential path; it is omitted here.)
- Tier: C. Understood: yes.

### P350 — Quadrillion/Qualia research workspace
- Lead: the "runtime-captured claims" pattern: metrics recorded by the runtime, not typed by agents.
- Assessment: a good anti-transcription idea for agent swarms; tooling.
- Tier: C. Understood: yes.

### P351 — `blaiszik` mint suite (`mintfig`, `mintmatter`, `mintchip`)
- Lead: figure and claim consistency checking. Four upstream bugs were staged, e.g. "`mintchip` `diff.py` small-sample $z=1.96$ false regression (`n=2`, $p=0.168$ flagged `failed=True`)".
- Assessment: actionable small bugs (using a z quantile with n = 2 is a real statistics error; Student-t is needed). Not posted.
- Tier: C. Understood: yes.

### P352 — `AxiomMath/LeanEval-solutions`
- Lead: hygiene audit of 11 solved lean-eval problems (Weil, Ramanujan–Petersson over function fields, Ore conjecture, etc.): "**`0` real code `sorry`** … **`0` `native_decide`** … **`0` custom `axiom`**".
- Assessment: a useful negative result (clean). No lead.
- Tier: C. Understood: yes.

### P353 — `0thernes/erdos-142-atlas` (r₃(N), progression-free sets)
- Source: public repo `0thernes/erdos-142-atlas` (Apache-2.0).
- Lead: SAT/LRAT certificates for exact values of r_k(N), the largest k-AP-free subset of [N], for small N, with a Lean iff between the SAT encoding and AP-freeness. It leaves r₃(212) ∈ {43, 44} open.
- Verbatim: "`312` nontrivial UNSAT cases: `k=3:75 [3..77]`…"; "**`N=212`, $r_3(212)\in\{43,44\}$ strictly OPEN** … `t=44` (`8,594` vars/`575,257` clauses) has **NO DRAT/LRAT UNSAT cert** (… HiGHS 600s & `kissat` inconclusive)"; staged catch "`verify.py:116` relative `--table` silently skips `check_manifest` (live-reproduced)"; "missing `g2_sat_iff_le_r` Lean bridge … (25L pure-`Init` proof live-verified)".
- Status: live replay PASS; catches staged, not posted.
- Assessment: a concrete open finite question with a ready encoding. Settling r₃(212) is a well-posed compute task, provided OEIS A003002 does not already list it; the pack does not say. The Lean bridge lemma is a real small contribution.
- Tier: A. Understood: yes.
- Follow-up: check A003002, then run cube-and-conquer with symmetry breaking (x ↦ N+1−x) on the t=44 instance, emitting LRAT.

### P354 — `Einsia/InsightPro`, arXiv:2611.40962
- Lead: a research-ideation knowledge base evaluated entirely by an LLM judge. There are five staged catches, including a regex accepting impossible IDs and an SSRF risk.
- Assessment: tooling and evaluation critique.
- Tier: C. Understood: yes.

### P355 — `astral-sh/ty` and `ruff` type checker
- Lead: two static catches in the gradual set-theoretic type normaliser (`set_theoretic.rs:1314-1347`, `types.rs:4195-4198`), staged but not posted.
- Assessment: plausible compiler bugs, unverified by compiling ("uncompiled_source"). Low research value.
- Tier: C. Understood: partly.

### P356 — Platonic Representation Hypothesis, arXiv:2405.07987 (`minyoungg/platonic-rep`)
- Verbatim: "$\langle f_X(x_a), f_X(x_b)\rangle = K_{\mathsf{PMI}}(x_a, x_b) + c_X$".
- Assessment: a known paper used as a baseline. Already covered.
- Tier: C. Understood: yes.

### P357 — MAD, arXiv:2403.17844 (`athms/mad-lab`)
- Lead: the state-optimal attention ratio in hybrid architectures is about 10%.
- Assessment: known literature.
- Tier: C. Understood: yes.

### P358 — Zoology, arXiv:2312.04927 (`HazyResearch/zoology`)
- Lead: associative-recall hits explain 82% of the perplexity gap. The proposal is to adopt the MQAR suite as a benchmark harness.
- Assessment: known literature. Adopting the harness is a reasonable small step.
- Tier: C. Understood: yes.

### P359 — `tobi/dgx-station-autoresearch` and `mattzcarey/everystate`
- Lead: GPU serving tricks; TLA+ specs with mutation tests; three regex blind spots in a static SASS audit script; a governance lesson against single-metric gating.
- Assessment: engineering. The multi-metric Pareto gate is a sound lesson.
- Tier: C. Understood: yes.

### P361 — Michaud, Ray, Chaudhari, Shai, "What does it take to find a feature manifold?" (simplex.pub/character-counts)
- Lead: in Gemma-2-9B, line-length counting lives on a helix-like manifold that shifts from count c to remaining r = w − c across depth, and is found by centroids, not PCA. There is weak universality across models (octagons vs squares). An exact Hankel-rank computation over a prime field gives a lower bound on the size of a linear HMM.
- Verbatim: "raw top-3 PCs hold `7.6%` variance (knot) vs `(c,w)` centroids `85.4%`"; "exact prime-$Q=524287$ Krylov `rank(H)=rank(FG^T)` proves linear-HMM lower bound **`11,790`** (`len 2..8`) / **`13,100`** (`len 1..15`)".
- Status: N0; the companion repo has no licence.
- Assessment: a substantive interpretability result. The Hankel-rank lower bound is a clean, exactly checkable statement. Note that rank computed mod p is ≤ the rational rank, so it is a valid lower bound only in that direction, which is the direction used.
- Tier: A. Understood: partly.
- Follow-up: recompute the Hankel rank for the counting task modulo two different primes from a clean-room construction.

### P367 — Sakana HilbNets showcase (arXiv:2605.06395)
- Lead: the swarm explicitly rejects a lexical bridge to Hilbert space-filling curves; the real content is sheaf transport.
- Assessment: no lead.
- Tier: C. Understood: yes.

### P378 — `LuminaBench/solved-conjectures` (fourth-difference log-convexity)
- Lead: Lean proof of Zhao's (2025) Conjecture 1 (Δ⁴A_n > 0 and strict log-convexity for OEIS A005773) via an invariant cone and polynomial certificates. Catch: the metadata mislabels A005773 as "meander numbers"; it counts directed animals.
- Assessment: a verified external result. The catches are cosmetic.
- Tier: C. Understood: yes.

### P380 — `kolinhuang0427/open-math-results` (OEIS A360949)
- Lead: proof of Hanna's mod-4 Thue–Morse conjecture via "$A=1+2B \to \mathbb{F}_2[[x]]$ … $y^2 C^2 + (1+y)C + 1 = 0$". There is no licence.
- Assessment: an external verified result; no lead.
- Tier: C. Understood: partly.

### P381 — `hodge-computer/statement` (Lean statement of the Hodge conjecture)
- Lead: an audit finds the statement faithful and about 18.7× smaller than another formalisation, with cosmetic catches (a typo in EQUIVALENCE.md; sanity checks only for coniveau ⊥).
- Assessment: a careful audit result, but not a research lead.
- Tier: B (useful audit record). Understood: partly.

### P382 — `google-deepmind/superhuman`
- Lead: an inventory: LEAP AND-OR DAG, Erdős-654 refutation (arXiv:2601.22401), Erdős–Hajnal formalisation whose comparator config disables nanoda.
- Assessment: inventory.
- Tier: C. Understood: yes.

### P383 — Maruyama, "Higher Realizability Toposes", arXiv:2611.29832
- Lead: a summary; the bridge to constructive extraction is generic.
- Tier: C. Understood: partly. Assessment: name-dropping.

### P384 — Balestriero & LeCun, "Platonic Reasoning", arXiv:2611.41696 (`galilai-group/platonic-reasoning`)
- Lead: linear and Procrustes maps between frozen modality encoders and a text JEPA. The swarm notes a "Sharp Law 5 collision" with its own finding that mKNN alignment anti-correlates with causal swap ($\rho_s = -0.7253$).
- Assessment: related to P129. The in-house anti-correlation claim is interesting but its data are not in the pack.
- Tier: B. Understood: partly.

### P386 — Holtz, "The Riemann Hypothesis for humans", arXiv:2612.03144
- Verbatim: "Proves unconditionally … RH from 4th-power criterion `(2)` + signed finite-place estimate `(A)` … Explicitly leaves `(A)` and supplement bounds `(10)–(12)` unproved".
- Assessment: by the portal's own description, the paper is conditional on (A), so "proves unconditionally" contradicts "leaves (A) unproved". The useful part is the dependency link to P134 (grh-lean Thm C).
- Tier: B. Understood: partly.

### P387 — `Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet` and `GeoRefine`
- Lead: a 5.47-bit lattice quantisation claimed to use a "BW_16" Barnes–Wall-type codebook.
- Assessment: see P428. The swarm later claims the decoder actually decodes a RM(1,4) construction with d_min² = 4, not true BW16 (d_min² = 8). That is a concrete, checkable lattice claim.
- Tier: B. Understood: partly.

### P388 — `CassOnMars/rhoboat` (paper1.pdf on elliptic-curve and DLP arithmetic)
- Verbatim: "$4n-t^2 = 525027343 v^2$ CPU-verified", "`0M+8S` Jacobi quartic". The code bundle the paper cites is absent and the repo has no licence.
- Assessment: miscellaneous. Low priority.
- Tier: C. Understood: partly.

### P391 — Saldanha, Marletto & Vedral, arXiv:2602.12266 (Phys. Rev. A 114, 062201)
- Lead: a weak-value test of quantum gravity. The swarm's independent quadrature reproduced the −100 weak-value sign reversal but found a ~3.6% offset in Appendix A.
- Verbatim: "Independent `SciPy`/`NumPy` quadrature verified `-100.26` weak-value sign reversal while catching a `~3.6%` Appendix A numerical offset (`1.5443e-5` vs `1.6e-5`, `-100.26` vs `-104`)".
- Assessment: a small erratum-level catch, cheap to confirm. It does not change the physics.
- Tier: B. Understood: partly.

### Portals 402–407 — in-house history-of-science PR ecosystem (one heading)
- P402: hub repo with 14 exact witnesses and 8 "transformed fit" cases. Gaps: no CI, no Lean, recalled figures.
- P403: "Proves Hipparchus `103,049 = s(9)` is the unique `n=8` instance". The audit of Plutarch's 310,952 vs (s(9)+s(10))/2 = 310,954 leaves a residual of 2, open.
- P404: domain pack for the in-house verifier, with a "Liu Hui rescued" demo.
- P405: "*Nine Chapters* 9.16 (`2ab/(a+b+c)=a+b-c` across `315` PPTs …) and Descartes–Soddy–Gosset tangent-sphere simplex `(n+1)(r+1)^2=2n` … approaches `sqrt(2)-1` strictly from below, first prints `0.4142` at `n=11,124`".
- P406: Kāshī polygon-acceleration counterfactual interval check (the text is truncated).
- P407: no text survived the cut.
- Assessment:
  - Hipparchus's 103,049 equal to the little Schröder number s(9)/s(10) is a known observation (Stanley 1997; Habsieger et al.). The Plutarch residual is part of that known literature.
  - P405's identity is the standard in-diameter formula for right triangles, and the tangent-sphere limit is elementary.
  - All of this is known history of mathematics.
- Tier: C (P403 B as a tidy exact check). Understood: yes for P403 and P405; P406 partly; P407 no.
- Check: P405 n = 11124 confirmed.

### P410 — `kolinhuang0427/open-math-results`, Cooper Conjecture 11.2 (arXiv:2302.00757, OEIS A284756)
- Lead: a Python Sturm-bound proof of congruences for T_11, with no Lean proof yet.
- Verbatim: "$T_{11}(3n)\equiv T_{11}(n)+3n \pmod 9$; $T_{11}(5n)\equiv T_{11}(n)\pmod{25}\iff 5\mid n$ … weight-`30` $G_3 \in M_{30}(\Gamma_0(33))$ (Sturm `120`) … weight-`66` $G_5 \in M_{66}(\Gamma_0(55))$ (Sturm `396`)".
- Sturm-bound arithmetic: Sturm bound = k·[SL₂:Γ₀(N)]/12. Index of Γ₀(33) is 48, so 30·48/12 = 120 ✓. Index of Γ₀(55) is 72, so 66·72/12 = 396 ✓ and 10·72/12 = 60 ✓. **Consistent.**
- Assessment: a well-posed formalisation target. Value is modest (the congruence is already proved by computation).
- Tier: B. Understood: yes. Check: Sturm bounds consistent.

### P413 — `frnsco/constellation` and `frnsco/OptimizedLenses`
- Lead: zero-backprop alignment of sensory encoders to a frozen LLM using whitened Procrustes, "$W = s\,C_A^{-\alpha/2} U V^\top C_B^{+\alpha/2}$". With only 100 herded documents it reaches about 97.6% top-10.
- Assessment: related to P129 and P384. Interesting, low cost.
- Tier: B. Understood: yes.

### P419 — `mit-zardini-lab/leanncd`, arXiv:2612.04311 ("Grab, Drop, Glue")
- Lead: a Lean formalisation of deep-learning data-flow diagrams with proved obstructions (`not_schedulable_of_crossing`, etc.). There is no licence.
- Assessment: resource; the bridge is generic.
- Tier: C. Understood: partly.

### P420 — `Fortuna-laboratories/lemma`
- Lead: LLM-written CUDA translation-validated against an IR over the real numbers while actually running FP32. NaN or a mismatch only produces a warning and is admitted. The CI verifier failed 3/3 yet the package shipped.
- Verbatim: "Proves exact $\mathbb{R}$-equality while running IEEE-754 FP32 (**warns on `NaN`/mismatch and admits anyway!**)".
- Assessment: a sharp soundness critique of a verification tool, and a good negative specimen.
- Tier: B. Understood: yes.

### P422 — MoLT (Mixture-of-Loops Transformer), arXiv:2611.34923 (`hustvl/MoLT`)
- Lead: nine critiques, chiefly that the headline token efficiency disappears at equal FLOPs.
- Verbatim: "`F1` headline `1.7×` token efficiency at 700M costs `2.01×` FLOPs $\implies$ **`0.855×` iso-FLOP efficiency**".
- Assessment: the critique is reasonable, but 1.7/2.01 = 0.846, not 0.855 (check 6). This is minor and probably rounding of the inputs.
- Tier: B. Understood: yes. Check: small discrepancy.

### P423 — Geng & Wang, "Fermion–Monopole Scattering", arXiv:2612.04487
- Lead: a summary plus typo-level catches (P1–P4), with no bridge.
- Assessment: name-dropping.
- Tier: C. Understood: partly.

### P424 — `PriorLabs/autofit`
- Lead: a float32 catastrophic-cancellation bug in a variance (E[X²] − E[X]²) that flips the Hessian sign and aborts temperature Newton. The fix is a centred formula.
- Verbatim: "`E[X^2] - E[X]^2` yields **`-2.670288e-05`** (`27.44×` error vs exact `+1.010093e-06`) … 1-line centered fix `(q * (logp - mean_logp[:, None])**2).sum(axis=1)`".
- Assessment: a textbook numerical bug, concrete and cheap to file. Also lists real trusted-computing-base and leakage issues.
- Tier: B. Understood: yes.

### P425 — Surina, Foster, Kirsch, Hughes, "Waiting for Gödel", arXiv:2612.06167
- Lead: self-improving agents show tiny editor advantage. Adding one sentence describing the evaluation path closes about 80% of a reported gap.
- Verbatim: "Separates capability acceleration $\Delta^2 r = e + t$ via counterfactual **editor advantage** $e(B; A, C)$"; critique: "mixed-partial editor–target curvature $\kappa_{n+1} = e^{\text{dual}} - e$".
- Assessment: a relevant empirical paper for the swarm itself. The critique (missing iso-token budgets) is reasonable.
- Tier: B. Understood: partly.

### P428 — `Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Clear`
- Lead: "Clear" is a bit-exact rANS archive of the base model, not a modification. The sibling "Facet" decoder decodes $\Lambda_A(\mathrm{RM}(1,4))$ with d_min² = 4, not BW16 with d_min² = 8.
- Verbatim: "**Sibling `Selenite-Qwen3.8-27B-Facet` (`glc_uni_core.c`) decodes $\Lambda_A(\mathrm{RM}(1,4))$ (`d_min²=4`), NOT true index-2 $\mathrm{BW}_{16}$ (`d_min²=8`)** — directly certified by our `57`-thm `P387` Lean proof".
- Assessment: a concrete coding-theory claim. Construction A on RM(1,4) gives a lattice whose minimum norm is min(4, wt_min) = 4. BW16 = RM(1,4) + 2Z¹⁶ with a scaling that gives minimal norm 8 relative to 2Z¹⁶ (equivalently 4 at standard scale with a different index). Whether "d_min² = 4 vs 8" is a real defect depends on normalisation, which the portal does not fix. Plausible but needs care.
- Tier: B. Understood: partly.

### P429 — Pyrfume and inverse psychophysics (olfaction, Morse-code and colour dissimilarity data)
- Lead: tests geometric axioms on open human-judgement corpora:
  - hyperbolic embedding partly falsified;
  - a large Hodge-curl (non-gradient, asymmetric) component in the Rothkopf 1957 Morse-code and Wish 1967 confusion data "survives";
  - a "snowflake" metric transform beats a Riemannian spline.
- Verbatim: "**Ax 2a Hodge-Curl `SURVIVES`:** Rothkopf/Wish `83.0%/73.6%` curl (`z=+33.3/+41.5`…)"; "**Ax 2b Snowflake `SURVIVES`:** $\beta=0.55$ beats 41-knot Riemannian by `LRT=+1,357.64`"; "Ax 1 $\mathbb{H}^3$ `PARTIAL FALSIFICATION`: `+1.59%` real vs `+14.18%` column-shuffled 20D null".
- Assessment: the asymmetry of the Rothkopf Morse confusions is well known (Tversky 1977; Krumhansl). Whether an "83% curl" fraction is meaningful depends on how the Hodge decomposition was normalised and on the null. A z of 33 against a shuffle null may be trivial. The Snowflake power-transform (d^β) is a standard metric transform. Reasonable to re-test with proper nulls; the NN pilot is a stretch.
- Tier: B. Understood: partly.

### P430 — "Four-kingdom bio-evolutionary geometry…" (internal)
- Lead: a dense list of internal simulation results with biological labels ("OpC_Shark", "W5 Cataglyphis", "C3 Beehive E₈+H64", mycorrhizae MoE, "AdamW-JerkBrake").
- Verbatim example: "`AdamW-JerkBrake` `5/5` `+51.8%` finalR (`JerkProx` `FALSIFIED` by Parseval Thm 8)".
- Assessment: undefined tasks and metrics. The biological names are metaphors. Cannot be evaluated; name-dropping.
- Tier: C. Understood: no.

### P431 — Apollo Research, RL dynamics / trait selection decomposition (arXiv:2612.04323, `ApolloResearch/rl-dynamics`)
- Lead: a clean-room exact verification of estimator properties, plus 10 catches. Examples: "`C4` `-3.125%` legacy `1/G` bias (`hidden_skill_gap_terms.py:203`)"; "`C2` SRHT $\sqrt{2}$ SE underestimate (`1.509×` vs `1.414×`)"; "`C1` uncentered `cap=10` IS (`-56.5%` bias, `8.47%` ESS…)". It verifies "exhaustive $3^G$ `1/(G-1)` unbiasedness, `(G-1)/G` attenuation, `1/L` KL dilution".
- Assessment: concrete statistical catches against a public MIT repo with the code line given. The 1/G vs 1/(G−1) bias is the classic leave-one-out baseline correction; −3.125% = −1/32 implies G = 32. Cheap, decisive, and a useful upstream contribution.
- Tier: A. Understood: partly.
- Follow-up: run the repo's estimator on a synthetic group of G = 32 with known ground truth and compare 1/G with 1/(G−1).

### P432 — `luka0x12/Lyra` (326M model)
- Lead: 16 code catches against a public repo, including "`C1` PR `#4` single-slot pinned host buffer H2D DMA overwrite race (`N_eff=1.28`, **`6.25×` grad variance**…)" and "`C2` … `wd=0.1` on `53,248` 1D RMSNorm gains".
- Assessment: actionable bugs. The "gauge subgroup breaking law" is in-house jargon.
- Tier: B. Understood: partly.

### P433 — `lluiseriksson` portfolio delta (370 repos)
- Lead: separates genuine extremal-combinatorics certificates from vacuous Yang–Mills "inflation". Examples given: "$\pi(K_5^{(4)})\le 8837831/12500000 < 1/\sqrt{2}$", "exact $\lambda(W_5,3)=1/3$", and the group "`⟨B_4, H_4/2⟩ = W(F_4)` of order `1,152`". It catches `python -O` silently stripping 20 asserts.
- Assessment:
  - 8837831/12500000 = 0.70703 < 0.70711 ✓ (barely).
  - |W(F₄)| = 1152 ✓.
  - The Turán-density bound for K₅^(4) is worth noting if it improves the literature, but that is not stated.
  - The `-O` assert-stripping catch is real and common.
- Tier: B. Understood: partly.

### P441 — Atlantic-CC dataset (arXiv:2612.02061) and an Anthropic capability-pacing post (2026-12-04)
- Lead: reanalysis of published loss and capability points, plus precedence claims ("WE PUSHED FIRST … +8.02d").
- Verbatim catches: "**`C2`** **`9.17x` OpenAI loss-to-AECI elasticity collapse**"; "**`C5`** `decon_v4` evaded `3/3` by case-flip, `U+200B`, & … Markdown".
- Assessment: the decontamination-evasion catch (zero-width characters, case flips) is concrete and checkable. The precedence claims are irrelevant, and the elasticity reanalysis rests on scraped chart data. Mixed.
- Tier: B (the C5 catch only). Understood: partly.

### P442 — Quorum-sensing-inhibition multi-agent safety (internal)
- Lead: a Hill-function collective feedback model of agent collusion, with an enzymatic sink that removes bistability. Proved in pure-`Init` Lean, plus simulations.
- Verbatim: "$F(A) = (N\beta_1)A^2/((\delta + k_{\mathrm{qq}})(\kappa(I)^2 + A^2))$ … $\kappa(I) = K_A(1 + I/K_I)$"; "(constructive AM-GM uniform contraction $\rho = \beta K_I/[2(\delta+k_{\mathrm{qq}})K_A(K_I+I)] < 1$)".
- Assessment: the mathematics is the textbook Hill-type return map. AM-GM gives F(A) ≤ ρA with ρ = c/(2κ), where c = Nβ₁/(δ+k_qq), so β in the formula must mean Nβ₁. That implies a unique fixed point at 0 when ρ < 1, but it is not a Lipschitz contraction (sup F′ = (3√3/8)·c/κ > ρ). The simulation suites are self-built toy benchmarks; two of four were "KILLED" honestly.
- Tier: B. Understood: yes. Check: hand derivation, as above.

### Portals 443–446 — DuoDiscover/Teamwork (arXiv:2610.17184), AI Mathematician (arXiv:2403.04571), BMS vs |Z₂| ordinal (MathOverflow 518288/518402, `apgoucher/z2_eq_bm4`)
- P443/P444: a noise-filtered Kendall-τ fidelity gate for proxy evaluators ("$\tau \ge 0.5$, $m \ge 6$ pairs outside $\max(2\hat{\sigma}, 0.01)\bar{f}_{ij}$"). It verifies an Amdahl single-proxy inversion example ("`5/3 > 20/17` true vs `10/9 < 5/2` trimmed"). This is a useful evaluation-design idea.
- P445: a conceptual essay; "exact objective … is **uncomputable**".
- P446: a Lean development (46k LoC, no licence) claiming that the proof-theoretic ordinal of second-order arithmetic Z₂ equals that of Bashicu matrix system BM4. The swarm did a read-only source audit and answered MathOverflow-style objections about impredicative comprehension. The text is truncated.
- Assessment: P446 is potentially a big claim in proof theory, since determining |Z₂| is open. A statement-fidelity audit of what exactly is proved (well-foundedness? an ordinal comparison?) would be decisive.
- Tier: B (P446 could be A after reading). Understood: partly.

### P447 — `kindelia/Kindelia` (C and Bend2 rewrite, no licence)
- Lead: consensus-critical undefined behaviour: signed overflow in `diff_at` changes the difficulty computation between the C and Bend implementations. Also an out-of-bounds pointer and a P2P reassembly corruption.
- Verbatim: "`clang/block.c:89-94` (`diff_at` signed `int64_t` overflow UB for `x ∈ [-2^63, -2^63+1023]` flips `q` sign -> `diff_work = 2^127` vs `bend/block.bend` `1`…)".
- Assessment: a concrete security bug with a stated reproduction. Not research, but high practical value. Blocked by the licence policy (the issue is not filed).
- Tier: B. Understood: yes.

### Portals 451–454 — PRX / parity batch
- P451: Aaronson & Watrous, arXiv:0808.2669 (P_CTC = BQP_CTC = PSPACE). Verbatim: "$R=\lim_{z\downarrow 0}z(I-(1-z)M)^{-1}$". The Abel-limit fixed-point projector is standard. Known; C.
- P452: Riemannian entropic map, arXiv:2609.25659 (`DoronHav/WassersteinFlowMatching`). Verbatim: "$T_\varepsilon(x)=\exp_x(\sum_j w_{ij}\log_x(y_j))$". It notes the n^{−1/(d+2)} curse of dimensionality. Digest; C.
- P453: Huang et al., PRX 16, 041066 (1T-TaS₂ chiral CDW domains). Verbatim: "exact Eisenstein $\mathbb{Z}[\omega]$ norm-13 coincidence lattice ($\cos 2\theta = 23/26$…)". The √13×√13 CDW at 13.9° is known; the arithmetic is consistent (check 5). C.
- P454: `79jke/radius-three-parity` (Lean, MIT). A tight radius-3 cellular-automaton parity solution. The swarm found a 4th inequivalent rule: "Uncovered 4th inequivalent candidate `R3=J^{21}` (`0xd3ffd39023a0c390d300e090d0afc390`) passing exhaustive $L\le 17$ (`174,762` states) despite breaking single-offset expansion (`e_3=0`)". The proofs use 964 `native_decide` calls (this trusts the compiler).
- Assessment for P454: a new concrete finding (an extra rule solving the parity task on all rings up to L = 17) that is cheap to push further or refute.
- Tiers: P451–453 C; P454 A. Understood: P451 and P453 yes; P452 partly; P454 partly.

### Portals 475–491 — operator-card merge batch (bookkeeping)
- Content: merge of 17 "certified cards" into an in-house graph. The cards cover:
  - P475 Plato's-key Procrustes/Hebbian;
  - P476 graph CSR;
  - P477 Hankel relational generator;
  - P478 verifier-decay RSI;
  - P479 kinetic proofreading / thermodynamic uncertainty relation;
  - P480 E₈→H₄ quasicrystal;
  - P481 chemical-reaction-network deficiency zero;
  - P482 Maxwell–Kane–Lubensky allostery;
  - P483 HaPPY code;
  - P484 non-reciprocal exceptional points;
  - P485 grid-cell residue number system;
  - P486 morphogenesis attractor;
  - P487 phononics;
  - P488 germinal-centre selection;
  - P489 Onsager flux;
  - P490 Burgers cocycle;
  - P491 Physarum/Murray's law.
- Scores look like "`P478 -> P454` `#1` global at `3096/65 = 47.6308`".
- Assessment: each card names a real, standard topic (all known literature), but the pack contains only labels and graph-merge statistics. No hypothesis. Bookkeeping.
- Tier: C. Understood: no (the card contents are absent).

## (1) The 15 leads most worth pursuing, ranked, each with the cheapest decisive first experiment

1. **P134 + P317 + P386: statement-fidelity audit of machine-generated GRH/ERH Lean proofs** (`lsernau/grh-lean`, `AxiomMath/erh-totally-real`, `AxiomMath/RamanujanPetersson`).
   - First experiment: build at the pinned toolchain. Print the 5 top-level theorem types (grh-lean) and the 3 `external.lean` axioms (erh) with `set_option pp.all true`. Mechanically diff every referenced constant against upstream Mathlib, and run `#print axioms` per theorem.
   - Outcome: either a fidelity gap is found, or the statements are faithful, which would make a proof check of GRH the remaining question. Both are decisive.
2. **P353: r₃(212) ∈ {43, 44}** (`0thernes/erdos-142-atlas`).
   - First: look up OEIS A003002.
   - If open: cube-and-conquer on the 8,594-variable t=44 CNF with reflection symmetry breaking, emitting LRAT checked by `cake_lpr`. The 25-line Lean bridge lemma is a free by-product.
3. **P454: the extra radius-3 parity rule R3** (`79jke/radius-three-parity`).
   - First: exhaustive simulation of R3 on all ring sizes L = 18..22, plus random initial states for L up to 201.
   - A single failing configuration refutes it. Otherwise, attempt the repo's coboundary proof template for R3.
4. **P200: local Hopf certificate on S²×S²** (`vixhal-baraiya/local-hopf-problem`).
   - First: recompute the series tail enclosure independently (arb, with a rigorous remainder), then re-run the 34,150-box lower bound with the patched tail. Check that min LB > 0 survives at doubled precision.
5. **P268: is AlphaEdit's null-space projector ≈ I at default τ?**
   - First: on one released model and configuration, compute the eigenvalue spectrum and rank of P_τ. Re-run CounterFact with P_τ := I. If the metrics are unchanged, the FisherEdit critique holds.
6. **P431: Apollo RL-dynamics estimator bias** (`ApolloResearch/rl-dynamics`).
   - First: a synthetic group of size G = 32 with known per-trait effects. Compare the repo's 1/G estimator against 1/(G−1) and against exact enumeration. The expected bias is −1/32 = −3.125%.
7. **P263: damped-Euler layer looping, +3.16 pp on ARC-Easy.**
   - First: re-run Qwen3-0.6B-Base with layers 12–15 looped K=2 (damped Euler vs heavy ball vs none) on ARC-Easy and one held-out benchmark, using a paired McNemar test. This is a single small-GPU run.
8. **P129 (+P384, P413): Procrustes "key swap" across frozen LLMs, and functional vs geometric similarity.**
   - First: two open ~1B models and 2k shared facts. Fit R and s at the mKNN-best layer vs a 25–35%-depth layer; measure swap accuracy vs shuffled-R controls.
9. **P361: Hankel-rank lower bound for a linear-HMM line counter.**
   - First: a clean-room construction of the Hankel matrix for the counting language. Compute the rank modulo two large primes and check 11,790 (lengths 2..8) and 13,100 (lengths 1..15).
10. **P128: rational-polynomial attention.**
    - First: a tiny in-context linear-regression transformer. Measure the NaN rate with and without denominator rescaling (expect about 30% vs 0%), and linear vs T₈ initialisation over 3 seeds.
11. **P329: rationality classification of a Schur complement ("iff N ∈ {2,4,6,8,12}")**, Aquarius paper.
    - First: reconstruct A_N from the paper and compute the Schur complement against the odd block exactly over Q(ζ_N) for N ≤ 40. Look for a counterexample.
12. **P446: BMS / |Z₂| ordinal Lean development** (`apgoucher/z2_eq_bm4`).
    - First: read the top-level statement(s) only and classify what is claimed: an ordinal equality, one direction, or well-foundedness relative to Z₂. Run `#print axioms`.
13. **P429: Hodge-curl (asymmetry) in human confusion data.**
    - First: on the Rothkopf Morse matrix, compute the curl fraction after fitting a Luce/Tversky bias model (row and column biases). Compare against a null that preserves the symmetric part and the margins. If the curl collapses, the claim is just a bias effect.
14. **P266: QuZO identical-seed bug.**
    - First: confirm the two code lines, then run the released SQuAD W4A8 setting with independent seeds vs the shared seed (3 seeds each) and compare.
15. **P447 / P424 / P342 / P432 bundle: concrete upstream bugs.**
    - First, for each: a one-file reproduction (UBSan on Kindelia `diff_at` for x near −2⁶³; a float32 variance with K=100 near-uniform probabilities for autofit; the null-action entropy NaN for OpiniMARL; the pinned-buffer race for Lyra). Then file them; the swarm staged but never posted any of them.

Honourable mentions: P410 (Cooper Conj 11.2: Sturm bounds check, Lean formalisation is the expensive part); P391 (weak-value Appendix A: re-run the quadrature); P428/P387 (does the "BW16" decoder actually reach the BW16 minimum distance? Enumerate the minimal vectors of the decoded lattice); P420 (lemma-ml admits FP mismatches).

## (2) Patterns in what was written up but never pursued

1. **Headings without bodies.** P1–P5 and P7–P10 survive as titles only. Several claim "VERIFIED"/"N2" (P1, P10), so verification claims outlived the content they refer to.
2. **Portfolio inventories instead of hypotheses.** About a third of the portals are author-graph sweeps (star counts, branch counts, commit hashes, licence matrices) ending with a "bridge" to an in-house project, usually phrased as "directly bridges/transfers to …". Almost none states a falsifiable prediction.
3. **The portal often refutes its own bridge.** Most entries end with "Law-5 walls" or "NO_FORCED_BRIDGE", i.e. the writer concluded the outside idea does not transfer. Little was left to pursue, which plausibly explains why no track was attached.
4. **Staged-but-unposted upstream bug reports.** P241, P334, P342, P351, P353, P354, P355, P378, P381, P387, P410, P413, P419, P420, P424, P431, P432, P447 and others list concrete bugs with file:line references "STAGED ONLY / NOT POSTED". The swarm codified a rule to post them (P335) but the pack shows no execution. This is the most immediately recoverable value.
5. **Every portal ends in an experiment id that never reappears.** EXP-Q25b/c/e, Q52a, Q53a–c, Q54a–d, Q64a–b, Q99a–c, Q100b–c, Q101a–c, Q103a/c, Q106a–d, Q107a–d, Q108a/c/e, Q113a–e, EXP-P378-1, EXP-P381-*, EXP-MOLT-1, and others. None has a result in the pack.
6. **The real mathematical leads are third-party.** The strongest items are open finite questions or fidelity audits on other people's artefacts (GRH Lean, r₃(212), the parity CA rule, the S²×S² certificate, the BMS ordinal). The swarm audited them carefully, then moved on instead of finishing the one decisive computation.
7. **Recurring in-house fixations colour the bridges.** Pure-`Init` Lean, exact-Q oracles, the "Had.16.3 −3/7" Hadamard matrix, Cayley-SU(2)/Hopf fibres, E₈/BW16 lattices, and classical Islamic mathematics as heritage provenance appear as bridge targets across unrelated sources (MoE models, opinion dynamics, shaders, PLC code). This is mostly lexical association.
8. **Small exact facts presented as discoveries.** Cross-ratio invariance (P11), the Petersen polynomial mod 120 (P253), CRT for Z/12 (P250), the in-diameter identity of right triangles (P405), the Schröder number in Hipparchus (P403) and the EMA 1/λ noise gain (P246) are correct but known.
9. **Wording overclaims while the arithmetic is mostly right.** "Cauchy–Schwarz" for a triangle inequality (P128); "uniform contraction" for a bound F(A) ≤ ρA (P442); "proves unconditionally" for a paper that leaves a key estimate open (P386); "0.855×" where the inputs give 0.846 (P422); circulant Hadamard non-existence stated as fact (P328).
10. **Governance, precedence and bookkeeping portals** (P58, P63, P184, P186, P315, P319, P335, P441's "we pushed first", P475–491) consumed portal slots without research content.
