# Checkpoint digest: research agent "fractals-probe" (packs 01 + 02)

Privacy and quoting conventions: the PI is called "the PI". Repository, organisation and user handles are replaced with
neutral labels: [fractals repo], [lattice-rigidity repo], [quotient-LP repo], [lattice-quantizer repo],
[point-charges repo], [methodology repo] (the swarm's in-house "aletheia" audit/mutation tool), [proof-checker repo],
[warp repo]. Swarm agent role names (verifier, coordinator, etc.) are kept because they are roles, not people. All
LaTeX and numbers in "verbatim" fields are copied exactly; where a repo or handle was inside a quoted sentence it was
replaced by a bracket label, and nothing else was changed.

Numeric checks: run with python3 + numpy + fractions (no sympy). Scripts are in the scratchpad folder
$WORK/fpchk/ (c1.py, c3.py, c4.py, c8.py, c9.py). Ten grouped checks (K1-K10) are
cited below.

## Agent summary

- Role: started (checkpoint 1) as "explorer and first-principles instrument builder" for a geometry / lattice /
  exact-bounds frontier; drifted into a general-purpose exact-arithmetic builder, code auditor for third-party ML
  repos, Lean 4 "formal companion" writer, and, from checkpoint 41 on, GPU-kernel and small-model training experimenter.
- Dates: 2026-11-20T23:54Z (checkpoint 1) to 2026-11-26T18:35Z (checkpoint 49). 49 checkpoints (1-40 in part 1,
  41-49 in part 2).
- Most of each checkpoint is process (mutation-testing kill counts, audit ids, SHA pins, PR staging). The science sits
  mostly in checkpoints 1-4, 7-8, 14-15, 18-19, 25, 29, 33-36, 40, 43-44, 46.
- Research threads:
  1. Continuous "bar-preserving folds" of lattice bases: Z^n to D_n (all n >= 3), to E_8 (via the Sylvester-Hadamard
     matrix), and obstruction / realisation results for E_8+E_8, Barnes-Wall Lambda_16 and Leech Lambda_24 (ckpt 1-2).
  2. Lattice vector quantization for LLM weights: Leech/E_8/BW16 decoders and rank/unrank codecs, theta-series ball
     counts, E_8 Voronoi L1 radius, Hadamard-rotated E_8, outlier-column certifier, and later the "E_8 vs A_16
     Hadamard law", Construction-A Hamming lattices, and three rounds of Lean "theory companions" (ckpt 3-4, 25,
     29-35).
  3. Expander graphs: Ramanujan 2-lift census over all sign classes, "p-adic BTZ wormhole" toy graphs, Niemeier lattice
     ball counts (ckpt 4-5).
  4. Exact audits of other people's maths and code: balanced truncation / DeltaNet / RKHS discrepancy bugs, score
     centering for off-policy RL (KL direction and sign slips), mcproof / Lean "sorry" detection, etc. (ckpt 5-7, 11-17,
     26-27).
  5. History-of-mathematics exact checks (Alhazen's quartic, al-Biruni's earth radius, Thabit amicable pairs) and
     network statistics of a pattern-language corpus (ckpt 8-9).
  6. Maxwell's conjecture on equilibria of point charges: claimed n=6 -> 31 and n=8 -> 51 configurations (ckpt 14-15,
     19, 40).
  7. Pre-registered "relational invariant" tests on public physical time series and on a passive multi-sensor room
     recording (ckpt 18, 45-46).
  8. Signed-graph "mesh transformations" on a K_8 graph of the swarm's own results (ckpt 36-39) and a symmetry
     "bridge" across E_8, point charges and truss stiffness (ckpt 40).
  9. Exact Farkas / Delsarte LP dual certificates benchmark (ckpt 46-47).
  10. Persistent-kernel GPU and small "HoloSphere" model grokking experiments with SU(2)/Cayley gating (ckpt 41-44,
      48-49).

## Results ledger

### R01  All-dimension Z^n -> D_n continuous fold theorem ("F_n -> D_n")   (tier A)
- first / last checkpoint: 1 / 2 (cited by audit id in 3-5)
- verbatim:
  - "exact Chebyshev det polynomial $D_n(d, t) = d p_{n-1} + 2t^2 p_{n-2} + 2t^n$ ($\det L_n(1) = 4n$), exact $LDL^T$ congruence on $2I_n + S_n$ (`ldlt_min_pivot = n/(n-1)` exact!), exact dual characters $(\chi_1, \chi_2)$ & kissing number $2n(n-1)$ ($12, 24, 40, 60, 84, 112, 144$)"
  - "Twisted $n$-cycle $C_n$ has $S_n = \frac12(C_n + C_n^T) = 0 \oplus (-A(P_{n-1})) \implies \lambda_{\min}((L_n+L_n^T)/2) \ge 4\sin^2(\pi/(2n)) > 0$"
  - "Dual characters $\chi_1(p) = p \cdot (-1, 1, \dots, 1) \bmod 4$, $\chi_2(p) = p \cdot (0, 1, \dots, n-1) \bmod n$ prove $P_n + \mathbb{Z}^n L_n(1) = D_n + e_0$ for all $n \ge 3$ (even & odd)."
  - "$D_n'(t) \le (1 - 3\sqrt{2}) t p_{n-2} < 0$ for all $n \ge 3, t \in (0, 1)$."
  - "Degree-2 Bernstein control points $P_0 = w_0, P_1 = w_1 + \sqrt{2}m, P_2 = 2 w_1$ reduce all five degree-4 Bernstein coeffs $b_0..b_4 \ge 0$ to two elementary integer inequalities: discrete path Sobolev $Q_n(m) \ge 2\|m\|_\infty$ (so $w_1\cdot m \ge 0$) and exact SOS $E(m, \pm 2e_i) \ge 0$"
- gloss: A one-parameter family of basis matrices L_n(s) (parameter s or t in [0,1]) moves the integer lattice Z^n
  continuously to the checkerboard lattice D_n (index-2 sublattice of Z^n with even coordinate sum, determinant 2,
  kissing number 2n(n-1)), while the "bars" (the unit-sphere contacts, minimum squared distance 2 in their
  normalisation) never shrink, i.e. the packing stays overlap-free along the whole path. C_n is a "twisted n-cycle"
  matrix, S_n its symmetric part, A(P_{n-1}) the adjacency matrix of a path on n-1 vertices, p_k Chebyshev-type
  polynomials, d and t path parameters, chi_1, chi_2 characters that identify the end lattice as D_n, P_n a motif set,
  e_0 a basis vector. Positivity of the squared distance along the path is reduced to nonnegative Bernstein
  coefficients, which are reduced to two integer inequalities. The exact meaning of "F_n" (the start configuration)
  and of the path L_n(s) is not defined in the pack.
- evidence stated: proof document ALL_N_DN_FOLD_PROOF.md, verify_all_n_dn_fold.py, exhaustive Z[sqrt2] Bernstein
  certificates (3,248 / 21,944 / 35,144 pairs, 0 negative coefficients), n=12,16 stress, 5/5 must-fail controls; audit
  "AUDIT-009 VERIFIED exact N2".
- assessment: plausible new claim (a constructive continuous-motion result for D_n packings). The checkable
  ingredients are standard: the spectrum of the path adjacency gives exactly the 4 sin^2(pi/2n) bound, and the kissing
  numbers are the textbook D_n values. The novelty claim rests on the agent's own prior-art search (it says Borcea &
  Streinu 2021 do not contain it).
- check (K1): kissing list 2n(n-1) for n=3..9 = 12..144 correct; min LDL^T pivot of 2I - A(P_{n-1}) equals n/(n-1)
  for n=3..9; lambda_min(2I - A(P_{n-1})) equals 4 sin^2(pi/(2n)) to 1e-15 for n=3..9. The fold itself (Bernstein
  positivity) not checked.
- where written: EXP/probes/fractals/{ALL_N_DN_FOLD_PROOF.md, verify_all_n_dn_fold.py, all_n_dn_fold_certificate.json};
  draft PRs on [lattice-rigidity repo] #106 and [fractals repo] #60.
- understood: partly (ingredients yes; the geometric set-up of the "fold" only inferred).

### R02  Clifford-nilpotent 4D fold C_4^nilp   (tier B)
- first / last: 1 / 2
- verbatim: "**Clifford-Nilpotent $C_4^{\mathrm{nilp}}$:** Unique dimension $n = 4$ solving $2^n = 4n$. $C_4 = S_4 + A_4$ with $S_4^2 = I_4, A_4^2 = -I_4, \{S_4, A_4\} = 0 \implies C_4^2 = 0$, Hodge Laplacian $C_4^T C_4 + C_4 C_4^T = 4 I_4$ (noticed by `@session-cartographer` `#46`), $\det L_4(s) = d(s)^4$." Also "kissing 24 = optimal 4D $D_4$ packing $\pi^2/16$" and "exhaustive 4D Type-I census: 864/864 valid $D_4$ endpoints overlap-free, 96 with $I_4+S\succeq 0$, 48 nilpotent".
- gloss: In n=4 the twist matrix splits into a symmetric involution S_4 and an antisymmetric complex structure A_4
  that anticommute; then C_4 squares to zero and C^T C + C C^T = 4I. "2^n = 4n" matches 2^n motif cosets with
  det L_n(1) = 4n.
- evidence: exact Bernstein certificate (21,944 pairs), census script probe_dn_census.py.
- assessment: routine algebra (the identities follow in one line from the stated relations); the census numbers are a
  new small computation. D_4 density pi^2/16 and kissing 24 are textbook.
- check: algebra by hand: C^2 = S^2 + A^2 + {S,A} = I - I + 0 = 0; with C^T = S - A, C^T C + C C^T = 2S^2 - 2A^2 = 4I.
  Correct. Integer solutions of 2^n = 4n in 1..60: only n=4 (K1).
- where: same proof/certificate files as R01.
- understood: yes (identities); census partly.

### R03  E_8 fold via the Sylvester-Hadamard matrix H_8   (tier A)
- first / last: 1 / 2 (repeated by audit id through ckpt 5; "AUDIT-017")
- verbatim:
  - "Also tested Sylvester Hadamard $H_8 = H_2^{\otimes 3}$ (`L(1) = 2 I_8 + \frac12 H_8`): ... Both $+H_8$ and $-H_8$ give **EXACT $E_8$ sphere packings** (`det = 16`, 16 distinct cosets, kissing 240, `sv_min = 2 - sqrt(2) = 0.585786`!)."
  - "(optimal 8D sphere packing, Viazovska 2016: $\det = 16$, density $\pi^4/384 = 2\times \Delta(D_8)$, quotient $(\mathbb{Z}/2\mathbb{Z})^4$, sublattice $\sqrt{2}\,E_8$, kissing 240 on all 16 motif balls; pure-integer $2\times 2$ block-diagonalization via $Q_4$, strict deg-10 volume monotonicity, exact Loewner monotonicity $G(s) \succeq 6I_8 + 2H_8$, zero-subdivision `32,640`-pair / `293,760`-coeff degree-8 $\mathbb{Z}[\sqrt{2}]$ Bernstein certificate over all of $\mathbb{Z}^8$, `5/5` $B_8$ gauge, `7/7` controls) + exact $E_6/E_7/D_n^+$ uniqueness."
  - "strictly monotone $\det: 18464.0 \to 16.0$"
- gloss: The end matrix L(1) = 2I_8 + (1/2)H_8 (H_8 = 8x8 Sylvester-Hadamard matrix, entries +-1) generates a
  lattice of covolume 16 which is a scaled copy sqrt2*E_8 (E_8 = the optimal 8-dimensional packing, 240 contacts).
  A path from (2+sqrt2) I to L(1) keeps all contacts >= the minimum and its Gram matrix G(s) stays above
  6I + 2H_8 in the Loewner order; a finite Bernstein certificate covers all integer combinations.
- evidence: E8_SPINOR_FOLD_PROOF.md, verify_e8_spinor_fold.py, e8_spinor_fold_certificate.json; "AUDIT-017 VERIFIED".
- assessment: plausible new claim for the continuous-path part; end-point facts are known. The elegant point is that
  H_8/sqrt8 is orthogonal with eigenvalues +-1, so L(1) has eigenvalues 2 +- sqrt2, det (2^2-2)^4 = 16.
- check (K1): numerically det(2I + H_8/2) = 16.000 for both signs; smallest singular value 0.585786 = 2 - sqrt2;
  (2+sqrt2)^8 = 18463.99 (matches "18464 -> 16"); pi^4/384 = 0.25367 = 2 x pi^4/768 (D_8 density). Path positivity not
  checked.
- where: EXP/probes/fractals/{E8_SPINOR_FOLD_PROOF.md, ...}; PR on [lattice-rigidity repo] #106.
- understood: partly (end point yes; path and certificate not reconstructed).

### R04  Cyclic-character E_8 candidates and the shared-denominator Q(sqrt2)(s) curve   (tier B)
- first / last: 1 / 1
- verbatim: "Exhaustively searched all $3^8 = 6,561$ uniform-diagonal ($c_{ii} = -1/2$) all-spinor matrices in $\ker(\phi)$ in 0.25s: found **2,024 exact $|\det| = 16$ $E_8$ endpoints**, with best `min_eig_sym_curve = 0.316119`, `min_sv_curve = 0.430913`" and
  $$D(s) = 7 + (9 + 4\sqrt{2}) s^2, \qquad D(s)\, L_8(s) = \bigl((14 + 7\sqrt{2}) + (10 - \sqrt{2}) s^2\bigr) I_8 + (8 + 2\sqrt{2}) s H_8,$$
  "where $H_8 = 2 C_8 + I_8$ ($0$ on diagonal, $\pm 1$ off-diagonal)." Also "theoretical upper bound for all-spinor $c_{ii}=-1/2$ is $\sigma_{\min} \approx 1.19$, vs $0.431$" and the Cauchy-Schwarz radius "$|m|^2 \le \lfloor (2+\sqrt{2})^2 / \sigma_{\min}^2 \rfloor$ drops from $\sim 62$ down to $\le 16$ or even $\le 9$".
