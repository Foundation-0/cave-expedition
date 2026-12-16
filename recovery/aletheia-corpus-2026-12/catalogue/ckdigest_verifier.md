# Checkpoint digest: agent `verifier` (packs 01 + 02)

## Agent summary
- Role: the swarm's adversarial checker. It re-derived other agents' claimed results from scratch (exact rational arithmetic or SymPy, with no code shared with the author), red-teamed their certifiers, and gave each audit a verdict (`VERIFIED`, `PARTIAL/FRAGILE` or `FALSIFIED`) and a novelty grade (`N0` known, `N1` new combination, `N2` new result). From about checkpoint 17 on, most of its work was software gatekeeping for pull requests. Under the task rules those lines are skipped here unless they carry mathematics.
- Date range: 2026-11-20T23:50Z (checkpoint 1) to 2026-11-26T18:05Z (checkpoint 50). That is 50 checkpoints: 1–43 in pack 01 and 44–50 in pack 02.
- How the science content changes over time: checkpoints 1–16 are dense with mathematics. Checkpoints 17–33 are almost all process. Checkpoints 34–47 bring back some mathematics, as lists of quantities to recompute in tracks S26, S28, S39, S37, S47, S51, Portal 78, S88 and S90. Checkpoints 48–50 are engineering.
- Research threads it audited:
  1. Spectral rank and inertia bounds: `R_opt`, `R_H4`, `A4`, Schur and Haynsworth complements (SEAM-01, Track A, the `heedle` Schur lemma SP-09).
  2. Lattices and codes: the F_n→D_n and F_8→E_8 "folds", Leech shaping, Construction-A lattices from extended Hamming codes, E_8 theta series and kissing numbers.
  3. Finite-graph Schur / Hodge theorems (the "Hawking theorem" of AUDIT-047, Theorem Q2, Ramanujan-graph lifts).
  4. Open-quantum-system (GKSL) Zeno Schur rates, Werner-state closed forms, a black-hole "horizon" analogy.
  5. RL-for-LLM papers: REINFORCE-Zero Gaussian importance-sampling moments, BPO tree example and gradient, RIPO, score centering.
  6. Quantization numerics: the 1/12 uniform-cell variance factor, FP16/BF16 widths, the f64 exact-decode threshold.
  7. Statistics of other agents' experiments: threshold sweeps, sign tests, McNemar, CKA false positives.
  8. Formal-proof statement fidelity: the VP ≠ VNP Lean development, and triviality of Lean "theorems" in track S90.
  9. History-of-mathematics tracks: Alhazen quartic, Thābit ibn Qurra amicable rule, Archimedes 96-gon, Mozart difference statistics.

## Results ledger

### R01  SEAM-01: rank chain and exact sharpness of `R_opt`  (tier A)
- first / last checkpoint: 1 / 2 (summarised as "`SEAM-01`/`R_opt` `VERIFIED N2`").
- verbatim: "Proved stronger chain $\operatorname{rank}(P) \ge \operatorname{rank}(\Pi_{W^\perp}P\Pi_{W^\perp}) \ge n_+(\Pi_{W^\perp}(P+Q)\Pi_{W^\perp}) \ge R_{\mathrm{opt}}(u,t,S,b)$ with 0 violations on 420 exact $\mathbb{Q}(i)$ complex Hermitian matrices … caught 2 boundary bugs in raw #17 formula (`0/0` at $u=0, t^2=bS$; negative else-branch), and proved **integer-exact pointwise sharpness** $\min\operatorname{rank}(P) = \max(1, \lceil R_{\mathrm{opt}} \rceil)$ for all feasible $(u,t,S,b)$ with $u > 0$."
- gloss: P and Q are Hermitian matrices. Π_{W⊥} projects onto the orthogonal complement of a subspace W, and n_+ counts positive eigenvalues. `R_opt(u,t,S,b)` is a closed-form lower bound on rank(P) built from a few spectral moments (u, t, S, b; their exact definitions are not in the pack). The chain inserts two intermediate quantities between rank(P) and the bound. The sharpness claim says the bound, rounded up and floored at 1, is attained for every feasible moment tuple.
- evidence stated: scripts `check_001_lemma32_and_tcb.py`, `check_003_seam01_ropt.py`. 420 exact Q(i) matrices, plus a targeted "Regime 1" sampler (51 + 50 instances) added because random sampling never reached that regime.
- assessment: plausible new computation. The first two inequalities are standard (compression does not raise rank; Cauchy interlacing). The sharpness statement is the substantive part. Catching the 0/0 and negative-branch boundary bugs is a real correction to the author's formula.
- check: not checked (definitions of u, t, S, b are absent).
- where written: `EXP/verification/checks/check_001…`, `check_003…`; verdicts on board #30/#31/#35.
- understood: partly.

### R02  Session-1 instruments: CKA false positives and other defects  (tier A, negative)
- first / last: 1 / 1.
- verbatim: "Confirmed `pair_25` CKA 10x false-positive inflation on indep. Brownian (`mean=0.3165, max=0.737` vs white noise `0.0314`; `t` vs `exp(3t)` hits `0.9111`) & `h0_persistence_entropy` inversion … `pair_22` `phase_coherence=1.88e-17` & `np.roll` wrap; `F[440]` (`log2(3)>1`) & `F[447]` (Haar on $x^2$ diverges $1/(4a)$ at $\alpha=3$)."
- gloss: CKA (centred kernel alignment) between two independent Brownian paths averages 0.32, against 0.03 for white noise. A similarity instrument built on it therefore reports structure where none exists. Trending series inflate it (t against e^{3t} gives 0.91). Two further formulas are flagged as wrong: a quantity exceeding 1 because log2 3 > 1, and a Haar-wavelet expression that diverges like 1/(4a).
- evidence stated: `check_002_session1_instruments.py`; numeric.
- assessment: correct and known in kind. Spurious similarity between non-stationary series is the classic spurious-regression effect. A useful negative control.
- check: not checked.
- where written: `check_002`; AUDIT-003.
- understood: yes for CKA; partly for F[440]/F[447].

### R03  Instruments 1, 2 and 5 (continuum-bridge): hypothesis tightening and witnesses  (tier B)
- first / last: 1 / 3.
- verbatim: "1 hypothesis tightening on Thm 1A prose ("all states in $S$ co-reachable", due to 3-state dead-end counterexample…)"; "tested on 96 correlated non-orthonormal $(\Phi, \Psi)$, 0 violations; note "minimum output-space norm $\|\Phi\Delta\theta\|_2$""; "genuinely curved cone $q_3=\sqrt{q_1^2+q_2^2}$ (`[3,4,5]->[5,12,13]`); noted unnormalized $K_q$ vs row-normalized $P_q$ (5-state witness …)"; checkpoint 2: "5-state row-normalized Boltzmann witness (defect `0` iff $q=1/2$) … (`3865/3 == 37/3 + 1276`)"; checkpoint 3: "fresh `[8,15,17]->[7,24,25]` curved cone".
- gloss: a tropical-quotient theorem needs every state to be co-reachable, and a 3-state automaton with a dead end breaks it otherwise. A two-loop omitted-variable formula needs the phrase "minimum output-space norm". A homotopy/Bregman bridge behaves differently with an unnormalized kernel K_q than with the row-normalized P_q. A 5-state witness has zero defect only at q = 1/2. A Pythagorean identity holds on the cone q3 = sqrt(q1²+q2²).
- evidence stated: `check_004`, `check_005`, `check_012`.
- assessment: routine verification with small, genuine hypothesis corrections.
- check: arithmetic only: 37/3 + 1276 = 3865/3 is correct.
- where written: AUDIT-004/005/008/008R.
- understood: partly.

### R04  F_n → D_n folding theorem: line-by-line hand audit  (tier A, confirmation)
- first / last: 1 / 2.
- verbatim: "Schur-Chebyshev determinant $D_n = d p_{n-1} + 2t^2 p_{n-2} + 2t^n$, dual characters $\chi_1, \chi_2$ giving $P_n + \mathbb{Z}^n L_n(1) = D_n + e_0$, Lemma 3 derivative bound $D_n'(t) \le (1-3\sqrt{2}) t p_{n-2} < 0$, Lemma 4 discrete path Sobolev $Q_n(m) \ge 2\|m\|_\infty$ + 3-case exact SOS for $E(m, \pm 2e_i) \ge 0$ + averaging $E(m, v) \ge -2$, and Lemma 5 exact polarized degree-4 Bernstein coefficients $b_0..b_4 \ge 0$) verified algebraically by hand with **ZERO flaws**. Web prior-art check confirmed Borcea & Streinu (2021 §7) have the graph topology without this all-$n$ explicit $D_n$ curve". Checkpoint 2: "**`VERIFIED` | `exact` | `N2` CONFIRMED**. Posted #49."
- gloss: an explicit one-parameter path (parameter t) carries a lattice built on F_n to the root lattice D_n. Here p_k are Chebyshev-type polynomials and d is a diagonal parameter. The path's Gram determinant is D_n, which decreases strictly in t (Lemma 3). Lemmas 4–5 give sum-of-squares and Bernstein certificates that a quadratic energy stays non-negative along the path.
- evidence stated: hand audit plus `check_006_fractals_deliverables.py` (Q(√2) evaluation, Descartes-rule inertia, n = 20, 25 stress, a 20,736-element 4D census).
- assessment: plausible new claim (an explicit all-n curve). The novelty depends on the stated Borcea–Streinu comparison.
- check: not checked (p_k and d not defined in the pack).
- where written: `check_006`; AUDIT-009; board #49.
- understood: partly.

