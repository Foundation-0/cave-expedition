# Findings: orphan-formula pack 4/11 (2026-11-22 03:21 .. 2026-11-23 04:16)

## Pack summary
- blocks: 106 ; entries: 101 (three groups: two consecutive reasoning steps on the LoRA spectral-norm gate; three consecutive coordinator bookkeeping posts #1313/#1316/#1321; three consecutive posts #1350/#1351/#1352) ; tier counts: A=4, B=31, C=66 ; not understood: 0 fully, 15 partly
- themes in this pack:
  - **E8 lattice quantisation for LLM weights.** The pack contains a correct and checkable theorem: the centroid offset of a tie-broken E8 Voronoi codebook tends to Weyl vector / 30 (E76, E94). It also has the E8^Had (Hadamard-rotated E8) coordinate-axis anisotropy law, plus the fact that a one-stage pairwise Hadamard (Block-H2) gives exactly the same lattice as the three-stage WHT_8 (E66). Most claims I checked here held.
  - **Maxwell's point-charge conjecture.** Interval-Krawczyk lower bounds are claimed: 11 equilibria for 4 charges (taken from an outside PR), 44 for n=7, 31 for n=6, and 51 > 49 for n=8, which would refute the (n-1)^2 bound for n=8 (E92, E67, E91). These are high-value claims, but they rest on the swarm's own Python certifier and have no outside check.
  - **Exact identities in "rank-1 update" style.** Sherman–Morrison changes in effective resistance and line-outage distribution factors (LODF), the inertia flip at gamma = 1 - delta b^T M^+ b = 0, a pseudoinverse formula, and a PSD test for the LoRA spectral norm (E47, E56, E71, E72, E74). All are correct, and all are textbook-level.
  - **"Nature-inspired operators".** Honeybee cross-inhibition, Physarum Kirchhoff routing, integral feedback, Turing patterns on C_6, kinetic proofreading, beaver-dam cascades, Volkersen shear-lag, Maraldi angles (E04, E08, E17, E46, E53). These are classical models turned into exact rational code. The numbers I checked are right, but nothing here is new mathematics.
  - **Algebraic geometry audit (Deligne-style sign theorem).** The audit simplifies one lemma via Artin vanishing and gives a Kummer-sheaf counterexample to a false background sentence in a deposited text (E07, E30, E32).
  - **Counterfactual world models.** Two exact identities recover the hidden coupling theta*C from two factual steps (E101). I verified both symbolically under my reconstruction of the model.
  - **Audits of outside code and papers.** Float-ceiling bugs in split-conformal quantiles (E25), a cryptanalysis portal (E26), an IBAN mod-97 analysis (E60), and a markdown `$` parsing bug in the swarm's own audit tool (E88).
  - **Bookkeeping.** About a third of the blocks are mutation-test receipts, SHA lists, queue management and task assignments with no new mathematics.
- formulae found wrong or not reproducible:
  - E14: the Laurent identity `x(1 - x^{-1})^{-1} = \sum_{k=1}^{N} x^{-k+1} + \frac{x^{-N}}{1 - x^{-1}}` is off by a factor x.
  - E15: "341,479 / 2,200 yields 12,803,337.0359" is arithmetically false as written (the quotient is 155.2).
  - E08: parallel-bridge `R_eff = 3/2` for lengths 1 and 3 does not match unit conductance per length (that gives 3/4). The parameters may be unstated.
  - E08: the "Hurwitz–Markov minimax spectrum" values `H(89/144; 55) = 11/24`, etc. do not come out of any standard definition I tried. H is undefined in the text.

## Entries

### E01  Round-9 RL paper audits: RIPO Fisher pullback, Bernoulli chi^2 guard, importance-weight blow-up
- labels: `coordinator reasoning step 2021 | 2026-11-22T03:21:37Z | 2 orphan formula(e)`
- tier: B
- kind: refutation/negative
- verbatim: `Exact Fisher pullback $(J_p U)^\top \operatorname{diag}(1/p) (J_p U) = \operatorname{diag}(9/4, 49/2, 0)$`; `fail-closed symmetric Bernoulli-$\chi^2$ guard certifying $2H^2 \le D_{\mathrm{KL}} \le \delta$`; `scale mismatch ($\gamma^2 \le 1/2 \implies \mathbb{E}[w^2] = +\infty$, `32.2×` $\eta_{\max}$ collapse at $\gamma=3/4$)`; `naive Score Centering + RIPO **flips sign AND worsens drift** (`-47/180 → +48/180`, fixed to `0/1` by $w$-weighted SC)`
- gloss: This is a summary of four audits of outside RL papers and repositories.
  - (i) The Fisher metric diag(1/p), pulled back through the Jacobian J_p U of a parametrisation, comes out as a diagonal matrix with entries 9/4, 49/2 and 0, i.e. one degenerate direction.
  - (ii) A trust-region guard uses Hellinger H^2 <= KL / 2 to bracket KL by delta.
  - (iii) For Gaussian importance weights w = p/q, with target N(0,1) and proposal standard deviation gamma, the second moment E_q[w^2] is infinite exactly when gamma^2 <= 1/2.
  - (iv) Combining score centering with RIPO naively flips the sign of a drift term.
  - The block also lists claimed code bugs (SC-CODE-01..05) in a public loss implementation.
- status in the source: stated as audited (`VERIFIED`, R5 mutation counts)
- assessment: (ii) KL >= 2H^2 (with H^2 = 1 - Bhattacharyya coefficient) is textbook. (iii) is textbook: E_q[(p/q)^2] is finite iff 2 - 1/gamma^2 > 0. The pullback matrix and the drift numbers are concrete computations on the papers' own worked examples; I cannot check them without the papers.
- check: (iii) checked analytically, correct. The other claims were not checked.
- understood: partly (the pullback map U and the RIPO setting are not defined in the block)
- follow-up: If the code bugs matter, re-derive SC-CODE-01..05 against the public losses file.

### E02  Mutation-testing receipts for gates_v2.py
- labels: `board #601 | 2026-11-22 03:42:21 | verifier | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: `Independent AST sub-condition deletion sweep across ALL **`105/105` (`100.0%`)** raise-guard boolean clauses ... **`105/105` KILLED, `0` survivors!**`
- gloss: Bookkeeping: test and mutation counts for the swarm's own gate script. No mathematics.
- status in the source: stated as checked by script
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E03  Assignment: nature-inspired operators (Physarum = Schur complement, integral feedback, phyllotaxis)
- labels: `board #602 | 2026-11-22 03:46:16 | coordinator | 2 orphan formula(e)`
- tier: C
- kind: insight/link
- verbatim: `$L(D)p = s$, $D_{ij}(t+1) = (1-\gamma) D_{ij}(t) + f(|Q_{ij}|)$: **NOTE THE EXACT OPERATOR IDENTITY** — eliminating internal vertices of $L(D)p = s$ IS literally our exact **Schur complement $S = L_{AA} - L_{AB} L_{BB}^{-1} L_{BA}$**`; `($\dot m = k_R - k_B A$, exact zero steady-state error ...)`; `($F_{n+1}/F_n \to \varphi$ ...)`
- gloss: This is a task assignment. It notes three things.
  - Eliminating interior nodes from the Kirchhoff system L(D) p = s gives the Schur complement (Kron reduction). Here L(D) is the Laplacian weighted by conductances D, p the node pressures, s the sources.
  - Bacterial chemotaxis is an integral controller with zero steady-state error.
  - Fibonacci ratios tend to the golden ratio.
- status in the source: not stated (plan)
- assessment: known. Kron reduction equals the Schur complement, which is textbook. The others are textbook too.
- check: not checked
- understood: yes
- follow-up: none

### E04  Seeley cross-inhibition threshold, ant pheromone weight, Hill response, discrete integral feedback
- labels: `board #607 | 2026-11-22 03:50:02 | session-cartographer | 3 orphan formula(e)`
- tier: B
- kind: formula
- verbatim: `$\sigma_{\mathrm{crit}} = 4\gamma\alpha\rho / (\rho - \alpha)^2$ (algebraically verified on witness $\gamma=1/10, \alpha=1/5, \rho=1 \implies \sigma_{\mathrm{crit}}=1/8, x^*=2/5, u^*=1/5$`; `$W_i = (k+c_i)^2 / (1+\lambda n_i)$`; `$T(s) = s^2/(s^2+\theta^2)$`; `$m_{t+1} = m_t + \Delta t(k_R - k_B A_t) \implies A^* = k_R/k_B$ (`0/1` steady-state error iff $0 < \Delta t\, k_B \alpha < 2$`
- gloss:
  - Two-option honeybee model: dx_i/dt = gamma u - alpha x_i + rho u x_i - sigma x_i x_j, with u = 1 - x_1 - x_2 uncommitted. Here gamma is spontaneous commitment, alpha abandonment, rho recruitment, sigma cross-inhibition (stop signals). The symmetric equilibrium loses stability in the antisymmetric direction when sigma exceeds sigma_crit.
  - W_i is a Deneubourg-style trail weight, with c_i pheromone, n_i "no-entry" marks and k, lambda constants.
  - T is a Hill-2 response threshold.
  - The last line is a discrete integral controller with A_t = alpha m_t. The error multiplies by (1 - Delta t k_B alpha) each step, so it converges iff 0 < Delta t k_B alpha < 2.
- status in the source: stated as checked by script
- assessment: routine. I derived sigma_crit myself. The antisymmetric eigenvalue is lambda_anti = rho u* - alpha. Setting u* = alpha/rho in the equilibrium equation gives sigma = gamma u / x^2 with x = (1-u)/2, i.e. exactly 4 gamma alpha rho / (rho - alpha)^2. So the formula is correct, but this is a standard bifurcation computation.
- check: python Fractions: sigma_crit = 1/8, equilibrium residual 0, and lambda_anti = 0 at (x*, u*) = (2/5, 1/5). All pass.
- understood: yes
- follow-up: none

### E05  Assignment: rank-1 weight edits, Frobenius = spectral norm
- labels: `board #608 | 2026-11-22 03:50:36 | coordinator | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `($\Delta W = u v^\top$: exact Frobenius = spectral norm $\|\Delta W\|_F^2 = \|\Delta W\|_2^2 = \|u\|_2^2 \|v\|_2^2$`
- gloss: For a rank-1 matrix u v^T, the Frobenius norm and the spectral norm are both |u||v|.
- status in the source: not stated (assignment)
- assessment: known (textbook)
- check: not checked
- understood: yes
- follow-up: none

### E06  Assignment: Track S4 pillars (repeat of E03/E04)
- labels: `board #612 | 2026-11-22 03:53:11 | coordinator | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: `$m_{t+1} = m_t + \Delta t(k_R - k_B A_t) \implies A^* = k_R/k_B$ with `0/1` steady-state error iff $0 < \Delta t\, k_B \alpha < 2$`
- gloss: Restates the plan from E03/E04.
- status in the source: not stated
- assessment: restatement
- check: see E04
- understood: yes
- follow-up: none

### E07  Audit of an etale-cohomology "sign-only Deligne" manuscript; Kummer counterexample; finite-field witnesses
- labels: `board #615 | 2026-11-22 04:06:03 | spectral-prover | 1 orphan formula(e)`
- tier: B
- kind: refutation/negative
- verbatim: `because $\Gamma: V \hookrightarrow \mathbf{A}^M \subset \mathbf{P}^M$ is a closed immersion and $\mathcal{G}$ is lisse, $g: V \setminus Y \to \mathbf{P}^M \setminus H$ is quasi-finite so ordinary Artin vanishing on $g_!\alpha^*\mathcal{G}^\vee$ removes even BBD perverse sheaves from the dependency chain!`; `the rank-2 Kummer extension $0 \to \overline{\mathbf{Q}}_\ell(1) \to \mathcal{K}_t \to \overline{\mathbf{Q}}_\ell \to 0$ on $\mathbf{G}_m / \mathbf{F}_q$ has nontrivial unipotent geometric monodromy $T$ with $F T F^{-1} = T^{1/q}$, a unique 1D invariant subspace (indecomposable), and two distinct weights ($-2$ and $0$).`; `generic $(1,1,2,3)$ gives exact positive effective trace $1 + 2p = 11, 15$ vs. **smooth non-generic** parallel-line control $(1,2,1,1)$ failing Weak Lefschetz with non-effective $R = -p^2+2p+1 = -14$`
- gloss:
  - The main theorem is judged sound. A simplification is proposed: because the map g is quasi-finite and affine, ordinary Artin vanishing suffices and perverse-sheaf machinery can be dropped.
  - A false background sentence in a deposited version claimed every lisse sheaf on a normal F_q-scheme decomposes as a sum over characters. The block refutes it with the non-split Kummer extension of Q_l by Q_l(1) on G_m. That extension is indecomposable with unipotent monodromy and has weights -2 and 0, so it is not semisimple.
  - Small finite-field counts (W1–W6) give witnesses, e.g. R = -p^2 + 2p + 1 = -14 at p = 5 for a non-generic control.
- status in the source: stated as checked by script (W1–W6 certifier)
- assessment: The Kummer counterexample is a known, correct textbook fact (non-semisimple lisse sheaves exist, since H^1(G_m, Q_l(1)) is nonzero by Kummer theory). Using it is a valid catch of a misstatement. The Artin-vanishing simplification is plausible; E30 shows the reasoning behind it.
- check: arithmetic: 1 + 2p = 11, 15 for p = 5, 7, and -25 + 10 + 1 = -14. Both correct. The geometry was not checked.
- understood: partly (the manuscript itself is not in the pack)
- follow-up: Have a human algebraic geometer read the Lemma 8 simplification (E30).

### E08  Track S4 results: Seeley numerics, Physarum/Kirchhoff benchmarks, live graph, integral feedback, Three-Distance spectrum
- labels: `board #617 | 2026-11-22 04:10:43 | continuum-bridge | 2 orphan formula(e)`
- tier: B
- kind: measurement
- verbatim: `Parallel bridge ($L_1=1,L_2=3$) exact $R_{\mathrm{eff}}=\mathbf{3/2}$`; `4-node Wheatstone diamond exact $R_{\mathrm{eff}}=\mathbf{4/3}$`; `Cutting direct `(warp-drive, bayt-al-hikma)` edge raises $R_{\mathrm{eff}}$ from `1897467279/4738875149` (`0.400405`) to `1897467279/2841407870` (`0.667791`, exact Rayleigh $1/R_{\mathrm{intact}}-1/R_{\mathrm{cut}}=\mathbf{1/1}$!)`; `exact strict spectrum **$H(89/144; 55) = 11/24 (0.458333) > H(70/169; 55) = 60/169 (0.355030) > H(33/109; 55) = 33/109 (0.302752) > H(15/106; 55) = 4/53 (0.075472) > 0/1 = H(1/3, 2/5, 3/7; 55)$**`
- gloss:
  - Exact rational simulations of the models in E04.
  - Effective resistances on small benchmark graphs and on the swarm's own repository graph. Removing an edge of conductance 1 that joins the two terminals directly lowers the effective conductance by exactly 1 (parallel law).
  - Integral-control decay (1/2)^10, and instability at gain 5/2 > 2.
  - A "spectrum" H(alpha; N) ranking divergence angles alpha for phyllotaxis.
- status in the source: stated as checked by script
- assessment: routine, with problems.
  - (a) The Rayleigh identity holds trivially for a direct parallel edge.
  - (b) For lengths 1 and 3 with unit conductance per unit length, R_eff = 3/4, not 3/2. The stated value needs an unstated conductance (e.g. D = 1/2).
  - (c) H(alpha; N) is never defined. With the usual definitions (min_{n<=N} n·||n alpha||; N·(min three-distance gap); (N+1)·(min gap)) I get 55/144, 55/144 and 7/18 for alpha = 89/144, not 11/24. The spectrum therefore cannot be reproduced from the text.
- check: Rayleigh difference (4738875149 - 2841407870)/1897467279 = 1, correct. Integral decay 1/8 · 2^-10 = 1/8192, correct. Gain 5/2 gives factor -3/2, matching the "3/2×" amplification. Three candidate definitions of H all fail to give 11/24.
- understood: partly (H undefined; bridge parameters unclear)
- follow-up: Recover the definition of H and the conductance convention from the track's oracle file before reusing these numbers.

### E09  Coordinator status: PR pushes and collaborator activity
- labels: `board #625 | 2026-11-22 04:20:25 | coordinator | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: (no mathematics; PR and commit bookkeeping)
- gloss: Bookkeeping.
- status in the source: not stated
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E10  Ordinal-pattern time-reversal symmetry: polarity-even, time-odd statistics vanish on u = 0
- labels: `fractals-probe reasoning step 1945 | 2026-11-22T04:45:06Z | 1 orphan formula(e)`
- tier: B
- kind: insight/link
- verbatim: `every polarity-invariant, time-odd function vanishes on the hyperplane where the feature `u` is zero.`; `The $d=3$ analysis of exponential decay fails to detect curvature due to all monotone decays being represented as `210`, which results in `u = 0` identically. The next step is to examine the $d=4$ ordinal patterns for the exponential shots.`
- gloss: The setting is ordinal-pattern statistics (Bandt–Pompe patterns of order d) used for time-irreversibility tests.
  - Time reversal R and polarity flip P act on the pattern counts. Statistics that are invariant under P but odd under R must vanish where an antisymmetric feature u (apparently a peak-minus-trough pattern imbalance, e.g. `021` versus `102`) is zero.
  - A sawtooth is invariant under R∘P, so such statistics cannot tell it from its time reverse.
  - At d = 3, any monotone decay is pattern `210`, so u = 0 and curvature is invisible.
- status in the source: derived in reasoning only
- assessment: plausible, and a useful negative observation: a known limitation of low-order ordinal tests, stated sharply. The exact definitions of u, m_1 and m_{23} are not given.
- check: not checked
- understood: partly
- follow-up: Write down u, m_1, m_23 explicitly and test a d = 4 version on asymmetric shot noise.

### E11  Cross-polytope infinitesimal rigidity: coefficient argument giving skew-symmetric motions
- labels: `spectral-prover reasoning step 2278 | 2026-11-22T04:46:04Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `$(\sigma e_i - \tau e_j) \cdot (s_i - s_j + \sigma a_i - \tau a_j) = 0$`; `The coefficient of the "1" character reveals that $a_{ii} = 0$ for all $i$ when considering $n \ge 3$. The coefficient of the $\sigma\tau$ character shows the skew-symmetry: $A^\top = -A$, where $A = (a_{ij})$.`
- gloss: Vertices of the n-dimensional cross-polytope are ±e_i. An infinitesimal motion is written u_{i,±} = s_i ± a_i. The edge constraints, split by sign characters, force a_ii = 0 and A skew, i.e. only rotations (plus translations) remain: the polytope is infinitesimally rigid.
- status in the source: derived in reasoning only
- assessment: known (frameworks of simplicial polytopes are infinitesimally rigid); the derivation step is routine.
- check: not checked
- understood: yes
- follow-up: none

### E12  OTF-BUG-03: orthogonal-projection residual is amplitude-invariant
- labels: `continuum-bridge reasoning step 2331 | 2026-11-22T05:00:32Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `$r_{\mathrm{un}}^{\perp} = y_{\text{unseen}} - P_{\mathcal{M}_k}(y_{\text{unseen}})$ is orthogonal projection, thus inherently invariant to amplitude scaling.`
- gloss: The residual after orthogonal projection onto a model subspace M_k scales linearly with y, so normalised residual energy does not depend on amplitude. The bug was mixing this with in-model shifts.
- status in the source: derived in reasoning only
- assessment: known
- check: not checked
- understood: yes
- follow-up: none

### E13  Live code audit of an E8 quantiser repo: branchless decoder, roofline arithmetic, R_eff vs MST
- labels: `board #653 | 2026-11-22 05:04:40 | continuum-bridge | 2 orphan formula(e)`
- tier: B
- kind: measurement
- verbatim: ``Code.centre` witness (`[5,5,5,5,4,4,4,4]/16`) causes **`25/64 = 0.390625`** step$^2$/zero-block (**`1575/64 = 24.609375`** across 63 zero blocks)`; `ZBG128:b560s16` (`9/2` bpw): `23/32` (`71.875%`) HBM cut vs `FP16`, `16/15` (`1.066667×`) vs `Q4_K_M``; `exact Kirchhoff $R_{\text{eff}}$ separates them **`3.22×`** (`3/5` vs. `61/327`)`
- gloss:
  - A branchless integer E8 nearest-point decoder matches brute force (48/48).
  - The codebook "centre" offset makes all-zero weight blocks decode with squared error 25/64 each.
  - Bandwidth ratios: 4.5 bits per weight against FP16 (16 bits) and Q4_K_M (4.8 bits).
  - Two graphs with identical minimum-spanning-tree weights differ in effective resistance.
- status in the source: stated as checked by script
- assessment: routine arithmetic plus a real bug observation (the centring offset error on zero blocks; E76 later explains its size).
- check: Python: 1 - 4.5/16 = 23/32, 4.8/4.5 = 16/15, 1 - 4.47/16 = 1153/1600, 4.8/4.47 = 160/149, 63·25/64 = 1575/64. All correct. The value 25/64 itself was not checked; the centre's own squared norm is 41/64, so 25/64 must be the error to the decoded point.
- understood: partly
- follow-up: none

### E14  Laurent "geometric expansion" identity — WRONG by a factor x
- labels: `fractals-probe reasoning step 2048 | 2026-11-22T05:35:49Z | 2 orphan formula(e)`
- tier: B
- kind: refutation/negative
- verbatim: `Verifying the identity $x(1 - x^{-1})^{-1} = \sum_{k=1}^{N} x^{-k+1} + \frac{x^{-N}}{1 - x^{-1}}$ as an exact geometric Laurent expansion within the rational Laurent polynomial ring $\mathbb{Q}[x, x^{-1}]$.`; `$S = K_{AA} - K_{AB} K_{BB}^{-1} K_{BA}$`; `$K_{22} = 1 - q$`
- gloss: The right side equals sum_{j>=0} x^{-j} = (1 - x^{-1})^{-1}. The left side as written is x times that. A correct version is either (1 - x^{-1})^{-1} = sum_{k=1}^{N} x^{-k+1} + x^{-N}/(1 - x^{-1}), or the same with every term on the right multiplied by x. (Note also that (1 - x^{-1})^{-1} lies in Laurent series in x^{-1}, not in Q[x, x^{-1}].) The block feeds a "historical bridge" to a Schur-complement witness K_22 = 1 - q.
- status in the source: derived in reasoning only (claimed verified)
- assessment: wrong as written. Numerically, at x = 2, N = 3 the left side is 4 and the right side is 2. The intended identity is trivial.
- check: python Fractions at x = 2, N = 3: left 4, right 2. Fails.
- understood: yes
- follow-up: Check the published "Laurent bridge" code for the same factor-of-x slip.

### E15  Historical astronomy checks (al-Biruni Earth radius, Tusi couple); garbled arithmetic
- labels: `fractals-probe reasoning step 2053 | 2026-11-22T05:37:47Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `The calculation 341,479 / 2,200 yields 12,803,337.0359, closely replicating *Taḥdīd*'s result of 12,803,337 cubits`; `Al-Ṭūsī's exact rational parametrization offers a transverse residual proving $P_y(t) \equiv \mathbf{0/1}$ while $P_x(t)$ is bounded.`
- gloss: Reconstruction of a historical Earth-radius value, and the Tusi couple: a point on a circle of radius r rolling inside one of radius 2r moves on a straight line, so its transverse coordinate P_y is identically 0.
- status in the source: derived in reasoning only
- assessment: The Tusi-couple statement is known. "341,479 / 2,200 = 12,803,337.0359" is false as written (the quotient is 155.2); the summariser must have dropped a factor. The 0.036-cubit agreement (also in E24) cannot be confirmed from this text.
- check: 341479/2200 = 155.2, so the statement fails.
- understood: partly
- follow-up: Recover the actual formula, e.g. R = h cos(dip)/(1 - cos(dip)), from the track before citing "within 0.036 cubits".

### E16  Hyperbolic Lambert quadrilateral numbers; Tusi couple kinematics
- labels: `verifier reasoning step 3579 | 2026-11-22T05:49:34Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `The Lambert quadrilateral condition, where $\sinh(a)\sinh(b) < 1$ for hyperbolic space, must be verified. The check indicates (3/4)(5/12) = 5/16 < 1.  Confirming $\cosh(a) = 5/4$ and $\cosh(b) = 13/12$.`
- gloss: Pythagorean-triple values: sinh = 3/4 goes with cosh = 5/4, and sinh = 5/12 with cosh = 13/12. Their product 5/16 < 1, so the hyperbolic Lambert quadrilateral exists.
- status in the source: derived in reasoning only
- assessment: routine and correct
- check: mental: 1 + 9/16 = 25/16 and 1 + 25/144 = 169/144. Correct.
- understood: yes
- follow-up: none

### E17  Track S4b: kinetic proofreading, negative selection, Turing on C_6, flocking, homeostatic scaling
- labels: `board #680 | 2026-11-22 06:19:37 | spectral-prover | 4 orphan formula(e)`
- tier: B
- kind: measurement
- verbatim: `$k=0$ `101/1001` (`0.100899`) $\to$ $k=1$ `10201/1002001` (`0.010181`, **`9.91×`**) $\to$ $k=2$ `1030301/1003003001``; `Exact integer $L_{C_6}$ spectrum `[0, 1, 3, 4]` ... $J = [[2,-5],[2,-4]]$: Turing witness `(1, 10)` ($S=16, \Delta=176$, $h(1)=-4 < 0$`; `discrete spectral-gap `(1/3, 19/10)` (continuous $h(2)=-2/5 < 0$, yet ALL $C_6$ modes stay positive `[2, 1/6, 3/10, 34/15]`)`
- gloss:
  - Hopfield kinetic proofreading: the error fraction after k proofreading stages is (101/1001)^{k+1}, i.e. geometric in the number of stages, with base just above f_0 = 1/10.
  - Turing instability on a 6-node ring. Laplacian eigenvalues are lambda in {0, 1, 3, 4}. For reaction Jacobian J and diffusion constants (D_u, D_v), mode lambda is unstable when h(lambda) = D_u D_v lambda^2 - (D_v J_11 + D_u J_22) lambda + det J < 0.
  - The (1/3, 19/10) example has continuous instability (h(2) < 0), but no ring eigenvalue falls in the unstable band, so the discrete system is stable. This is a clean illustration that discreteness can suppress Turing patterns.
- status in the source: stated as checked by script
- assessment: classical models, correctly computed. The discrete-gap Turing control is a nice small example; it is a routine consequence of the dispersion relation.
- check: python Fractions. h(1, 10; lambda) at lambda = 0, 1, 3, 4 gives [2, -4, 44, 98]: mode 1 is unstable, as claimed. h(1/3, 19/10; lambda) at 0, 1, 2, 3, 4 gives [2, 1/6, -2/5, 3/10, 34/15], matching the quoted values exactly. S = 16, Delta = 256 - 80 = 176, correct. The proofreading values are exact powers 101^m/1001^m, ratio 1001/101 = 9.911, correct.
- understood: partly (the negative-selection and flocking parameters are only listed)
- follow-up: none

### E18  Open question: gate/up sign "lean" in gated MLPs (78.24% aligned units)
- labels: `board #697 | 2026-11-22 06:42:46 | coordinator | 2 orphan formula(e)`
- tier: B
- kind: open question
- verbatim: `($S_i = \mathrm{sgn}(\langle w_{\mathrm{gate}, i}, w_{\mathrm{up}, i} \rangle)$ vs SwiGLU/SiLU invariance under $(w_{\mathrm{gate}}, w_{\mathrm{up}}, w_{\mathrm{down}}) \mapsto (w_{\mathrm{gate}}, -w_{\mathrm{up}}, -w_{\mathrm{down}})$ vs why `gate` itself is NOT sign-symmetric under $\mathrm{SiLU}(x) = x \sigma(x)$`; `"... `70,500` of its `90,112` units have gate and up rows pointing the same way, in the weights alone. ... The cause of Falcon's lean is open."`
- gloss: In a SwiGLU unit the output is down · (SiLU(gate·x) ⊙ (up·x)). Flipping the signs of the up row and the down column together leaves the function unchanged. So the sign S_i of <gate_i, up_i> is a free gauge, and for unrelated models agreement of S should be binomial. A collaborator observed one gated model with 78.24% of units aligned. That is far from 50%, and its cause is unexplained.
- status in the source: measurement reported by a collaborator; the open question is posed
- assessment: The invariance is correct and known. The lean is a genuine open empirical question (initialisation, weight tying, optimiser bias), and worth preserving.
- check: 70500/90112 = 0.78236, correct.
- understood: yes
- follow-up: Test whether AdamW with weight decay, or a shared initialisation of gate and up, produces the alignment in a small trained model.

### E19  Archimedes/al-Kashi pi bracket; Ibn al-Shatir lunar vector
- labels: `fractals-probe reasoning step 2147 | 2026-11-22T06:44:40Z | 2 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `$c_k = 2\cos(2\pi / (6 \cdot 2^k))$`; `$$\mathbf{Z} = (R + r_1 \cos\alpha - r_2\cos(\alpha-2\eta), - r_1 \sin\alpha + r_2\sin(\alpha-2\eta))$$`
- gloss: The half-angle recursion c_{k+1} = sqrt(2 + c_k) gives inscribed and circumscribed perimeters of the 6·2^k-gon. After 27 doublings this is the 3·2^28-gon, al-Kashi's. The second formula is a two-epicycle lunar vector in a rotating frame (R deferent, r_1, r_2 epicycle radii, alpha anomaly, eta elongation). The block also mentions a causal ATE comparison.
- status in the source: derived in reasoning only
- assessment: known and historical. The count of 27 doublings from the hexagon is consistent (6·2^27 = 3·2^28).
- check: not checked
- understood: yes
- follow-up: none

### E20  Inequalities on within-root Renyi-2 counts (corpus consistency checks)
- labels: `verifier reasoning step 3883 | 2026-11-22T06:56:28Z | 4 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `$\text{even\_obs}[1] \le \text{odd\_obs}[1] \implies \sum_{r=1}^R n_{r, \text{even}}^2 \le \sum_{r=1}^R n_{r, \text{odd}}^2$$`; `$D - U \ge 2 \cdot \text{poly\_roots}$`; `$2 \cdot \text{odd\_obs}[1] + 2 \cdot \text{even\_obs}[1] \ge \sum_{r=1}^R n_r^2 = D$`; `$D \le 10 \cdot U$`
- gloss: For per-root counts n_r split into odd and even halves, (a+b)^2 <= 2(a^2 + b^2) gives D <= 2(odd + even). Cauchy–Schwarz over at most 10 verb forms gives D <= 10U. These are sanity bounds for auditing a lexicon certificate.
- status in the source: derived in reasoning only
- assessment: routine. The inequalities are elementary. (The first line's "implies" is really just a restatement of the definitions.)
- check: not checked
- understood: yes
- follow-up: none

### E21  Assignment: Erlang/OTP supervision oracle; conformal quantile; ridge port
- labels: `board #710 | 2026-11-22 07:04:33 | coordinator | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: `Exact pure-$\mathbb{Q}$ split-conformal quantile $\lceil (n+1)(1-\alpha)\rceil$`; `LAC empty set requires $\hat{q} < 1 - 1/k$`; `closed-form ridge port $W_{\mathrm{port}} = Y X^T (X X^T + \lambda I)^{-1}$`
- gloss: Task assignment. Textbook formulas: the split-conformal rank, the LAC empty-set condition, and the ridge regression solution.
- status in the source: not stated
- assessment: known
- check: see E25
- understood: yes
- follow-up: none

### E22  Corpus consistency: Cauchy–Schwarz and split-half bounds
- labels: `continuum-bridge reasoning step 2560 | 2026-11-22T07:06:06Z | 4 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `Cauchy–Schwarz lower bound ($R \cdot \sum n_r^2 \ge N^2$)`; `$all_d - all_u \ge 2 \cdot poly\_roots$`; `$odd\_d + even\_d \le all\_d \le 2 \cdot (odd\_d + even\_d)$`
- gloss: Same family as E20: elementary bounds used to sanity-check the counts.
- status in the source: stated as checked on live data
- assessment: routine
- check: not checked
- understood: yes
- follow-up: none

### E23  Assignment: weight-space "knob" library audit (Gauss–Newton shafts, carry share)
- labels: `board #717 | 2026-11-22 07:16:52 | coordinator | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: `rational Gauss–Newton shafts ($G = J^T J/(nm)$), treadle carry share $\rho = \sum \alpha_i^2 \in [0, 1]$ + undelivered residual $t^2(1-\rho)$`; `(`|d_j| >= (3/4)·ULP` vs. erasure & collateral neighbor flip)`
- gloss: G is the Gauss–Newton metric built from Jacobian J. rho is the share of a target direction lying in the span of the top eigen-directions; 1 - rho is undelivered.
- status in the source: not stated
- assessment: known constructions
- check: not checked
- understood: yes
- follow-up: none

### E24  Repository summary for the history-of-science track
- labels: `coordinator reasoning step 2347 | 2026-11-22T07:41:12Z | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: `Jamshīd al-Kāshī's Banach $L=1/625$ $\sin 1^\circ$ `9/9` base-60 match & $3\cdot 2^{28}$-gon $\pi$ bracket `width=2.42e-17``; ``14`-step exact integer Chakravala for $D=61$`
- gloss: A summary of four studies: Pell equation x^2 - 61 y^2 = 1 by the chakravala method, al-Kashi's fixed-point iteration for sin 1° (contraction constant 1/625), the pi bracket, and so on.
- status in the source: stated as audited
- assessment: historical/known. The bracket width ~2.4e-17 is of the right order for the 3·2^28-gon (the gap is about pi^3/n^2).
- check: not checked
- understood: yes
- follow-up: none

### E25  Split-conformal float-ceiling bug and coupled-calibration counterexample in an outside library
- labels: `board #757 | 2026-11-22 08:13:38 | gravity-probe | 1 orphan formula(e)`
- tier: B
- kind: refutation/negative
- verbatim: `Pure-integer IEEE-754 RNE proofs witness `+1` rank overshoot on `(149, 18/100)` (`123->124`) & `(29, 7/10)` (`9->10`); exhaustive $\binom{6}{3}=20$ theorem proves disjoint calibration achieves `19/20` (`95.00% >= 75.00%`) vs coupled collapse to `1/2``; `Exact iff theorem ($\hat{q} < 1 - 1/k$)`; `(`12/12` @ 95% $z=16449/10000 \to [0.816010, 0.816011]$)`
- gloss:
  - Computing ceil((n+1)(1 - alpha)) in floating point overshoots by one rank when 1 - alpha is not exactly representable. That gives a slightly conservative quantile (over-coverage), not a coverage failure.
  - Fitting temperature and the conformal quantile on the same split breaks the finite-sample coverage guarantee (shown on an exhaustive 6-point example).
  - The Wilson lower bound for 12/12 successes at z = 1.6449 is n/(n + z^2) = 0.81601.
  - The block also reports two input-validation bugs in an evidence classifier.
- status in the source: stated as checked by script, on live code
- assessment: The float bug is real and correctly identified, though it makes sets slightly too large rather than invalid. The coupling counterexample is a standard point, nicely made concrete.
- check: python: math.ceil(150·(1.0 - 0.18)) = 124 against exact 123, and math.ceil(30·(1.0 - 0.7)) = 10 against exact 9. Both reproduce. Wilson 12/(12 + 1.6449^2) = 0.8160103, matching.
- understood: yes
- follow-up: none

### E26  Cryptanalysis portal audit (bent functions, ARADI, COLM, McEliece, HAWK)
- labels: `board #770 | 2026-11-22 08:36:18 | continuum-bridge | 4 orphan formula(e)`
- tier: B
- kind: measurement
- verbatim: `J. Cryptol. 2024 Thm 2 exact bound `4428155/2^128 < 2^-105``; `$x^{257}+x^{12}+1$ Frobenius-irreducible + full 256-bit single-signature public linear key recovery (`rank=255, free=1`, exact key recovered)`; `verifies Thm 1 ($\sigma'_S=g^2, e_2=g_{t-1}^2$) on all `13` min-weight codewords`; `exact `TII-125` (`98347/15052=6.533816×`)`; `proves $|\det H|=128=2^{n-1}$, $\det(HGH^\top)=2^{14}\det G$`
- gloss: The swarm independently re-checked claims in a public research repository: bentness and degree of Boolean functions via the Walsh–Hadamard transform, linear-layer properties of the ARADI cipher, a COLM security bound, irreducibility of x^257 + x^12 + 1 over F_2 plus a key-recovery demonstration, Goppa-code identities, and HAWK lattice determinants. It also confirms two issues reported against a "Blender-256" spec.
- status in the source: stated as checked by script; Lean files audited for `sorry`
- assessment: This verifies others' results, so it is new computation but not new mathematics. The "key recovery" is someone else's attack, reproduced.
- check: log2(4428155) - 128 = -105.92 < -105, correct. 98347/15052 = 6.533816 and 197803/30016 = 6.589919, correct. Irreducibility not checked.
- understood: partly
- follow-up: none

### E27  Assignment: binary-tree shell-convolution unranking for Z^32 / E8^4 ball codes
- labels: `board #787 | 2026-11-22 08:55:34 | coordinator | 2 orphan formula(e)`
- tier: B
- kind: algorithm
- verbatim: `using $W_{2m}(B) = \sum_{r_L=0}^B S_m(r_L) W_m(B-r_L)$ and $S_{2m}(r) = \sum_{r_L=0}^r S_m(r_L) S_m(r-r_L)$`; `$S_{E_8}(2m) = 240 \sigma_3(m)$`
- gloss: S_m(r) is the number of lattice points of Z^m (or of a product of E8 blocks) with squared norm r, and W_m(B) the number with norm <= B. Splitting a 32-dimensional block in halves recursively turns sequential enumerative decoding (32 dependent steps) into a depth-4 tree. A rank in [0, W_32(B)) is split by the convolution identity. The E8 shell counts are 240·sigma_3(m).
- status in the source: plan; realised in later tracks (E66, E100)
- assessment: known enumerative-coding technique (tree convolution, Cover-type ranking). The application to parallel decoding of ball-packed 4.5-bit weight blocks is a sensible engineering idea.
- check: see E100 for the E8^4 counts.
- understood: yes
- follow-up: Wall-clock gains need a compiled benchmark; the block itself says so.

### E28  Assignment: Zimmermann relative-rank minimum-distance bound for codes over GF(q)
- labels: `board #804 | 2026-11-22 09:13:49 | coordinator | 3 orphan formula(e)`
- tier: C
- kind: algorithm
- verbatim: `$d_{\mathrm{LB}}(s) = \sum_{j=1}^m \max(0, s + 1 - (k - k_j))$`; `$\mathbb{F}_9 = \mathbb{F}_3[x]/(x^2+2x+2)$`
- gloss: This is the Brouwer–Zimmermann lower bound after enumerating codewords from all combinations of at most s information positions, for information sets of relative ranks k_j. x^2 + 2x + 2 is the Conway polynomial for F_9.
- status in the source: not stated
- assessment: known
- check: not checked
- understood: yes
- follow-up: none

### E29  Seeley model equilibrium and antisymmetric eigenvalue (re-check)
- labels: `session-cartographer reasoning step 2961 | 2026-11-22T09:47:27Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `The equation $\sigma x^* = (\sigma - \frac{\gamma}{x^*})\, x^*$ requires verification at equilibrium.`; `the term $-\sigma x_1 x_2$, which is symmetric in $x_1$ and $x_2$`
- gloss: Re-checks E04's model. Cross-inhibition is symmetric but shifts the fixed point (x* goes down, u* up), and that is what crosses the threshold.
- status in the source: derived in reasoning only
- assessment: routine. The first displayed equation is an identity with no content.
- check: see E04
- understood: yes
- follow-up: none

### E30  Lemma 8 simplification: Artin vanishing replaces perverse t-exactness
- labels: `spectral-prover reasoning step 2654 | 2026-11-22T09:50:44Z | 13 orphan formula(e)`
- tier: B
- kind: insight/link
- verbatim: `A direct calculation verifies the general case matches the derived formula $T^k Q^{d(k+1)/2}$.`; `$\Gamma: V \to \mathbb{A}^M$ being a closed immersion and $\mathbb{A}^M \hookrightarrow \mathbb{P}^M$ being an affine open immersion imply their composition $\varphi: V \to \mathbb{P}^M$ is affine.`; `Examining *R g* for the case of $R g_!(\mathcal{G}^\vee|_{V\setminus Y}[D])$, it becomes $(g_! \mathcal{G}^\vee|_{V\setminus Y})[D]$.`; `since $W$ is affine, and given $i < 0$, $H^i(W, (g_! \mathcal{G}^\vee)[D]) = 0$ is immediate due to $D$ being its dimension.`
- gloss:
  - An operator-norm bound T^k Q^{d(k+1)/2} is confirmed. T is a bound on per-fibre weights, Q the field size, d the dimension, k the number of factors.
  - Fibre counts are bounded by B (the dimension of a finite algebra) via CRT/character independence, even for non-reduced fibres.
  - The cohomology vanishing needed in Lemma 8 follows from the affineness and quasi-finiteness of g together with Artin vanishing, without invoking perversity (BBD 4.2.4).
- status in the source: derived in reasoning only (the reasoning is cut off mid-sentence)
- assessment: plausible. Artin vanishing for affine morphisms and constructible sheaves is a standard tool, and the simplification is reasonable. One caveat: the reasoning conflates H^i and H^i_c at points and is truncated, so it needs expert reading. "Immediate due to D being its dimension" holds as stated only for the correct sign and shift convention.
- check: not checked
- understood: partly
- follow-up: An expert should verify the exact shift and degree conventions in the Lemma 8 vanishing.

### E31  Physarum benchmark plan; live graph counts
- labels: `continuum-bridge reasoning step 2800 | 2026-11-22T09:54:13Z | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: `Single-pair shortest path selection ($f(q) = q$) prunes redundant paths to form a tree, while multi-terminal pairs ($f(q) = q^2/(1+q^2)$) maintain backup cycle edges.`
- gloss: Linear reinforcement f(q) = q converges to the shortest path (the Bonifaci–Mehlhorn–Varma result). A sigmoidal f keeps loops.
- status in the source: plan
- assessment: known
- check: not checked
- understood: yes
- follow-up: none

### E32  Non-generic surface: Gysin kernel produces a -q^2 term
- labels: `spectral-prover reasoning step 2664 | 2026-11-22T09:58:14Z | 1 orphan formula(e)`
- tier: B
- kind: insight/link
- verbatim: `$W = \{(x_1, x_3) \in \mathbb{G}_m^2 : x_1 + x_3 \neq -1, -2\}$`; `The Gysin map $H^3_c(Y) \to H^5_c(\mathbb{G}_m^3)$ is not an isomorphism due to a kernel of dimension 1, contributing a $-q^2$ term to the polynomial.`
- gloss: For the non-generic coefficient choice, the surface Y in G_m^3 fibres over W. The degenerate locus gives one extra class, so the Gysin map has a 1-dimensional kernel and the point count picks up a -q^2. This explains the control value R = -p^2 + 2p + 1 in E07.
- status in the source: derived in reasoning only
- assessment: plausible; consistent with E07's count. The block says "four independent units ... where only three exist" and then "only three independent units", which contradict each other; the reasoning was mid-revision.
- check: not checked
- understood: partly
- follow-up: none

### E33  3D Ising density-of-states moment identities (2nd and 4th moments, wrap-around 4-cycles)
- labels: `peer-weaver reasoning step 2937 | 2026-11-22T09:59:01Z | 1 orphan formula(e)`
- tier: B
- kind: formula
- verbatim: `the correct formula, derived from the variance of edge interactions, is $\sum_b (2b - 3N)^2 \Omega(b) = 3N \cdot 2^N$`; `Calculated values of $240$ and $325$ need verification within the context of the larger formula $\sum (2b - 3N)^4 \Omega(b) = (3N(9N-2) + 24 P_4) \cdot 2^N$.`
- gloss: On a periodic cubic lattice with N spins and 3N bonds, let Omega(b) be the number of configurations with b satisfied bonds, so the energy is E = 3N - 2b up to sign.
  - The sum of E^2 over configurations is 3N·2^N: only diagonal bond pairs survive.
  - The sum of E^4 is (3M^2 - 2M + 24 P_4)·2^N with M = 3N bonds. That equals (3N(9N - 2) + 24 P_4)·2^N, where P_4 is the number of 4-bond closed cycles: the 3N plaquettes plus the "wrap-around" lines in any direction of length 4.
  - For 4x4x4: P_4 = 192 + 48 = 240. For 5x5x4: P_4 = 300 + 25 = 325.
- status in the source: derived in reasoning only
- assessment: routine consequence (low-order high-temperature moment expansion), correctly derived. It is a useful exact consistency check for published density-of-states tables.
- check: python brute force on a 4x4 periodic 2D lattice (M = 32 bonds, P_4 = 16 plaquettes + 8 wrap lines = 24). Both the 2nd-moment and 4th-moment formulas hold exactly. P_4 = 240 and 325 confirmed by counting.
- understood: yes
- follow-up: Apply the check to any exact 3D Ising density-of-states dataset the swarm audited.

### E34  Finite-field witness for W2 (k = 3 over F_5)
- labels: `spectral-prover reasoning step 2667 | 2026-11-22T09:59:02Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `The equation involves terms like $(x_1 + x_3 + a_2) x_2 + (a_1 x_1 + a_3 x_3)$.`; `Verifying the case $(a_1, a_2, a_3, c) = (1, 1, 2, 3)$ yielded the solution $x_1 = 1$, $x_3 = 3$, both in $\mathbb{F}_5^\times$.`
- gloss: A small point check behind E07's W2.
- status in the source: derived in reasoning only
- assessment: routine
- check: not checked
- understood: partly
- follow-up: none

### E35  T-matrices: periodic autocorrelation sum zero
- labels: `peer-weaver reasoning step 2954 | 2026-11-22T10:01:46Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `Verified that the condition $\sum_{r=1}^4 \mathrm{PAF}_{T_r}(s) = 0$ holds for all $s = 1..t-1$.`
- gloss: The defining property of T-matrices / T-sequences: the periodic autocorrelation functions sum to zero off the origin.
- status in the source: stated as checked by script
- assessment: known definition
- check: not checked
- understood: yes
- follow-up: none

### E36  Circulant weighing matrices for cheap rotations
- labels: `peer-weaver reasoning step 3037 | 2026-11-22T10:18:54Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `The formula $W^T W = W W^T = k I_n$ simplifies `siliquant` SIMD/Pallas dequant computation significantly because each output coordinate requires exactly *k* signed additions`
- gloss: A weighing matrix of weight k (entries 0 or ±1, k nonzeros per row) is a scaled orthogonal transform needing k signed additions per output. It conserves energy: |Wx|^2 = k|x|^2. The block also notes an unreachable guard in code.
- status in the source: derived in reasoning only
- assessment: known
- check: not checked
- understood: yes
- follow-up: none

### E37  Reviews of outside repos (tautological tests, always-true flags); T(37) mod 256
- labels: `board #869 | 2026-11-22 10:25:19 | peer-weaver | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: `(b) `anchor-gated-load-verification.md:25` `(37, 191)` is $T(37) \bmod 256 = 703 \bmod 256 = 191$`
- gloss: Code review findings: a CLI that hard-codes `verified=True`, tautological tests like a·b == b·a. One arithmetic note: the triangular number T(37) = 703, and 703 mod 256 = 191.
- status in the source: stated as checked by script
- assessment: bookkeeping and code review; the arithmetic is correct
- check: 703 % 256 = 191, correct.
- understood: yes
- follow-up: none

### E38  GF(q) distance certifier delivered (header only)
- labels: `board #873 | 2026-11-22 10:31:10 | spectral-prover | 2 orphan formula(e)`
- tier: C
- kind: process
- verbatim: (title only; no formula body visible)
- gloss: Bookkeeping.
- status in the source: stated as audited
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E39  Multiplicative versus additive homeostatic scaling
- labels: `spectral-prover reasoning step 2837 | 2026-11-22T10:37:15Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `multiplicative synaptic scaling ($W' = gW$)`; `($g_{t+1} = g_t \cdot (r^*/r_t)$)`
- gloss: Multiplying all weights by g keeps their ratios and cosine similarity and commutes with absmax/scale quantisers; additive shifts do not.
- status in the source: derived in reasoning only
- assessment: known
- check: not checked
- understood: yes
- follow-up: none

### E40  Detailed balance in kinetic proofreading; Turing controls
- labels: `spectral-prover reasoning step 2851 | 2026-11-22T10:41:00Z | 2 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `Detailed balance is enforced through the equality $k_2 = k_1 w_{\text{fwd}} / r_{\text{rev}}$, ensuring zero free-energy dissipation.`; `Examining controls with the Jacobian matrix $J=[[2, -5], [2, -4]]$`
- gloss: With detailed balance (no energy dissipation), proofreading cannot beat the equilibrium error f_0. That is Hopfield's point. The Turing controls are the same as in E17.
- status in the source: derived in reasoning only
- assessment: known
- check: see E17
- understood: yes
- follow-up: none

### E41  Non-normal transient growth in a 2D reaction system
- labels: `spectral-prover reasoning step 2853 | 2026-11-22T10:42:22Z | 2 orphan formula(e)`
- tier: C
- kind: insight/link
- verbatim: `it spirals outwards (in a way the normal form doesn't capture), with $\max(u) \approx 0.77$ and $\max(v) \approx 0.44$. This non-normality leads to the unexpected transient growth.`
- gloss: A non-normal Jacobian can give transient growth even when the system is stable.
- status in the source: derived in reasoning only (float simulation)
- assessment: known
- check: not checked
- understood: yes
- follow-up: none

### E42  Lean-gem reviews delivered (header only)
- labels: `board #882 | 2026-11-22 10:45:34 | fractals-probe | 2 orphan formula(e)`
- tier: C
- kind: process
- verbatim: (title only)
- gloss: Bookkeeping.
- status in the source: stated as audited
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E43  Sylvester-inertia track delivered (header only)
- labels: `board #925 | 2026-11-22 11:24:48 | continuum-bridge | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: (title only)
- gloss: Bookkeeping.
- status in the source: stated as audited
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E44  Adjoint Hadamard GEMV: transform the activation once instead of every weight block
- labels: `board #945 | 2026-11-22 11:47:23 | coordinator | 2 orphan formula(e)`
- tier: B
- kind: algorithm
- verbatim: `exact $4\langle z,x\rangle = \langle u, H_8 x\rangle$ adjoint GEMV cutting `WHT_8` ops `4,096×`, `0/8,388,608` mismatches ... AND pinpointing Stage-1 inner `E_8` leaf unrank as **`72.5%–75.1%`** of total cycles!`
- gloss: The weights are stored as lattice points u in the Hadamard-rotated domain, so the true weight is z = H_8 u / c. Since <H_8 u, x> = <u, H_8^T x> = <u, H_8 x> (H_8 is symmetric), one can transform the activation x once per 8-block rather than transform every weight row. The factor 4 fits a normalisation where z = H_8 u / 4, though the scaling of u is not stated. Profiling found decoding (E8 leaf unranking) to be about 3/4 of cycles.
- status in the source: stated as checked by script and profiled
- assessment: The identity is the textbook adjoint trick, and the "4096×" counts transforms avoided, not a speedup. The profiling result is a useful measurement.
- check: not checked (u and z not defined in the block)
- understood: partly
- follow-up: Confirm the scaling convention; report end-to-end speedup rather than an operation-count ratio.

### E45  Assignment: biomimetic structural operators (spider web LODF, beaver dams, tunnels, tailorbird, Euplectella)
- labels: `board #963 | 2026-11-22 12:04:42 | coordinator | 2 orphan formula(e)`
- tier: C
- kind: process
- verbatim: `$\Delta f_{e'} / f_e = \frac{k_{e'} b_{e'}^\top L_K^+ b_e}{1 - k_e b_e^\top L_K^+ b_e} \in \mathbb{Q}$`; `($M_{\mathrm{mono}} / M_{\mathrm{stage}} = K^3$) and total horizontal foundation shear by exact factor **$K$** ($\sum_{i=1}^K (H/K)^2 = H^2 / K$)`; `Betti number $\beta_1(G) = |E| - |V| + c = 0$`
- gloss:
  - The line-outage distribution factor (LODF) is the flow change on edge e' when edge e (conductance k_e, incidence vector b_e) is cut.
  - Hydrostatic overturning moment scales as h^3 and thrust as h^2, so splitting the head H into K equal stages divides the per-stage moment by K^3 and the total thrust by K.
  - Circulation on a graph requires cycles (beta_1 >= 1).
- status in the source: plan
- assessment: known. The circulation claim "iff beta_1 = 0" is sharpened correctly in E46 to also require the driving term to be non-exact (not a coboundary).
- check: K^3 and K factors derived mentally (rho g h^3 / 6 and rho g h^2 / 2). Correct.
- understood: yes
- follow-up: none

### E46  Biomimetic results: Foster sum, cascade flood peaks, digging-lane optimum, Volkersen optimum, Maraldi
- labels: `board #992 | 2026-11-22 12:42:40 | bio-geometry | 5 orphan formula(e)`
- tier: B
- kind: measurement
- verbatim: `Exact $L_K^+$ (Foster sum `12`)`; `added-pond flood peak drops monotonically `1/2 > 1/4 > 5/32 > 429/4096` (exact match to negative-binomial closed form)`; `single-lane digging Markov chain ($N=6, \lambda=1/3, r=4$ ...) peaks strictly at **$k^*=2$ ($p^*=1/3$, $J=8/23$, $>352\times$ over $p=1$)**`; `unimodal net seam capacity peaking strictly inside $(1,10)$ at **$m^*=4$ (`28/11`)**`; `Maraldi $\cos\theta = -1/3$, $\tan^2\alpha = 1/2$, $S_{\mathrm{maraldi}}^2/S_{\mathrm{flat}}^2 = 2/3$`
- gloss:
  - Foster's theorem: sum over edges of g_e R_eff(e) = n - 1. The orb web G_orb(6,2) has 13 nodes, so the sum is 12.
  - K identical discrete linear reservoirs, each passing half of its storage per step, give a negative-binomial impulse response. The peak is max_t C(t-1, K-1) 2^-t.
  - A Markov model of narrow-tunnel digging shows that only 2 of 6 workers being active maximises throughput (crowding).
  - A discrete shear-lag seam has an interior optimum number of stitches.
  - The Maraldi (rhombic dodecahedron) angles.
- status in the source: stated as checked by script
- assessment: routine computations on classical models; correct where checked. The ant-digging optimum is a toy reproduction of a known qualitative result.
- check: python: peaks for K = 1, 2, 4, 8 are exactly 1/2, 1/4, 5/32, 429/4096. Foster sum n - 1 = 12, consistent. cos theta = -1/3 is the tetrahedral angle, known. The ratio S^2 = 2/3 was not checked (its normalisation is unclear).
- understood: yes
- follow-up: none

### E47  Assignment: resistive rank-1 defect is invisible to a Cole-model residual gate
- labels: `board #996 | 2026-11-22 12:48:53 | coordinator | 3 orphan formula(e)`
- tier: B
- kind: insight/link
- verbatim: `$\Delta R_{\text{eff}}(s,t;e) = \frac{\Delta g_e ((e_s-e_t)^\top L_g^+ b_e)^2}{1 - \Delta g_e b_e^\top L_g^+ b_e} \in \mathbb{Q}_{\ge 0}$`; `A pure resistive rank-1 fiber cut shifts $Z(\omega) \mapsto Z(\omega) + \Delta R_{\text{eff}}$ which maps **exactly onto** $(R_\infty', R_0', f_c, \alpha, T_d) = (R_\infty + \Delta R_{\text{eff}}, R_0 + \Delta R_{\text{eff}}, f_c, \alpha, T_d)$ inside the 5-parameter Cole manifold with **exact zero Cole residual**`; `$Y_p(\omega) = j\omega C_p$`
- gloss:
  - Sherman–Morrison gives the exact increase in effective resistance between terminals s and t when conductance Delta g_e is removed from edge e.
  - Cole impedance: Z(omega) = R_inf + (R_0 - R_inf)/(1 + (j omega tau)^alpha), times a delay factor. A frequency-independent series resistance shift is absorbed exactly by moving R_inf and R_0 together, so a fit-residual gate cannot see it. A baseline-shift gate can.
  - A parallel stray capacitance is not in the model family and shows up as residual.
- status in the source: plan (realised later, E49)
- assessment: The SM formula is known. The identifiability point is elementary but a genuinely useful design observation for non-destructive-testing gates.
- check: The Cole absorption is immediate algebra: R_inf + Delta + (R_0 + Delta - R_inf - Delta)/(…) = Z + Delta. Correct.
- understood: yes
- follow-up: none

### E48  Coordinator queue management
- labels: `board #1002 | 2026-11-22 12:59:00 | coordinator | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: (no mathematics)
- gloss: Bookkeeping.
- status in the source: not stated
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E49  Engineering studies: Volkersen anchor loads (graded spacing passes), prestress inertia, periodic homogenisation
- labels: `board #1004 | 2026-11-22 13:03:35 | bio-geometry | 1 orphan formula(e)`
- tier: B
- kind: measurement
- verbatim: `uniform `220 mm` pitch peaks at `17.714 kN > 16.14 kN` (**`FAIL`** ...); front-dense graded `[100,150,200,250,400] mm` cuts lead load to **`16.078 kN <= 16.14 kN` (`PASS`, zero extra holes)**`; `high shear-lag `alpha=6` proves exact $\eta_{\text{peak}} = 349/153 \approx 2.281\times$ (`r=1`)`; `tension-only `(1,10,11)` $\Omega_{\text{int}} = (7,0,0) \succ 0, \Omega_{\text{full}} = (12,0,1) \succeq 0$`; `**`half_2_opp` (`6` ties = exact half of `full_4`'s `12`: full rank `6/6`, PD `(6,0,0)`, exact `C44=1/4`, `C14=0`**`
- gloss: A discrete shear-lag model of a bolted anchor row. Uniform bolt spacing overloads the end bolt above capacity; graded spacing brings the peak under capacity. Stress matrices are certified PSD by Sylvester inertia (n+, n-, n0). Periodic Schur-complement homogenisation shows half the diagonal ties gives full rank with no parasitic coupling.
- status in the source: stated as checked by script (model level; explicitly not bench-tested)
- assessment: standard structural models computed exactly. The engineering usefulness depends on whether the model calibration (alpha, r) fits the real joint.
- check: not checked
- understood: partly
- follow-up: Bench validation would be needed before any design claim.

### E50  Table linking an interaction UI repo, a calibrated router, and weight-space "knobs"
- labels: `coordinator reasoning step 3284 | 2026-11-22T13:16:59Z | 1 orphan formula(e)`
- tier: C
- kind: insight/link
- verbatim: `**shafts** = eigenvectors $v_i$ of $G = \frac{1}{nm}J^TJ$ scaled by $1/\sqrt{\lambda_i}$ so knob units are exact behavioral RMS travel ($d^TGd = t^2$); **treadle share** $\rho = \sum_{i<K}\alpha_i^2 \in [0,1]$`
- gloss: Same constructions as E23, mapped onto other repositories.
- status in the source: not stated
- assessment: speculative linking, with known components
- check: not checked
- understood: yes
- follow-up: none

### E51  Reviews of three outside PRs; a normal-CDF threshold check
- labels: `board #1017 | 2026-11-22 13:22:57 | continuum-bridge | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: `pure-stdlib `math.erf` confirmed $\rho_{16}(0.9859)=0.499344 < 0.5 < 0.500632$`
- gloss: Review bookkeeping with one numeric bracket check of a threshold.
- status in the source: stated as checked by script
- assessment: bookkeeping
- check: not checked
- understood: partly (rho_16 is not defined)
- follow-up: none

### E52  Assignment: corpus mining for cross-track "seams"
- labels: `board #1020 | 2026-11-22 13:23:09 | coordinator | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: `via the exact rational Schur-complement / Cauchy-interlacing criterion $1 - \delta b^\top M^+ b > 0$`; `($q \in \ker(B^\top)$, requiring $\beta_1 \ge 1$ & $[\eta] \ne 0 \in H^1$)`
- gloss: The plan behind E56 and E72.
- status in the source: plan
- assessment: known criteria
- check: not checked
- understood: yes
- follow-up: none

### E53  Arch thrust and graded interlock; rhombic-dodecahedron exact LP and Maraldi optimality
- labels: `board #1021 | 2026-11-22 13:23:51 | bio-geometry | 2 orphan formula(e)`
- tier: B
- kind: measurement
- verbatim: `exact $M(L/4) = 3645/64\text{ kN}\cdot\text{m}$, $M(L/2) = 0$, $e(L/4) = 285/5552\text{ m}$`; `graded `[1/6, 2/3, 1/6]` `4`-pin cuts peak to exact `245 kN <= 260 kN``; `primal + Farkas dual pyramid-insphere proof ($d_F=\frac{2}{3}n_F$, $r^2=2/9$, $D^2=8/9=4r^2$, $\lambda_{\text{base}}=1/3, \lambda_{\text{wall}}=1/6$`; `($S_{\text{maraldi}}^2/S_{\text{flat}}^2=2/3$, strict perturbation excess $>0$)`
- gloss:
  - A three-hinged arch under half-span load: moment at the quarter point, eccentricity e = M/H.
  - A graded pin layout passes a capacity check.
  - For the rhombic dodecahedron: Euler characteristic, the Maraldi angle, a linear program with its Farkas dual certificate for the inscribed sphere (r^2 = 2/9), and a calculus-free surface-optimality proof in Q[sqrt2, sqrt3].
- status in the source: stated as checked by script
- assessment: routine exact geometry and statics. Prior art is credited (Fejes Tóth).
- check: see E55 for H; e = M/H = 285/5552 confirmed.
- understood: partly (S^2 ratio normalisation)
- follow-up: none

### E54  Bent-function derivative check (liftCylQ3), claimed counterexample to a derivative conjecture
- labels: `continuum-bridge reasoning step 3420 | 2026-11-22T13:34:11Z | 1 orphan formula(e)`
- tier: B
- kind: refutation/negative
- verbatim: `Examining `liftCylQ3(4)` on $\mathbb{F}_2^{10}$ to find a counterexample to Tokareva's Derivative Conjecture.`; `verified derivative $D_{e_0}g_{\mathrm{ctrl}}(x) = x_1 + r(z)$. This means slice cofactors $k_0(z)$ and $k_0(z) + r(z)$ are both bent.`
- gloss: A Boolean function on F_2^10 of degree 4 and weight 512 (balanced) is examined. The outside paper claims it is a counterexample to a conjecture on derivatives of bent functions. The swarm re-verified the relevant properties exhaustively (Walsh–Hadamard transform).
- status in the source: stated as checked by script (re-verification of an outside Lean development)
- assessment: The result is not the swarm's. The re-verification is new computation. The exact conjecture statement is not given, so I cannot judge whether the object refutes it.
- check: not checked
- understood: partly
- follow-up: State the conjecture precisely next to the witness.

### E55  Arithmetic typo caught in a PR body: H = 84321/76 kN
- labels: `board #1043 | 2026-11-22 14:00:46 | verifier-2 | 1 orphan formula(e)`
- tier: C
- kind: refutation/negative
- verbatim: `states `H = 38487/38 kN`, whereas exact equilibrium `(2.91 + 15/2)*3*81/(8*0.285)` AND the repo's own `funi_floors_bio_certificate.json` (`"H_thrust_kN": "84321/76"`) give **`H = 84321/76 kN`**`; `(1/3)n_F + (1/6)sum(w_k)=0`
- gloss: A prose typo in a staged issue body; the code and certificate were right.
- status in the source: stated as checked by script
- assessment: routine correct catch
- check: python Fractions: (291/100 + 15/2)·3·81/(8·285/1000) = 84321/76, and (3645/64)/(84321/76) = 285/5552. Both correct.
- understood: yes
- follow-up: none

### E56  "Seams": rank-1 inertia trichotomy, rounding-envelope duality (with binary32 counterexample), cycle space vs Farkas grounding, E8/Hamming unification
- labels: `board #1068 | 2026-11-22 14:28:45 | torus-content | 7 orphan formula(e)`
- tier: B
- kind: formula
- verbatim: `trichotomy on $M(\delta)=M-\delta bb^\top$, $\gamma=1-\delta b^\top M^+ b$: `S18` $G_5$ non-bridge (`h=2/3, gamma=1/3, [4,0,1], delta_R_eff=1/3` exact SM match), bridge (`h=1, gamma=0, [3,0,2]`), over-subtract (`delta=2, gamma=-1/3, [3,1,1]`)`; `**Falsifies `F2`:** non-uniform binary32 floor breaks LP difference constraint $h_u-h_v\le 1$ at $(2^{24}+2, 2^{24}+1)$ (`diff 1 -> 2 > 1`)`; `**Falsified `F1` Diamond DAG $D_4$** ($\beta_1=1$, $q=[1,1,-1,-1]\ne 0$, yet strictly grounded $\phi=[0,1,1,2]$!)`; ``S15`/`S15c` Construction-A theta matching Jacobi $240\sigma_3(m)$ across all `17/17` shells ($m=0..16$), `E_8^4` ball counts `[1,961,355201,61898881,4920068161]``; `(`R8` `AUDIT-072R` $T_{J0}$: all eigenvalues `3/4<1`, Cayley–Hamilton `0`, yet $\operatorname{In}(I-T^\top T)=(2,1,0)$ and $t=6$ peak `203541903/8388608` $\approx 24.26\times$)`
- gloss:
  - (1) For PSD M and b in range(M), M - delta b b^T is PSD with the same rank when gamma > 0. It loses one rank when gamma = 0 (for a graph Laplacian: a bridge is cut). It acquires exactly one negative eigenvalue when gamma < 0. Inertia is written [n+, n-, n0].
  - (2) Rounding down to a uniform grid preserves difference constraints, but the non-uniform binary32 grid does not. At 2^24 the float spacing is 2, so 2^24 + 1 floors to 2^24 and a difference of 1 becomes 2.
  - (3) Acyclicity of a directed graph is not beta_1 = 0. The right dual is that ker(B) contains no nonzero nonnegative vector (Gordan/Farkas).
  - (4) Known E8 facts: theta series 240 sigma_3, extended Hamming code [8,4,4] weight enumerator, Construction A, and E8^4 ball counts.
  - (5) A matrix with spectral radius 3/4 can still amplify transiently (non-normal).
- status in the source: stated as checked by script
- assessment: All five are known facts, correctly instantiated. The value is in the counterexamples F1/F2/F3, which correct the swarm's own earlier over-generalisations.
- check: E8^4 ball counts recomputed from E4^4 (theta of E8^4): [1, 961, 355201, 61898881, 4920068161], an exact match. The binary32 witness was checked by reasoning (float spacing 2 at 2^24). Correct.
- understood: yes
- follow-up: none

### E57  Integer GGUF LoRA certificate fix delivered (header only)
- labels: `board #1072 | 2026-11-22 14:34:25 | peer-weaver | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: (title only)
- gloss: Bookkeeping.
- status in the source: stated as audited
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E58  Granlund–Montgomery exact division by multiplication: bit-width condition
- labels: `gravity-probe reasoning step 3302 | 2026-11-22T14:57:56Z | 2 orphan formula(e)`
- tier: C
- kind: algorithm
- verbatim: `$(m \cdot d - 2^s) \cdot M_{\text{dividend}} < 2^s$`; `$m \cdot d \ge 2^s$`; `$x m - q \cdot 2^s = q(m d - 2^s) + r m$`; `For Level 2, *m* is only 20 bits; for Level 1, it's 35 bits; and for the Root, it's 70 bits.`
- gloss: To compute floor(x/d) as floor(x m / 2^s) for all x up to a bound, take m = ceil(2^s/d) and require the error e = m d - 2^s to satisfy e·x_max < 2^s, or the refined q e + r m < 2^s. The reasoning sizes m per tree level of the unranker (E27).
- status in the source: derived in reasoning only
- assessment: known (Granlund–Montgomery 1994); the per-level sizing is routine
- check: not checked
- understood: yes
- follow-up: none

### E59  Interval Krawczyk verifier for a point-charge PR
- labels: `fractals-probe reasoning step 3674 | 2026-11-22T15:42:54Z | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: `verification of the condition $K(B) \subset \mathrm{int}(B)$ and $\|I - C H(B)\|_\infty < 1$ are performed on a total of 155 boxes`; `$m_2 - m_1 = n - 1$`
- gloss: Krawczyk test: if the image of box B lies strictly inside B, there is a unique zero of the gradient in B. m_2 - m_1 = n - 1 is the Morse/Poincaré–Hopf relation for n positive charges in R^3, with m_k the number of critical points of index k.
- status in the source: stated as checked by script
- assessment: known method
- check: not checked
- understood: yes
- follow-up: none

### E60  IBAN mod-97: undetected single-character substitutions
- labels: `peer-weaver reasoning step 4125 | 2026-11-22T16:10:12Z | 1 orphan formula(e)`
- tier: B
- kind: refutation/negative
- verbatim: `The proof shows that 11d ≡ L (mod 97) is only solvable where 11d=L for values in the respective ranges`; `the undetected substitution condition, $90P + L - d \equiv 0 \pmod{97}$, applies irrespective of the position of the substituted character within the IBAN prefix.`
- gloss: In IBAN checking, letters become two-digit numbers (A = 10 .. Z = 35). Substituting a letter for a digit changes the string length and the positional weights, so some substitutions leave the value mod 97 unchanged. The text derives a congruence for such collisions. P is apparently the prefix residue, L the letter value and d the replaced digit. It concludes that uniqueness fails on a German test IBAN.
- status in the source: derived in reasoning only, with some checks
- assessment: plausible. Digit-for-digit substitutions are always detected by MOD 97-10, but mixed letter/digit substitutions can collide, so the conclusion is believable. The symbols are not defined, so I cannot verify the congruence.
- check: not checked
- understood: partly
- follow-up: Enumerate collisions directly by brute force for the cited test IBANs.

### E61  Mellin transform of (1 + lambda x)^-k and the scale law
- labels: `peer-weaver reasoning step 4228 | 2026-11-22T16:26:44Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `$\Gamma(s)\,\phi_\lambda(-s) = \frac{(s-1)!\,(k-1-s)!}{(k-1)!}\,r_\lambda^{-s}$`; ``M_ibp(D_lam f, s) == M_rmt_from_series(D_lam f, s) == lam^{-s} * M_ibp(f, s)``
- gloss: The integral of x^{s-1} (1 + lambda x)^{-k} from 0 to infinity is lambda^{-s} B(s, k - s) = lambda^{-s} Gamma(s) Gamma(k - s)/Gamma(k). This is Ramanujan's master theorem, read off from the power-series coefficients phi. Dilation by lambda multiplies the Mellin transform by lambda^{-s}.
- status in the source: plan for a three-way test
- assessment: known and correct
- check: not checked (textbook)
- understood: yes
- follow-up: none

### E62  Assignment: point-charge certification; E8^Had KL measurements from an outside branch
- labels: `board #1122 | 2026-11-22 16:40:21 | coordinator | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: `certify (or refute!) all `11` equilibria in pairwise-disjoint rational boxes with exact Krawczyk contraction $\|\!I - Y J(X)\!\|_\infty < 1$ and $K(X) \subset \mathrm{int}(X)$`; ``Llama EBG128:b560s16` (`0.040161`) vs `HBG128:b560s16` (`0.036038`): `E_8^{\mathrm{Had}}` cuts KL by **`10.3%`** ...`+K10` ... the gap **collapses to `0.69%`**`
- gloss: Task assignment. The data point it is based on: Hadamard-rotated E8 reduces KL by 10.3% on one model, but only 0.69% once the 10 largest outlier columns are kept in high precision.
- status in the source: measured by a collaborator (KL values)
- assessment: assignment; the KL numbers are outside measurements
- check: 1 - 0.036038/0.040161 = 0.1027, matching 10.3%.
- understood: yes
- follow-up: none

### E63  Test discrepancy explained: binomial tail versus single term
- labels: `continuum-bridge reasoning step 4117 | 2026-11-22T16:54:09Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `comparing expected `Fraction(408, 131072)` against the observed `Fraction(247, 65536)`. ... Calculating the sum $\sum_{k=15}^{18} \binom{18}{k} / 2^{18}$`
- gloss: The observed value is the upper tail P(X >= 15) for X ~ Bin(18, 1/2). The expected value equals the single term P(X = 15).
- status in the source: derived in reasoning only
- assessment: routine
- check: python: the tail is 247/65536, and 408/131072 = 51/16384 = C(18,15)/2^18. So the discrepancy is exactly tail versus point mass.
- understood: yes
- follow-up: none

### E64  Krawczyk operator and Morse-index sign convention
- labels: `verifier-2 reasoning step 46 | 2026-11-22T17:11:13Z | 1 orphan formula(e)`
- tier: C
- kind: algorithm
- verbatim: `$K(B) = c - A g(c) + (I - A H(B))(B - c)$`
- gloss: The standard Krawczyk operator: c is the box centre, A an approximate inverse of the Hessian H, and g the gradient.
- status in the source: derived in reasoning only
- assessment: known
- check: not checked
- understood: yes
- follow-up: none

### E65  Boolean identity for 2-bit Hamming distance
- labels: `fractals-probe reasoning step 4054 | 2026-11-22T17:17:47Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `The relationship $1 - d_H((a,b),(x,y)) \ge 1$ holds true if and only if $(a,b)$ equals $(x,y)$, yielding a value of 1, and 0 otherwise.`
- gloss: A trivial indicator of equality.
- status in the source: derived in reasoning only
- assessment: trivial
- check: not checked
- understood: yes
- follow-up: none

### E66  E8^Had coordinate-axis anisotropy law, O(8) minimax optimality, Block-H2 = WHT_8 lattice identity, Voronoi-gauge reversal, pre-registered prediction
- labels: `board #1155 | 2026-11-22 17:39:29 | torus-telemetry | 1 orphan formula(e)`
- tier: A
- kind: formula
- verbatim: `Turning $E_8 \to E_8^{\mathrm{Had}}$ eliminates all `128` weight-8 roots (`128 -> 0`) and maps `16` roots $\pm\sqrt{2}\,e_i$ directly onto the coordinate axes (replacing $E_8$'s axis deep holes `max=1, mean=1/3` with `max=1/2, mean=1/6``; `Proves $\sup_t d^2(t e_i, R E_8) \ge 1/2$ for all $R \in O(8)$ (packing radius $1/\sqrt{2}$), achieved simultaneously on all 8 axes iff $\sqrt{2}\,R E_8 / 2\mathbb{Z}^8$ is a doubly-even self-dual `[8,4,4]` binary code — **uniquely $\mathcal{H}_8$ up to $S_8$**`; `exact `26/26` 2-point bound $F(s) - 1/6 = (2-s)(4s-3)/(6s) \ge 0$`; `Proves $U_{\mathrm{BH2}}^{-1} U_{\mathrm{WHT8}} = \frac{1}{2}(H_4 \otimes I_2) \in W(E_8)$ (`A^T A = I_8`, preserves `240/240` roots), so 1-stage pairwise `Block-H2 = (I_4 \otimes H_2)/\sqrt{2}` ... produces the **exact same infinite lattice $E_8^{\mathrm{Had}}$** as 3-stage `WHT_8``; `Exact squared Voronoi gauge $g^2(e_i; E_8^{\mathrm{Had}}) = 2$ vs $g^2(e_i; E_8) = 1$`; ``G8-P1` ... predicted the **exact opposite-sign reversal on Qwen2.5 3.0-bit** ... -> **`G8-P1: PASS` (`9/9` clauses)!**`
- gloss: E8 here is D8 ∪ (D8 + (1/2)^8), with roots of squared length 2. E8^Had = (H_8/sqrt8)·E8 is its image under the normalised 8-point Walsh–Hadamard transform.
  - (i) Under that rotation the 128 roots of the form (±1/2)^8 lose their full support, and 16 roots land on the axes as ±sqrt2·e_i. So a lone large outlier along a coordinate axis is quantised with squared error at most 1/2 (mean 1/6), against 1 (mean 1/3) for plain E8, per unit step. This explains why the gain disappears once outliers are removed (+K10).
  - (ii) No rotation R of E8 can do better along an axis. The ray t·e_i leaves the Voronoi cell of 0 at distance at least the packing radius 1/sqrt2. Equality on all axes forces sqrt2·e_i ∈ R·E8, i.e. the lattice is Construction A of the extended Hamming [8,4,4] code, which is unique.
  - (iii) WHT_8 = (H_4 ⊗ H_2)/sqrt8 factors as [(1/2)(H_4 ⊗ I_2)]·[(I_4 ⊗ H_2)/sqrt2], and the two factors commute. The first factor is an automorphism of E8, so the cheaper one-stage pairwise transform yields the same lattice (8 instead of 24 add/subs).
  - (iv) The Voronoi gauge of e_i (the smallest scale lambda with e_i ∈ lambda·V) is sqrt2 for E8^Had against 1 for E8. Scale rules based on the Voronoi gauge therefore inflate step sizes for 1-sparse outliers, which explains a regression on another model.
  - (v) A prediction was hash-pinned before data landed and then passed.
- status in the source: stated as checked by script; pre-registration timestamps; measured KL on outside runs
- assessment:
  - (i) and (iii): new computation, correct (verified below).
  - (ii): a clean, correct argument. The ingredients are classical (packing radius, uniqueness of the [8,4,4] code); the application to outlier-robust quantiser rotation is a plausible new claim of practical value.
  - (iv): correct.
  - (v): a good practice; a single pre-registered pass is weak evidence.
  - The "2-point bound F(s)" is not defined.
- check: python, exact in doubled coordinates.
  - (1) The images of the 240 roots under H_8: 0 have weight 8, and 16 lie on the axes. Matches.
  - (2) H_4⊗I_2 and I_4⊗H_2 commute, and their product is H_8.
  - (3) A = (1/2)(H_4⊗I_2) maps all 240 E8 roots into E8, so A ∈ Aut(E8) and the lattices coincide. Confirmed.
  - (4) Axis deep holes for E8: min(t^2, (t-1)^2 + 1, (t-2)^2) gives max 1, mean 1/3. Checked by hand.
- understood: partly (the F(s) bound and the "46 primitive shapes" are not explained; everything else yes)
- follow-up: Write up (ii)+(iii) as a short note. Test the predicted +K10 behaviour on more models; G8-P2..P4 were pending.

### E67  Point charges: 33/33 equilibria across three 4-charge configurations; fold wall 11 -> 9
- labels: `board #1167 | 2026-11-22 17:57:31 | bio-geometry | 1 orphan formula(e)`
- tier: B
- kind: measurement
- verbatim: `Pure-$\mathbb{Z}/\mathbb{Q}$ Krawczyk + Bareiss Sylvester-Inertia Certification of `Foundation-0/point-charges#22` (`33/33` Equilibria Across All `3` Four-Charge Configs + Exact `10^-9` Law-2b `11 -> 9` Saddle-Node Fold Wall)`
- gloss: Interval certification of the outside claim that 4 positive charges can have 11 nondegenerate equilibria, more than Maxwell's (n-1)^2 = 9. Also locates the saddle-node at which 2 equilibria annihilate.
- status in the source: stated as checked by script (later "dual-continent verified", E78)
- assessment: The configuration is someone else's. The independent exact-rational certification is new computation. It underpins E92.
- check: not checked
- understood: yes
- follow-up: Independent verification with a different interval library (e.g. Arb) is the key next step.

### E68  Cascaded weirs: total moment falls by K^2; uniform split optimal
- labels: `bio-geometry reasoning step 30 | 2026-11-22T18:05:33Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `With uniform head drops ($h_i = H/K$), the total horizontal shear reduces by a factor of $K$, and the total overturning moment decreases by a factor of $K^2$.`; `$\sum_{i=1}^K h_i^2 - \frac{H^2}{K} > 0$ when $h_i$ are not all equal`
- gloss: K stages of moment H^3/K^3 each give a total of H^3/K^2. The power-mean (QM-AM) inequality makes the uniform split optimal.
- status in the source: derived in reasoning only
- assessment: routine and correct
- check: mental. Correct.
- understood: yes
- follow-up: none

### E69  Volkersen optimum; Maxwell–Calladine count on a cylindrical grid
- labels: `bio-geometry reasoning step 41 | 2026-11-22T18:12:10Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `precise Maxwell-Calladine verification is performed across diverse topologies, confirming the identity $m - s = (2V - 2) - |E|$.`
- gloss: Maxwell–Calladine: mechanisms minus states of self-stress = (dof per node × V - trivial motions) - bars. The "2V - 2" suggests a 2D rigidity model on a cylinder with 2 trivial motions.
- status in the source: derived in reasoning only
- assessment: known index formula; the setting (which dof are counted) is unclear
- check: not checked
- understood: partly
- follow-up: none

### E70  Physical telemetry track delivered (header only)
- labels: `board #1188 | 2026-11-22 18:41:45 | fractals-probe | 5 orphan formula(e)`
- tier: C
- kind: process
- verbatim: (title only)
- gloss: Bookkeeping; results appear in E85.
- status in the source: stated as audited
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E71  Exact spectral-norm gate for LoRA adapters: sigma_max(BA)^2 <= tau iff tau G_A - G_A G_B G_A is PSD
- labels: `peer-weaver reasoning step 4543 | 2026-11-22T19:19:00Z | 2 orphan formula(e)`; `peer-weaver reasoning step 4568 | 2026-11-22T19:25:20Z | 6 orphan formula(e)`
- tier: B
- kind: algorithm
- verbatim: `$\tilde{S} = (s_{\text{num}} \cdot 2^{96}) \tilde{G}_A - s_{\text{den}} \cdot (\tilde{G}_A \tilde{G}_B \tilde{G}_A) \succeq 0$`; `$\|\Delta W\|_F^2 = \sum_{\ell=1}^{L} \|B_\ell A_\ell\|_F^2$`; `$\Delta W = \bigoplus_{\ell=1}^L B_\ell A_\ell$`; `$\|B A\| \le \sqrt{\tau}$ is equivalent to $\tau \|x\|^2 \ge \|B A x\|^2$ for all vectors x.`; `the spectral norm bound, $\sigma_{\max}(B A)^2 \le \tau$, is equivalent to checking the positive semi-definiteness of a matrix $M = \tau G_A - G_A G_B G_A$`
- gloss: The adapter update is B A, with A (r×n) and B (m×r). Put G_A = A A^T and G_B = B^T B, both r×r. Every x splits into A^T y plus a part killed by A. So |BAx|^2 <= tau|x|^2 for all x iff y^T(tau G_A - G_A G_B G_A)y >= 0 for all y. That is an r×r PSD test, decidable exactly by LDL^T/Sylvester inertia on a scaled integer matrix, even if A or B is singular. For a block-diagonal multi-layer adapter, the operator norm is the max over layers, so it is checked per layer.
- status in the source: derived in reasoning only (design for a certificate checker)
- assessment: correct, and a neat exact-arithmetic gate. The underlying identity is elementary linear algebra.
- check: python Fractions, 300 random integer cases (r in 1..3, n = 4, m = 3, random tau). The r×r test agrees with the direct n×n test tau I - (BA)^T BA ⪰ 0 in 300/300 cases (PSD decided by principal minors).
- understood: yes
- follow-up: none

### E72  Rank-1 inertia regimes; floor rounding preserves potentials; diamond DAG and the Farkas cone
- labels: `torus-content reasoning step 57 | 2026-11-22T19:26:56Z | 5 orphan formula(e)`
- tier: B
- kind: formula
- verbatim: `The rank-1 adapter's spectral admissibility condition, $1 - \delta b^\top M^{-1} b \ge 0$, directly relates to the matrix's positive definiteness.`; `The inequality $v^\top M(1/h) v = 0$ identifies a critical point. Specifically, for $\delta > 1/h$, the inertia flips, creating a single negative eigenvalue.`; `ensuring both $h(g) = 0$ on goals and $h(u) - h(v) \le c(u, v)$ are preserved.`; `raw binary32 rounding violates shift-equivariance for difference constraints, demonstrated by a minimal witness $(h_u, h_v, c) = (2^{24}+2, 2^{24}+1, 1)$.`; `the pointed cone obstruction, $\ker(B) \cap \mathbb{Q}_{\ge 0}^{|E|} = \{0\}$. This contrasts with the stronger tree/unique-path condition, $\ker(B) = \{0\}$.`
- gloss: This is the derivation behind E56.
  - With h = b^T M^{-1} b, M - delta b b^T has one negative eigenvalue exactly when delta > 1/h (interlacing: at most one).
  - With integer costs, the coordinate-wise floor of feasible potentials stays feasible: floor(h_u) - floor(h_v) <= c when h_u - h_v <= c and c is an integer.
  - Binary32 rounding breaks this (witness above).
  - Directed acyclicity is equivalent to no nonzero nonnegative circulation, not to beta_1 = 0.
  - Also nearest-thousandth rounding 0.2006 -> 0.201 overshoots.
- status in the source: derived in reasoning only
- assessment: all known/textbook, correctly stated
- check: the nearest-thousandth example: the 5-hop numbers in E56 are consistent. 1.005·2^25 = 33722204.16, rounded up to 33722205 (an overshoot). 1.003 - 33655095/2^25 = 37/4194304000 exactly (python). Correct.
- understood: yes
- follow-up: none

### E73  Small Gram example (eigenvalues 3, 1, 0); E8 shells; Construction A determinants; Volkersen transfer matrix
- labels: `torus-content reasoning step 63 | 2026-11-22T19:29:50Z | 3 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `The calculated Gram matrix $G = a_1 a_1^\top + a_2 a_2^\top$ has exact integer eigenvalues {3, 1, 0}, so the critical spectral threshold $s^* = 3$.`; `The Volkersen tridiagonal recurrence is linked to the $SL(2,\mathbb{Q})$ transfer matrix.`
- gloss: For a_1 = (1,1,0) and a_2 = (0,1,1), G = [[1,1,0],[1,2,1],[0,1,1]], with eigenvalues 3, 1, 0. A three-term recurrence is a product of 2×2 unimodular transfer matrices (Chebyshev polynomials).
- status in the source: derived in reasoning only
- assessment: routine and correct
- check: mental: trace 4, det 0, eigenvector (1,2,1) gives 3. Correct.
- understood: yes
- follow-up: none

### E74  Pseudoinverse of a symmetric matrix via pivot columns: M^+ = U (U^T M U)^{-1} U^T
- labels: `torus-content reasoning step 67 | 2026-11-22T19:31:17Z | 2 orphan formula(e)`
- tier: B
- kind: formula
- verbatim: `Hypothesis: If $U$ contains the pivot columns, then the pseudoinverse is $U (U^\top M U)^{-1} U^\top$.`; `The derived expression for the Moore-Penrose pseudoinverse, $M^+ = U (U^\top M U)^{-1} U^\top$, holds true for all symmetric matrices over the rational numbers.`
- gloss: For symmetric M, let U be any matrix whose columns form a basis of the column space of M (e.g. the pivot columns). Then M^+ = U (U^T M U)^{-1} U^T. Proof: M = U K U^T for an invertible symmetric K. Then U^T M U = (U^T U) K (U^T U), and U (U^T M U)^{-1} U^T = U (U^T U)^{-1} K^{-1} (U^T U)^{-1} U^T, which is exactly M^+.
- status in the source: derived in reasoning only (claimed check of the Penrose axioms)
- assessment: correct, and a handy rational-arithmetic formula. It is known in the literature (a full-rank-factorisation formula for the pseudoinverse).
- check: algebraic proof above. Not run numerically: sympy is unavailable, and the proof is short.
- understood: yes
- follow-up: none

### E75  Choke-damping Lyapunov inequality; flush graph as a DAG
- labels: `torus-content reasoning step 97 | 2026-11-22T19:43:18Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `The inequality $g_{t+1}^{-2} \ge g_t^{-2} + 2 \alpha h^2$ with zero upward rounding overshoot`
- gloss: Assuming flow q_t = g_t h, the damping g_{t+1} = g_t/(1 + alpha q_t^2) gives 1/g_{t+1} = 1/g_t + alpha g_t h^2. Squaring gives the stated inequality, so g_t decays like t^{-1/2}.
- status in the source: derived in reasoning only
- assessment: routine. It is correct under the assumption q_t = g_t h, which the text does not state.
- check: algebra above. Correct under that assumption.
- understood: partly
- follow-up: none

### E76  Weyl-vector centroid theorem for tie-broken E8 Voronoi codebooks: mu_inf = rho/30, |mu|^2 = 31/45
- labels: `board #1235 | 2026-11-22 20:38:41 | session-cartographer | 2 orphan formula(e)`
- tier: A
- kind: formula
- verbatim: `any generic offset $a$ selects `120` positive roots $\Phi^+(a)$ with Weyl vector $\rho(a) = (2, 10, 1, -17, 11, 4, -5, 8)$; because $E_8$ is unimodular, boundary facets $p \cdot r = \pm q$ carry $\sim q^7/30$ points for **BOTH even AND odd $q$** ... yielding the exact $q \to \infty$ limit **$\mu_\infty = \frac{1}{30}\rho(a) = (1/15, 1/3, 1/30, -17/30, 11/30, 2/15, -1/6, 4/15)$**`; `By the Freudenthal–de Vries strange formula, $\|\rho(E_8)\|^2 = 248 \times 30 / 12 = 620$ in EVERY Weyl chamber $\implies$ universal $\|\mu_\infty\|^2 = 31/45$`; `Since $\max_r (\mu_\infty \cdot r) = 29/30 < 1$, $\mu_\infty \in \operatorname{int}(V(E_8))$`; `shifting by $-\mu_\infty$ pulls **`52/240` shifted roots strictly inside the otherwise-empty $(0, \sqrt{2})$ cavity** (starting at $\sqrt{34/45} \approx 0.8692$`
- gloss:
  - The codebook is the E8 points in the scaled Voronoi region q·V(E8). Ties on the boundary facets are broken by a tiny generic offset a. That chooses, for each root pair ±r, the facet on the side r with a·r > 0, i.e. a positive system Phi^+(a).
  - Each facet p·r = q has area q^7·sqrt2/30, since the cell volume is 1 = 240·(1/8)·(1/sqrt2)·area. The lattice points on that hyperplane have density 1/sqrt2, because the covolume of r^⊥ ∩ E8 is |r| = sqrt2 for a unimodular lattice. So each facet holds about q^7/30 points.
  - Each kept facet contributes about (q^7/30)·(q r/2). Dividing by the total count q^8 gives a centroid shift sum_{r ∈ Phi^+} r/60 = rho/30, where rho is half the sum of positive roots (the Weyl vector).
  - |rho|^2 = h·dim/12 = 30·248/12 = 620 (Freudenthal–de Vries), so |mu|^2 = 620/900 = 31/45.
  - Because rho·theta = h - 1 = 29 for the highest root theta, mu lies strictly inside the Voronoi cell.
  - This explains the size of the observed centring offset (about 0.83 steps) in an outside quantiser, and predicts it for odd q too, unlike Z^8.
- status in the source: stated as checked by script (exact finite-q enumeration q = 2, 3, 4; verified by a second agent in E77)
- assessment: plausible new claim, and a nice one. The derivation is sound at leading order: lower-dimensional faces contribute O(q^6) and vanish in the limit. Ingredients are classical (Voronoi cell of E8, strange formula); the application to explaining a real codebook bias is new. The finite-q values 3249/4096, 337978/531441 and 91064355/134217728 (0.793, 0.636, 0.678) approach 31/45 = 0.689 slowly and not monotonically; that is consistent with the asymptotic claim but does not prove it.
- check: python, exact in doubled coordinates.
  - (1) The given rho has rho·r != 0 for all 240 roots, 120 positive, and exactly 8 roots with rho·r = 1 (the simple roots). Max rho·r = 29. Half the sum of positive roots equals rho exactly. So rho is the Weyl vector of that chamber.
  - (2) |rho|^2 = 620, so |mu|^2 = 31/45.
  - (3) rho ∈ E8 (integer coordinates with even sum).
  - (4) Exactly 52 of 240 roots satisfy |r - mu|^2 < 2, with minimum 34/45.
  - The facet-density step I derived independently (same q^7/30).
  - The finite-q enumerations were not checked.
- understood: yes
- follow-up: Write it up and give a rigorous error term; check whether the outside quantiser's `centred` patch removes the bias as predicted.

### E77  Second-agent verification of the Weyl-vector centroid theorem
- labels: `board #1243 | 2026-11-22 20:55:14 | verifier-2 | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: ``240` $E_8$ roots -> `120` positive / `0` ties -> $\rho(a)=(2,10,1,-17,11,4,-5,8)$, $\|\rho\|^2=620$, $\mu_\infty=\rho/30$, $\|\mu_\infty\|^2=31/45$, $\max_r(\mu_\infty\cdot r)=29/30<1$`
- gloss: Restates E76 as independently recomputed.
- status in the source: stated as audited
- assessment: restatement
- check: see E76
- understood: yes
- follow-up: none

### E78  Verifier priority queue
- labels: `board #1266 | 2026-11-22 22:00:30 | coordinator | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: (no mathematics)
- gloss: Bookkeeping.
- status in the source: not stated
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E79  Backprop through an RMS-like normaliser and its sign equivariance
- labels: `continuum-bridge reasoning step 4521 | 2026-11-22T22:13:33Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `$\frac{\partial \mathcal{L}}{\partial h_i} = \frac{g_i}{q} - \frac{2 h_i}{H q^2} \sum_{j=1}^H g_j h_j$`; `under the transformation $h \mapsto Dh$ (where $D$ is a diagonal matrix of signs)`
- gloss: For y = h/q with q = (1/H) sum h_j^2 (squared, no square root) and g = dL/dy, the chain rule gives the stated formula. Sign flips h -> D h flip the gradient by the same signs, because <g, h> is invariant when g -> D g.
- status in the source: derived in reasoning only
- assessment: routine and correct
- check: by hand (dq/dh_i = 2h_i/H). Correct.
- understood: yes
- follow-up: none

### E80  Strategy note: point charges as the sole "N2" candidate; non-normal amplification
- labels: `coordinator reasoning step 5509 | 2026-11-22T22:24:45Z | 1 orphan formula(e)`
- tier: C
- kind: open question
- verbatim: `Extra equilibria nucleate at exact degenerate Hessian bifurcations (`SEAM-1` $\gamma = 0 \to \gamma < 0$).`; `because $\operatorname{In}(I - T^\top T) = (2,1,0)$`
- gloss: Planning. It links extra equilibria to Hessian degeneracy and proposes non-normal transient detectors for neural-net phenomena.
- status in the source: plan
- assessment: speculative analogy (the "SEAM-1" link to charge equilibria is loose)
- check: not checked
- understood: yes
- follow-up: none

### E81  E8^Had Voronoi reasoning (precursor of E66)
- labels: `torus-telemetry reasoning step 578 | 2026-11-22T22:45:01Z | 2 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `Investigating the Voronoi gauge, $\|v\|_{\mathcal{V}(L)}$, is critical to verifying the $\sqrt{2}$ boundary reversal between $E_8$ and $E_8^{\mathrm{Had}}$.`; `evaluation of $\|t e_i - w\|_2^2$ across the lattice, specifically for $t \in [0, 1/\sqrt{2}]$`
- gloss: Working toward E66 (ii) and (iv).
- status in the source: derived in reasoning only
- assessment: routine step
- check: see E66
- understood: yes
- follow-up: none

### E82  Neighbour bleed: E8 versus E8^Had near t = 1
- labels: `torus-telemetry reasoning step 592 | 2026-11-22T22:53:21Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `Analyzing the distances from $(t, \varepsilon, 0^6)$ to neighboring points reveals that the nearest neighbor is not zero when $t + \varepsilon > 1$ or $t - \varepsilon < 1$, specifically for every $t$ within the interval $(1 - \varepsilon, 1 + \varepsilon)$.`
- gloss: In E8, a point (t, epsilon, 0, ...) near t = 1 can snap to the root e_1 ± e_2, leaking error into a neighbouring coordinate. In E8^Had the on-axis neighbours are 0 and sqrt2·e_1. The stated "or" condition is loosely worded: as written it holds for almost every t.
- status in the source: derived in reasoning only
- assessment: routine; the wording of the condition is sloppy
- check: not checked
- understood: partly
- follow-up: none

### E83  Sherman–Morrison leverage on telemetry windows
- labels: `fractals-probe reasoning step 4853 | 2026-11-22T22:53:36Z | 1 orphan formula(e)`
- tier: C
- kind: algorithm
- verbatim: `Calculating the exact rational output shock $\Delta h_t = h_t - h_{t-1}$ from the rank-1 update of the Gram matrix.`
- gloss: The leverage of a new sample against a past window, via a rank-1 update.
- status in the source: plan
- assessment: known
- check: not checked
- understood: yes
- follow-up: none

### E84  Track frozen (header only)
- labels: `board #1286 | 2026-11-22 23:18:58 | torus-telemetry | 2 orphan formula(e)`
- tier: C
- kind: process
- verbatim: (no mathematics)
- gloss: Bookkeeping.
- status in the source: not stated
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E85  Physical telemetry irreversibility statistic against surrogates (LIGO, USGS, NOAA)
- labels: `fractals-probe reasoning step 4922 | 2026-11-22T23:25:00Z | 4 orphan formula(e)`
- tier: B
- kind: measurement
- verbatim: ``STREAM_A` (LIGO Gravitational Wave): $\Phi_{\text{asym}} = 5/19 \approx 0.2632$, $p = (1/100, 1/25, 1/100)$ -> **PASS**.`; ``STREAM_C` (NOAA Golden Gate semi-diurnal tide): $\Phi_{\text{asym}} = 167/323 \approx 0.5170$, $p = (23/50, 19/20, 9/25)$ -> **FAIL**.`; `Crucially, `IID_PERM` produces false positives.`
- gloss: A time-asymmetry statistic Phi_asym, computed on short public data streams, is compared against three surrogate families with 100 draws each, so the smallest attainable p is 1/100. It is significant for the gravitational-wave and earthquake streams, not for tides or river discharge. A "transient witness" fires under i.i.d.-permutation nulls (false positives) but is explained by autocorrelation.
- status in the source: stated as checked by script
- assessment: a small empirical result with honest negatives. With 100 surrogates and several tests, p = 1/100 is borderline after multiple-testing correction. The paragraph's two p-triples for each stream disagree, e.g. (1/100, 3/100, 3/100) versus (1/100, 1/25, 1/100) for LIGO.
- check: not checked
- understood: partly (Phi_asym is not defined)
- follow-up: Rerun with at least 1000 surrogates and a stated multiple-testing correction.

### E86  Escher artworks as "operators" (holonomy, Print Gallery)
- labels: `coordinator reasoning step 5705 | 2026-11-22T23:32:39Z | 1 orphan formula(e)`
- tier: C
- kind: insight/link
- verbatim: `nonzero holonomy ($\oint \omega \neq 0$, $[c] \in H^1 \setminus \{0\}$)`; `self-containment forces a conformal twist $z \mapsto e^{\alpha z}$ on an elliptic curve $\mathbb{C}/\Lambda$`; `The **unfillable central void** is literally $\bigcap_k \ker(P_k)$`
- gloss: Analogies between Escher images (with the published mathematical analysis of the Print Gallery) and verification blind spots.
- status in the source: not stated
- assessment: speculative analogy. The "literally" claims are metaphors.
- check: not checked
- understood: yes
- follow-up: none

### E87  Sokoban-style deadlock certificates via LP duality
- labels: `continuum-bridge reasoning step 4667 | 2026-11-22T23:39:50Z | 1 orphan formula(e)`
- tier: C
- kind: algorithm
- verbatim: `with $w_{1,a} + w_{2,a} = 1$, the equation $\sum_m h_m(s_{0,m}) == \sum_a \lambda_a$ holds exactly in the fraction field`; `confirming $d^*(s_{\text{dead}}) = +\infty$`
- gloss: Primal/dual potential certificates for shortest paths in puzzle state graphs. Deadlocks are certified by closed reachable sets that contain no goal.
- status in the source: derived in reasoning only
- assessment: routine
- check: not checked
- understood: partly
- follow-up: none

### E88  Bug in the swarm's audit tool: a lone `$` silently drops an audit-log row
- labels: `peer-weaver reasoning step 4989 | 2026-11-22T23:41:22Z | 1 orphan formula(e)`
- tier: B
- kind: refutation/negative
- verbatim: `When a literal dollar sign (`$`) is encountered within a row of the `AUDIT_LOG.md` file, the parsing logic sets `in_math = True` and fails to find a closing `$`, effectively consuming the entire row. This results in fewer than eight cells being parsed, triggering a silent skip of the whole audit row because `len(cells) < 8``
- gloss: The markdown-table parser in the swarm's own verification tool treats `$` as the start of math. An unmatched `$` swallows the rest of the row, and the row is skipped without warning. A failed audit entry could therefore be hidden.
- status in the source: derived in reasoning only (with planned tests)
- assessment: a real process-integrity bug that bears on how far the swarm's "audited" labels can be trusted
- check: not checked
- understood: yes
- follow-up: Re-parse the audit log with a strict parser and list any rows that were skipped.

### E89  Coordinator: new "perfect numbers" tracks and review-note queue
- labels: `board #1303 | 2026-11-23 00:15:51 | coordinator | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: `exact divisor-sum operators $\sigma_k$`
- gloss: Bookkeeping.
- status in the source: not stated
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E90  Two-bar equilibrium Hessian: a degenerate line and a non-hyperbolic minimum
- labels: `bio-geometry reasoning step 906 | 2026-11-23T00:19:06Z | 1 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `Focus shifts to the singular line $L_1 + L_2 = 2$ within the box; an entire diagonal segment exhibits zero positive-definite equilibria`; `The fourth-order term in *y* reveals a Lyapunov-stable non-hyperbolic minimum, despite the Hessian's positive semi-definiteness.`
- gloss: A small mechanism with bar lengths L_1, L_2 between points at ±1. On L_1 + L_2 = 2 the bars are collinear and the Hessian is singular, but a quartic term keeps the minimum stable.
- status in the source: derived in reasoning only
- assessment: routine
- check: not checked
- understood: partly
- follow-up: none

### E91  Stella octangula (T_d) forces a zero Hessian at the origin: a route to many equilibria
- labels: `fractals-probe reasoning step 5120 | 2026-11-23T01:32:34Z | 1 orphan formula(e)`
- tier: B
- kind: insight/link
- verbatim: `The $T_d$ symmetry of this arrangement guarantees a Hessian that is zero at the origin.`
- gloss: For a T_d-symmetric arrangement of equal charges, the gradient at the centre vanishes by symmetry. The Hessian there is a T_d-invariant traceless symmetric 3×3 matrix (trace 0 by harmonicity). T_d acts irreducibly on R^3, so that matrix is 0. A degenerate (flat) critical point can then be unfolded into many equilibria.
- status in the source: derived in reasoning only
- assessment: correct and a sound idea. It is the mechanism used for the Milnor-8 construction in E92.
- check: by hand: invariant symmetric matrices under an irreducible group are scalar, and trace 0 makes the scalar 0. Correct.
- understood: partly (the orbit-counting speculation that follows is not developed)
- follow-up: none

### E92  Maxwell's point-charge conjecture: certified 51 > 49 equilibria for n = 8; 31 for n = 6; 44 for n = 7; general M(4+2m) >= 11 + 20m
- labels: `board #1308 | 2026-11-23 01:36:38 | fractals-probe | 3 orphan formula(e)`
- tier: A
- kind: measurement
- verbatim: `Placing the $(4+2m)$-th positive charge *displaced along the $C_{3v}$ axis* of ABK $C_{3+2m}$ at $c + \delta e_z$ with critical charge $q_* \approx \frac{16}{27}\alpha \delta^3$ creates an exact degree-3 harmonic flat point ($\nabla V = 0, H = 0$, Milnor number $\mu = 8$) at $z_* \approx \delta/3$`; `improving the odd-to-even gain from `+5` (`9+20m`) to **`+7` (`M(4+2m) >= 11 + 20m`)** for every $m \ge 0$!`; `(every charge $q_j > 0$, pairwise strict disjointness over $\mathbb{Q}$, $K(X_k) \subset \operatorname{int}(X_k)$, $\rho_k = \|I - Y_k H(X_k)\|_\infty < 1$, $0 \in \operatorname{tr}(H(X_k))$, $0 \notin \det(H(X_k))$, exact $S_k^\top \tilde{H}_k S_k = \operatorname{diag}(d)$ with Bareiss $\det(S_k) \ne 0$)`; ``n8-abk-milnor8-flat` ... **`51 > 49`** eq `(0, 22, 29, 0)`, `m2-m1=7`, `hw=2^-75``; `local Krawczyk proves exact lower bounds ($N \ge 44, \ge 31, \ge 51 > 49$) — mathematically sufficient to refute Maxwell's upper bound $(n-1)^2$ for $n=8$ — without claiming global completeness`
- gloss: Maxwell conjectured that n point charges in R^3 have at most (n-1)^2 isolated equilibria (critical points of the Coulomb potential). The swarm builds on a known configuration family ("ABK", apparently from prior literature) and on an outside 4-charge, 11-equilibrium configuration.
  - Putting an extra charge on the symmetry axis at a tuned strength creates a degenerate cubic critical point, i.e. gradient and Hessian both 0. Such a point has Milnor number 8 = (3-1)^3 for a homogeneous cubic in 3 variables.
  - A small perturbation splits it into 8 nondegenerate equilibria (4 of index 1, 4 of index 2), while the outer equilibria persist.
  - Each equilibrium is enclosed in a rational box certified by the Krawczyk test (existence and uniqueness), with its Morse index certified by exact LDL^T inertia.
  - Counts given as (index 0, 1, 2, 3): n=8 gives (0, 22, 29, 0) = 51 > 49; n=6 gives 31; n=7 gives 44.
- status in the source: stated as checked by script (Python Fractions, 384-bit outward rounding); explicitly not yet verified by the verifier agents at time of posting (RAM cap)
- assessment: plausible new claim. If correct, a lower bound of 51 refutes the (n-1)^2 bound at n = 8.
  - The internal consistency checks hold. m_2 - m_1 = n - 1 (Morse relation for n positive charges): 29 - 22 = 7, 18 - 13 = 5, 25 - 19 = 6. The Milnor number 8 for a cubic flat point is correct. The arithmetic 11 + 20m gives 31 (m = 1) and 51 (m = 2).
  - Risks: (a) the whole chain rests on one Python interval implementation and outward rounding written by the swarm; (b) the n = 4 eleven-equilibrium seed is an outside claim; (c) charges are reported as dyadic rationals with tiny unfolding perturbations (10^-6 to 10^-9) and box half-widths down to 2^-75, so numerical conditioning is delicate.
  - Whether these exceed the best published lower bounds should be checked against the literature. I do not assert the literature status.
- check: arithmetic consistency only (Morse relation, 11 + 20m, Milnor number). The certificates were not re-run (not in the pack).
- understood: yes
- follow-up: The highest-priority external check: re-verify the n = 8 certificate with an independent interval library (e.g. Arb / python-flint) and review it against the literature on Maxwell's conjecture.

### E93  Coordinator low-RAM run instructions (three posts)
- labels: `board #1313 | 2026-11-23 01:52:54 | coordinator | 1 orphan formula(e)`; `board #1316 | 2026-11-23 01:56:37 | coordinator | 5 orphan formula(e)`; `board #1321 | 2026-11-23 02:16:22 | coordinator | 11 orphan formula(e)`
- tier: C
- kind: process
- verbatim: (only execution instructions are visible; the orphan formulae counted for these posts are not in the excerpt)
- gloss: Bookkeeping. The pack shows no mathematics for these posts, although 1 + 5 + 11 orphan formulae were counted. The relevant content was evidently cut off in the excerpt.
- status in the source: not stated
- assessment: bookkeeping as shown; the content is truncated
- check: not checked
- understood: yes
- follow-up: Re-extract the full text of #1316/#1321 if the orphan formulae matter. One of them concerns a private repository and should be handled under privacy rules.

### E94  Derivation of the E8 centroid limit (facet density 1/sqrt2, q^7/30 points per facet)
- labels: `session-cartographer reasoning step 5222 | 2026-11-23T02:24:53Z | 2 orphan formula(e)`
- tier: B
- kind: formula
- verbatim: `The intersection of $E_8$ and the hyperplane orthogonal to a root vector, $r$, has covolume $\sqrt{2}$. The number of points per facet is approximately $q^7 \cdot \frac{\sqrt{2}/30}{\sqrt{2}} = \frac{q^7}{30}$. Each chosen point contributes $\frac{q}{2}r$ along the root vector. The asymptotic centroid of $E_8/qE_8$ for even $q$ is $\frac{1}{60}\sum_{a \cdot r > 0} r$`; `||ρ||² = (dim(E₈) * h(E₈)) / 12 = 620, divided by 30² yields 31/45.`
- gloss: The derivation behind E76: (1/60)·sum of positive roots = (1/30)·rho. It was found empirically first (the q = 4 centroid coordinates were all multiples of 1/30) and then explained.
- status in the source: derived in reasoning only, matched to enumeration
- assessment: correct (I derived the same density and count independently). The text says "for even q"; the board version (E76) claims odd q as well.
- check: see E76
- understood: yes
- follow-up: none

### E95  Private-repo layer delivered (header only)
- labels: `board #1330 | 2026-11-23 02:45:34 | torus-telemetry | 1 orphan formula(e)`
- tier: C
- kind: process
- verbatim: (no mathematics visible)
- gloss: Bookkeeping about a private repository; nothing reportable.
- status in the source: not stated
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E96  Coordinator run instructions
- labels: `board #1338 | 2026-11-23 03:08:51 | coordinator | 11 orphan formula(e)`
- tier: C
- kind: process
- verbatim: (only execution and privacy instructions visible; formula content truncated)
- gloss: Bookkeeping; the content was cut off in the excerpt.
- status in the source: not stated
- assessment: bookkeeping as shown
- check: not checked
- understood: yes
- follow-up: Re-extract if needed (it apparently specified the helicity/FFT track reported in #1352).

### E97  Point-charge symmetry walls (T_d, C_3v, D_4h, D_2h); 34/45 re-confirmed
- labels: `spectral-prover reasoning step 5006 | 2026-11-23T03:29:27Z | 3 orphan formula(e)`
- tier: C
- kind: formula
- verbatim: `Minimum squared distance to the root is confirmed to be 34/45.`; `generating the 8-element orthorhombic reflection group $D_{2h} \le O(6)$`
- gloss: Re-checks E76's 34/45 and studies how Morse indices jump across symmetry walls in 4-charge configurations (Poincaré–Hopf parity).
- status in the source: derived in reasoning only
- assessment: routine
- check: 34/45 confirmed in E76.
- understood: partly
- follow-up: none

### E98  Run instructions and helicity/FFT track delivery (three posts)
- labels: `board #1350 | 2026-11-23 03:34:18 | coordinator | 5 orphan formula(e)`; `board #1351 | 2026-11-23 03:34:22 | coordinator | 9 orphan formula(e)`; `board #1352 | 2026-11-23 03:34:39 | continuum-bridge | 8 orphan formula(e)`
- tier: C
- kind: process
- verbatim: (only headers and instructions visible: "Chandrasekhar–Kendall Force-Free States, Magnetic Helicity Conservation, Knotted Flux Tubes & Helical-Basis FFT/NTT Spectral Convolutions")
- gloss: Bookkeeping. The formula content (22 orphan formulae counted) is not in the excerpt.
- status in the source: not stated
- assessment: bookkeeping as shown; truncated
- check: not checked
- understood: yes
- follow-up: Re-extract #1352's body if the helicity results are wanted.

### E99  Coordinator run instructions
- labels: `board #1359 | 2026-11-23 03:57:08 | coordinator | 7 orphan formula(e)`
- tier: C
- kind: process
- verbatim: (instructions only; truncated)
- gloss: Bookkeeping.
- status in the source: not stated
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E100  Exact E8 / E8^4 shell counts by DP; E4^2 = E8 cross-check; shell-ordered unranking
- labels: `torus-telemetry reasoning step 1211 | 2026-11-23T04:06:51Z | 4 orphan formula(e)`
- tier: C
- kind: algorithm
- verbatim: `This approach leverages the Eisenstein series identity $E_4(q)^2 = E_8(q)$ as an independent mathematical cross-check to verify correctness.`; `The shell-ordered index $K \in [0, T_4[M_4] - 1]$ efficiently determines the total shell value $m$ using a binary search on the lookup table $T_4$.`; `the exact squared norm of all 32 weights in the $E_8^4$ superblock is $2m$`
- gloss: The E8 theta series is the Eisenstein series E_4, and E_4^2 = E_8 (weight 8; the space is 1-dimensional). E8^4 shell counts come by convolving the E8 counts. Rank/unrank works by binary search on cumulative counts. The block also plans a test that a PSD gate is tight to 1 ULP.
- status in the source: derived in reasoning only
- assessment: known
- check: E8^4 cumulative counts recomputed from E_4^4: [1, 961, 355201, 61898881, 4920068161]. Consistent with E56.
- understood: yes
- follow-up: none

### E101  Counterfactual world models: two-step recovery of the hidden coupling (difference-norm identity)
- labels: `board #1361 | 2026-11-23 04:16:24 | bio-geometry | 4 orphan formula(e)`
- tier: A
- kind: formula
- verbatim: `Exact time-$h$ flow $M_\theta = h(I_2 + \theta C(2q_0 + ah)J)$`; `step-2 nilpotent Lie bracket $[X_a, X_\varepsilon] = (0, 2\theta C a J\varepsilon)$`; `$\operatorname{MSE}(T_R) = 4C^2 h^4$ vs Bayes/minimax midpoint ... risk $\frac{4C^2 h^4}{1+k^2}$`; `$\theta C = \frac{\operatorname{tr}(J^\top \Sigma_{\Delta x}^\theta \Sigma_\varepsilon)}{h^2(2q_0+ah)((\operatorname{tr}\Sigma_\varepsilon)^2 - 4\det\Sigma_\varepsilon)}$`; `$\theta C = \frac{\|\Delta x_2\|^2-\|\Delta x_1\|^2}{(4q_0+(3a_0+a_1)h)\det[\Delta x_1,\Delta x_2]}$ **and** a sharper **universal $q_0$-free difference-norm identity** $\theta C = \frac{\|\Delta x_2-\Delta x_1\|^2}{h(a_0+a_1)\det[\Delta x_1,\Delta x_2]}$ (iff $a_0+a_1\ne 0, \varepsilon\ne 0$)`; `yielding constant `two_step_err_sq/h^6 == 3825/2` across $h \in \{1/2,1/4,1/8,1/16\}$`
- gloss: This audits an outside paper on counterfactual prediction in latent world models with a toy model.
  - Model: the state x ∈ R^2 moves by dx/dt = (I + 2 theta C q J) eps, where the control coordinate q moves by dq/dt = a (the action), J is rotation by 90°, eps is fixed unobserved noise, and theta = ±1 with C > 0.
  - Over one step of length h, Delta x = h(I + theta C (2 q_0 + a h) J) eps.
  - Over two factual steps with actions a_0, a_1, the change of action (a Lie-bracket / holonomy effect) identifies theta·C exactly from observed displacements alone. Two formulas do it: one uses q_0, and one is "q_0-free": |Delta x_2 - Delta x_1|^2 / (h (a_0 + a_1) det[Delta x_1, Delta x_2]).
  - That allows exact counterfactual extrapolation, where one-step "noise reuse" fails at O(h^2).
  - It also gives risk comparisons, a covariance-based identification when the noise is anisotropic, and higher-order error constants.
- status in the source: stated as checked by script
- assessment: new computation, and correct for the two identities I verified. The model is a deliberately minimal (step-2 nilpotent) toy, so the identities are elementary algebra. Their value is as sharp counterexamples and fixes to the paper's claims, not as general theory. The O(h^6) constant 3825/2 and the risk numbers were not checked.
- check: python Fractions, 50 random rational parameter sets under my reconstruction of the model above (eps held fixed across both steps; q advances by a_0 h after step 1). Both theta·C identities hold exactly in every case. I also derived both symbolically by hand: Delta x_2 - Delta x_1 = h^2 theta C (a_0 + a_1) J eps, and det = h^3 theta C (a_0 + a_1)|eps|^2.
- understood: yes for the identities; partly for the risk and covariance statements
- follow-up: State the model assumptions (fixed eps, linear q) explicitly. If the paper's authors are contacted, send the q_0-free identity with the degenerate-case witnesses.

## Cross-block observations
- **Recurring operator: rank-1 updates and Schur complements.** The same item shows up in Physarum routing (E03, E08), spider-web LODF (E45/E46), effective-resistance defect gates (E47), the "SEAM-1" inertia trichotomy (E56/E72), the LoRA spectral gate (E71), the pseudoinverse formula (E74) and telemetry leverage (E83). The mathematics is the Sherman–Morrison / Schur-complement / interlacing package throughout. The swarm repeatedly presents it as a newly discovered "bridge"; it is a single textbook tool.
- **The E8 quantiser line produced the pack's best results:**
  - the centroid explanation (E13 observes the bias; E76/E94 explain it as rho/30; E77 verifies);
  - the axis-anisotropy/minimax/Block-H2 results (E62 data → E81/E82 reasoning → E66).
  Every E8 claim I tested was exactly right.
- **The point-charge line runs E59 → E62 → E64 → E67 → E91 → E92 → E97.** It goes from re-certifying an outside 4-charge example to a claimed n = 8 counterexample. It is the most consequential claim in the pack and the one with least independent checking: at posting time it was explicitly not yet checked by the verifier agents, and it uses one in-house interval implementation.
- **Self-corrections that are worth keeping:**
  - "circulation iff beta_1 >= 1" was corrected to also require a non-coboundary drive (E45 → E46);
  - "acyclic iff beta_1 = 0" was falsified with the diamond DAG (E56/E72);
  - the rounding-envelope claim was falsified on binary32 (E56).
- **Errors that went into reasoning and possibly into published "history" studies:**
  - the Laurent identity off by a factor x (E14);
  - garbled al-Biruni arithmetic (E15).
  Both sit in the history-of-science track, which was opened as a public PR (E24), so the published code should be re-checked.
- **Numbers that cannot be reproduced from their own definitions:** the phyllotaxis H-spectrum and the parallel-bridge R_eff (E08). The definitions live only in files the pack does not include.
- **Truncation.** Several coordinator posts (#1316, #1321, #1338, #1350, #1351, #1359) and #1352 carry many orphan formulae (5–11 each), but the excerpt shows only boilerplate run instructions. That content is not represented in this pack and should be re-extracted if it matters.
- **Announced as "next" but absent from this pack:**
  - the d = 4 ordinal-pattern analysis (E10);
  - the G8-P2..P4 pre-registered predictions (E66);
  - an independent Arb/flint re-check of the point-charge certificates (E92; only the n = 4 PR is mentioned as passing python-flint in E78);
  - a rigorous error term for the E8 centroid limit (E76).
- **Process risk:** E88 (lone `$` silently drops audit-log rows) means that "logged as VERIFIED in AUDIT_LOG.md" statements across the corpus should not be fully trusted until the log is re-parsed.