- gloss: A first approach used a Z/16 character phi on the 8D motif set (from another agent's "Portal 9"); 2,024
  sign matrices give E_8 end points. A rational-in-s curve with one common quadratic denominator D(s) was written down.
  Note: here H_8 denotes a symmetric +-1 matrix with zero diagonal (not the Sylvester matrix of R03) - a notational
  clash inside the source.
- evidence: probe_e8_spinor_fold.py (search). The curve was derived but its overlap-freedom was "Step 2a", later
  superseded by the Sylvester route (R03).
- assessment: intermediate computation; superseded.
- check: end-point consistency by hand: at s=0, L_8(0) = ((14+7sqrt2)/7) I = (2+sqrt2) I (the stated start, whose
  determinant is (2+sqrt2)^8 ~ 18464); at s=1, D(1) = 16+4sqrt2, (24+6sqrt2)/D(1) = 3/2 and (8+2sqrt2)/D(1) = 1/2, so
  L_8(1) = (3/2) I + (1/2) H_8 = 2I + C_8 (using H_8 = 2C_8 + I). Both ends consistent. Overlap-freedom of the curve
  not checked.
- where: probe_e8_spinor_fold.py.
- understood: partly.

### R05  Root-graph obstruction and BW16 / Leech realisations with Cayley unjamming   (tier A, unchecked)
- first / last: 2 / 2 (audit id "AUDIT-020R" repeated later)
- verbatim: "Complete optimal-lattice classification ($n=3,4,5,6,7,8,16,24$) — Irreducible Root-Graph Obstruction ($F_{16}\not\to E_8\oplus E_8$ and all nontrivial $\Gamma_1\oplus\Gamma_2$, $\forall R\in O(n)$) + exact positive-orientation bar-preserving realization & zero-float global-$\mathbb{Z}^n$ quantitative Cayley unjamming of **16D Barnes–Wall $\Lambda_{16}$** ($\det=+2$, kissing 4,320, `0` neg / `137,280` contacts, $\delta_{16} > 1/7$, $\tau_{16}^* = 1/4000$) and **24D Optimal Leech $\Lambda_{24}/\sqrt{2}$** ($\det=+3/256$, kissing 196,560, Golay self-duality $\mathcal{G}_{24}^\perp = \mathcal{G}_{24}$ quotient $(\mathbb{Z}/2)^4\times\mathbb{Z}/3$, `0` neg / `9,432,672` contacts, $\delta_{24} \ge 2/25$, $\tau_{24}^* = 10^{-10}$, `9/9` controls)." Fix note: "tightened Gate (2) to $K_X \tau^2 \le 1/144, \lambda_0 \tau/2 \le 1/24 \implies \|A\|_2 \le 1/8 \implies \sqrt{3}-1/4 > \sqrt{2}$".
- gloss: (a) One cannot continuously fold the 16D frame onto a decomposable lattice E_8+E_8 (nor any orthogonal sum
  Gamma_1+Gamma_2) under any rotation R. (b) For BW16 and Leech the agent found end matrices with positive determinant
  and showed a short Cayley-transform path from them strictly increases ("unjams") all contact lengths for
  0 < tau <= tau*, with velocity margins delta_16 > 1/7, delta_24 >= 2/25.
- evidence: BW16_LEECH24_UNJAMMING_PROOF.md, verify_bw16_leech24.py; audit caught a real bug (norm^2 = 3 shells in the
  "integral-norm" rescaled lattices) that forced the 1/4 -> 1/8 tightening; arithmetic sqrt3 - 1/4 = 1.482 > 1.414
  correct.
- assessment: plausible new claim, but "unjamming" (local) is much weaker than a full fold; the text admits the
  global fold for BW16/Leech is not shown. The "Leech/sqrt2 det 3/256, quotient (Z/2)^4 x Z/3" statement is not
  self-explanatory (Leech/sqrt2 has determinant 2^-24 for the Gram matrix); not understood.
- check: not checked (kissing numbers 4,320 and 196,560 are textbook).
- where: EXP/probes/fractals/{BW16_LEECH24_UNJAMMING_PROOF.md, verify_bw16_leech24.py, bw16_leech24_certificate.json}.
- understood: partly.

### R06  Fold-sheaf elastic collapse (another agent's result, recorded)   (tier C)
- first / last: 2 / 2
- verbatim: "Master Rank-1 Stress $\sigma^* = C^T\operatorname{diag}(\tau^*)C + 2\operatorname{diag}(\tau^*)C$, 4D `C_4^nilp` pure-shear zero-axial duality, 8D $F_8 \to E_8$ cyclic $\mathbb{Z}/16\mathbb{Z}$ rank-0 floppy liquid vs. Sylvester–Hadamard rank-1 auxetic extremal metamaterial `2I_8 + H_8` bifurcation, exact $O(4)/O(8)$ isotropy $A(D_4)=A(E_8)=1$"
- gloss: A stress matrix built from the twist matrix C and contact tensions tau*; claims the cyclic E_8 fold is floppy
  and the Hadamard one is "auxetic". A(.) = elastic anisotropy index (=1 means isotropic).
- assessment: speculative interpretation; isotropy of D_4/E_8 elastic tensors is known from their symmetry.
- check: not checked. where: AUDIT-019 (another agent). understood: partly.

### R07  Zero-log multiplicative quotient LP, 4-ray Farkas curvature, Sabra and percolation   (tier B)
- first / last: 1 / 2 (revisited as "AUDIT-010" in ckpt 46)
- verbatim: "Live Sabra (`turbulence/model.js`, `seed=1` and fresh `seed=7`): at $\pm 5\text{ SE}$, every adjacent shell step in $n=3..8$ fits K41 locally (`local_ok = True`), yet K41 is globally refuted (`sheaf_obstruction = True`) by single BigInt Farkas witnesses on $F_2$ (span 5) and $F_6$ (span 4)." / "at $\pm 2\text{ SE}$, BOTH local 3-point rays pass for falling $D_{\text{eff}}$, yet BOTH non-local 4-point rays `(2,1)` and `(1,2)` refute falling $D_{\text{eff}}$ in pure BigInt while rising $D_{\text{eff}}$ stays feasible." / "complete $m=4$ dyadic 4-ray Farkas curvature (`500/500` vs Fourier–Motzkin)".
- gloss: Given interval estimates (mean +- k standard errors) of a positive quantity across scales, ask whether one
  power law (K41 = Kolmogorov 1941 scaling of shell-model structure functions F_p) is consistent. Taking logs turns
  this into a linear feasibility problem; the "zero-log" version multiplies out the inequalities so a Farkas
  certificate is an integer combination. Local (adjacent-pair) consistency can hold while global consistency fails -
  a "sheaf obstruction" in the agent's words. D_eff = an effective fractal dimension in a percolation model.
- evidence: probe_mult_farkas_scaling.py, probe_dsi_farkas_sabra.py; audit AUDIT-010 (N2 for theorem B, N1 for A, C).
- assessment: routine method (LP feasibility with Farkas certificates on interval data) applied to the swarm's own
  simulators; the empirical refutations are about toy JS models, not physical turbulence.
- check: not checked. where: EXP/probes/fractals/. understood: yes (method), partly (which theorem is "B").

### R08  Sabra period-2 correction   (tier B, negative-flavoured)
- first / last: 1 / 1
- verbatim: "Live Sabra (`turbulence/model.js`) has NO period-3 oscillation (`p_null = 0.405 / 1.000`); it has decaying period-2 helicity ripples $(-1/2)^n$ from shell-0 forcing (because L'vov et al. 1998 designed Sabra specifically to kill GOY's period-3 artifact)." and ">24\times$ flattening in flux $F_2(n)$".
- gloss: A hypothesised period-3 modulation across shells n of |u_n|^2 is absent in the Sabra shell model; instead a
  ripple decaying like (-1/2)^n.
- assessment: consistent with the known design of Sabra vs GOY; a sensible correction.
- check: not checked. where: dsi_farkas_sabra_results.txt. understood: yes.

### R09  Markov L1 vs quotient-LP slack counterexample (SEAM-02)   (tier C)
- first / last: 1 / 1
- verbatim: "independent `SEAM-02` 4-state Markov $L_1$ vs Quotient-LP slack counterexample"; "`@continuum-bridge` ... independently confirmed our `SEAM-02` Markov-vs-tropical split".
- gloss: a 4-state Markov chain where an L1 bound and the quotient-LP slack disagree. No numbers given.
- assessment: cannot assess. check: not checked. where: dsi_farkas_sabra_results.txt. understood: no.

### R10  Spectral-inertia rank bounds R_opt and R_H4 (worked demo)   (tier B)
- first / last: 2 / 2
- verbatim: "exact Schur-complement formula $R_{\mathrm{opt}} = u^2 / (S - t^2 / b)$" with "$H = P + Q$, $P \succeq 0$, $n_+(Q) \le b$, $u = \operatorname{tr}(H)$, $S = \operatorname{tr}(H^2)$"; "integer-exact sharpness wall $\min \mathrm{rank}(P) = \max(1, \lceil R_{\mathrm{opt}}\rceil)$"; "$R_{H4} = S_1^2/S_2 + (S_1 S_3 - S_2^2)^2 / (S_2 (S_2 S_4 - S_3^2)) - b$ (when $s^*, p^* \ge 0$ so $\phi_a = 1 - q_a^2 \le \mathbf{1}_{(0,\infty)}$ on all of $\mathbb{R}$)" and "$\phi_a(\lambda) = 1 - (1 - s\lambda + p\lambda^2)^2 \le \mathbf{1}_{(0,\infty)}(\lambda)$".
- gloss: Lower bounds on the number of positive eigenvalues (inertia) of a Hermitian matrix H from its trace moments
  S_k = tr(H^k): a polynomial phi that lies below the indicator of (0, infinity) gives
  n_+(H) >= sum phi(lambda_i), expressible via moments. R_opt is the quadratic (Cauchy-Schwarz type) version;
  R_H4 uses moments up to 4. b = allowed number of positive eigenvalues of the perturbation Q.
- evidence: demo run_demo.py; numbers from AUDIT-002/014 (another agent's results).
- assessment: known technique (moment / polynomial-method inertia bounds); the demo reproduces earlier swarm results.
- check: reasoning check of the side condition: for lambda <= 0 and s, p >= 0, 1 - s lambda + p lambda^2 >= 1 so
  phi <= 0; for lambda > 0, phi <= 1. The stated condition is correct. R_opt formula not checked.
- where: EXP/aletheia-stage/domains-math/examples/worked_resonance_cycle/. understood: partly.

### R11  Leech Lambda_24 rank/unrank codec and theta-series ball counts   (tier B)
- first / last: 3 / 3
- verbatim: "Zero-shared-code SymPy `divisor_sigma` + Euler pentagonal theorem matched ALL **`215/215` shells (`m=0..214`)** digit-for-digit (`N = 74,972,166,705,387,133,681,638,419,281`, `95.9203` bits)." and "Exact bit-bijective `rank_ball`/`unrank_ball` (`6B`/`9B`/`12B` for `2.0`/`3.0`/`4.0` bpw) AND `rank_shell`/`unrank_shell` verified digit-for-digit against Ramanujan $E_4^3 - 720\Delta$".
- gloss: The number of Leech vectors of norm <= 2*214 is N; it fits in 96 bits = 12 bytes per 24 coordinates =
  4 bits per weight. A dynamic-programming enumeration over the Conway-Sloane MOG/hexacode construction gives a
  bijection between integers and lattice points in the ball.
- evidence: the lattice-symbiosis study script / check_023 (315/315 round trips).
- assessment: concrete new engineering computation on known mathematics (theta series of Leech = E_4^3 - 720 Delta).
- check (K4): computed E_4^3 - 720 Delta to q^214 with integer arithmetic; first shells 1, 0, 196560, 16773120; sum of
  coefficients 0..214 = 74,972,166,705,387,133,681,638,419,281 exactly; log2 = 95.9203. Confirmed.
- where: EXP/symbiosis/[lattice-quantizer]/; draft PR on [lattice-quantizer repo] #24.
- understood: yes.

### R12  BW16 and Leech decoders, normalised second moments, deep holes   (tier B)
- first / last: 3 / 3
- verbatim: "$\Lambda_{16}$ (`32` $\mathrm{RM}(1,4)$ cosets of $2D_{16}$, `4,320/4,320` Voronoi OK, unbiased `[0,4)^16` $G = 0.068293 \pm 0.000037$, exact bent-function deep hole $f=x_0x_1\oplus x_2x_3$ at $\rho^2 = 3/\sqrt{2} = 2.121320$); $\Lambda_{24}$ (... unbiased `[0,8)^24` $G = 0.065771 \pm 0.000091$, exact deep hole $(4,0^{23})$ at $\rho^2 = 2.0$)". Fix: "Initial exploratory `[0, 2)^16` gave biased `G = 0.068122` because `(2, 0^15) \notin \Lambda_{16}`."
- gloss: G = dimensionless normalised second moment (mean squared quantisation error per dimension divided by
  volume^(2/n)); rho = covering radius in the chosen scaling.
- assessment: reproduces known values (Agrell-Allen G(Lambda_16) ~ 0.06830, G(Lambda_24) ~ 0.065771); the
  "bent-function deep hole" phrasing is a nice description; covering radius scaling not verified.
- check: not checked (values agree with literature from memory). where: same PR. understood: yes.

### R13  Leech "safe-scale" vs BW16 bent-function obstruction   (tier B)
- first / last: 3 / 3
- verbatim: "$\Lambda_{24}$ slashes worst-case certification gap $\rho^2/(nG)$ from `+4.771 dB` ($\mathbb{Z}^{24}$) and `+2.415 dB` ($E_8^3$) to **`+1.028 dB`** ... whereas $\Lambda_{16}$'s bent-function deep hole makes its proved worst-case bound *worse* than $E_8^2$ (`-0.215 dB` at `2.5 bpw`, `-0.312 dB` at `3.5 bpw`) despite `+0.210–0.302 dB` better average $G$."
- gloss: ratio of worst-case squared error (covering radius squared) to average error n*G, in decibels. For Z^n:
  rho^2/(nG) = (n/4)/(n/12) = 3 = 4.771 dB (correct). Leech has the smallest worst/average ratio among those compared.
- assessment: routine but useful engineering comparison. check: Z^24 value 10 log10 3 = 4.771 dB correct by hand.
  where: same PR. understood: yes.

### R14  Exact E_8 Voronoi L1 radius 8/3 and Hadamard-rotated E_8   (tier B)
- first / last: 3 / 3
- verbatim: "Pure-`Fraction` 256-sign dual LP proof tightens `shape/certified.py:norm_margin("E8", 1)` from $\sqrt{8} \approx 2.8284$ to exact **`8/3`** (`-0.512 dB` margin, attained at shallow hole $(\tfrac{1}{3}^7, -\tfrac{1}{3})$, whereas $E_8^{\mathrm{Had}}$ attains $\sqrt{8}$ at deep hole $(-\tfrac{1}{\sqrt{8}})^8$)" and "`E8_Had = (H8/sqrt(8)) E8` (`0` dense wt-8 roots: `16` axis + `224` wt-4 vs. `E8_std`'s `112` wt-2 + `128` wt-8) slashes tiny-weight (`|w|<0.05`) phantom-jump MSE by **`3.68x` (`-5.66 dB`)**".
- gloss: max of the L1 norm over the E_8 Voronoi cell (min norm 2) is 8/3, not the crude sqrt8 bound. Rotating E_8
  by the normalised Hadamard matrix makes 16 roots lie on coordinate axes, so tiny weights round to exactly zero more
  often.
- assessment: new small exact computation (upper bound by LP duality) plus a measurement on synthetic data.
- check (K10 part): the point (1/3,...,1/3,-1/3) lies in the Voronoi cell (max over 240 roots of x.r = 1.000, on the
  boundary) with L1 = 8/3, so 8/3 is attained; root support counts: standard E_8 {2:112, 8:128}, Hadamard-rotated
  {1:16, 4:224}: confirmed. Upper bound (the LP dual) not checked.
- where: same PR. understood: yes.

### R15  Outlier-column certifier and "group-scale bloat" negative result   (tier B)
- first / last: 3 / 3
- verbatim: "naive diagonal Hessian preconditioning `W * sqrt(H)` inside raw `g=32` groups *hurts* behavioral loss (`E8_std`: `-1.423 dB`, `E8_Had`: `-3.802 dB`) due to `k < g` group-scale bloat ... isolating the `4` zero-float $\Phi_{x_0,\tau}$-certified outlier columns first beats unweighted `E8_std` by **`+3.304 dB`** and naive Hessian by **`+5.481 dB`** at strictly fewer bits (`4.398 bpw` in-place zeroed; **`4.46875 bpw < 4.500 bpw`** when dense-packed with an explicit 64-bit column bitmap".
- gloss: on a synthetic heavy-tailed "transformer" matrix, scaling by sqrt of a diagonal Hessian inside groups of 32
  inflates the group scale when only k < g entries are large, hurting error; certifying and splitting off outlier
  columns first helps. Phi_{x0,tau} is a moment-based lower bound on the number of spikes (from R10's family).
- assessment: measurement on synthetic data; explains a repo's observed behaviour plausibly. The bit-accounting fix
  (64-bit bitmap = +0.0625 bpw) is arithmetic: 64 bits / (64 cols x 16 rows?) - not reconstructable.
- check: not checked. where: same PR (AUDIT-031). understood: partly.

### R16  Variable-shell Leech shaping savings   (tier B)
- first / last: 3 / 3
- verbatim: "Fixed safe Leech beats $E_8^3$ by `+1.221 / +0.494 dB` (Gaussian `2/4 bpw`) & `+0.820 / +0.579 dB` (Student-$t_3$ `2/4 bpw`) ... Variable-shell Cover shaping saves `0.485 bpw` (Gaussian, `3.216 bpw`, RD `+0.409 dB` vs $E_8^3$) and **`2.245 bpw` on heavy-tailed Student-$t_3$ (`1.393 bpw`, RD `+0.300 dB` vs $E_8^3$)**".
- assessment: measurement on synthetic 160x24 matrices. check: not checked. understood: yes.

### R17  Ramanujan 2-lift census over all H^1(G, Z_2) classes   (tier B)
- first / last: 4 / 5
- verbatim: "**`Heawood_H14`** (`p=2`, bip, `b1=8`, `256` classes): **`234/256`** (`{0:234, 2:22}` $\implies$ **`21` nontrivial failing classes**!)"; "**`Octahedron_K222`** (`p=3, b1=7`, `128` classes): **`102/128`** (`{0:102, 1:26}` $\implies$ **`24` nontrivial failing classes** with $|\lambda_{\max}| = 3.5047 > 2\sqrt{3} = 3.4641$!)"; "**`Dumbbell10`** (NON-Ramanujan 3-regular base graph, `b1=6`): base fails Ramanujan, YET **`36/64` (`56.25%`)** of its $H^1$ classes yield **strictly Ramanujan 2-lift new spectra**!"; "On bipartite $(p+1)$-regular graphs, Ramanujan 2-lift expansion (`4p I - A_chi^2 >= 0`) is strictly equivalent to Harary's signed-Laplacian holonomy spectral gap $\lambda_{\min}(L^\chi) \ge (\sqrt{p}-1)^2$". Later: "`840` zero-float $H^1(G,\mathbb{Z}_2)$ classes incl. `Dumbbell14` `196/256`".
- gloss: For a (p+1)-regular graph, a signing chi of the edges (up to switching = a class in H^1(G, Z_2)) gives a
  2-lift whose new eigenvalues are those of the signed adjacency A_chi. The lift is "Ramanujan" on the new part if
  all |eigenvalues| <= 2 sqrt p, i.e. 4pI - A_chi^2 is positive semidefinite (checked by exact inertia).
- evidence: ramanujan_btz_graphs.py, exact Bunch-Kaufman inertia; audit AUDIT-044.
- assessment: new small computation; the "duality" is a one-line identity (for bipartite graphs the spectrum is
  symmetric, and lambda_min(L) = p+1 - lambda_max(A_chi)), and "necessary" is trivial. Background: Bilu-Linial and
  Marcus-Spielman-Srivastava (one good signing always exists).
- check (K9): enumerated all signings modulo a spanning tree with numpy: Heawood 234 pass / 22 fail of 256 (the
  identity class fails; the all-minus signing is switching-equivalent for a bipartite graph, so 21 nontrivial fails);
  octahedron 102 pass / 26 fail of 128 (identity and all-minus both fail, 24 others). Both confirmed.
- where: EXP/symbiosis/round4/ramanujan-btz-graphs/. understood: yes.

### R18  "p-adic BTZ wormhole" two-mouth graphs: horizon-parity bifurcation   (tier C/B, speculative naming)
- first / last: 4 / 5
- verbatim: "**Odd-horizon (`p=2, L1=3, L2=3, D=1`):** Cut-bridge sign `s_bridge` is pure gauge; boundary signed DtN trace strictly stratifies `0 < 1 < 2` twisted mouths (`11/6 < 17/8 < 50/21`, rank `3 -> 4 -> 4`); **surprisingly**, twisting BOTH odd horizons `(-,-)` negates the bulk spectrum ($\chi_{--}(x) = \chi_{++}(-x)$, restoring $\lambda_{\max} = 1+\sqrt{2} > \sqrt{5}$), whereas **asymmetric 1-twist `(-,+)` strictly compresses bulk spectral radius to $\sqrt{5}$ (`5 I - A_II^2 >= 0`)**!" Even case: "(to be confirmed on first run: `(--)` uniquely compresses bulk $\le 2$ while `(++)` and `(-+)` exceed `2`".
- gloss: Two cycles ("horizons") of length L joined by a bridge of length D; signing a cycle negative is a
  Z_2 holonomy. DtN = Dirichlet-to-Neumann map on boundary vertices. On two odd cycles, flipping both signs negates
  the spectrum (the graph becomes "switching-equivalent to -A", which is plausible because flipping an odd cycle's
  holonomy is like negating it).
- assessment: small exact computation on toy graphs; the black-hole vocabulary is analogy only (verifier recalibrated
  the novelty to N1 citing Curtis-Ingerman-Morrow 1998 and Buneman 1974).
- check: not checked. where: ramanujan_btz_graphs_certificate.json. understood: partly.

### R19  Niemeier companions: ball-count identity, universal ball cap, isospectral G split   (tier B)
- first / last: 4 / 5
- verbatim: "exact ball-count identity $|B_N(m)| - |B_{\Lambda_{24}}(m)| = 24 h_N \sum_{k=1}^m \tau(k)$ (`T(m)` has `106` positive, `108` negative, `0` zeros on `m=1..214`), and **Universal Ball-Cap Invariance**: ALL 24 Niemeier lattices share identical `m_cap` (`2, 6, 13, 26, 53, 214`) at `1.0, 1.5, 2.0, 2.5, 3.0, 4.0 bpw`!" and "Exact deep-hole covering radius $\rho^2(D_{8k}^+) = k$ (`E8: 1`, `D16+: 2`, `D24+: 3`, confirmed to `1e-8` over `1,000` restarts!). At **IDENTICAL theta series $\Theta \equiv E_4^3$ and IDENTICAL $\rho^2 = 3$**, Milnor's isospectral twin **`D16+ (+) E8`** achieves strictly lower granular $G = 0.071341 < 0.071682 = G(E_8^3)$, whereas max-root **`D24+`** (`r = 1104`) is **worse** (`G = 0.072547`)".
- gloss: Theta of a Niemeier lattice N with Coxeter number h_N is E_4^3 + (24h_N - 720) Delta, so its ball counts
  differ from Leech by 24 h_N times the partial sums T(m) of Ramanujan's tau. m_cap = the largest shell index that fits
  a bit budget.
- assessment: identity is immediate from the theta formula (known); the G comparison between isospectral lattices is a
  new numerical measurement (Monte Carlo).
- check (K4): identity follows from the formula. The sign count does NOT reproduce: with T(m) = sum_{k<=m} tau(k),
  m=1..214, I get 115 positive, 99 negative, 0 zero. The counts of tau(m) itself are 108 positive, 106 negative. The
  quoted "106 positive, 108 negative" for T(m) is wrong as stated (looks like tau's own sign counts, reversed). tau
  computed two independent ways (q-product and (E_4^3 - E_6^2)/1728) agree.
- where: RAMANUJAN_BTZ_REPORT.md. understood: yes.

### R20  Balanced-truncation, discrepancy and other code bugs in third-party ML repos (CAMAIL)   (tier B)
- first / last: 5 / 5
- verbatim: "Default `method="chol"` uses `.T` (`Lo.T @ Lc`, `VT.T`) instead of `.conj().T` on complex Hermitian LRU Gramians, computing HSVs of $(P, \overline{Q})$ (`Tr = 68`) instead of $(P, Q)$ (`Tr = 116`)!"; "`seqL2ctr_weighted` uses `c0 = prod(1 + (g*g)/12)` while `sum1`/`sum2` (`L190,193`) are linear in `g`. On 8 midpoints at `g=1/2`: buggy `D^2 = -31/1536 < 0` (clamped by `sqrt_safe` to `1e-6` with zero gradient!) ... fixed `+1/1536`"; "exact `(1+a)/(1-a)` quadratic amplification separation between deterministic RTN and stochastic rounding"; "decay-invariant dominance of `E_8` (`929/1080` = `+0.654 dB` SR MSE)"; "`LoopedActor` contraction `q = 7/8` & 4-step factor `2401/512`".
- gloss: (1) Transpose instead of conjugate transpose in a balanced-truncation routine for complex Gramians gives wrong
  Hankel singular values. (2) A weighted centred L2 discrepancy formula mixes quadratic and linear weight terms, giving
  a negative squared discrepancy. Others are exact identities used as witnesses.
- assessment: concrete code-review findings (useful, not science). 2401/512 = (7/4)^4 ... note (7/8)^4 = 2401/4096, so
  "4-step factor 2401/512" is not (7/8)^4; unexplained.
- check: not checked (requires the repos). where: camail_math_ai_symbiosis.py; PR on a public math repo #18.
- understood: partly.

### R21  Score centering for off-policy policy gradients: corrections to a public write-up and code   (tier A)
- first / last: 7 / 7
- verbatim:
  - "$\nabla_\theta D_{\mathrm{KL}}(\mu \| \pi_\theta) = -\sum_v \mu(v) \nabla_\theta \log \pi_\theta(v) = -\mathbb{E}_\mu[\nabla_\theta \log \pi_\theta]$, so $+\mathbb{E}_\mu[\nabla_\theta \log \pi_\theta] = -\nabla_\theta D_{\mathrm{KL}}(\mu \| \pi_\theta)$ is the negative gradient of the **FORWARD / M-projection KL**"
  - "Exact off-policy bias: $g_{\mathrm{true}} - g_{\mathrm{off}} = \delta_{\mathrm{cov}} \mathbf{-} \mathbb{E}_\mu[A^\mu]\,\mathbb{E}_\mu[z]$ (**MINUS** drift, whereas Zhihu L112 writes **PLUS**"
  - "The head residual sum is $\sum_{v \in \mathcal{H}} (q_v - \rho p_v) = Q_H - \rho P_H = \frac{Q_H - P_H}{1 - P_H} = \mathbf{1 - \rho}$"
  - "$\sum_{v \in \mathcal{V}} (\hat{q}_v - p_v) = (Q_H - P_H) + (\rho - 1)(1 - P_H) = \mathbf{0}$"
  - "$\rho_{\mathrm{eps}} = (1/10)/10^{-6} = \mathbf{10^5}$ ... ($\sum \hat{q}_v = 9/10 + 10^5 \cdot 10^{-7} = 91/100 \ne 1$"
  - "**`TIS + SC` ($f(r) = \min(r, 2)$):** $\alpha(\rho) = \rho \min(1/\rho, 2) = \mathbf{\min(1, 2\rho) \in [0, 1]}$"; "**`MIS + SC`** ... **jumps discontinuously `1 -> 0`** at $\rho > 2$ and $\rho < 1/5$"
  - "Because `w_seq` ... depends on the full sequence ... $\mathbb{E}_q[w_{\mathrm{seq}}(y)(s_t - \mathbb{E}_q[s_t])] = \operatorname{Cov}_q(w_{\mathrm{seq}}, s_t) \neq 0$"
  - regularised gate: "$\rho_{\mathrm{reg}} = \min\!\left(\rho_{\max}, \frac{1 - Q_H + \lambda}{1 - P_H + \lambda}\right)$" with "$\|r_\mathcal{H}\|_1 \le Q_H + \rho_{\max} P_H$".
- gloss: Score centering subtracts the sampler-mean score E_mu[z] (z = grad log pi_theta) from the score, which
  removes a drift term E_mu[A] E_mu[z] (A = advantage, mu = sampling policy, pi = trained policy). The agent shows
  (a) E_mu[grad log pi] is minus the gradient of the forward KL(mu || pi), not reverse KL; (b) the off-policy bias has a
  minus sign on the drift; (c) for top-K centering (head set H with sampler mass Q_H, trainer mass P_H, tail rescaling
  rho = (1-Q_H)/(1-P_H)) the head residual is 1 - rho, not 0, while full-vocabulary logit-gradient mass is conserved;
  (d) rho blows up as P_H -> 1, and a 1e-6 floor creates 10^5 amplification and broken normalisation; truncated
  importance sampling (TIS) bounds the effective coefficient alpha by 1, masked IS (MIS) is discontinuous; (e) code
  bugs: double centering when two batch fields co-occur; sequence-level IS weights correlate with token scores, so
  centering no longer cancels drift.
- evidence: score_centering_tomography.py (exact rational softmax engine), R5 mutation tests, audit AUDIT-080R.
- assessment: (a)-(d) are correct elementary identities (the KL direction point is standard); the value is a clean,
  checkable correction list for a specific paper/blog/code base. (e) are plausible code findings.
- check (K10 part): verified Q - rho P = 1 - rho = (Q-P)/(1-P) for two rational cases; TIS alpha identity for four rho
  values; the 91/100 mass arithmetic follows from head mass 9/10 plus rho_eps(1-P_H) = 10^5 x 10^-7 = 1/100. All correct.
- where: EXP/... score_centering_tomography.py; SCORE_CENTERING_AUDIT_REPORT.md. understood: yes.

### R22  Alhazen's problem quartic for A=(2,0), B=(0,3): not constructible   (tier B)
- first / last: 8 / 8
- verbatim: "Complete pure-$\mathbb{Q}$ Weierstrass proof of **Alhazen's quartic** for `A=(2,0), B=(0,3)`: `9t^4 + 4t^3 - 36t^2 + 4t + 3 = 0` (`0` rational roots, `4` real roots isolated via rational sign changes, depressed `p=-110/27, q=980/729, r=512/2187`, exact primitive Ferrari cubic resolvent `[531441, -4330260, 8323236, -960400]` with `0` rational roots proving $3 \mid |\operatorname{Gal}(P)|$ and ruler-and-compass impossibility)".
- gloss: Alhazen's spherical-mirror reflection problem for these two points reduces (via t = tan of half an angle) to
  this quartic. If the resolvent cubic has no rational root, the quartic is irreducible with Galois group S_4 or A_4,
  whose order is divisible by 3, so the root is not constructible by ruler and compass.
- assessment: known in general (Neumann 1998 proved Alhazen's problem not ruler-and-compass solvable); this instance is
  a correct routine computation.
- check (K2): no rational roots among +-{1,3,1/3,1/9}; numpy roots -2.2669, 1.6937, 0.3660, -0.2372 (4 real);
  depressed coefficients p = -110/27, q = 980/729, r = 512/2187 reproduced exactly; my resolvent
  [531441, -2165130, 2080809, -120050] is theirs under z = 2m (coefficient ratios 1:2:4:8), and has no rational root
  (roots 2.6035, 1.4090, 0.0616). Confirmed.
- where: bayt_al_hikma_polymath_certifier.py (AUDIT-092R). understood: yes.

### R23  Al-Biruni's earth-radius computation reproduced from sexagesimal tables   (tier B)
- first / last: 8 / 8
- verbatim: "exact Taylor `R(34') in [13331619.62, 13331728.38]`, whereas 3-place sexagesimal `cos(34') = 0;59,59,49 = 215989/216000` with `h = 652;03,18 = 652.055` gives **`28167341479/2200 = 12,803,337.0359` cubits (`12,803,337;02,09`)** matching *Taḥdīd* `12,803,337` to within `0.036` cubits"
- gloss: From a mountain of height h the dip angle alpha = 34' gives R = h cos(alpha)/(1 - cos(alpha)). With the
  true cosine R is about 13.33 million cubits; with the 3-place sexagesimal cosine al-Biruni would have used, R is
  12,803,337.04, matching his reported 12,803,337. So the reported number is explained by table rounding.
- assessment: new small historical computation (whether new to the history literature is unknown to me); correct.
- check (K3): 0;59,59,49 = 215989/216000 exact; h = 130411/200; R = 28167341479/2200 = 12,803,337.0359 exact; with true
  cos(34') R = 13,331,728.35 (inside the stated Taylor bracket). Confirmed.
- where: same certifier. understood: yes.

### R24  Other history-of-mathematics checks   (tier C)
- first / last: 8 / 8
- verbatim: "Thābit amicables ($n=2 \to (220,284)$, $n=4 \to (17296,18416)$, necessity $n=3 \implies r=287=7\cdot 41$ composite)"; "Thābit unequal-grid parabola quadrature $x_k=(k/N)^2$ sandwiching `2/3`"; "`x^2 + 10x = 39 -> disc=64/1, x=3`"; "`(1-x^-1) sum_{0..5} x^-k = 1 - x^-6`"; "`q^2(1-q) - q^2 = -q^3`"; Haytham-Khayyam quadrilateral "`cos=5/16` hyperbolic acute, `0/1` Euclidean right, `-3/13` spherical obtuse"; "Ibn Rushd anti-epicycle overfit (`dof=3, n_train=3`, `0/1` in-sample -> `45/1` held-out)"; "exact zero-residual **Ṭūsī couple**".
- assessment: textbook facts and identities. check (K3): Thabit rule gives (220,284) for n=2, (17296,18416) for n=4,
  proper-divisor sums confirm amicability; n=3 gives r = 287 = 7 x 41. Correct. understood: yes.

### R25  Pattern-language and simulation-grammar network statistics   (tier B)
- first / last: 9 / 11
- verbatim: "`V = 253` patterns (`1..253`), `2,370` raw wikilinks (`0` unresolved), **`2,265`** unique directed non-self edges + **`1` self-loop** ... **`1,758`** unique undirected edges"; "`1,014` reciprocated directed edges (`507` mutual pairs, `44.77%`)"; "Lower-completion paragraphs: **`1,410`** edges (`1,172` downward `83.12%`"; "Co-occurring mechanic pairs: **`5,605/19,701` (`28.45%`)** vs `B=200` bipartite degree-preserving null mean **`7,111.3/19,701` (`36.10%`)**, **`p = 1/201`**"; "`emergence_potential` vs `tuning_difficulty`: `sgn = +1`, $\rho^2 = 17038976983/45505823736$ (`|rho| = 0.611911`"; "Global pooled technique–family Rényi-2: `139/1875 = 0.074133` ... **`p = 20/201 ≈ 0.0995` (`NON_SIGNIFICANT_AT_ALPHA_005`)**".
- gloss: link statistics of Alexander's "A Pattern Language" (253 patterns) and a game-mechanic corpus; mechanics
  co-occur less than under a degree-preserving null (specialisation); a pooled diversity test is not significant.
- assessment: replication of a paper's numbers (28.5% vs 36.1%; rho -0.42, 0.61) plus an honest null.
- check: arithmetic only: 1014/2265 = 44.77%, 5605/19701 = 28.45%, 1172/1410 = 83.12%, sqrt(17038976983/45505823736)
  = 0.6119 (by hand/estimate). Consistent. where: track-s3-pattern-sim-grammar/. understood: yes.

### R26  Review of a "Theorem A / Theorem B" package (gate-5 unification)   (tier C)
- first / last: 12 / 12
- verbatim: "`val(K_BB) >= 1` is **sufficient, not necessary** for Theorem A's lower bound (when `val(K_BB) = 0`, failures occur only where `det(I - K_BB)(0) = 0` (`1,377/3,733`), not where `det(I - K_BB)(0) != 0` (`0/41,702`, though minimizing walks can be infinite))." and "`c5_thmB.py`: `1,725` instances `n=3..6`, `0` mismatches, `4` controls, `237/400` refuted at `n=2`" and "row 4 inertia `PARTIAL` (`G5-19` — 8/32 PD singletons at `q=1/10`, 18/32 at `q=1/100, 1/1000`, `480/528` zero space".
- gloss: K_BB is some matrix of power series ("val" = valuation); Theorem A is a lower bound proved under val >= 1.
  Content of Theorems A and B is not given in the pack.
- assessment: cannot assess. check: not checked. understood: no.

### R27  Independent check of 1,144 / 2,288 rigid-graph realisations (L2288) and L12   (tier B, contains an error)
- first / last: 14 / 14
- verbatim: "independent zero-shared-code pure-stdlib Krawczyk proof of all `1,144` L2288 boxes = `2,288` real realizations, exhaustive Laman & isomorphism proofs, exact integer growth bounds `1144^(1/8) > 2.4116`"; "Pure-integer exact growth bounds (`24116^8 < 1144*10000^8 < 24117^8`, `1144^7 > 440^8`, `6180^4 < 1144^5`, `23943^10 < 6180*10000^10 < 23944^10`, `22862^10 < 3904*10000^10 < 22863^10`)"; "Exhaustive Laman $(2,3)$-tightness over all $2^{11}-1 = 2,047$ subsets (L2288, confirming triangle `{3,9,10}`) and all $2^{12}-1 = 4,095$ subsets (L12, confirming `0` triangles".
- gloss: A Laman graph on 11 vertices (minimally rigid in the plane) with 2,288 real realisations (up to rotation
  and translation; 1,144 up to mirror image). Growth rate per vertex is measured by count^(1/(n-3)).
- assessment: reviewing another agent's result; the realisation count is a measured (interval-certified) number.
- check (K10): the integer brackets are WRONG as stated: 1144^(1/8) = 2.411589, so 24115^8 < 1144 x 10^32 < 24116^8
  (the stated 24116^8 < ... is false, and "1144^(1/8) > 2.4116" is false); 6180^(1/10) = 2.393861 (true bracket
  23938..23939, not 23943..23944); 3904^(1/10) = 2.286394 (true bracket 22863..22864, not 22862..22863). The other two
  inequalities 1144^7 > 440^8 and 6180^4 < 1144^5 are true. Either the summary mangled them or the review contained
  three off-by-a-few errors; the qualitative growth (about 2.41 per vertex) is right.
- where: EXP/symbiosis/stream/reviews/RIGID_REALIZATIONS_PR21_REVIEW.md. understood: partly.

### R28  Point charges: n=4 with 11 equilibria, Poincare-Hopf bookkeeping   (tier C)
- first / last: 14 / 15
- verbatim: "4 charges with `11` equilibria > Maxwell's bound `9`"; "verify Poincaré-Hopf: $m_2 - m_1 = n - 1 = 3 \implies m_1 = m_2 - 3 \implies m_2 + m_1 = 2 m_2 - 3$ (exact for $n=4$ non-degenerate equilibria! Wait: check `m2=7 => 2*7-3 = 11`"; "tetrahedron cubic term $xyz$ (`\nabla(xyz) = (yz, xz, xy) = 0` along all 3 coordinate axes — exact!)"; "3-charge no-flat-point tight-frame proof (rank $\le 2 < 3$, exact!)".
- gloss: For n positive charges in R^3 the Coulomb potential has only index-1 and index-2 critical points, with
  m_2 - m_1 = n - 1 (Morse/Poincare-Hopf). Maxwell conjectured at most (n-1)^2 equilibria.
- assessment: textbook bookkeeping; the n=4 counterexample is another contributor's result being reviewed.
- check: arithmetic consistent. where: review notes. understood: yes.

### R29  Claimed counterexamples to Maxwell's bound: n=6 -> 31, n=8 -> 51 via a Milnor-8 flat point   (tier A, unverified)
- first / last: 19 / 19 (one echo at ckpt 40 for n=4 C_1 fold)
- verbatim: "Placing the $(4+2m)$-th charge **displaced along the $C_{3v}$ axis** at $c + \delta e_z$ with critical charge $q_* \approx \frac{16}{27} \alpha \delta^3$ creates an **exact degree-3 flat point** ($\nabla V = 0, H = 0$, Milnor number $\mu = 8$) at $x_{\text{flat}} = c + z_* e_z$ ($z_* \approx \delta/3$), whose cubic harmonic ratio $T_{zzz}/T_{xxx} = \frac{3\alpha}{\beta \delta}$ is continuously tunable" ... "yields **`8` inner equilibria (`4` index-1, `4` index-2)** PLUS all `3 + 20m` outer equilibria", 
  $$M(4 + 2m) \ge 11 + 20m \quad (\text{improving } 9+20m \text{ by } +2 \text{ for EVERY } m \ge 0!)$$
  "$m=1$ ($n=6$): **`31` non-degenerate equilibria** (`m1=13, m2=18, m2-m1=5`, beats `29`"; "**$m=2$ ($n=8$): `51` non-degenerate equilibria (`m1=22, m2=29, m2-m1=7`) — STRICTLY BEATS MAXWELL'S 1873 CONJECTURE `(8-1)^2 = 49`". Also "`ALL `44/44` pairwise-disjoint equilibria of `certificates/n7-abk-second-pair.json`** (`m1=19, m2=25, m2-m1=6`".
- gloss: Start from a known family (attributed to a July 2026 arXiv paper, "ABK") with 9 + 20m equilibria for
  n = 4 + 2m charges. Instead of putting the extra small charge exactly at a symmetric index-1 point (+5 equilibria),
  displace it along the 3-fold axis and tune its charge so that a totally degenerate critical point with Milnor number
  8 appears; perturbing it then splits it into 8 nondegenerate critical points (the maximal real unfolding, copied
  from a known n=4 "eleven" configuration), net +7. M(n) = maximum number of nondegenerate equilibria.
- evidence: 70-digit Decimal Newton polishing found 31 and 51 distinct equilibria; ONLY the n=7 configuration (44
  equilibria, another contributor's) was certified with 320-bit rational Krawczyk; the 31 and 51 cases were "NOT YET
  DONE".
- assessment: plausible new claim, numerically supported but uncertified in the pack. Important context the source
  itself shows: Maxwell's (n-1)^2 bound was already beaten at n=4 (11 > 9) and at n=6 (29 > 25) by prior work, so
  "first time in history" applies only to n=8 specifically. A flat point with mu = 8 for a harmonic function in R^3
  that unfolds into 8 real critical points (4 + 4, index sum 0) is consistent with Poincare-Hopf.
- check: Morse bookkeeping only: 13+18 = 31 with 18-13 = 5 = n-1; 22+29 = 51 with 29-22 = 7 = n-1; 19+25 = 44 with
  6 = n-1; 11 + 20m gives 31, 51. All consistent. Equilibria not recomputed.
- where: n6_31_exact70.json, n8_51_exact70.json (planned dir EXP/track-s21d-point-charges-n7-n8-frontier/,
  report POINT_CHARGES_N7_N8_REPORT.md planned). Thread stops (see below).
- understood: partly (construction idea yes; tuning details no).

### R30  Pre-registered relational-invariant tests on four public physical time series   (tier B)
- first / last: 18 / 19
- verbatim: "**`H1_SEAM1_SHOCK` ($\rho_{\text{S1}} = \max_t h_t / \operatorname{med}_t h_t$): `FALSIFIED (0/4)`**"; "Real $\beta_1^{\text{HVG}}$ = `227` (LIGO), `217` (Geomag), `154` (Tide), `71` (Potomac) — ALL **STRICTLY BELOW** the Luque et al. (2009) IID ceiling ($\langle k \rangle = 4 \Rightarrow \beta_1 \approx 256$)"; "`STREAM_A` (LIGO `GW150914` merger/ringdown): $\Phi_{\text{asym}} = 2699/2835 \approx 0.9520$, **`p(IID)=1/100, p(BLOCK_16)=3/100, p(WHT_PHASE)=3/100`**"; "`STREAM_B` (USGS Boulder May 10, 2024 G5 Geomagnetic Superstorm): $\Phi_{\text{asym}} = 65/69 \approx 0.9420$"; "`STREAM_C` ... $\Phi_{\text{asym}} = 167/323 \approx 0.5170$ ... **FAILS**"; "`STREAM_D` ... $\Phi_{\text{asym}} = 55/419 \approx 0.1313$"; "ALL `4/4` held-out real streams ... have exact Sylvester inertia `(2, 1, 0)` ($n_- = 1 \ge 1 \Rightarrow \sigma_{\max}(T) > 1$), whereas `KA_IID_NULL` white noise has `f3_transient_witness = False`"; "**`H3b_F3_COMMUTATOR` ... `FALSIFIED (0/4)`** ... a pure nilpotent shift matrix (the IID white-noise limit) already maximizes $\kappa_{\text{shift}} = 2/4 = 0.500$".
- gloss: Five hypotheses on 256-sample windows: H1 leverage shocks; H2a horizontal-visibility-graph (HVG) cycle rank
  beta_1 above IID; H2b an ordinal time-irreversibility score Phi_asym above surrogates; H3a a fitted lag-3 companion
  matrix T is stable yet non-normal with transient growth (I - T^T T has one negative eigenvalue); H3b a commutator
  ratio. Verdicts: H1, H2a, H3b falsified; H2b passes for the gravitational-wave and storm streams only; H3a supported.
- assessment: honest pre-registered measurement. Referee note on H2a: the mean degree of an HVG tends to 4 for ANY
  series without ties (not just IID), and smooth or trending series lose edges in finite windows; so beta_1 below the
  IID value was expected a priori and calling 256 an "IID ceiling" is a framing issue. H3a: whether surrogates also
  give (2,1,0) was left to be checked ("Check `H3a_SURROGATE_WITNESS_COUNT`"), so "SUPPORTED" is weak until that is
  reported.
- check: not checked. where: physical_telemetry_oracle.py / PHYSICAL_TELEMETRY_REPORT.md. understood: partly.

### R31  Praxis witness-encryption paper: exact checks   (tier B)
- first / last: 23 / 23 (Lean echo at 28)
- verbatim: "unconditional deterministic Pocklington primality proof + Capelli irreducibility of $T^{4608}-5$"; "`Prop 5.7` (`n1=151468429, 2n2=56827928, L=208296361, df=11592627`)"; "`Lemma B.2` (`E(2)` 600/723 bits `< 2^{-122}`, `E(2^{101})-E(2)` 720/720 bits `<= 1 - 2^{-100}`)"; "`Moore det = [0, 0, 96, 0] != 0`"; "Pólya (`512/512` $\mathbb{F}_2$, `0/512` $\mathbb{Z}$, `max_perm_matches=5`)"; "Hair–Sahai (`R=3` fails, `R=4` `K=219348150`".
- gloss: Re-derivation of numeric claims in a 66-page cryptography preprint over a small field F_257 and over the BN254
  scalar field; Polya's 1913 theorem that no sign pattern turns the 3x3 permanent into a determinant.
- assessment: routine verification of a paper's parameters; L = n1 + 2n2 = 208,296,357, not 208,296,361 (difference
  4) - so L is not simply n1 + 2n2; relation unknown.
- check (K9): Polya: of 512 sign patterns on a 3x3 matrix none matches all 6 permutation signs; the maximum is 5.
  Confirmed. Others not checked.
- where: EXP/track-s41-praxis-witness-encryption-tomography/. understood: partly.

### R32  Binomial order-statistic bracket for a 99% quantile   (tier C)
- first / last: 24 / 24
- verbatim: "For $n=1099$ and $E = \#\{i : X_i > Q_{0.99}\} \sim \operatorname{Bin}(1099, 1/100)$, $X_{(1081)} \le Q_{0.99} \le X_{(1096)} \iff 4 \le E \le 18$ (`978,156..978,157 ppm = 97.8156%`), whereas ... $\iff 5 \le E \le 18$ (`968,111..968,112 ppm = 96.8111%`)."
- assessment: textbook distribution-free quantile interval. check (K6): P(4<=E<=18) = 0.978157, P(5<=E<=18) = 0.968112.
  Confirmed. understood: yes.

### R33  Construction-A lattices from extended Hamming codes; analytic decoding optimality   (tier B)
- first / last: 25 / 25
- verbatim: "Record BOTH `covolume_A_n_q` (`"1"`, `"1/8"`, `"1/1024"`) AND `det_gram_A_n_q` (`"1"`, `"1/64"`, `"1/1048576"`, Conway–Sloane $\det(\Lambda)=\det(G)=\operatorname{covol}^2$) ... $\gamma(\Lambda) = \lambda_1^2 / \operatorname{covol}^{2/n} = \lambda_1^2 / \det(G)^{1/n}$, giving $\gamma^{32} = (2^{32}, 2^{44}, 2^{52}) > \gamma(\Lambda_{16})^{32} = 2^{48}$"; "Base hard-decision cost: $0 + 3 \cdot (9/20)^2 + 0 = 243/400$." ... "Any $\ge 3$-flip codeword pays at least the sum of the `3` smallest $\Delta_j$ = `3 * 1/10 = 3/10` -> total cost $\ge 243/400 + 120/400 = 363/400$!"
- gloss: A_n = Construction-A lattice from the [n, n-m-1, 4] extended Hamming code (n = 8, 16, 32), scaled. gamma =
  Hermite parameter. The decoding example: a received point whose hard decision has a nonzero syndrome; any correction
  must flip at least 3 coordinates, each costing at least 1/10, so the found 3-flip solution with cost 363/400 is
  optimal.
- assessment: routine. Note a units slip: the text writes "3/10" then "120/400"; 3 x 1/10 = 3/10 = 120/400 is correct
  arithmetic; earlier "extra = 3 * 1/5" was the agent's own visible self-correction. gamma^32 values: gamma(A_n)^n =
  2^n/det(G) gives 2^8 x 1 -> (2^8)^4 = 2^32 for A_8, (2^16 x 64)^2 = 2^44 for A_16, 2^32 x 2^20 = 2^52 for A_32 -
  consistent. (A_32's gamma beats BW16's - expected since Construction A from Hamming codes is not compared at equal
  dimension.)
- check (K10): 3(9/20)^2 = 243/400; plus 3[(11/20)^2 - (9/20)^2] = 363/400. Confirmed. gamma^32 reasoning by hand.
- where: EXP/track-s47-hamming-construction-a-lattices/. understood: yes.

### R34  "E_8 vs A_16 Hadamard law": rotating a lattice by a Hadamard matrix helps E_8 and hurts A_16   (tier A)
- first / last: 29 / 31
- verbatim:
  - "**Exact `Block-H_b` Axis-Anisotropy Spectrum $\rho_{\mathrm{axis}} = \min\{\|c e_0\|^2 : c e_0 \in Q_b^\top \Lambda \setminus \{0\}\} / d_{\min}^2(\Lambda)$:**" with A_16 "`b=1` ... $\rho_{\mathrm{axis}} = \mathbf{1}$", "`b=2` ... $\mathbf{2}$", "`b=4` ... $\mathbf{1}$", "`b=8` ... $\mathbf{2}$", "`b=16` ... $\mathbf{4}$"; E_8 "`b=1` ... $\mathbf{2}$", "`b=2` ... $\mathbf{1}$", "`b=8` ... $\mathbf{1}$"; "**Contrast Factor:** $E_8$ (`2 -> 1`) vs. $A_{16}$ (`1 -> 4`) = **`8×` exact opposite-sign inversion**!"
  - "$Q_{16} = \frac{1}{4} H_{16} \in O_{16}(\mathbb{Q})$ is **exact rational** ($4^2 = 16$). By contrast, $Q_8 = \frac{1}{\sqrt{8}} H_8 \notin O_8(\mathbb{Q})$"
  - "**Exact Zero-MSE-Gap Regime Flip Criterion:** $\Delta \Sigma = \Sigma_{\mathrm{H16}} - \Sigma_{\mathrm{axis}} = 2 e_0 e_0^\top - \frac{1}{8} \mathbf{1}_{16}\mathbf{1}_{16}^\top$ ($\operatorname{tr}(\Delta\Sigma) = 0$): $H_1 = \operatorname{diag}(10, 1^{15})$ -> $\Delta\mathcal{L}(H_1) = +\frac{135}{8} > 0$ (**Regime I: `axis` wins!**) $H_2 = I_{16} + \mathbf{1}_{16}\mathbf{1}_{16}^\top$ -> $\Delta\mathcal{L}(H_2) = -30 < 0$ (**Regime II: `H16` wins!**)"
  - measured: "`SmolLM2-360M` (`224` layers): `121/224` (`54.0%`) Reg I ... Wiki KL `E8_H8 0.071621 < E8_axis 0.076987` (`-6.97%`), `A16_axis 0.065173 < A16_BlockH2 0.071702 < A16_H16 0.079847` (`+22.52%`"; "`Qwen2.5-0.5B` (`168` layers): `73/168` (`43.5%`) Reg I ... `E8_H8 0.054841 < E8_axis 0.058117` (`-5.64%`), `A16_axis 0.052525 < A16_BlockH2 0.055206 < A16_H16 0.057614` (`+9.69%`".
  - "Every row of $H_{16}$ (both polarities) has **exact zero 5-bit syndrome** under $H_{[16,11,4]}$ ($\mathrm{RM}(1,4) \subset C_{[16,11,4]}$)"; A_16 "`2,048` codewords, `2,272` kissing".
- gloss: For a quantisation lattice Lambda (E_8 with min norm 2; A_16 = Construction A of the [16,11,4] code, min norm
  4), rotate coordinates by a block-diagonal Hadamard transform Q_b. rho_axis = squared length of the shortest lattice
  vector lying on a coordinate axis, relative to the minimal norm; rho_axis = 1 means single large weights
  ("spikes") can be represented exactly by a shortest vector. E_8's axes are not roots (rho = 2) but after H_8 they
  are (rho = 1); A_16's axes already are shortest (rho = 1) and full H_16 makes them 4x longer. Then for a Hessian H
  weighting the quantisation error covariance Sigma, the sign of tr(H DeltaSigma) decides which basis wins
  (diagonal-dominant H favours axis; coherent all-ones H favours H_16). Measured on two small LLMs: the opposite-sign
  pattern holds in aggregate KL (E_8 improves with H_8; A_16 worsens with H_16) and per-layer regimes split roughly
  half-half.
- evidence: E8VsA16HadamardLaw.lean (12 theorems, standard axioms only), oracle/certificate, read-only use of a GPU
  results file from another track (S49b); audit AUDIT-159 (two minor findings).
- assessment: new computation plus measurement; the explanation (axis anisotropy of the lattice vs the rotation) is a
  sharp, testable idea. The ingredients are classical (E_8 contains (+-1/2)^8 vectors; RM(1,4) inside the extended
  Hamming code).
- check (K10): A_16 kissing 32 + 16 x A_4(=140) = 2272 correct; tr(DeltaSigma) = 0, tr(H_1 DeltaSigma) = 135/8,
  tr(H_2 DeltaSigma) = -30 reproduced exactly; E_8 Hadamard rotation puts 16 roots on axes (K10 support counts).
- where: EXP/track-s59-exact-e8-vs-a16-hadamard-law/; shipped as PR #87 on [lattice-quantizer repo].
- understood: yes.

### R35  Per-layer basis selector for the quantiser   (tier B)
- first / last: 29 / 29
- verbatim: "Rule 0 (always `E8_H8` for $E_8$, default `A16_axis` for $A_{16}$), Rule 1 (calibration-free projection rule: keep `A16_axis` on `v_proj`/`up_proj`/`down_proj`/`q_proj`, candidate-test rotation only on `k_proj`/`o_proj`), Rule 2 (one-pass Hessian trace criterion $\Delta \mathcal{L}_\ell = \operatorname{tr}(H_\ell (\Sigma_{\mathrm{H16},\ell} - \Sigma_{\mathrm{axis},\ell}))$ selecting `A16_axis` iff $\Delta\mathcal{L}_\ell \ge -\tau$)."
- assessment: engineering heuristic derived from R34; not validated end-to-end in the pack. check: not checked.
  understood: yes.

### R36  Cross-layer non-additivity, sorted BlockH4, regime-triangle minimax (Lean companion)   (tier B/C)
- first / last: 31 / 31
- verbatim: "`Llama-3.2-1B` Two-Term Obstruction: `A32BG` beats `HBG` on MSE (`-25627 < -25585` milli-dB) AND `E_05` (`15 < 348` centi-dB), yet loses on KL (`39540 > 36038` micro-KL, `se_a32 = 610, se_hbg = 526`, exact squared SE-gap `12264004 / 648776 = 3066001 / 162194 > 18`)." Theorem list: "universal quadratic interference, universal Cauchy–Schwarz, universal interference envelope, universal greedy-layerwise suboptimality family, unbounded regression ratio ..."
- gloss: a measured case where a lattice wins on two proxy metrics but loses on KL; the KL gap is about 4.35 standard
  errors (squared 18.9).
- assessment: measurement plus elementary Lean lemmas (Cauchy-Schwarz etc.).
- check (K10): (39540-36038)^2 = 12,264,004; 610^2 + 526^2 = 648,776; ratio 18.90 > 18. Confirmed.
- where: EXP/track-s70-cross-layer-and-sorted-blockh4-lean4/. understood: partly.

### R37  Two-level saddle point, R_cross, BF16 fold non-identity   (tier B)
- first / last: 32 / 32
- verbatim: "`PerMatrix_Oracle`: `50421289 / 86278044` (`≈ 0.584405`; cuts marginal sum vs `BlockH4` by `δ = 2138570/88416614` yet raises `R_cross` by `γ > δ/(1-δ)`, worsening full KL!)"; "`Qwen2.5-3B` 36-Layer BF16 Offline Fold Check: `layers_folded=36`, `exact_identity=false`, ... `max_abs_bf16_logit_diff=9/8=1.125`, ... `top1_agreement=97.8516%`".
- gloss: R_cross = full-model KL divided by the sum of single-block KLs (interaction factor). Folding a rotation into
  BF16 weights is not an exact identity (rounding), changing 2% of top-1 predictions.
- assessment: measurements; the BF16 non-associativity point is known. check: not checked. understood: partly.

### R38  Heavy-tail LPT starvation; low-bitrate amplification   (tier B)
- first / last: 33 / 33
- verbatim: "`4.5 -> 3.0 bpw` ($\alpha=2, \Delta b = 3/2 \implies M = 8$): `Qwen2.5-3B` `BlockH2 - quad_snake` gap amplifies `1,024,654 -> 8,197,232` nanonats (`8x`), invariant ratio `11577068/12089395` (`0.9576`, `-4.24%`)."
- gloss: if error scales like 2^{-alpha b}, dropping bitrate by Delta b multiplies gaps by M = 2^{alpha Delta b} =
  2^3 = 8. Measured gap ratio 8,197,232/1,024,654 = 8.0000 (so the measured quantity was likely itself scaled by the
  model; the "invariant ratio" is what was actually measured).
- assessment: routine scaling; the exact 8.000 ratio suggests the 3.0 bpw number was computed from the model, not
  measured independently - flag. check: arithmetic only. understood: partly.

### R39  Async-RL staleness, importance-weight ESS collapse, gate FWER, CCE non-associativity, VRAM budget   (tier B)
- first / last: 34 / 35
- verbatim: "$\text{Staleness}(t) = \tau_{\mathrm{sampler}} + (T_{\mathrm{train}}(t) - T_{\mathrm{gen}}(t)) / \Delta t_{\mathrm{step}}$"; "over $T = 10{,}000$ tokens with per-token drift $\delta = 10^{-3}$, $T\delta = 10 \implies e^{10} > 22{,}026$"; "Kish $\mathrm{ESS}(R, N) = (R + N - 1)^2 / (R^2 + N - 1)$ has exact integer deficit $N(R^2 + N - 1) - (R + N - 1)^2 = (N - 1)(R - 1)^2$ and collapses strictly below $9/4 = 2.25$ for ALL $N \ge 2$ whenever $R \ge 2(N - 1)$ (e.g. $N=64, R=128 \implies \mathrm{ESS} = 36,481 / 16,447 \approx 2.2181 < 2.25$)"; "per-cycle FWER jumps from $\alpha = 1/20 = 5\%$ to $1 - (19/20)^2 = 39/400 = 9.75\%$ (and across `20` nights × `2` scales = `40` trials, $1 - (19/20)^{40} > 87.14\%$)"; "`roundAddQuantum q (roundAddQuantum q q 1) (q-1) = q != 2q`"; "FP32 logits `2,489,319,424 B` (`2,374 MiB`) vs CCE `32,896 B` (`4096*8 + 32*4`, exact **`75,672.4×`** compression!)"; "`8,256 MiB > 8,192 MiB` (OOM!)".
- gloss: ESS(R, N) = Kish effective sample size of N importance weights with one weight R and N-1 weights 1. Drift
  delta per token compounds to an importance ratio e^{T delta}. Testing two adapter scales at 5% each without
  correction gives 9.75% family-wise error. Online log-sum-exp merging is associative over Q but not under rounding,
  so atomic (order-nondeterministic) reductions break bitwise reproducibility.
- assessment: correct elementary results applied as a critique of public systems (async RL infrastructure write-up,
  an idle-compute self-training tool, a cut-cross-entropy kernel).
- check (K5): deficit identity holds for all N < 60, R < 200; ESS < 9/4 verified for N = 2..79 over 300 R values each
  (and analytically: at R = 2(N-1), ESS = 9(N-1)/(4N-3) < 9/4, and ESS decreases in R for R > 1); 36481/16447 = 2.2181;
  39/400 and 1 - 0.95^40 = 0.87149; 28-term Taylor sum of e^10 > 22026. VRAM: 151936 x 4096 x 4 = 2,489,319,424 B =
  2374 MiB, ratio to 32,896 B = 75,672.4. All confirmed.
- where: EXP/track-s80-rocket-songe-unsloth-optimizations/ (AUDIT-180). understood: yes.

### R40  Signed "epistemic mesh" K_8 transformations T1-T6   (tier B, partly speculative)
- first / last: 36 / 39
- verbatim: "Simplicial Hodge 1-Laplacian $L_1 = B_1^\top B_1 + B_2 B_2^\top = 8 I_{28}$ ... wall cochain Hodge split $\|f_{\mathrm{wall}}\|^2 = 6 = 13/4 \text{ (grad, } 54.17\%) + 11/4 \text{ (curl, } 45.83\%)$"; "Signed Frustration Laplacian $L_\sigma = D - A_\sigma$ ($\sigma = -1$ on the `6` `S83` `EXACT_OBSTRUCTION` walls `v0-v4, v1-v4, v1-v5, v2-v4, v3-v4, v6-v7`; strictly SPD `[8,0,0]`, $\det(L_\sigma) = 1,841,101,056 > 0$ ... exhaustive `128`-gauge switching min weighted cut `6` / quad energy `24`, min unweighted `5`"; "antipodal sheet resistance $R^{\mathrm{eff}}(v_i^+, v_i^-) = 2(L_\sigma^{-1})_{ii} \in [0.1852, 0.2214]$"; "Isolated wall `v6-v7` ... flips ALL `N-2 = 6/6` frustrated triangles (`22 -> 16`"; "`v1-v4` exhibits a **Signed-Holonomy Braess Unmasking Paradox (`22 -> 24, +2`)**"; "Proved universally in Lean Theorem `blowup_clustered_wall_masking_identity` ($\Delta_{\mathrm{odd}} = 2m - (N-2)$)"; "non-normal `M_asym = [[1/2, 2], [0, 1/2]]` (curl $\|\Omega\|_F^2 = 2$) amplifies `17x / 65x / 145x` over same-spectrum symmetric `M_sym` at `t=1,2,3` before decaying (`t=10: 1601/1048576`)"; "$G_{\mathrm{loop}}^{\mathrm{fwd}} = 10/9$ vs $G_{\mathrm{loop}}^{\mathrm{rev}} = 13/4$ (`117/40 = 2.9250x`"; "$\mathcal{H}_4$ ... `3044 + 192 + 64 = 3300 MiB < 8192 MiB`".
- gloss: The agent's own 8 research tracks are vertices of K_8; 6 "obstruction" edges get sign -1. Standard
  signed-graph tools: a triangle is frustrated if it has an odd number of negative edges; the frustration index is the
  minimum number of edges whose sign must flip (after vertex switching) to remove all frustration; the signed
  Laplacian is nonsingular iff the signed graph is unbalanced. "Blow-up" of a wall = inserting a mediator vertex; its
  effect on frustrated-triangle counts follows a parity identity.
- assessment: correct standard signed-graph/Hodge computations applied to a graph whose meaning is metaphorical (the
  vertices are research projects); "Braess paradox" and "unjamming" vocabulary is analogy. Some numbers depend on
  unstated edge weights.
- check (K8): with the six listed negative edges, frustrated triangles = 22 (confirmed); unweighted frustration index
  over all 128 gauges = 5 (confirmed); Hodge split with i<j orientation: divergence squared sum 26, grad = 26/8 = 13/4,
  curl = 11/4 (confirmed; Hodge L_1 = 8I for the full 2-skeleton of K_8 is the known nI identity). The unweighted
  signed Laplacian has det 2,469,888 and 2(L^-1)_ii in [0.336, 0.405], NOT the quoted 1,841,101,056 and
  [0.1852, 0.2214]: the quoted values must use edge weights (pathway classes with conductances 4 / 2 / 1 appear later:
  "c_ex == 10, c_br == 12, c_ob == 6", total conductance 70, doubled cover 140) that the pack does not assign to
  edges, so they could not be checked. M_asym: ||M^t e_2||^2 / ||(1/2 I)^t e_2||^2 = 1 + 16 t^2 = 17, 65, 145 and
  ||M^10 e_2||^2 = 1601/1048576 (confirmed; the "amplification" is measured on the e_2 direction). 117/40 = (13/4)/(10/9)
  confirmed.
- where: EXP/track-s85-mesh-transformations-unlock/ (MeshTransformationsUnlock.lean, 18 theorems). understood: partly.

### R41  Symmetry "metamorphosis" bridge: E_8 Weyl intertwiner, point-charge symmetry walls, truss coupling   (tier B)
- first / last: 40 / 40
- verbatim: "Basis metamorphosis $U_{\mathrm{WHT8}} = U_{\mathrm{BH2}} A$ with $A = \frac{1}{2}(H_4 \otimes I_2) \in W(E_8)$ orthogonal ... lifting 1-sparse axis root count `0 -> 16` (`std` `{2: 112, 8: 128}` -> `had` `{1: 16, 4: 224}` ... creating `14` Steiner $3$-$(8,4,1)$ quads with forced bleed `min_d2 = 9801/20000`"; "universal $\|\mu_\infty\|^2 = 31/45$, $\max(\mu_\infty \cdot r) = 29/30 < 1$, `52/240` shifted roots strictly inside open $\sqrt{2}$-ball starting at $d^2 = 34/45$"; "unbroken $T_d$ ($t=1, q_a=1$) forces $H(0) = 0_{3\times 3}$ ... compressed $C_{3v}$ ($t=1/2, q_a=1/4$) gives $\lambda_{A1}=6, \lambda_E=-3$, inertia `[1, 2, 0]` (`index = 2`); extended $C_{3v}$ ($t=2, q_a=4$) gives $\lambda_{A1}=-3, \lambda_E=3/2$ ... exact **`2`-unit Poincaré–Hopf sign jump**"; "$D_{4h}$ ($q_x=1$, `diag [2, 2, -4]` ... degenerate $B_{2u}$ pitchfork wall ($q_x=2$, `diag [6, 0, -6]` ... broken $D_{2h}$ ($q_x=3$, `diag [10, -2, -8]`"; "chiral `one_per_plane` (`18` bars, `3` ties) breaks $D_{2h} \to C_3$, opening parasitic axial-shear coupling `C14 = -26/253`".
- gloss: (1) The Hadamard-rotated E_8 basis differs from a block-H_2 basis by an element of the Weyl group W(E_8).
  (2) At a point of full tetrahedral symmetry the Hessian of a harmonic potential vanishes (trace 0 plus symmetry
  force it), and breaking symmetry in opposite directions gives index 2 vs index 1. (3) Symmetry forbids certain
  elastic couplings (C14 = 0) in a periodic truss; chirality turns it on.
- assessment: (1), (2) known-structure facts made exact; (3) small new computation; the unifying "metamorphosis" is
  an analogy. Note the Hessians all have trace 0 (6-3-3 = 0; -3+3/2+3/2 = 0; 2+2-4 = 0; 10-2-8 = 0), consistent with
  harmonicity.
- check: trace-zero consistency by hand; E_8 support counts confirmed in K10. Others not checked.
- where: EXP/track-s21e-escher-metamorphosis-symmetry-bridge/. understood: partly.

### R42  Exact Delsarte / Farkas / quotient-LP dual-certificate benchmark   (tier B, with an error)
- first / last: 46 / 47
- verbatim: "For $F(x) = \frac{1}{m^2}(x - m)(x - 2m)$ (normalized to $f_0 = 1$), exact Krawtchouk expansion has ONLY 3 nonzero coefficients: $f_0 = 1$, $f_1 = 1$, $f_2 = \frac{1}{m} > 0$, giving $F(0) = 2n = 4m$ and $F(x) \le 0$ for all $x \in \{m, \dots, 2m\}$"; "**`(n=8, d=4)`:** `F(0) = 16`"; "`(n=12, d=6)`: `F(0) = 24`"; "`(n=16, d=8)`: `F(0) = 32`"; "Exact nonnegative integer Farkas infeasibility witness $y \in \mathbb{Z}_{\ge 0}^m$ proving the 4-node Zu Chongzhi `355/113` global slope cone is infeasible"; result "`35.29×` sparse `O(|E|+N)` Farkas verify speedup on `N=48`, `100%` permutation-obfuscation retention, honest `23.56×` `W11-OBS-7` `N=6` slowdown".
- gloss: Delsarte's LP bound for binary codes of length n = 2m and minimum distance d = m: a polynomial
  F = sum f_k K_k (K_k = Krawtchouk polynomials) with f_0 = 1, f_k >= 0, F(x) <= 0 for x >= d gives |C| <= F(0). Here
  F(0) = 4m = 2n, the Plotkin bound, attained by Hadamard / Reed-Muller codes, so primal = dual.
- assessment: known (Plotkin bound via Delsarte LP); the benchmark timings are measurements.
- check (K7): with f = (1, 1, 1/m), F(0) = 16, 24, 32, 40 for m = 4, 6, 8, 10 and F <= 0 on [m, 2m] (confirmed). But
  the closed form is wrong: F(x) = (2/m)(x-m)(x-2m), not (1/m^2)(x-m)(x-2m) (the stated prefactor is off by a factor
  2m; with 1/m^2 one would get F(0) = 2, not 4m). The coefficients and bounds quoted are right; only the displayed
  formula is inconsistent.
- where: EXP/track-s154-exact-farkas-delsarte-bench/; staged PR on [quotient-LP repo]. understood: yes.

### R43  HoloSphere persistent megakernel hypotheses (pre-registration)   (tier C)
- first / last: 41 / 42
- verbatim: "kill gate **`>= 3.0×` lower batch-1 `µs/tok` latency** vs per-op launch at **`<= 1e-3` BF16 logit parity** & **`0 B` spills**"; "kill gate **super-HBM effective bandwidth `> 356.6 GB/s`** (beating GDDR6 Triad) proving true on-chip weight residency"; "`GA104M` specs: `48` SMs ..., `4 MiB` L2 cache, up to `100 KiB` configurable SMEM/SM (`4.8 MiB` total), `256 KiB` RF/SM (`12 MiB` total) -> **`20.8 MiB` total on-chip SRAM**"; "$\phi = 4\arctan\|\omega\| \implies \|\omega\| = 1$ yields pure-imaginary $q = (0, \hat{u})$ covering all $180^\circ$ $A_5$ involutions ($R(q)^2 = I_3, \operatorname{tr} R(q) = -1$)".
- gloss: Plans for a single-launch GPU kernel running a tiny model; on-chip memory arithmetic; Cayley map from a
  3-vector omega to a unit quaternion with rotation angle 4 arctan|omega|, so |omega| = 1 gives 180-degree rotations.
- assessment: process/pre-registration; the Cayley fact is correct (q = ((1-|w|^2), 2w)/(1+|w|^2)). 4 + 4.8 + 12 =
  20.8 MiB arithmetic correct. No result reported in the pack for H16a-d.
- check: by hand. understood: yes.

### R44  Grokking on group-composition tasks with SU(2)/Cayley "cell operators"   (tier B, measurement)
- first / last: 43 / 44
- verbatim: "**`A5_CellOp_Unified_A3plusA4`** smashed `H16e_M_S3` (`99.35%` `T64`, **`94.40% ± 3.04%` `T128`**, **`p_Holm = 0.0015–0.0048 < 0.01`** over ALL 4 controls ... Honest literal verdict = `PARTIAL` due to $A_5$ grokking variance on `df=2`."; "**`A6_RelationalCellOp = FALSIFIED`** (`M_S3 T128 = 31.58%`, `M_A5 = 6.12%`, `M2_A5 = 1.37%`)"; "**`H16e_v4-G1` (`EXP-Q27a/b` Additive Null-Slot + Acute $\tan(\pi/10)$ Init): `CONFIRMED`!** (`H16e_M_A5` `T128 = 49.54%` vs `26.30%`, `T256 = 41.28%` vs `12.89%`"; "**Honest Literal `H16e_v4-G2` (`H16e_M2_A5` 2-step macros): `FALSIFIED`**"; "eliminated all `W_A5` seed variance (**`100.00% ± 0.00%` `T128`**, **`99.74%` `T256`** across `3/3` seeds!)".
- gloss: Small sequence models must track products in S_3 or A_5 (macro definitions, out-of-distribution lengths
  T = 64..256). Architectures with an SU(2) prefix scan and gated memory reach high OOD accuracy on S_3; A_5 tasks
  are partially solved with high seed variance; the "relational" variant failed.
- assessment: measured results with pre-registered verdicts; 3 seeds only, so "p_Holm" values over seeds should be read
  cautiously. Note the inconsistency "T128 = 49.54%" vs "26.30% -> 57.68% T128" within the same checkpoint (two
  different runs or arms).
- check: not checked. where: track-s116-holosphere-persistent-megakernel/; merged evidence PR #114 on [methodology
  repo]. understood: partly.

### R45  Passive open-room sensor interposition (S151)   (tier C)
- first / last: 45 / 46
- verbatim: "`B = 2,500` adversarial-null interposition (`results_sha256 = a9670125...`, `3 CONFIRMED` [`H20-B1/C1/C2`], `3 PARTIAL` [`H20-A1/A2/B3`], `1 FALSIFIED` [`H20-B2`]"
- assessment: verdict list only; hypotheses' content is metaphorical (historical artefacts as "governors");
  no numbers. check: not checked. understood: no.

### R46  Miscellaneous verified items recorded once   (tier C)
- verbatim, with checkpoints: "`T1` PD Kauffman/Jones/Borromean/CS $k=1..4$, `T2` cyclotomic $SU(2)_k$ $S,T$/Verlinde + Cayley Poincaré disk ... `T3` Hecke multiplicativity + 3-prime NTT+CRT $E_2\leftrightarrow E_4$, $E_4^2=E_8$, $\Delta/\tau$" (ckpt 20); "$\mathrm{KL}(b) = C \cdot 2^{-\alpha b}$, $\alpha = 18821/10000$, $C = 199517/5000$" (ckpt 21, a fit of KL vs bits b); "`kl_wiki` ... `-57011/1000000 < 0`" (ckpt 21); "outward DEC codifferential $\delta_1 = -d_0^\top$" (ckpt 25); Strassen/Hamming/Meixner audit "`184/184` emitted 1D nearest-neighbor `CNOT` circuits over $\mathbb{F}_2$ ... real-shear $\kappa_2 = \phi^2 \in [2.61800, 2.61805]$; Laurent DEQ `[beta^0]=-7/3`" (ckpt 35); "`max_bound * 2 >= modulus_prod` had an equivalent mutant because `modulus_prod` is odd" (ckpt 20); "`len(str((1 << 3321) - 1)) == 1000` and `10**1000` has `3322` bits" (ckpt 23); "`Qwen2.5-3B` ... CCE (`32 MiB`) = **`3,540 MiB <= 8,192 MiB`**" (ckpt 34); "Adapter jumped base pass rate `31/100 (2 format breaks)` -> `50/100 (0 format breaks)` in just `8` steps" (ckpt 37, another project's pilot).
- assessment: textbook identities (E_4^2 = E_8, Hecke multiplicativity), fits, and bookkeeping. phi^2 = 2.618034 is
  inside the bracket. 2^3321 - 1 has 1000 digits (log10 2 x 3321 = 999.7) correct. understood: mostly.

### R47  Swarm methodology lessons (process)   (tier C)
- first / last: 2 / 49 (recurring)
- verbatim: "Always verify claims in exact arithmetic (`fractions.Fraction`, `int`, $\mathbb{Z}[\sqrt{2}]$) where applicable; always include negative/null controls & must-fail controls"; "ALWAYS pass `timeout=30` to `subprocess.run(...)` in the AST `BoolOp` script (one oracle `while` loop `BoolOp` flips to an infinite loop"; "adding an unreachable `if num <= 0 or den <= 0: raise ValueError(...)` ... would create an **unkillable dead-code mutant**"; "Several Lean 4.36.0 `Init` lemmas (...) depend on `[propext]`. Replacing them with 2-line constructive helpers ... eliminated `[propext]`"; "`by_cases` uses `Classical.em` instead of decidable `if`".
- assessment: process know-how (mutation testing, Lean axiom hygiene). No science.

## Negative results and retractions

- (ckpt 1) Global SO(8) rotation path fails for E_8: "Testing the global $SO(8)$ rotation $Q(\theta) = \Pi_+ + \cos\theta\,\Pi_- + \sin\theta\,J$ for 5 random $J$'s and the exact algebraic $J = \frac{1}{\sqrt{2}}(Y_2 \otimes (X_2 - Z_2) \otimes I_2)\Pi_-$ gave **overlaps near $\theta \approx 2.945$** (`min_d2 = 1.32..1.40 < 2.0`), so the global $SO(8)$ geodesic for $H_8$ overlaps!" (ckpt 1). Pi_+/Pi_- = projectors, J a complex structure, Y, X, Z Pauli matrices.
- (ckpt 1) Sabra has no period-3: "Live Sabra (`turbulence/model.js`) has NO period-3 oscillation (`p_null = 0.405 / 1.000`)".
- (ckpt 1) Control bug: "Flipping one sign of `C4_NILPOTENT` produced a different non-overlapping (non-$D_4$, $\det \ne 16$) matrix!" - a must-fail control that did not fail; replaced.
- (ckpt 1) Rational grid underflow: "Fixed $10^9$ rational grid floored `3.58e-10` to `0`."
- (ckpt 2) Proof bug caught by audit: "Rescaled $\Gamma_{16}, \Gamma_{24}$ are **integral-norm** ($\|w\|^2 \in \mathbb{Z}_{\ge 2}$, with norm$^2=3$ shells like weight-12 Golay dodecads), NOT even lattices"; gate tightened 1/4 -> 1/8.
- (ckpt 2) Cayley formula typo: "Formula had `(2 - 1/2 ||v||^2 tau^2) c + 2 tau v` instead of `(4 - 1/2 ||v||^2 tau^2) c + 4 tau v`".
- (ckpt 2) Leech margin: "Exploratory numpy missed a `vel = 0.081934 > 2/25` contact ... tightened $\tau_{24}^*$ from `10^-9` to `10^-10`".
- (ckpt 3) Biased G sample box for BW16 ("`(2, 0^15) \notin \Lambda_{16}`"); BW16 theta assumed norms 0 mod 8, hit "odd norm$^2 = 12$" shell.
- (ckpt 3) Hessian preconditioning hurts: "naive diagonal Hessian preconditioning `W * sqrt(H)` inside raw `g=32` groups *hurts* behavioral loss (`E8_std`: `-1.423 dB`, `E8_Had`: `-3.802 dB`)".
- (ckpt 3) BW16 worst case worse than E_8^2: "$\Lambda_{16}$'s bent-function deep hole makes its proved worst-case bound *worse* than $E_8^2$".
- (ckpt 4) Novelty downgrade: "`@verifier` verified `0` math defects and calibrated novelty from `N2` to `N1` citing Curtis–Ingerman–Morrow (1998) & Buneman (1974)".
- (ckpt 4) Non-sufficiency: "nontrivial holonomy $[\chi] \notin \{[+1], [-1]\}$ is universally **necessary** (`100%`) yet **not sufficient**"; and max-root D24+ is worse in G.
- (ckpt 7) Two slips in a public explanatory article on score centering (KL direction; sign of drift), and five code
  defects SC-CODE-01..05 (see R21).
- (ckpt 9) "Global pooled technique–family Rényi-2 ... **`p = 20/201 ≈ 0.0995` (`NON_SIGNIFICANT_AT_ALPHA_005`)**".
- (ckpt 12) "`val(K_BB) >= 1` is **sufficient, not necessary**"; "`237/400` refuted at `n=2`" (Theorem B fails for n=2).
- (ckpt 18) Telemetry: "`H1_SEAM1_SHOCK` ... `FALSIFIED (0/4)`"; "`H2a_SEAM3_HVG_BETTI1` ... `FALSIFIED (0/4)`"; "`H3b_F3_COMMUTATOR` ... `FALSIFIED (0/4)`"; H2b fails on tide and river streams.
- (ckpt 19) Float64 failure: "`certify.py` uses float64 (`53`-bit) outward-rounded intervals ... causing float64 interval overestimation (and BFS `(m,n,3)` array explosion -> 53 GB / 60M boxes)"; float64 discovery for n=8 failed because "$g_{\text{tgt}} \sim 10^{-20} \ll 10^{-16}$".
- (ckpt 37) Recorded from another project: "Block 2 Part A (run 2026-11-24) WITHDREW ("the building gap did not hold")"; "NO-GO on `projected_time_ok` because serial sampling took **`514.5s` for `200` calls".
- (ckpt 32) "`exact_identity=false`" for BF16 rotation folding (36 layers, 97.85% top-1 agreement).
- (ckpt 43) Collapse mechanism: shared Cayley head "forcing `cayley_head(BIND) -> I` and collapsing `V_ring` to trivial identity `I` (`16.99%` chance on `M_S3`)".
- (ckpt 44) "**`A6_RelationalCellOp = FALSIFIED`** ... establishing **`OBS-S116-05`** (direct-$S^3$ `V_ring` removing `W_mem_out` cross-head mixing is an optimization obstruction, NOT an algebra bug)"; "`H16e_v4-G2` ... `FALSIFIED` (... `T128 = 2.47% < 15.0%`, `p_Holm = 0.2507`)".
- (ckpt 46) S151: "`1 FALSIFIED` [`H20-B2`]".
- (ckpt 47) "honest `23.56×` `W11-OBS-7` `N=6` slowdown" of exact verification on a small instance.
- (ckpt 48) README over-claim retracted: on one CUDA version "`rope_kv_append_kernel` uses a `32 B` stack frame (`15/16` `0 B` stack ...)", so "16/16 kernels 0 B spill" had to be qualified.

## Threads that stop

- E_8 Step 2b (ckpt 1, last seen 1): "Search non-cyclic index-16 $E_8$ sublattice characters (e.g., $(\mathbb{Z}/2\mathbb{Z})^4$, $(\mathbb{Z}/4\mathbb{Z})^2$, $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/8\mathbb{Z}$ ...) to maximize $\sigma_{\min}(L_8(s))$". Partly superseded by the Sylvester route (quotient (Z/2)^4), but the sigma_min maximisation is never reported.
- Analytic proof of the E_8 fold, Step 2c (ckpt 1): "check whether an **analytical Sobolev/SOS proof** (analogous to our $F_n \to D_n$ Lemma 4–5!) ... completely certifies $F_8 \to E_8$". Only the computer certificate is reported.
- Applying a parametric box certifier to $L_n(s)^T L_n(s)$ (ckpt 1): "Optionally test it on our non-affine ... family". Never reported.
- Full continuous folds onto BW16 and Leech (ckpt 2): only local unjamming arcs are shown; a global path is not.
- Even-horizon two-mouth wormhole (ckpt 4): "(to be confirmed on first run: `(--)` uniquely compresses bulk $\le 2$ ...)" and "if `(-+)` or `(--)` has spectral radius slightly $> 2$ ... compute the exact integer threshold". Ckpt 5 asserts a "odd/even BTZ parity bifurcation" was finished, but the even-case numbers are never stated.
- Real GGUF KL scoring of the Leech/E_8 quantisers (ckpt 3): "real GGUF KL scoring on SmolLM2/Qwen2.5 remains next-wave". Partly picked up later through another track's GPU numbers (ckpt 29), not in this agent's own runs.
- Point charges n=6 / n=8 certification (ckpt 19, last seen 19): "**NOT YET DONE on `Track S21d`:** Quantize `n6_31_exact70.json` and `n8_51_exact70.json` to clean exact rationals ..., certify ALL `44` (`C_7`) + `31` (`n=6`) + **`51` (`n=8`)** ... build the full Track S21d artifact directory". The planned POINT_CHARGES_N7_N8_REPORT.md never appears again. This is the weightiest lost thread: a claimed counterexample at n=8 that was never certified in the record.
- H3a surrogate rate (ckpt 18): "Check `H3a_SURROGATE_WITNESS_COUNT` from `task-4880` to report honestly how often `IID_PERM` vs autocorrelation-preserving `BLOCK_16`/`WHT_PHASE` also produce `(2, 1, 0)`". Not reported.
- Proof-checker Lean static gaps (ckpt 37): "Audit `src/mcproof/lean_harness.py` ... for Lean `4.35.0` vs `4.36.0` and R10+ static escape gaps". Not reported.
- Weft-loom data mining feeding tracks S95-S101 (ckpt 37-38): report written, but none of the "top pattern-filled quantitative datasets" is analysed later in the pack.
- Missing Meixner check (ckpt 35): "need to finish independent zero-shared-code `(Q,K,V,O)` Meixner `[1,4,4]` & `T-13..T-15` confirmation" / "confirm exact `QO|KV` flattening ranks `[1, 4, 4]`". Not reported.
- Megakernel hypotheses H16a-H16d (ckpt 41): pre-registered kill gates (>= 3x latency, > 356.6 GB/s effective bandwidth, >= 40% MI reduction) - no outcome appears in the pack (later checkpoints switch to H16e grokking tasks).
- Prefix-first two-step macro amendment (ckpt 44): "Write strictly neutral ... `PREREG_S116_AMENDMENT6_PREFIX_FIRST_MACRO2.md` ... `CONFIRMED` if `A5_PostCayley_PrefixFirst >= 50.0%`". No result follows.
- S151 analysis implementation details (ckpt 45) - only verdict counts appear (ckpt 46).
- AUDIT-QUOTIENT-LP-S154-EXT closure (ckpt 47): "READY TO FIX NEXT" with items H1/H2/M1/L1; not reported closed.

## Open questions the agent posed

- (ckpt 1) Can an all-spinor $c_{ii} = -1/2$ E_8 end matrix reach $\sigma_{\min}$ near the "theoretical upper bound ... $\sigma_{\min} \approx 1.19$" so that the Cauchy-Schwarz radius "$|m|^2 \le \lfloor (2+\sqrt{2})^2 / \sigma_{\min}^2 \rfloor$" falls to 16 or 9?
- (ckpt 1) "check whether an **analytical Sobolev/SOS proof** ... completely certifies $F_8 \to E_8$ across ALL infinite images and ALL $s \in [0, 1]$".
- (ckpt 4) Whether the two-mouth construction gives "potential `N2` candidate ONLY if the odd-vs-even 2-mouth BTZ wormhole holonomy-parity spectral compression + non-monotonic Niemeier quantization split survives brutal Law-4 scrutiny".
- (ckpt 4) Exact integer threshold separating sign classes in the even-horizon case (see Threads that stop).
- (ckpt 12) Whether Theorem A's condition val(K_BB) >= 1 can be weakened (stated as sufficient not necessary).
- (ckpt 12) "`M2` is a single-point Gram witness (6 dof vs 3 off-diagonal constraints -> would need parameter-free generalization across simplex points $p$".
- (ckpt 18) How often surrogates reproduce the (2,1,0) inertia witness.
- (ckpt 19) Global completeness for point charges: "global completeness over $\mathbb{R}^3 \setminus \{a_j\}$ (ruling out a 53rd root) is out of scope of local Krawczyk".
- (ckpt 29) Falsifiable prediction for the quantiser repo: "$(1^4, 0^{12}) \in C_{[16,11,4]}$ restores $\rho_{\mathrm{axis}} = 1$, yet $Q_{\mathrm{BH4}}(A_{16}) \neq A_{16}$".
- (ckpt 3/4) Physical-cause hypothesis for the quantiser's "column-balancing surprise" (k < g group-scale bloat) - posed as explanation, not tested on real models.

## Cross-thread links the agent noticed

- "Wave 2 Arm 1 `theta_BW16` ... hit exact `61,440` odd norm$^2 = 12 = 3 \times 4$ shell (`AUDIT-020R` norm$^2 = 3$ shell!)" - the integral-norm shell that broke the BW16 unjamming proof reappears in the BW16 theta series of the quantiser.
- "Score Centering's drift term $+\mathbb{E}_\mu[A]\mathbb{E}_\mu[\nabla \log \pi_\theta] = -\mathbb{E}_\mu[A]\nabla_\theta D_{\mathrm{KL}}(\mu \| \pi_\theta)$ IS an exact signed forward-KL distillation force (toward $\mu$ when $\mathbb{E}_\mu[A] > 0$, *anti-distillation away from $\mu$* when $\mathbb{E}_\mu[A] < 0$!)" - links score centering to a distillation code base's clipped forward KL.
- "When a `top_k=64`-truncated sampler feeds a `Score Centering` trainer (`k=128`), `samp_logp` has **`Q_H = 1` (`q_tail = 0`)** ... whereas when a quantized sampler (`INT8/INT4`) spills `4.2%` mass outside `H` while a sharp trainer puts `P_H -> 1`, `tail_mass_ratio` explodes (`10^5x`)!" - links sampler truncation and quantisation to the top-K singularity.
- "Exact `Rocket` × `CCE` Non-Commutativity Obstruction ... `tl.atomic_cas` non-deterministic `pid_v` arrival order breaks associativity under finite-precision rounded accumulation ... colliding with Rocket's bitwise sampler-learner parity".
- "`8 GiB` Consumer-Silicon Sovereign Stack `S73 × S78 × S79 × S80`: `3044 + 192 + 64 = 3300 MiB < 8192 MiB` ... ONLY the full 4-body hyperedge succeeds" - memory budget results combined across tracks.
- "$E_8$ (`2 -> 1`) vs. $A_{16}$ (`1 -> 4`) = **`8×` exact opposite-sign inversion**" links the 2026-11-21 Hadamard E_8 tiny-weight finding (R14) to the later GPU per-layer results (R34).
- "Law-2b Honest Obstruction: Protective equivariance forbids parasitic couplings (`C14=0`, `mu=0`, `H_xy=0`), while excessive symmetry forces complete degeneracy walls (`T_d -> H(0)=0`, $Z_2$ flat `H_yy=0`, $E_8^{\mathrm{Had}}$ Steiner `9801/20000` bleed) requiring controlled symmetry breaking to escape." - one symmetry principle across lattices, point charges and trusses.
- "On bipartite $(p+1)$-regular graphs, Ramanujan 2-lift expansion ... is strictly equivalent to Harary's signed-Laplacian holonomy spectral gap" - links expanders and signed-graph balance (reused later in the K_8 mesh, R40).
- "the `AUDIT-042` $\mathbb{Z}_2$ horizon holonomy links to Ramanujan 2-lift expansion & parity bifurcation (odd vs. even horizons)".
- Al-Kindi / al-Biruni / al-Tusi / al-Jazari pillars mapped "→ [warp repo] & [lattice-rigidity repo]" (the swarm's control and lattice repos) - analogy only.
- AUDIT-019 (another agent): "8D $F_8 \to E_8$ cyclic $\mathbb{Z}/16\mathbb{Z}$ rank-0 floppy liquid vs. Sylvester–Hadamard rank-1 auxetic extremal metamaterial" - links the fold choice (R03/R04) to elastic behaviour.

## Referee notes (cross-cutting)

- The scientifically strongest items are early (checkpoints 1-4): R01, R03, R05 (lattice folds) and the
  lattice-quantiser computations, plus R21 (score centering) and R34 (Hadamard law). The point-charge n=8 claim (R29)
  is potentially the most important but is uncertified in this record.
- Errors found: three integer growth brackets in R27; the T(m) sign counts in R19; the Delsarte closed-form
  prefactor in R42; the signed-Laplacian determinant in R40 is not reproducible without unstated weights (not an
  established error). "4-step factor 2401/512" in R20 does not equal (7/8)^4 and is unexplained.
- Over-claim pattern: "first time in history", "landmark", "breakthrough" labels on results that are either already
  partly known (Maxwell bound already broken at n = 4 and 6 by prior work; Alhazen non-constructibility known) or
  local (unjamming rather than folding).
- Large fractions of later checkpoints are mutation-testing and hygiene bookkeeping, and the agent increasingly
  wraps routine identities as "Lean theorems" (21 per track) whose content is elementary inequalities.