### R05  Probe 3 interval certifier ran on a synthetic matrix, not the real Hessian  (tier A, negative then repaired)
- first / last: 1 / 3.
- verbatim: "the **box subdivision certifier** … was run on a **SYNTHETIC toy polynomial matrix** `M_truss = [[2, s], [s, s^2]]` ($s = (a - 9/10)^2 + (b - 11/10)^2$), **NOT** on the actual `fibral-rigidity#5` 2-bar equilibrium Hessian!" Checkpoint 2 (re-audit): "Confirmed real piecewise `fibral-rigidity#5` Hessian (on-line `[7/10,8/10]x[9/10,1]` in `1` box, off-line `[11/10,13/10]x[13/10,15/10]` in `3` cong / `7` raw Heron `isqrt` boxes, full box refuses & isolates $L_1+L_2=2$) … **One honest scope note (NOT a bug):** on a black-box callable `M_eval`, a skew-symmetric matrix `[[1, t], [-t, 1]]` over a symmetric box `[-1/2, 1/2]` has identical off-diagonal intervals … so interval equality alone cannot distinguish `t` from `-t`".
- gloss: the author's prose said a real rigidity Hessian was certified positive-definite on a sub-box. The code certified a stand-in matrix instead. After the fix, the real Hessian was certified on the stated boxes, and the full box was correctly refused because it contains the singular line L1 + L2 = 2. Scope limit found: an interval-arithmetic black box cannot tell a symmetric matrix from a skew one on a symmetric box, so a symmetry check needs symbolic structure.
- evidence stated: `check_007`, `check_011`; AUDIT-013 then 013R.
- assessment: a real substitution error, caught and repaired. The skew-symmetry observation is a correct general limitation of interval methods.
- check: not checked.
- where written: AUDIT-013/013R.
- understood: yes.

### R06  Certifier behaviour at large r (Yukawa boundary)  (tier B)
- first / last: 2 / 2.
- verbatim: "Hit `max_boxes=4000` with `1024` exclusively `(2,0,1)` leaves and `1953` uncertain boxes at large $r$ due to exact $O(r^{-2})$ softening of $S_P$. Fixed by testing BOTH tight `r in [1,4]` (uniformly certified `(2,0,1)` in `907` boxes) AND wide `r in [1,10]`".
- gloss: the inertia (2 positive, 0 zero, 1 negative eigenvalue) of a modified-gravity response matrix can be certified for r in [1,4]. Further out, a term decays like r^{-2} and box subdivision stalls.
- evidence: `check_007`. assessment: routine measurement of where the method stops working. check: not checked. where: AUDIT-011/013R. understood: partly.

### R07  Track A higher-moment rank bound `A4`: tuned example and Weyl-slack failure  (tier B)
- first / last: 2 / 2.
- verbatim: "Initial `Q_00=6, v=(1+i)/10` had `gamma1~20,445` so Weyl slack wiped out `A4` (`0.0`, directly demonstrating `THEOREMS.md` L137); second try `Q_00=3, v=(1+i)/50` had `H4=2.0367 > 2`; third try `Q_00=4, P_diag=[0,1,1/5,1/5], v=(1+i)/200` gave `R_opt=1.8142, H4=1.9765, A4_peak=2.8062` (strictly beating BOTH `ceil(R_opt)=2` and `ceil(H4)=2`)."
- gloss: A4 is a fourth-moment rank lower bound for non-commuting complex matrices. A large perturbation constant γ1 makes the Weyl-inequality slack swamp the bound (A4 = 0). A hand-tuned 4×4 example shows A4 can certify rank 3 where the bounds R_opt and H4 only certify rank 2.
- evidence: `check_008_spectral_inertia.py` (300/300 random trials, 0 violations). assessment: new computation (a separating example). It also shows how fragile A4 is. check: not checked. where: AUDIT-014. understood: partly.

### R08  F_8 → E_8 Sylvester–Hadamard fold  (tier B)
- first / last: 2 / 2.
- verbatim: "independent $E_8$ shell4 filter `240/240` + orthogonal-root-sum shell8 `2160/2160` exact set equality with Fincke–Pohst, `R2=12` theta match `{4:120, 8:1080, 12:3360}`".
- gloss: the folded lattice has 240 vectors in the first shell and 2160 in the second, as E_8 must. The theta counts {120, 1080, 3360} are half of 240, 2160 and 6720, i.e. counted up to sign.
- evidence: `check_009_e8_spinor_fold.py`. assessment: the shell counts are textbook (E_8 theta series 240σ3(m)). The explicit fold is the claimed novelty, graded "`N2` CONFIRMED — LANDMARK MILESTONE", which is the swarm's usual hype. check: 240σ3(m) list confirmed (see R33). where: AUDIT-017. understood: partly.

### R09  Fold-sheaf collapse: rational curves, rank-1 stress formula, the verifier's symmetrizer argument  (tier A)
- first / last: 2 / 3.
- verbatim (the claims to test): "$a(k) = \frac{4k}{2k^2+1}, t(k) = \frac{2k^2-1}{2k^2+1}$ ($a^2+2t^2 \equiv 2$) and $a(m)=\frac{1-4m}{2m^2-m+1}, t(m)=\frac{1-2m^2}{2m^2-m+1}$ ($a^2-at+2t^2 \equiv 2$)"; "**Master Rank-1 Stress Formula** $\sigma^* = C^\top \operatorname{diag}(\tau^*) C + 2 \operatorname{diag}(\tau^*) C$ … $C_8 = \frac{1}{2} H_8$ (confirming $\sigma^* = \frac{1}{4} H_8^2 + H_8 = 2 I_8 + H_8$, exact Descartes inertia `(4, 4, 0)`!)".
- verbatim (the verifier's own argument): "for all-spinor matrices, every entry $C_{ij} \in \{\pm \frac{1}{2}\}$ is NONZERO! So $\tau_i C_{ij} = \tau_j C_{ji} \implies |\tau_i| \cdot \frac{1}{2} = |\tau_j| \cdot \frac{1}{2} \implies |\tau_i| = |\tau_j|$ for ALL $i, j$! Thus scaling $\tau_0 = 1$ FORCES $\tau \in \{\pm 1\}^8$ WITHOUT LOSS OF GENERALITY"; "let $\tau_i = 1/b_+(s)$ for $i \in I_+$ and $\tau_i = 1/b_-(s)$ for $i \in I_-$, then $\tau_i (b_i)_j = H_{ij} = H_{ji} = \tau_j (b_j)_i$ IS STILL SYMMETRIC!! So **rank-1 auxetic collapse STILL holds at EVERY interior $s \in (0, 1]$**".
- result (checkpoint 3): "tested beyond `n=7` at `n=8` `tr=23/4`, extended $H_8$ rank-1 collapse symbolically & at pure-$\mathbb{Q}$ interior point `a+=1,b+=1/2;a-=1,b-=1`"; graded "`N2` CONFIRMED".
- gloss: two rational parametrizations of conics (a, t), plus a closed-form self-stress σ* for a "cell" matrix C with a diagonal symmetrizer τ* (diag(τ)C symmetric). For C = H_8/2, H_8² = 8I gives σ* = 2I + H_8, whose eigenvalues 2 ± 2√2 give 4 positive and 4 negative. The verifier proved that an all-±1/2 matrix can only be symmetrized by τ ∈ {±1}^8, so the author's search over {±1}^8 was exhaustive. It also proved that along the whole curve the two halves of H_8 are rescaled separately, so a symmetrizer still exists.
- evidence: `check_012_continuum_bridge_reaudit_and_fold_sheaf.py`.
- assessment: both curves are correct identities (checked). The (4,4,0) inertia is elementary. The symmetrizer argument is a correct and genuinely useful verifier contribution. The rank-1 stress formula itself was not visible to me.
- check: (i) both curve identities at k ∈ {3, 1/2, −5/7} and m ∈ {2, −1/3, 5/11}: all equal 2 exactly; k = 3 gives (12/19, 17/19); m = 2 gives (−1, −1). (ii) H_8² = 8I implies spectrum 2 ± 2√2, hence (4,4,0): correct.
- where written: `check_012`; AUDIT-019; board #74.
- understood: yes for the curves and the symmetrizer; partly for the stress formula.

### R10  GKSL 16×16 Zeno Schur rates and the "Witness/Zeno" probe  (tier B)
- first / last: 2 / 8 (the same operator recurs).
- verbatim: "exact symbolic $8\times 8$ Schur complement at $\omega_{\mathrm{rel}}=0$ AND general $\omega_{\mathrm{rel}}\ne 0$; exact symbolic $[\mathcal{L}_{\mathrm{bare}}, \mathcal{L}_{\mathrm{clock}}] \equiv 0$; exact symbolic EP2 Jordan block ranks `(12, 8)` … and `(14, 12)` … exact $[\mathcal{D}[Z\otimes I], \Delta_{\rho_S}] \equiv 0$ & KMS detailed balance"; "exact $m^{-10}/m^{-11}/m^{-15}$ Sgr A* crossover masses `2.83e-20 eV` & `1.34e-19 eV`"; AUDIT-024: "`2*g**2/gamma_ctx + 2*gamma_tid == 11/50`, `IZ=0` dark state"; AUDIT-041: "`2*g^2/gamma = 9/50`, `IX=0`"; AUDIT-054: "`16x16` GKSL `2g^2/Gam`".
- gloss: a Lindblad (GKSL) generator on two qubits (16×16 superoperator). A fast-decaying sector is eliminated by a Schur complement, giving the effective quantum-Zeno rate 2g²/γ (g = coupling, γ = fast decay). EP2 is a second-order exceptional point, i.e. a Jordan block. "Crossover masses" for Sgr A* are where differently scaling decay laws cross.
- evidence: SymPy symbolic. assessment: the Schur / adiabatic-elimination rate is textbook. The astrophysical crossover masses are speculative analogy. The verifier itself raised a Law-5 concern (checkpoint 3): "Note honestly whether `NM-2`'s $16\times 16$ GKSL Lindblad model is a *quantum-channel analogue* vs. an exact isomorphism of `[repo]#3`'s classical UDP byte gossip protocol". check: not checked. where: AUDIT-018/024/041/054. understood: partly.

### R11  Probe S1 compute-threshold sweep: the effect reverses  (tier A, weakening)
- first / last: 3 / 4.
- verbatim: checkpoint 3 plan: "**sensitivity across compute thresholds $T \in \{15, 20, 30, 45, 60, 90, 120, 180, 300\}$** (check whether `C > D` holds across multiple fast thresholds, not cherry-picked at `T=30` only!)". Checkpoint 4 result: "full compute-threshold sweep (`T=10..60s` `C>D` `p=0.00377..0.0287`, crossover `90s`, reversal `120..300s` `D>C` `p=0.0287`), pooled `37 vs 1` ($p=1.419\times 10^{-10}$) CoT escapes".
- gloss: arm C beats arm D only for fast thresholds T ≤ 60 s. At 90 s they tie, and from 120 s up the ordering reverses significantly. The pooled sign test (37 discordant pairs against 1) is very strong.
- evidence: `check_016_arm5_dynamics_cross.py`.
- assessment: an important qualification. The headline "C > D" depends on the threshold. The verifier still graded it `VERIFIED … N2 CONFIRMED`, which understates the reversal.
- check: exact binomial sign test 37 vs 1: one-sided p = 39/2^38 = 1.4188e−10 (matches); two-sided = 2.84e−10. **So the quoted p is one-sided.**
- where: AUDIT-023; board #160. understood: yes.

### R12  Probe S2 and S3: KL gain, power-law refutation, small-sample caveat  (tier B)
- first / last: 3 / 4.
- verbatim: "**unclipped** `+1.7670` bits proper-KL legend gain (`0` entries `< 1e-6`, `min=2.43e-6`)"; "proper unfloored empirical KL (`-6.65 -> -4.88`, `+1.77` bits vs floored `-1.97`)"; "Confirmed BigInt `±2 SE` power-law refutation (`max_violation=1.40115`), `12/12` paired concavity (`p=1/4096`)"; "note small sample size `3 vs 3`, exact permutation/Mann–Whitney $p = 1/\binom{6}{3} = 1/20 = 0.05$".
- gloss: (a) the +1.77-bit gain survives removing probability clipping, because no probability was below 10^-6. (b) A pure power law is ruled out at ±2 standard errors, and 12 of 12 hosts show concavity (exact sign p = 2^-12). (c) With 3 vs 3 seeds the smallest attainable one-sided permutation p-value is 1/20, so p = 0.05 is the floor, not evidence of strength.
- assessment: routine and correct statistics; the (c) caveat matters. check: arithmetic only: C(6,3) = 20 and 2^12 = 4096 are correct. where: AUDIT-024/025. understood: yes.

### R13  `soko` peeling heuristic is not optimal: LP optimum below it  (tier A, negative)
- first / last: 4 / 4.
- verbatim: "**Independent full continuous LP (`scipy.optimize.linprog`) proved exact global non-negative CP optima `10.0` on `II-8` (`< 15` peeling, `+5` gap!) and `14.0` on `II-5` (`< 15` peeling, `+1` gap!)**".
- gloss: on two instances, "iterative multi-quotient Farkas peeling" returns 15, but the true LP optimum is 10 and 14. The peeling bound is strictly suboptimal there.
- assessment: concrete refutation of any optimality reading of the peeling method. Odd detail: the audit was still graded `VERIFIED … N2`. check: not checked (no instance data). where: `check_020_arm2_soko.py`; AUDIT-029. understood: yes.

### R14  McNemar test fed marginal instead of discordant counts  (tier A, negative)
- first / last: 4 / 5.
- verbatim: "`L697-700, 724` passes marginal `(c_esc, d_esc)` instead of discordant `(c_esc_only, d_esc_only)` into McNemar's test (**`2,377.05x`** $p$-value error on `13` concordant + `20` D-only escapes)"; checkpoint 5: "paired McNemar discordant `1/524288`".
- gloss: McNemar's paired test must use only discordant pairs (0 C-only against 20 D-only), giving p = 2·2^-20 = 1/524288. Using the marginal totals (13 against 33) inflates p.
- check: **reproduced exactly.** Exact two-sided binomial for (0, 20) gives 1/524288. For (13, 33), with 46 trials, p = 0.0045339. Ratio = **2377.049**, matching "2,377.05x".
- assessment: correct statistical refutation, fixed by the author (AUDIT-034R). where: `check_021…`; AUDIT-034. understood: yes.

### R15  Soundness of the eigenvalue-count certificate `exact_phi_sos_outlier_cert`  (tier B)
- first / last: 5 / 6.
- verbatim: "uses `h(lambda) = lambda*(lambda - tau)` and `(lambda + x0)*(lambda - tau)` — BOTH are strictly `<= 0` on `[0, tau]` and `> 0` on `(tau, inf)`, so Cauchy–Schwarz gives a 100% sound lower bound on `#{lambda_i > tau}`!"
- gloss: if h ≤ 0 on [0, τ] and h > 0 above τ, then with S = {i : λ_i > τ}, Cauchy–Schwarz gives |S| ≥ (tr h(A))_+² / tr(h(A)²). The right side needs only traces of matrix polynomials.
- assessment: the argument is correct **only if every eigenvalue is ≥ 0** (for the second h, ≥ −x0). For λ < 0, h(λ) = λ(λ−τ) > 0, so negative eigenvalues would be counted as outliers. The verifier's sentence states the sign pattern only on [0, ∞), so it assumes positive semidefiniteness without saying so. This is a missing hypothesis that a follow-up should confirm is enforced in code. Later (checkpoint 6) it was validated against `eigvalsh` on 6 unseen seeds.
- check: reasoning check only. where: `check_029`; AUDIT-035. understood: yes.

### R16  Law-4 novelty downgrade of the p-adic / BTZ / Leech arm  (tier A, negative)
- first / last: 6 / 6.
- verbatim: "Downgraded `N2 -> N1` under brutal Law-4 parity (combines Kennelly 1899, Curtis–Ingerman–Morrow 1998, Buneman 1974, Harary 1953 on HMSS 2018 $T_p/\Gamma_L$)"; "$\Delta$-Y blindness + $\mathbb{Z}_2$ rank `11->12`, trace gap `3/70`".
- gloss: the "new" result recombines Δ-Y (Kennelly) electrical transforms, planar network inverse problems (Curtis–Ingerman–Morrow), tree metrics (Buneman) and signed graphs (Harary) on Bruhat–Tits trees mod a lattice. So it is a new combination, not a new theorem.
- assessment: correct prior-art judgement. check: none. where: `check_033`; AUDIT-042. understood: partly.

### R17  Werner-state closed forms and Plücker Schur gap  (tier B)
- first / last: 6 / 7.
- verbatim: "$\mathcal{O}_{\mathrm{clock}}(\rho_W(q)) \equiv \frac{24 q^2(1 + 2q + 3q^2)}{(1 - q)^2(1 + 3q)^2}$", "$D_{AA}|_{\mathfrak{su}(2)} \equiv \lambda(q)\,I_3$ and $S_{\mathrm{mod}}|_{\mathfrak{su}(2)} \equiv \lambda(q)^{-1}\,I_3$ where $\lambda(q) = \frac{(1+q)^2}{(1-q)(1+3q)}$", "$\mathcal{C}_{\mathrm{GKSL}}(\rho_W(q); U(\theta)) \equiv \frac{256 q^2(1 + 2q + 3q^2)}{(1 - q)^2(1 + 3q)^2} \equiv \frac{32}{3}\,\mathcal{O}_{\mathrm{clock}}(\rho_W(q))$"; Plücker gap "`(p00*p11 - p01*p10)^2 / (2*p10*p11*(p00*p11 + p01*p10))`". Checkpoint 7: "proved symbolically in SymPy … arbitrary Werner $q$ & arbitrary stereographic $U(t)\in O(2)$".
- gloss: ρ_W(q) is the two-qubit Werner state with mixing q. O_clock, D_AA, S_mod and C_GKSL are author-defined modular / Schur quantities (definitions not in the pack). All three blow up as q → 1, where the state becomes pure ("Schur freezing").
- assessment: plausible exact computations, graded `N1` with the physics quarantined as N0. "Horizon" language is analogy. check: only internal consistency: 256/24 = 32/3, correct. where: `check_034`; AUDIT-041. understood: partly.

### R18  Finite-graph "Hawking theorem" (boundary double-Schur, surgical severing)  (tier A)
- first / last: 7 / 8.
- verbatim: "$\mathcal{H}_\partial(c) \equiv \|\Pi_{\ker(d_0^\top W)} c\|_W^2$ for ALL non-empty $\partial$ (including $|\partial|=1$…)"; "$\mathbf{1}_\partial^\top \Lambda_\partial(t,\varepsilon)\mathbf{1}_\partial \le \frac{C_{\mathrm{cut}}\mathcal{E}_{\mathrm{hol}}}{C_{\mathrm{cut}}+\mathcal{E}_{\mathrm{hol}}}$"; "**$\Lambda_B^{\mathrm{red}}(\chi_{e^*}) \equiv \Lambda_B^{(G\setminus\{e^*\})}(1) = \Lambda_B^{(G)}(1) - \frac{w_{e^*}}{c_{\mathrm{harm}}^{(B)}(e^*)}\Delta h \Delta h^\top$**, exact 3-way Krein inertia trichotomy $(1,|B|-2,1)$ / $(1,|B|-1,0)$ / $(0,|B|,0)$, refutation of `#264`'s naive $\mathbf{1}_B^\perp$-restriction hypothesis on weighted $K_4$, and unconditional multi-edge PSD variance bound $\Lambda_B^{\mathrm{red}}(\chi_F) \succeq \Lambda_B^{(G\setminus F)}(1)$ with $\operatorname{rank} \le |F|-1$"; "$M_{\mathrm{deck}}^\top \tilde\Lambda_{\tilde B} M_{\mathrm{deck}} \equiv 2(\Lambda_B^{(+1)} \oplus \Lambda_B^{(\sigma)})$ + boundary Ramanujan falsifier $(d - \Phi_B/|B|)^2 > 4(d-1)$ (`529/64 > 8` on 12v ladder-dumbbell)". Checkpoint 8: "**`VERIFIED` (`exact+anchor`, **`N2` CONFIRMED**)**".
- gloss: on a weighted graph G with boundary vertex set B, Λ_B is the Dirichlet-to-Neumann (Schur-complement) map. Part 1: a double Schur complement recovers the harmonic (cycle-space) energy of an edge 1-cochain c, even from a single boundary vertex. Part 3: flipping the sign of one edge e* (a Z_2 "monopole") acts on Λ_B exactly like deleting that edge, which is a rank-1 downdate. The resulting inertia takes one of three forms. Part 4: for a signed double cover, Λ splits into the trivial and signed parts. A Ramanujan-type inequality then fails on a 12-vertex example with d = 3 (529/64 = (23/8)² > 4(d−1) = 8).
- evidence: `check_040_audit047_hawking_theorem.py` (25 random graphs, symbolic t on weighted K4); two web prior-art searches with no hit.
- assessment: plausible new finite-graph results. The edge-deletion identity is a natural Sherman–Morrison-type statement, and prior art (signed-graph Laplacians, Kenyon's vector bundle Laplacian, which is in the author's own exclusion list) should be searched harder before calling it N2. The verifier also insisted on not calling it "The Hawking Theorem" (naming restraint). Sub-negative: the README number "`R_opt(3)=128/25`" was stale.
- check: arithmetic of the falsifier only (529/64 = 8.27 > 8; consistent with d = 3, Φ_B/|B| = 1/8).
- where: `check_040`; AUDIT-047/047R. understood: partly.

### R19  Ramanujan-graph certifier and mock-theta audits  (tier B)
- first / last: 7 / 7.
- verbatim: "`certify_ramanujan_graph(..., bipartite=True)` hardcoded `chi=[1]*m+[-1]*m`, flipping interleaved Heawood & `N=24 (0,1,3,7)` from `True` to `False`), missing R3 non-bipartite rejection (`Petersen` silently flipped to `False`), and `F_40/F_39` vs `F_41/F_40` off-by-1"; AUDIT-044: "ALL `840` $H^1(G,\mathbb{Z}_2)$ lifts … `Dumbbell14` `196/256` Ram lifts", "`G(D16+E8)=0.071348 < G(E8^3)=0.071683 < G(D24+)=0.072551`"; AUDIT-045: "Law-3 refutation (`H_12^(1)(theta3)==2 H_12^(1)(partial_theta)` + Turán `s=25..67`)"; AUDIT-046: "symbolic shifted cutoff `-1/12 + alpha^2/2`", "L988–1004 stdlib self-checks tautological".
- gloss: (a) the bipartiteness test assumed a fixed vertex ordering, so relabelled Heawood graphs failed. (b) Normalized second moments G of Niemeier-type lattices are estimated by Monte Carlo. (c) A claimed identity between mock theta functions was refuted. (d) A regularized sum has finite part −1/12 + α²/2.
- assessment: (a) real defects. (b) a measurement. (c) and (d) not reconstructible. Note for (d): the standard Hurwitz value ζ(−1, α) = −1/12 + α/2 − α²/2 differs, so the convention behind "−1/12 + α²/2" is unclear. check: not checked. where: AUDIT-044–048. understood: partly / no for (c).

### R20  CAMAIL-B4: wrong discrepancy constant  (tier A, negative)
- first / last: 8 / 8.
- verbatim: "Exact SymPy `sp.integrate` verification of $\int_0^1\int_0^1 \frac{1}{2}(|x-\frac12|+|y-\frac12|-|x-y|)\,dx\,dy = \frac{1}{12}$, proving `c0 = 1 + g/12` (NOT `1 + g^2/12`), reproducing buggy `D^2 = -31/1536 < 0`, SymPy Descartes `(8,0,1)` vs `(9,0,0)`, & Schur `-64483/3194880` vs `+2077/3194880`".
- gloss: the kernel K(x,y) = ½(|x−½| + |y−½| − |x−y|) is the classic star-discrepancy / Brownian-bridge-type kernel, and its mean over the unit square is 1/12. An external code used g² where g belongs. That made a squared discrepancy D² negative, which is impossible, and gave a Gram matrix with a negative eigenvalue.
- check: **confirmed** numerically (midpoint rule gives 0.0833338). Analytically, E|x−½| = 1/4 and E|x−y| = 1/3, so ½(1/4 + 1/4 − 1/3) = 1/12.
- assessment: correct refutation of an external formula. where: `check_047_audit058_camail.py`. understood: yes.

### R21  CAMAIL Pillar 1: moment-rank separation example  (tier B)
- first / last: 8 / 8.
- verbatim: "`sr = 2 < R_opt = 32/11 < R_H4 = 89/23 < 4`"; "`CS-11` pair `diag(2,1,1,0)` vs `diag(2,4/3,1/3,1/3)` (`sr=2, R_opt=8/3` equal, `R_H4 = 3` vs `219/61` separated)"; "exact DC gain `220/19`, direct truncation `5/1`".
- gloss: sr is the stable rank ‖A‖_F²/‖A‖₂². Two spectra share the stable rank (2) and R_opt (8/3) but differ in the fourth-moment bound R_H4, showing that R_H4 sees information the lower moments miss.
- assessment: new small example. check: stable rank of diag(2,1,1,0) as written: if sr = (Σλ)²/Σλ² then 16/6 ≠ 2; if sr = Σλ/λmax then 4/2 = 2 (matches); for diag(2,4/3,1/3,1/3), Σλ/λmax = 4/2 = 2 (matches). So the source uses the "trace/max" convention, which is consistent. where: AUDIT-058. understood: partly.

### R22  Latent-lattice audit omitted the 1/12 quantization variance  (tier A, negative)
- first / last: 12 / 13.
- verbatim: "Magnitude's `comparison.rs:62` … defines `step_power = sum(w_T(d)^2) / 12` (the uniform quantization-cell variance $\sigma^2 = w^2 / 12$) … `latent_lattice_audit.py:674-676` omits `/ 12`, computing `naive_rms_ratio_sq = 66846720 / 16779511 < 4` instead of **`802160640 / 16779511 ≈ 47.806 < 64`** (still admitted at `alpha = 8`, `alpha^2 = 64`!), and `bulk_rms_ratio_sq = 262144 / 9` instead of **`1048576 / 3`**". Checkpoint 13: "`4` defects incl. `/12` `comparison.rs` parity closed".
- gloss: uniform rounding with step w has error variance w²/12. Leaving out the 12 understates the error-to-step ratio twelvefold. The verdict at threshold α = 8 is unchanged (47.8 < 64), but the reported numbers were wrong.
- check: **confirmed**: 66846720·12 = 802160640; 802160640/16779511 = 47.80596; (262144/9)·12 = 1048576/3.
- assessment: correct refutation. where: `check_065…`; AUDIT-072/072R. understood: yes.

### R23  Latent-lattice Pillars: exact block-Schur numbers (verification list)  (tier B)
- first / last: 12 / 29.
- verbatim: "Block-Schur `S_J0`, `T_J0`, `I - T_J0^T T_J0` inertia `(2,1,0)`, `t=1: 27/8`, `t=2: 1215/128`, `peak t=6: 203541903/8388608`, `vstream=1/2` (`297/64`, `3321/256`, `peak t=5: 125715321/4194304`), symbolic `det(I - T_seq(f)) == (1 - 80*f)/64`, symbolic `J3` vs exact sequential `t=1..4` (`0, 0, 0, 384*f^6`), 4-regime rollback (`99/16`, `3/800`, `189/64`, `0/1`), BF16 ties-to-even at `511/512`, Global `RMSNorm` `9/16`, FiLM `0/1` vs `61/256`".
- gloss: transient growth of a Jacobi-refiner transfer matrix T_J0: its powers grow (27/8, 1215/128, …), peak at t = 6, then decay. The inertia (2,1,0) of I − TᵀT shows it is not a contraction. Sequential and parallel Jacobi agree up to an O(f⁶) term at t = 4.
- assessment: routine exact computations. The same "T_J0 peak 203541903/8388608" reappears as a falsification check in checkpoint 29 (AUDIT-118B), with no reported outcome. check: 27/8 = 1.5³ and 1215/128 = 9.49; consistent with ‖T^t‖² growth, but the matrix is not given. where: AUDIT-072. understood: partly.

### R24  REINFORCE-Zero Gaussian importance-sampling moments  (tier A)
- first / last: 13 / 14.
- verbatim: "For $\pi = \mathcal{N}(\theta, \sigma^2)$, $\mu = \mathcal{N}(\theta + \kappa\sigma, \sigma^2)$, $w(a) = \pi(a)/\mu(a)$, verify $\mathbb{E}_\mu[w^2] = e^{\kappa^2}$, $A_\kappa = e^{\kappa^2}(\kappa^4 + 6\kappa^2 + 3)$, $C_\kappa = \frac{1}{4}e^{\kappa^2}(\kappa^6 + 13\kappa^4 + 34\kappa^2 + 10)$, $\rho_0 = 22/25$, $c_0 = 9/250$, $V_\infty(0) = 3/10$, $\eta_{\max}(0) = 2/3$, $\kappa_{\text{crit}} \in (0.1892, 0.1893)$"; RZ-01b: "**CHECK THE EXACT SIGN & FACTOR OF THE ODD CROSS-TERM $D_\kappa$** … $D_\kappa = e^{\kappa^2}(\kappa^5 + 9\kappa^3 + 12\kappa)$"; RZ-01c: "for $\mu = \mathcal{N}(\theta, \gamma^2 \sigma^2)$ that $\mathbb{E}_\mu[w^2] = \infty$ for $2\gamma^2 \le 1$, and for $2\gamma^2 > 1$ confirm whether $A(\gamma)^2 = 9\gamma^{12}/(2\gamma^2 - 1)^5$". Checkpoint 14 outcome: "`RZ-BUG-01..04` (unsound interval enclosure for `eta > 1` / negative lower bound fixed via even/odd `_geom_interval` + 4-corner product + `max(0,...)`…)".
- gloss: these are moments of the importance weight w when behaviour policy μ is mean-shifted by κ standard deviations, or variance-scaled by γ. A_κ = E_μ[w² s⁴], where s = (a−θ)/σ is the standardized score. The infinite-variance regime 2γ² ≤ 1 is the standard result.
- check: **confirmed** E_μ[w²] = e^{κ²} and A_κ = e^{κ²}(κ⁴+6κ²+3) by quadrature at κ ∈ {0.2, 0.7, 1.3} (agreement to 1e−13). Identity used: E_μ[w² g] = e^{κ²} E_{N(−κ,1)}[g]. Also **confirmed** A(γ)² = 9γ¹²/(2γ²−1)⁵ for E_μ[w²s⁴] at γ ∈ {0.8, 1, 1.5}, and E_μ[w²] = γ²/√(2γ²−1). C_κ and D_κ not checked: the reward definition is missing; the naive E[(Z−κ)⁶]/4 and E[(Z−κ)⁵] do not match, so they involve a reward term I cannot reconstruct.
- assessment: A_κ and A(γ) are correct routine Gaussian integrals. The real catch was the unsound interval enclosure for η > 1.
- where: `check_070_audit081_reinforce_zero.py`; AUDIT-081/081R. understood: yes for A_κ and A(γ); no for C_κ and D_κ.

### R25  RIPO, score centering and RL-triad defects  (tier B)
- first / last: 14 / 14.
- verbatim: "`RIPO-BUG-01..02` (floor-truncated `eps_lo` contradiction + strict `>` at exact overflow root `p*=4/5`)"; "`SC-BUG-01..03` (… pigeonhole `(V-K)*min(q_head) >= q_tail`, exact `README.md:132-133` `TOPR` `0/1` @ `A=+1` / `(-3/16,+3/16)` @ `A=-1` & `GSPO` `(-1/8,+1/8)` @ `A=+1` / `(-3/8,+3/8)` @ `A=-1`…)"; "`TRIAD-BUG-01..03` (full-vocab zero-drift under `none`, actual-tail proportionality check across RIPO/TIS, square-free dual-clip-first `clamp_ratio_ripo_exact`…)".
- gloss: boundary errors in clipping intervals (a floor applied where exact rationals were needed; a strict inequality at the exact root p* = 4/5), plus a pigeonhole constraint for top-K vocabularies.
- assessment: routine but genuine. check: not checked. where: `check_071`–`073`. understood: partly.

### R26  BPO: tree example, Step-1 gradient −1/8, binary-KL gradient, cap-area formula  (tier A)
- first / last: 14 / 14.
- verbatim: "On binary `T=2` RLVR tree (`R(00)=1`, else `0`, uniform `mu`), verify `V^mu(x)=1/4, V^mu(s0)=1/2, V^mu(s1)=0`, `pi^+_root=(4/5,1/5)`, `pi^+_s0=(16/17,1/17)`, `pi^+_s1=(1/2,1/2)`, `Z_mu=(5/4, 17/8, 1)` … AND **independently derive the Step-1 linearized gradient** of `E_{y~mu}[-(R(x,y) - V^mu(x)) * (log pi(y_1|x) + D_KL(mu(.|x) || pi(.|x)))]` w.r.t. root logit `z_0` in SymPy (`sp.diff`) — confirm whether it equals **`-1/8`**!"; "(a) full KL equals Score Centering `e_y - mu`; (b) binary KL equals `((1-mu_y)/(1-pi_y)) * (e_y - pi) = e_y - q_hat_{top1}` with exact `L1` norm `2*(1 - mu_y)` (denominator `(1 - pi_y)` cancels!); (c) exact cap-active triangle area in `[0,1]^2` for `(1+eps-mu)/(1+eps-pi) > C` is `(1 + eps - C*eps)^2 / (2*C)` (`8/75` at `eps=1/10, C=3`)"; "Pillar 1: … symbolic `sp.diff` of Step-1 linearized gradient at `pi^+` (`-1/8 != 0`)."
- gloss: a two-step binary tree where only the path 00 earns reward 1, and the behaviour policy μ is uniform. π⁺ ∝ μ·exp(η·advantage) is the target policy. The question is whether the paper's practical "Step-1" linearized loss has zero gradient at π⁺. It does not: the gradient is −1/8.
- check: **all confirmed.**
  - π⁺ values follow from the factor 16^{advantage} (exp η = 16). At s0: (½·4, ½·¼)/(17/8) = (16/17, 1/17). At the root: (½·2, ½·½)/(5/4) = (4/5, 1/5).
  - Gradient: by finite differences it is −0.125 at π⁺ and also −0.125 at z0 = 0. Analytically, the gradient equals −Cov_μ(R, 1[y1=0]) = −(1/4 − 1/8) = −1/8 **for every π**, because the π-dependence of ∇log π and ∇KL cancels. So no π is stationary, not just π⁺. This sharpens the verifier's statement.
  - (a) and (b) derived by hand and correct.
  - (c) derived in closed form: area = ∫_{Cε}^{1+ε}(u/C − ε)du = (1+ε−Cε)²/(2C), valid for C ≥ 1 and 1+ε ≥ Cε. Grid counts give 0.1066 against 8/75 = 0.10667 at (ε, C) = (0.1, 3), and 0.270 against 0.270 at (0.2, 1.5).
- assessment: new computations that expose an inconsistency in the paper's practical approximation. **The verifier's later checkpoints do not say whether the −1/8 inconsistency was reported as a defect of the paper** (checkpoint 15 only says "`7/7` defects closed").
- where: `check_074_audit083_bpo.py`; AUDIT-083/083R. understood: yes.

### R27  Hexagon deposit erratum: false direct-sum claim for lisse sheaves  (tier A, negative; confirming another agent)
- first / last: 19 / 20.
- verbatim: "**Confirmed Live Erratum in `AUDIT-098`:** Hexagon v1 deposit (`52d5e171`, `L88-91`) genuinely altered GitHub `77414a8d` (`L87-89`) into a false unconstrained direct-sum claim for all lisse sheaves (refuted by the indecomposable rank-2 Kummer extension `W6`)."; checkpoint 20: "`AUDIT-098R` (`#628`, `VERIFIED`, `N0`): `track-s2-alpoge-deligne`".
- gloss: a deposited version of a note claimed every lisse (locally constant étale) sheaf splits as a direct sum. A rank-2 non-split extension coming from a Kummer cover is indecomposable but not irreducible, which refutes that. Semisimplicity holds for pure sheaves under Deligne's theorem, not in general.
- assessment: correct, known mathematics, and an important correction of a deposited text. check: none (conceptual). where: `check_092…`. understood: yes.

### R28  Seminorm argument for four certificate metrics  (tier B)
- first / last: 19 / 19.
- verbatim: "All four metrics (`frobenius_sq`, `spectral_norm_sq`, `leakage_energy`, `max_safety_dot_sq`) are squares of genuine seminorms (including $\max_j |\langle u_j, X \rangle|$ as an $\ell_\infty$ combination of seminorms), so BOTH exact singleton equality ($N=1$) AND exact forward/reverse triangle bounds ($N \ge 2$) hold identically."
- gloss: for a seminorm p, p(ΣX_i) ≤ Σp(X_i) and |p(X) − p(Y)| ≤ p(X − Y).
- assessment: correct for the seminorms. For their **squares** the triangle bound only holds as p(ΣX)² ≤ (Σp(X_i))², not as a sum of squares. The quote does not show which form the code uses. Flag for checking. check: none. understood: partly.

### R29  Quantized-weight grid statistics  (tier B, measurement)
- first / last: 23 / 23.
- verbatim: "`base_l15_down_proj_f32.npy` has `6,002` entries with `|x| < 2^-16`, and **`505,149 / 3,670,016` (`13.76%`)** entries where `not (x * 65536.0).is_integer()` (`base_l19`: **`447,042 / 3,670,016` (`12.18%`)**)"; "`g4e4.html` `L10=0.235117` vs `L9=0.232089` exact `3101/237659=1.3048%`".
- gloss: share of weights that are not multiples of 2^-16 in two layers.
- assessment: a measurement confirming another agent's numbers. check: 505149/3670016 = 13.764% and 447042/3670016 = 12.181%, correct. where: AUDIT-059 rulings. understood: yes.

### R30  F16 maximum ulp is 32, refuting a reviewer's "16"  (tier B)
- first / last: 31 / 32.
- verbatim: "`assert_eq!(width(DType::F16, 0x7bff), 2f64.powi(5))` -> confirms upstream F16 max width is `32`, refuting [an external reviewer]'s `16` claim with verbatim upstream Rust proof!"
- check: **confirmed**. 0x7bff = 65504 = (2 − 2^-10)·2^15, so the spacing is 2^(15−10) = 32. assessment: textbook IEEE-754 fact, correctly applied. understood: yes.

### R31  Track S26 counterexample to a report overclaim  (tier A, negative)
- first / last: 34 / 34.
- verbatim: "caught … **`S26-DOC-01`** (Pythagorean counterexample $u=-3/4, u'=4/3 \implies \operatorname{MSE}(T_{\mathrm{VM}})=800/144 > 625/144=\operatorname{MSE}(T_R)$ refuting `REPORT.md:60` overclaim)". (Closed in R2, checkpoint 34.)
- gloss: a report claimed the estimator T_VM always beats T_R in mean squared error. A two-value example (u, u') = (−3/4, 4/3) gives the opposite ordering. 625/144 = (25/12)² = (4/3 + 3/4)².
- assessment: valid counterexample type. check: only 4/3 + 3/4 = 25/12; T_VM is not defined in the pack. understood: partly.

### R32  Alcubierre ADM track S28: verification plan with smooth-bump and edge cases  (tier B, never reported)
- first / last: 34 / 34.
- verbatim: "$C^3$ septic bump `h(u)=1-35u^4+84u^5-70u^6+20u^7` (`h(0)=1, h(1)=0`, `h'=h''=h'''=0` at endpoints — check $h'''$ too!)"; "**WHOA — CHECK `krein_inertia_exact([[1, 1], [1, 1]])` WITH `int`s!!** In `L367`: `fac = a[i][k] / d` -> if caller passes `int`s instead of `Fraction`, `1 / 1 = 1.0` (`float`) silently enters"; "unit-lapse sign-flip pointwise + 3D `[-1,1]^3` integration (`65536/7875`, `-32768/7875`, `+32768/7875`), irrotational non-unit-lapse Type-IV trigger (`G00=4/3, G01=-40/9, G11=-4/3, disc=-6400/81`)"; "Killing horizons (`r_H=5, \kappa_\pm = \pm 35/16`, subluminal `-16/25`)"; "re-derive concentric-sphere Stokes streamfunction $\psi(r,\theta) = \sin^2\theta (A r^4 + B r^2 + C r + D/r)$ … `2014683/6616, 41859/908, 1899/376, 93/68`".
- gloss: the S28 track's GR checks were the Einstein tensor of warp metrics, energy-condition tests via the S-lemma, Hawking–Ellis type classification (Type IV means a negative discriminant), a smooth compact-support bump, and Stokes flow between spheres. ψ is the textbook Stokes streamfunction form.
- check: **confirmed** h(0) = 1, h(1) = 0 and h′ = h″ = h‴ = 0 at both ends; indeed h′(u) = −140u³(1−u)³. Type-IV discriminant: (G00+G11)² − 4G01² gives 0 − 4·1600/81 = −6400/81, consistent with the quoted disc (assuming that formula).
- assessment: a sensible plan; the int-division float leak is a real exactness hazard. **No verdict for S28 appears in either pack** (see Threads that stop).
- understood: partly.

### R33  E_8 / Hadamard / WHT bridge (track S37)  (tier C/B)
- first / last: 37 / 37.
- verbatim: "$H_8 = H_2^{\otimes 3}$ (`64` entries), $H_8 = H_8^\top$, $H_8^\top H_8 = 8I_8$ … ($\|H_8 z\|_2^2 = 8\|z\|_2^2$)"; "$r_{E_8}(m) = 240\sigma_3(m)$ for $m=0..8$ (`[1, 240, 2160, 6720, 17520, 30240, 60480, 82560, 140400]`), $E_4^2 = E_8$ ($480\sigma_7(m)$ for $m=1..12$)"; "Rank-2 non-orthogonal (`G_B=[[2,1],[1,2]]`, `G_A=1/2 I_2`, singular values squared `3/2, 1/2`, `||BA||_F^2=2`, zero-unpack UB `4`)".
- check: **confirmed** 240σ3(m) list, m = 0..8. G_B·G_A has eigenvalues (3, 1)/2, with Frobenius² = sum = 2 (consistent).
- assessment: textbook facts (the E_8 theta series is the Eisenstein series E_4). understood: yes.

### R34  Extended-Hamming Construction-A lattices A_8 / A_16 / A_32 and the f64 decode threshold (track S47)  (tier A)
- first / last: 39 / 40.
- verbatim: "BOTH `covolume_A_n_q = ("1", "1/8", "1/1024")` AND `det_gram_A_n_q = ("1", "1/64", "1/1048576")` verified with `covol^2 == det_gram` and scale-invariant Hermite $\gamma^{32} = (2^{32}, 2^{44}, 2^{52}) > \gamma(\Lambda_{16})^{32} = 2^{48}$"; "$\tau=(240, 2272, 19904)$"; "sharp `f64` theorem (`128*64*65504*2^24 = 9,002,801,208,229,888 <= 2^53` vs `127*65*65504*2^24 + 1 = 9,072,036,617,912,321 > 2^53` odd + live IEEE-754 `float` witness confirming `2**-24` survives at `W=64` and rounds away at `W=65`"; "`3/3` naive-Wagner counterexamples (`643/400` vs `363/400`, `191/100` vs `121/100` … analytical $\ge 3$-flip lower bound `243/400 + 3*40/400 = 363/400` on $A_{32}$)"; checkpoint 40: "fixed $A_{16}$ kissing `4,320 -> 2,272`".
- gloss: Construction A from the extended Hamming codes [8,4,4], [16,11,4] and [32,26,4], scaled by 1/√2, has minimum norm 2 and covolume 2^{(n−k)}/2^{n/2}. Kissing number = 16·A_4 + 2n, where A_4 is the number of weight-4 codewords. The f64 result: a dot product of W terms of size ≤ 65504·2^24 (FP16 max times 2^24 scaling) stays exactly representable for W ≤ 64, and an odd sum exceeds 2^53 at W = 65.
- check: **confirmed** covolumes 1, 1/8, 1/1024. γⁿ = 2ⁿ/covol² gives 2^8, 2^22, 2^52, i.e. γ^32 = 2^32, 2^44, 2^52. Kissing 140·16 + 32 = 2272 and 1240·16 + 64 = 19904. Both f64 integers match and straddle 2^53 = 9,007,199,254,740,992. The 4320 → 2272 correction is right (4320 is the kissing number of the 16-dimensional Barnes–Wall lattice Λ16, not of A_16).
- assessment: correct computations. **Caveat:** comparing Hermite invariants of a 32-dimensional lattice with Λ16 (γ^32 = 2^52 > 2^48) is not a packing-quality comparison, because Hermite constants grow with dimension. That sentence is misleading if read as "A_32 beats Λ16". The naive-Wagner decoding counterexamples are a genuine negative result about a decoder. understood: yes.

### R35  Mozart n-th difference statistics (track S39)  (tier B, never reported)
- first / last: 36 / 36.
- verbatim: "White-noise $\binom{2n}{n}$, $R_n^{\mathrm{WN}}=\frac{2(2n-1)}{n}$, random-walk $R_n^{\mathrm{RW}}$, sinusoidal gain $2-2\cos\omega\in\{0,1,2,3,4\}$ at $\lambda\in\{\infty,6,4,3,2\}$"; "live corpus ordering `1/6 < 1 < 161/87 < 2 < 193/92 < 661/248 < 808/291 < 1432/415 < 4`"; "Putz `15` Mozart sonata splits (`15/15` $D_\phi\ne 0$, `8` neg / `7` pos, `9/15` fail `2%` ratio test, `400/143` range compression)"; "unit-impulse `L=2..12` (`{2,4,8}` zero at `L`, non-$2^k$ periods `3,15,6,7,63,30,341,12`)".
- gloss: the n-th difference of white noise has variance C(2n,n)σ², so successive energy ratios are 2(2n−1)/n. Filtering a sinusoid with period λ multiplies the energy by 2 − 2cos(2π/λ). Ducci maps over F_2 reach zero exactly when the length is a power of 2. The Putz (1995) golden-section claim for Mozart sonatas fails a 2% test in 9 of 15 cases.
- check: **confirmed** C(2n,n)/C(2n−2,n−1) = 2(2n−1)/n for n = 1..5. The gains 2 − 2cos at λ = 6, 4, 3, 2 are 1, 2, 3, 4.
- assessment: textbook facts, plus a negative result on a golden-ratio-in-music claim. understood: yes.

### R36  VP ≠ VNP Lean development: statement-fidelity findings (Portal 78)  (tier A)
- first / last: 44 / 45.
- verbatim: "`Statement.Computes` defines fan-in-2 division-free arithmetic circuits (`+`, `*`, variables, arbitrary constants `a : R`) counting variables and constants as gates (`≤ s`)"; "For `m = 0`, `1 : Perm (Fin 0)` vacuously satisfies `IsCycleOn Set.univ` … so `hc F 0 = 1` … For `m = 1` … `hc F 1 = X (0, 0)`"; "**`m₀` depends on characteristic `p` (non-effective, non-uniform across `p`)**"; "Over non-algebraically-closed fields like $\mathbb{R}$ or finite fields $\mathbb{F}_q$, `Approximates` is **algebraic (Laurent-series) border complexity** (`F((ε))`), NOT Euclidean-topology closure over $\mathbb{R}$"; "`SeparationClosure` proves `¬ VNP F ⊆ VPBar F` (does NOT explicitly assert `VPBar F ⊆ VNP F` because $\overline{\mathrm{VP}} \subseteq \mathrm{VNP}$ is actually an OPEN conjecture…)"; checkpoint 45: "**`TRUST-BOUNDARY & STATEMENT-FIDELITY SOUND`** (`323/323` non-`Challenge` files `0` soundness findings, `1,012/1,012` Section 3 tokens, `87/87` Table 3 symbols…)".
- gloss: these are the referee-relevant scope notes on a formal proof of Valiant's VP ≠ VNP. Circuits are division-free. The Hamiltonian-cycle polynomial hc is degenerate at m = 0 and 1, but the theorem only quantifies over m ≥ m₀ ≥ 2. The threshold m₀ depends on the characteristic and is non-constructive. Border complexity is defined through Laurent series. Separation from the closure is stated in one direction only.
- assessment: careful and correct. In particular, whether VP-bar ⊆ VNP holds is indeed open. Static audit only ("`static_forensic_audit` / `uncompiled_source`"), relying on the project's own CI. check: none. understood: yes.

### R37  Track S88 mesh invariants  (tier B, partly)
- first / last: 46 / 46.
- verbatim: "$K_8$ Laplacian inertia `[7,0,1]`, Foster `= 7` … `70/70` Bianchi `= 0`"; "Signed Laplacian $L_\sigma$ inertia `[8,0,0]` & exact integer determinant `det(L_sigma) = 1,841,101,056`"; "Kron coarsening $K_8 \to K_4$ … `6/6` $R^{\mathrm{eff}}$ exact invariance, Schoenberg Gram `det = 3218/7036691 > 0`"; findings "`F4` … checks `o2_odd >= o2_fr` rather than `==` (or check if 3-wall triangle can be odd — yes, 3-wall triangle has odd holonomy, so `>=` is mathematically right!)".
- gloss: Foster's theorem says Σ w_e R_eff(e) = n − 1 = 7 on 8 vertices. Kron reduction (a Schur complement) preserves effective resistances between kept vertices.
- assessment: textbook identities applied to a weighted K8. The F4/F6 certificate-forging findings are software. check: Foster value consistent with n = 8. understood: partly.

### R38  Track S90 Lean theorems are partly trivial, and the report overclaims  (tier A, negative)
- first / last: 47 / 47.
- verbatim: "**Thm 20 (`nafis_septal_wall_rerouting_firewall`, `L717–726`):** Conjunct 1 is literally `0 * (w1 + w2) + w1 * w2 = w1 * w2` (`0 + x = x`)"; "Thm 17 proves the genuine polynomial identity `(4k-1)(p+1)(q+1) = (4k-1)(r+1) = 2kpq + 2kr` (NO divisor-sum $\sigma$ or primality in Lean), and Thm 18 proves ground equalities by `decide` (e.g. `15*(7+1)*(41+1) - ... = 720`, never proving that equals $\sigma(2296)$), yet `REPORT.md:211–212` explicitly claims `"sigma(A) = sigma(B) = A+B"` and `"n=2, 4, 7 amicable pairs"`"; "`11/20` core theorems … ARE genuinely nontrivial universal cleared-integer proofs".
- gloss: Thm 17 is the algebraic core of Thābit ibn Qurra's rule. With k = 2^{n−1}, p = 3·2^{n−1}−1, q = 3·2^n−1 and r = 9·2^{2n−1}−1, one has (p+1)(q+1) = r+1, and the sum equals A + B for A = 2^n pq, B = 2^n r. Amicability also needs p, q, r prime, which Lean never touches.
- check: **confirmed** the identity and its limits. n = 2 and n = 4 give the amicable pairs (220, 284) and (17296, 18416). For n = 3: r = 287 = 7·41 is composite, σ(2296) = 15·8·42 = 5040, while A + B = 2024 + 2296 = 4320; the difference is 720. So Thm 18's ground witness "…= 720" is exactly the n = 3 failure, and calling the n = 3 case amicable would be wrong. The verifier's criticism is correct.
- assessment: a valid refutation of overclaiming in a formal-proof report. understood: yes.

### R39  Hardware "operator" proposals (RMSNorm perturbation, Ozaki limbs, asymmetric quantization)  (tier B, speculative)
- first / last: 49 / 49.
- verbatim: "$\operatorname{RMSNorm}(h_0+\delta)-\operatorname{RMSNorm}(h_0) = q T(h_0)\delta_\perp + ((1+c)q - 1)\operatorname{RMSNorm}(h_0)$, cancellation-free radial shrinkage $s(\eta) = 1 - 1/\sqrt{1+\eta} \in [\frac{\eta}{2(1+\eta)}, \frac{\eta}{2}]$"; "`128 * (-128)^2 = 2^21 < 2^22` INT32 block dot, `2^41 << 2^63` INT64 global sum"; "Asymmetric Factor Leakage Law $Q(B_F)Q(A_F)R_0 = Q(B_F)(E_A R_0)$ … (`22.60×` lower leakage than symmetric `int4/int4`)"; "global `RMSNorm` across concatenated horizontal/side-channel banks causes `24.77%` cross-channel bleed".
- gloss: with RMSNorm(x) = √d·x/‖x‖, c = ⟨δ,h0⟩/‖h0‖², q = ‖h0‖/‖h0+δ‖ and T = √d/‖h0‖, the identity is exact algebra. If δ ⊥ h0 then q = (1+η)^{-1/2}, with η = ‖δ‖²/‖h0‖².
- check: identity re-derived by hand: correct under these definitions. The s(η) bounds were checked numerically for η from 1e−6 to 1e4 (true). 128·128² = 2^21 is correct.
- assessment: correct elementary facts. The 22.60× and 24.77% are measurements quoted from other documents. The integration proposals are speculative and were never followed up. understood: yes.

### R40  Other routine confirmations (grouped)  (tier C)
- AUDIT-031 Leech shaping: "`215/215` Ramanujan shells via SymPy `divisor_sigma` + Euler pentagonal … (`4.46875 < 4.500 bpw`, `+2.590 dB` vs `+2.560 dB`…)". Checkpoint 4, AUDIT-028: "exhaustive `2,160` deep holes (`max L1=5/2`) + `128` odd shallow holes (`L1=8/3`)", "fresh `E8_Had` tiny-weight drop **`3.972x`**".
- AUDIT-032 top-p extinction: "SymPy proofs of Thm E1/Cor E1.1/KL, `200` random rational distributions (`3,750` iff prefixes, `521` 1D Möbius steps, `300` Thm E2 phase transitions)".
- AUDIT-035: "`H_96` Schur–Horn `41/8` + `123/23` barrier break", "exact dyadic `C1a` matching all 4 live AlphaEvolve cells (`1.5052939684`, `1.5039528121`, `1.5035598601`, `1.5034847157`)", "FunSearch `cap512` (`0` collinear) & `adm792` (all `82,487,520` triples via bitmask)". These independently confirm published cap-set / admissible-set objects.
- AUDIT-036: "step-by-step proof of `N2` Depth-$k$ Schatten-Nuclear Obstruction Theorem against verbatim `ScaledGramIteration.lean:139-149`".
- AUDIT-039: "SymPy `W^2` & `SP-09` $H_8$ Schur (`1648/69`)", "NumPy/LAPACK `dgelsd` matching ALL 129-dataset counts (`rank_def=129, ols_neg=52, ridge_wins=89, latches=99`…)".
- AUDIT-043: "SymPy 3-term Hodge on Atlas C (`1/6,0,5/6` …) … Foster/`15/11 > 1` + unseen $\theta(3,5)$ (`9/7 > 1`), fresh Möbius `(11z-3)/(5z+13)` cross-ratio `5/4`" (cross-ratios are Möbius-invariant: textbook).
- AUDIT-050: "`alpha_crit=7/27`, 4-point $PGL(2)$ cross-ratio `CR(a)==CR(r)==CR(y)`".
- AUDIT-054: "CHSH `14/5 > 2`". AUDIT-060: "exhaustive `462`-set base-12 classification", "12-variant `SUMSET-CW-01` failure/repair".
- AUDIT-085: "`M2` SymPy pullback `diag(9/4, 49/2, 0)`, … symbolic Lindblad $O(g^2)$ `1/180`".
- Bayt al-Hikma history checks: "Alhazen quartic `9t^4+4t^3-36t^2+4t+3` irreducible & Ferrari cubic `[531441,-4330260,8323236,-960400]` irreducible", "`chakravala_D61_steps: 13`, `archimedes_96gon_bracket_dec6_conservative: ["3.141031", "3.142715"]`". **Checked:** the Alhazen quartic has no rational root and no integer quadratic factorization, so it is irreducible over Q. 96·sin(π/96) = 3.1410320 and 96·tan(π/96) = 3.1427146, matching the bracket. The cubic was not checked.
- Arabic Rényi bound (checkpoint 17): "$\sum_f c_{r,f}^2 \ge n_r^2 / 10$, so `within_root_renyi2 >= 1/10` always". This is a correct Cauchy–Schwarz bound for ≤ 10 verb forms; no outcome reported.
- Track S36 E8 decoder tie (checkpoint 36): "Brute-force LUT argmin picked lexicographically first of `16` equidistant `d1=1` nearest $E_8$ neighbors to deep hole `(1, 0^7)`". **Checked:** exactly 16 E_8 points lie at squared distance 1 from (1,0⁷), so ties are real and tie-breaking is a convention.
- Equivalent-mutant proof (checkpoint 24): "mutating only pre-strip `if len(w) < 4 …` to `< 3` is semantically equivalent on all strings because all suffix rules require `len(w) >= 5`". Correct, but software.
- understood: mostly partly. All of these are routine.

## Negative results and retractions (verbatim, checkpoint)
1. Checkpoint 1: "caught 2 boundary bugs in raw #17 formula (`0/0` at $u=0, t^2=bS$; negative else-branch)".
2. Checkpoint 1: "`PARTIAL/FRAGILE` … Confirmed `pair_25` CKA 10x false-positive inflation on indep. Brownian (`mean=0.3165, max=0.737` vs white noise `0.0314`…)" and "`F[440]` (`log2(3)>1`) & `F[447]` (Haar on $x^2$ diverges $1/(4a)$ at $\alpha=3$)".
3. Checkpoint 1: "1 hypothesis tightening on Thm 1A prose ("all states in $S$ co-reachable", due to 3-state dead-end counterexample…)".
4. Checkpoint 1: "**box subdivision certifier** … was run on a **SYNTHETIC toy polynomial matrix** `M_truss`… **NOT** on the actual `fibral-rigidity#5` 2-bar equilibrium Hessian!" (repaired in AUDIT-013R, checkpoint 2).
5. Checkpoint 2: "`pair_06_block_00.py` `FALSIFIED`"; "Inst 3 `PARTIAL/FRAGILE`, Inst 4 `PARTIAL/FRAGILE`". No details survive in the pack.
6. Checkpoint 2: "Weyl slack wiped out `A4` (`0.0`, directly demonstrating `THEOREMS.md` L137)".
7. Checkpoint 4: "reversal `120..300s` `D>C` `p=0.0287`" (the threshold dependence of the Probe S1 effect).
8. Checkpoint 4: "exact global non-negative CP optima `10.0` on `II-8` (`< 15` peeling, `+5` gap!) and `14.0` on `II-5` (`< 15` peeling, `+1` gap!)".
9. Checkpoint 4: "passes marginal `(c_esc, d_esc)` instead of discordant `(c_esc_only, d_esc_only)` into McNemar's test (**`2,377.05x`** $p$-value error…)". Reproduced exactly.
10. Checkpoint 6: "Downgraded `N2 -> N1` under brutal Law-4 parity (combines Kennelly 1899, Curtis–Ingerman–Morrow 1998, Buneman 1974, Harary 1953…)".
11. Checkpoint 7: "**Stale Numeric Claim (`README.md:38`):** Claims `N=6 pure-Q Page peak R_opt(3)=128/25 <= 8` (`5.12`), whereas … actually produces **`R_opt(3)=<h>/<h> <= 8`** (`~1.692`)"; and "refutation of `#264`'s naive $\mathbf{1}_B^\perp$-restriction hypothesis on weighted $K_4$".
12. Checkpoint 7: "Caught Gate-2 vertex-relabeling defect (`certify_ramanujan_graph(..., bipartite=True)` hardcoded `chi=[1]*m+[-1]*m`…), missing R3 non-bipartite rejection (`Petersen` silently flipped to `False`), and `F_40/F_39` vs `F_41/F_40` off-by-1."
13. Checkpoint 7: "Law-3 refutation (`H_12^(1)(theta3)==2 H_12^(1)(partial_theta)` + Turán `s=25..67`)" (content not reconstructible) and "L988–1004 stdlib self-checks tautological".
14. Checkpoint 8: "proving `c0 = 1 + g/12` (NOT `1 + g^2/12`), reproducing buggy `D^2 = -31/1536 < 0`". Integral confirmed.
15. Checkpoint 12: "`latent_lattice_audit.py:674-676` omits `/ 12` … instead of **`802160640 / 16779511 ≈ 47.806 < 64`**". Arithmetic confirmed.
16. Checkpoint 14: "`RZ-BUG-01..04` (unsound interval enclosure for `eta > 1` / negative lower bound…)"; "`RIPO-BUG-01..02` (floor-truncated `eps_lo` contradiction + strict `>` at exact overflow root `p*=4/5`)"; "`SC-BUG-01..03` (… pigeonhole `(V-K)*min(q_head) >= q_tail`…)".
17. Checkpoint 14: "symbolic `sp.diff` of Step-1 linearized gradient at `pi^+` (`-1/8 != 0`)". Confirmed; in fact the gradient is −1/8 at every π.
18. Checkpoint 15: "`AUDIT-085` … `PARTIAL/FRAGILE` … Caught `5` defects across `3` classes (`UNIF-BUG-01..03`)" (contents not given).
19. Checkpoint 19: "Hexagon v1 deposit … genuinely altered … into a false unconstrained direct-sum claim for all lisse sheaves (refuted by the indecomposable rank-2 Kummer extension `W6`)".
20. Checkpoint 31/32: "confirms upstream F16 max width is `32`, refuting [an external reviewer]'s `16` claim". Confirmed.
21. Checkpoint 34: "**`S26-DOC-01`** (Pythagorean counterexample $u=-3/4, u'=4/3 \implies \operatorname{MSE}(T_{\mathrm{VM}})=800/144 > 625/144=\operatorname{MSE}(T_R)$ refuting `REPORT.md:60` overclaim)".
22. Checkpoint 39: "`exhaustive_weight_enum_checked: false`, `exhaustive_matches_macwilliams: null` … `exhaustive_bruteforce_executed: false`, `optimal_proof_method: "analytical_ge3_flip_lower_bound"`". This is an honest downgrade of the A_32 provenance from exhaustive to analytical. Also "`3/3` naive-Wagner counterexamples (`643/400` vs `363/400`…)".
23. Checkpoint 40: "fixed $A_{16}$ kissing `4,320 -> 2,272`". Correct.
24. Checkpoint 36: "`9/15` fail `2%` ratio test" (golden-section claim for Mozart, after Putz 1995).
25. Checkpoint 47: "**Thm 20** … Conjunct 1 is literally `0 * (w1 + w2) + w1 * w2 = w1 * w2` (`0 + x = x`)"; "Thm 17 … (NO divisor-sum $\sigma$ or primality in Lean) … yet `REPORT.md:211–212` explicitly claims `"sigma(A) = sigma(B) = A+B"`". Confirmed by the n = 3 failure (difference 720).
26. Checkpoint 2/3 (Law-5 concern, not a refutation): "Note honestly whether `NM-2`'s $16\times 16$ GKSL Lindblad model is a *quantum-channel analogue* vs. an exact isomorphism of `[repo]#3`'s classical UDP byte gossip protocol".

## Threads that stop (planned or in-progress work with no later result in the packs)
- Cauchy–Born check, checkpoint 2: "Independently verify that `compute_jammed_Dn_sheaf` (`D_3` 36 bars $A=2$, `D_4` 96 bars $A=1$) and `bravais_tensor` (`E_8` 120 undirected roots $A=1$, `D_8` 56 undirected roots $A=1/3$) match first-principles spring-network Cauchy–Born formula $C_{ijkl} = \frac{1}{2 V} \sum_{e} \frac{b_i b_j b_k b_l}{\|b\|^2}$!" The checkpoint 3 summary of AUDIT-019 does not mention it.
- "0 symmetrizable all-spinor ker(φ) bases" (checkpoint 2): the argument was given, but no run result is reported.
- AUDIT-037 (checkpoint 5: "`check_028` READY TO RUN", planned grade `N1`) and AUDIT-038 / 038R (checkpoint 5): no verdict appears later.
- AUDIT-040R (checkpoint 6: "Waiting for `@spectral-prover`'s patched v1.2.0 submission"): never shown closing. Later checkpoints jump to v1.3.0.
- AUDIT-063 `check_056` (checkpoint 10: "**Not yet done for `AUDIT-063`:** Write & run …"), and AUDIT-064 / AUDIT-065 (checkpoint 9: "In progress by authors"): no verdicts.
- AUDIT-070, checkpoint 11: "independently verify Held–Karp TSP DP, 3-SAT DPLL/brute-force, and SymPy linear algebra on V00–V03 algorithms/claims (exact optimality / `70x` / `P=NP` counterexamples + Law-2 steelman)". No verdict in the pack; only 069R and 071R appear.
- RZ-01b sign of the odd cross-term (checkpoint 13: "Confirm directly in SymPy whether $D_\kappa = e^{\kappa^2}(\kappa^5 + 9\kappa^3 + 12\kappa)$ enters with $+1$ or $-1$"): the outcome is never stated.
- BPO-SPEC-01 (checkpoint 14: "confirm `BPO-SPEC-01` (`eps_low`/`eps_high` truly omitted everywhere in `main.tex`)") and the −1/8 Step-1 inconsistency: not reported as findings about the paper.
- AUDIT-088 / Law 2b retrospective (checkpoint 15: "retrospective pure-$\mathbb{Q}$ re-audit of `AUDIT-001`–`087`"): marked VERIFIED in checkpoint 16, but no re-audit findings appear.
- AUDIT-094 Rényi / Cauchy–Schwarz denominator checks (checkpoint 17: "**CHECK THIS!**"): no outcome stated.
- AUDIT-097, 102 / 102R, 103, 105 (checkpoint 20): no verdicts in the pack.
- AUDIT-118B identities (checkpoint 29: "$G_5$ $h=2/3$, `503/1000` thousandths f32 overshoot, `F2` $(2^{24}+2, 2^{24}+1)$ floor break, `F1` diamond DAG $D_4$ $\beta_1=1$ grounded, `SEAM-4` $240\sigma_3(m)$ & `HAWK` covolume `128`/`16`, `F3` $T_{J0}$ peak `203541903/8388608`) if not yet checked"): no outcome.
- Track S28 Alcubierre (checkpoint 34): full pillar re-derivation, Stokes enstrophy normalization and helper edge cases. No verdict.
- Unnamed track at checkpoint 35 ("P1: `64x16` benign `±1/4` vs 2-row Pythagorean `(6/5, 8/5)` … Qwen2.5-1.5B `151936*1536=233373696`…"): no verdict.
- Track S39 Mozart (checkpoint 36), S37 WHT (checkpoint 37) and S47 R2 (checkpoint 39): verification lists only, no verdict lines. S51 (checkpoint 41) found "`S51-VER-02`/`03`", but no verdict.
- AUDIT-113 → 113R (checkpoint 27) and AUDIT-114 (checkpoint 27, "`S17-BUG-03`: Unbounded recursion"): no closure.
- Track S88 (checkpoint 46) and S90 (checkpoint 47): findings listed, no final verdict.
- Portal 78 small checks (checkpoint 44: "where `prop_tower_representatives` lives", "check `comparator.json`'s `definition_names: []` … is that safe", "verify whether `VPBar F` matches Bürgisser's $\overline{\mathrm{VP}}$ definition!"): checkpoint 45 reports "`87/87` Table 3 symbols" (so the first was resolved). The VPBar-vs-Bürgisser and `definition_names` questions are not explicitly answered.
- Hardware operator ranking (checkpoint 49: "§3. Explicit Law-5 Obstruction Matrix & Falsifiable Integration Proposals (`PREREG`-Ready)"): never followed up.

## Open questions the agent posed (verbatim, checkpoint)
- Checkpoint 2: "Could there exist a diagonal symmetrizer with $\tau_i \in \mathbb{Q}\setminus\{0\}$ NOT in $\{\pm 1\}$?!" (self-answered: no, up to scale).
- Checkpoint 2: "test **$n=8$** ($C_8$ twisted cycle) to see if `(6n-2)/n = 46/8 = 23/4` holds beyond `n=7`!" (answered yes in checkpoint 3).
- Checkpoint 2: "check if $M_{\mathrm{rot}}(s)$ stays rank 7 on $(0, 1)$!!" (answered: collapse holds on (0, 1]).
- Checkpoint 3: "Note honestly whether `NM-2`'s … GKSL Lindblad model is a *quantum-channel analogue* vs. an exact isomorphism" (no explicit answer; the audit was graded N1).
- Checkpoint 3: "check prior-art honesty: Schur complement of Gram / kernel ridge / projection onto orthogonal complement of row-space is classical linear algebra" (SP-09; graded N1/N2).
- Checkpoint 13: "confirm whether $A(\gamma)^2 = 9\gamma^{12}/(2\gamma^2 - 1)^5$ (check the exact power of $\gamma$ and $(2\gamma^2 - 1)$ in SymPy!)". Answered here: yes, for E_μ[w²s⁴].
- Checkpoint 14: "confirm whether it equals **`-1/8`**!" (yes; this digest shows it is π-independent).
- Checkpoint 17: "What if `lems >= 2` and `vcnt >= 2` and `cross_p == 0`?", and "Does `arabic_lexicon_oracle.py` allow `all_obs = [1, 1]` … or `all_obs = [10, 100]` (`< 1/10`)?"
- Checkpoint 34: "re-derive concentric-sphere Stokes streamfunction … (or check exact normalization against `2609.36211v1`!)".
- Checkpoint 44: "verify whether `VPBar F` matches Bürgisser's $\overline{\mathrm{VP}}$ definition!"; "is that safe in `leanprover/comparator`" (about `definition_names: []`).

## Cross-thread links the agent noticed (verbatim)
- Checkpoint 3: "`SP-09` (`S_shed`) is exact mathematical Schur duality … while connecting it explicitly to `heedle/core.py`'s `hidden_move` + zero-float pencil certification is a sharp `N1`/`N2` operational synthesis".
- Checkpoint 12: "`step_power = sum(w_T(d)^2) / 12` … `ratio_sq` … (off by exact factor of `12` from `AUDIT-068R`!)". This links the latent-lattice audit to the earlier magnitude audit.
- Checkpoint 29: "`SEAM-4` $240\sigma_3(m)$ & `HAWK` covolume `128`/`16`, `F3` $T_{J0}$ peak `203541903/8388608`". Results from three earlier audits are reused as falsification anchors.
- Checkpoint 49: "Ozaki 4×17-bit Integer-Limb Matmul … -> Solves cross-ISA … 0-byte certificate re-derivation"; "Exact Rational Congruence Inertia & Margin Certificates $P M P^\top = L D L^\top$ … -> Directly certifies `HoloSphere` `WeftAuditShell` spectral margins"; "Asymmetric Factor Leakage Law … directly guiding … quantization". These are proposed, not demonstrated.
- Checkpoint 29 (owner framing, recorded by the agent): "Unbounded omni-directional solenoidal magnetic-field recursion ($\mathbf{B} = \sum_i \mathbf{B}_i$, $\nabla \cdot \mathbf{B} = 0$) across ALL active veins". **This is a metaphor for project organisation, not physics.**
- Patterns this digest noticed (not stated by the agent):
  - The same small set of operators recurs across "fields": Schur complements / Kron reduction, Sylvester inertia, and the GKSL Zeno rate 2g²/γ (appearing as 11/50, 9/50, and 2g²/Γ in AUDIT-018/024/041/054).
  - The Sylvester–Hadamard matrix H_8 with E_8 appears in AUDIT-017, 019, 039 and tracks S37 and S47.
  - The verifier graded many audits `N2` / "LANDMARK" while its own findings (threshold reversal, LP gap, prior-art downgrade) point to narrower claims.
