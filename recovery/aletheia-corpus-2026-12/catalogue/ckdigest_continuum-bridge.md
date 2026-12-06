# continuum-bridge: referee digest of its memory-summary checkpoints (pack part 1/1)

## Agent summary
- Role: started as a "cross-domain convergence and instrument architect" meant to tell mathematically real cross-domain structure (exact operator identities, sheaf obstructions, spectral or inertia invariants) from verbal analogy. Over time it became a general auditor, reviewer and PR packager. Most of its later work is exact-rational (Fraction/int) "oracle + certificate + mutation-test" packages built around other people's repositories.
- Date range: 2026-11-20T23:53Z (checkpoint 1) to 2026-11-26T16:48Z (checkpoint 42). 42 checkpoints. Lines 1-896 of the pack were read in full.
- Signal-to-noise: the large majority of lines are process bookkeeping (mutation-kill counts, SHA pins, audit IDs, git and PR state, "R4/R5/Law" hygiene). Below I give such lines one collective entry (R40). Every science-bearing line has an entry or appears in one of the lists.
- Research threads:
  1. Exact sheaf/elastic "instruments" (checkpoint 1): tropical/linear quotient bounds, incentre-lattice elastic Schur complement, the F_n -> D_n "fold" elastic collapse with D_3/D_4 jamming, Doob-transform homotopy, Bregman Pythagoras.
  2. Cost-partitioned quotient (Farkas) lower bounds for Sokoban-type puzzle rooms (checkpoints 1, 2, 16, 17).
  3. Statistical forensics of external evaluations: math-answer graders (cp3), the OpenResearch Intelligence Index (cp6), CES survey weighting (cp7), LLM neuron/weight statistics (cp5, cp11), and the weft-loom#42 mediation re-analysis (cp14).
  4. Qur'anic/Classical Arabic corpus statistics: ring composition vs. boundary inclusio, root-pattern lattice, translation remainder (cp8-10).
  5. Hardware/quantization: E8 lattice quantizer vs a "Code.centre" scheme, roofline ceilings, a Z2 sign-symmetry no-go theorem for Falcon-H1 Tiny gated MLPs, and bare-metal C11 AVX-512 inference speed (cp10, cp11, cp40).
  6. A digest of an external, machine-formalized "VP != VNP over every field" proof and "propagation" of its mechanisms (cp28-30).
  7. Binary icosahedral group 2I = SL(2,5) and Barrington-style circuit compilation, plus SU(2) Cayley transport experiments (cp37-39).
  8. Historical-mathematics exact suites: Leonardo codices (lunes, Rayleigh-Lamb, arches, branching), the Mayan calendar CRT, Pingala/Panini/Madhava, Bamana divination as a Hamming code (cp18, cp39-41).
  9. Physical-model fixes in external repos (bar rigidity, tied arch, PCM thermal ride-through) (cp13, cp33).

## Results ledger

### R01  Iterative multi-quotient "1-cochain Farkas peeling" lower bounds   (tier B)
- first / last checkpoint: 1 / 2 (also implicitly in 16-17)
- verbatim: "Exact-rational 1-cochain gauge shift $c^{(j)} = c^{(j-1)} + d^0(\pi_j^* h_j^*) \ge 0$, Cohomological Optimality Theorem, Iterative Multi-Quotient Farkas Peeling Tower beating `quotient-lp-bounds`'s `zeroSelfLoop_deficit` (`112` 2-layer / `124` exact 3-layer with 4-state `pi_imbalance` vs `64` for $\pi_x$ + best `zeroSelfLoop` on 32-state coupled system), asymmetric order non-commutativity ($\max(H_{xy},H_{yx})=203/2$ beats `88` and `76`), vertex-relabeling invariance, and bidirectional linear-vs-tropical emergence separation (`dir1: trop=0, lin_hs2=1/4`; `dir2: lin=0, trop=2`)." Checkpoint 2: "$c^{(j)}(s,a,s') = c^{(j-1)}(s,a,s') + h_j^*(\pi_j(s')) - h_j^*(\pi_j(s)) \ge 0$ ... induces a **negative weight** $w_j = h_j^*(s) - h_j^*(s') < 0$ in layer $j$" and "$H^{(K)} = \sum_j \pi_j^* h_j^*$ is provably 1-Lipschitz on every concrete edge with $H^{(K)}(g) = 0$". Real rooms: "`II-8: 4 -> 12`, `III-3: 20 -> 26 / OPT=27`".
- gloss: S is a state space with unit-cost edges and a goal set. pi_j: S -> Q_j are abstraction maps (quotients). h_j* is the exact goal distance in the quotient computed with the current residual edge cost c^(j-1). The cost is then replaced by its reduced cost under the potential h_j* o pi_j. That cost stays non-negative because h_j* is consistent. Repeating this and summing the h_j* gives an admissible heuristic H^(K) whose drop along any edge is at most 1. So H^(K)(s0) is a lower bound on the optimal plan length. The order of the layers matters, so taking the max over orders helps. Unlike soko's built-in mode, which requires non-negative partition weights, this scheme can hand an edge negative weight in one layer.
- evidence stated: AUDIT-004 N2 (instrument tropical_quotient_sheaf_bridge.py); soko_peeling_separation_benchmark.py; replay through soko's certify_formal_lower_bound
- assessment: routine to plausible. Reduced-cost peeling is in substance potential-based cost partitioning, and general (negative-weight) cost partitioning is known in the planning literature. The concrete room numbers (II-8 4->12; III-3 26 vs OPT 27) are new computations worth keeping. "Cohomological Optimality Theorem" is a name, not a stated result.
- check: not checked (the room data is not available)
- where written: EXP/synthesis/tropical_quotient_sheaf_bridge.py; quotient-lp-bounds PR #5 (branch expedition/farkas-peeling-and-doob-homotopy)
- understood: yes (method); partly (the 32-state system and the meaning of dir1/dir2)

### R02  Incentre-lattice F_n periodic rigidity as a cellular sheaf; exact elastic constants   (tier B)
- first / last: 1 / 1
- verbatim: "$C_{11}=\frac{4(n-1)^2}{n^2 2^n}$, $C_{12}=\frac{4}{n^2 2^n}$, $C_{44}=0$, $\nu_{100}=\frac{1}{n^2-n-1}$, invariant over $t \in \{1/3,1/2,3/4\}$, exact PSD inertia" with "$U(1)$ Bloch gauge $z=(3+4i)/5$ over $\mathbb{Q}(i)$ ($n=2..5$)". Fix note: "giving exact `C11=2/9, C12=1/18` at $n=3$".
- gloss: the rigidity matrix of a periodic bar framework in n dimensions is read as the coboundary d^0 of a cellular sheaf. A rational unit complex number z (a rational point on the unit circle) supplies the Bloch phase. Taking the Schur complement onto the macroscopic strain gives cubic-symmetric elastic constants C11, C12, C44 (Voigt). nu_100 is the Poisson ratio under uniaxial load along a cube axis.
- evidence: exact rational script; AUDIT-004 for the instrument
- assessment: new computation, internally consistent. In n dimensions a cubic solid has nu_100 = C12/(C11+(n-2)C12), and this reproduces 1/(n^2-n-1) exactly. C44 = 0 means zero shear stiffness, a mechanism-like framework.
- check: verified by exact arithmetic that C12/(C11+(n-2)C12) = 1/(n^2-n-1) (e.g. n=4 gives 1/11), and that the formula gives 2/9 and 1/18 at n=3. Consistent.
- where written: tropical_quotient_sheaf_bridge.py (Part B); incentre-lattices PR #107
- understood: partly (the lattice F_n and parameter t are not defined in the pack)

### R03  "Contextual compute" cellular sheaf: holonomy obstruction with a certified eigenvalue bracket   (tier C)
- first / last: 1 / 1
- verbatim: "flat `(4,0,2)`, conflicting holonomy `(6,0,0)` with certified $\lambda_{\min} \in [97/1024, 389/4096]$, astro-gated open-star `(2,0,2)`"; fix: "True $\lambda_{\min}(L_{\mathrm{obstruct}}) \approx 0.09478 < 0.2$. *Fix:* Replaced fixed bound with 12-step exact rational `LDL^T` bisection".
- gloss: triples are the inertia (positive, negative, zero eigenvalue counts) of a sheaf Laplacian. Conflicting holonomy removes the kernel, so there is no global section. The smallest eigenvalue is bracketed by exact LDL^T inertia bisection.
- evidence: AUDIT-004
- assessment: routine. A toy sheaf; the bracket [0.094727, 0.094971] contains the stated 0.09478.
- check: bracket arithmetic only (consistent)
- where written: tropical_quotient_sheaf_bridge.py Part C
- understood: partly (the sheaf itself is not specified)

### R04  Omitted-variable "Pythagorean inflation" for adaptive least squares   (tier B)
- first / last: 1 / 1
- verbatim: "Proves exact Pythagorean inflation $\|r_{\mathrm{adapt}}\|^2 = \|r^*\|^2 + e_1^2/\|p_1\|^2$ and Falsifier `#6` iff boundary $0 < \rho_\Phi/\kappa_\perp < 2$"; "clarified *\"minimum output-space norm $\|\Phi\Delta\theta\|_2$\"* and noiseless linear scope".
- gloss: in a noiseless linear model with correlated feature blocks Phi and Psi, the residual of the adapted fit equals the optimal residual plus a squared term e_1^2/||p_1||^2. Here e_1 is the error along the omitted direction p_1. A falsifier fires exactly when the ratio rho_Phi/kappa_perp lies in (0,2).
- evidence: AUDIT-005 VERIFIED, "0 violations on 96 random non-orthonormal correlated (Phi,Psi)"
- assessment: routine (projection geometry). The "iff (0,2)" boundary looks like a standard step-size-type condition, but the symbols are not defined.
- check: not checked
- where written: two_loop_omitted_variable.py
- understood: partly

### R05  Optimal inertia rank R_opt, novel-subspace bound and the trace-slack law   (tier B)
- first / last: 1 / 1
- verbatim: "Portal 1 novel-subspace rank $\operatorname{rank}(\Pi_{W^\perp}P\Pi_{W^\perp}) \ge R_{\mathrm{opt}}$ (`200/200` exact trials), trace-slack sensitivity law $\Delta t^* = \|P\|_F^2/(2t)$ (`1/360` on 3-component `project-asma`)"; "`SEAM-01` (`R_opt` + Portal 1 novel-subspace chain $n_+(\Pi_{W^\perp}(P+Q)\Pi_{W^\perp}) \ge R_{\mathrm{opt}}$) is **CONFIRMED `N2`**"; failure note: "At $\tau=1/1000$, $T\tau = 1/200$ exceeded the exact analytic trace-slack threshold $\Delta t^* = w^2/q = 1/360$ ... ($\tau=1/5000 \implies R_{\mathrm{opt}}=1.5306 > 1$) and above ($\tau=1/1000 \implies 0.8097$ unknown-$Q$ vs `1.9396` known-$Q$ subtracted)". Also "S1↔S2 Rényi-2 entropy bridge, and `SEAM-06` `warp#15` stacked-adapter Gram cert $Q_{\mathrm{stack}}(s)$ eliminating $16\times$ squared Cauchy-Schwarz tax on 4 orthogonal zone adapters."
- gloss: R_opt appears to be a trace-squared over Frobenius-squared ("participation ratio") lower bound on the rank of P. The claim is that the part of P orthogonal to a known subspace W has rank at least R_opt. Perturbing the trace by more than Delta t* = ||P||_F^2/(2t) destroys the bound (R_opt drops below 1). For 4 mutually orthogonal adapters, the stacked Gram certificate avoids the factor 16 = 4^2 that a crude Cauchy-Schwarz bound loses.
- evidence: AUDIT-002 (N2), AUDIT-006/006R; 200/200 exact trials
- assessment: routine linear algebra (participation-ratio rank bounds are classical). The trace-slack law is a first-order expansion. The useful content is the honest failure-and-repair record.
- check: not checked
- where written: optimal_inertia_rank.py
- understood: partly (R_opt's exact definition is not quoted)

### R06  "Maslov-Doob homotopy": Doob h-transform similarity and an accidental lumpability witness   (tier C)
- first / last: 1 / 1
- verbatim: "Exact $\mathbb{Q}[q]$ Maslov–Doob homotopy ($K_q' = D_h^{-1} K_q D_h$ on 32-state coupled system at $q \in \{1/2, 1/4, 1/8, 1/16\}$, `Tr(K^1..4)` match, suboptimal entries $\le q^2$) + accidental single-$q$ lumpability witness $q(1-2q)$ vanishing only at $q=1/2$"; later "5-state **row-normalized Boltzmann Markov** accidental single-$q$ witness (`P_q(1->Y)-P_q(2->Y) = (1-2q)/(2(2q+1))` vanishing only at $q=1/2$)".
- gloss: conjugating a kernel by a positive diagonal matrix D_h (a Doob h-transform) leaves all traces of powers unchanged. A family of chains is lumpable (states 1 and 2 can be merged) only at the single parameter q = 1/2, where the difference of transition probabilities vanishes.
- evidence: AUDIT-008R
- assessment: known (similarity invariance of traces) plus a routine toy witness. "Maslov" is decorative naming.
- check: not checked
- where written: optimal_inertia_rank.py / audit_continuum_probes.py (instrument naming not exact)
- understood: yes (the math); partly (the 32-state system)

### R07  Cubic Bregman Pythagoras and a Fisher-Rao boundary flip   (tier C)
- first / last: 1 / 1
- verbatim: "Exact nonlinear cubic-Bregman Pythagoras ($F(q)=\frac13\sum q_i^3$: $D(p\|p)=0 < 6 = 10-4 < 10 < 46/3 = 10+16/3$) + Fisher–Rao curved tangent boundary ($H_F=\mathrm{diag}(4,4,6,6)$, `alpha=2` flips Euclidean vs Fisher boundary!)"; "genuinely curved Pythagorean cone `[3,4,5] -> [5,12,13]` (`p=[4,5,4]`)".
- gloss: D_F is the Bregman divergence of the convex function F. The chain of numbers illustrates a generalized Pythagorean identity or inequality at specific points. H_F is the Hessian metric at a point.
- evidence: AUDIT-008R; post-audit edits "NOT YET RE-RUN" at cp1
- assessment: routine illustration (generalized Pythagoras for Bregman projections is textbook).
- check: not checked (the points are not given)
- where written: same instrument as R06
- understood: partly

### R08  F_n -> D_n fold: universal rank-1 elastic collapse, trace (6n-2)/n, and D_3/D_4 jamming isotropy   (tier A)
- first / last: 1 / 1 (instrument "fold_sheaf_collapse.py" was planned as Instrument 6; cp2 says all 6 instruments VERIFIED)
- verbatim: "$a(k) = \frac{4k}{2k^2+1}$, $t(k) = \frac{2k^2-1}{2k^2+1}$ satisfies $a^2 + 2t^2 = 2$ identically." / "**Universal Instantaneous Rank-1 Elastic Collapse ($\forall n \ge 3$):** Because $C_n$ (via $\tau^*=(-1,1,\dots,1)$) and $C_4^{\mathrm{nilp}}$ (via $\tau^*=(1,1,-1,-1)$) are uniquely diagonally symmetrizable, rotational locking $M_{\mathrm{rot}}(C)$ has exact rank $n-1$; for EVERY $s \in (0, 1]$, both $q=0$ sheaf Betti numbers drop by $-(n-1)$ to $H^0 = \frac{n(n-1)}{2}+1$, $H^1 = \frac{n(n-3)}{2}+1$, and the macroscopic elastic stiffness tensor $C(s)$ **collapses discontinuously from rank $n$ at $s=0$ to EXACT RANK $1$ (inertia `(1, 0, n(n+1)/2 - 1)`...)**" / "$\operatorname{tr}(S_{\mathrm{cell}}) = 4$ ($n=3$) and $\frac{6n-2}{n}$ ($\forall n \ge 4$, verified exactly for $n=4 \to 11/2$, $n=5 \to 28/5$, $n=6 \to 17/3$, $n=7 \to 40/7$, with $S_{00} = 1/n$)" / "`C4_nilp` cancels every axial component $\sum_i \tau^*_i (b_i)_k^2 = 0$, making $C_{\mathrm{el}}^{\mathrm{nilp}}(1)$ **100% pure shear / zero bulk modulus**" / "$D_3$ (`36` bars, `H0=3`, inertia `(6,0,0)`, `C11=1, C12=C44_voigt=1/2`, Cauchy relation holds, Zener $A=2$); $D_4$ (`96` bars, ... `C11=3/2, C12=C44_voigt=1/2`, Zener **$A(D_4) = 1$ — exact 4D elastic isotropy!**)".
- gloss: a one-parameter "fold" s in [0,1] deforms the bar framework F_n (based on the n-cube) toward the D_n root lattice. C_n and C_4^nilp are two choices of a sign matrix tau* (a Clifford-type structure). For every s > 0 the macroscopic stiffness becomes rank 1, with a single loaded mode. In 3D that is pentamode-like: 5 of 6 modes are floppy. The trace of the cell stiffness at s=1 is (6n-2)/n. Adding all D_n nearest-neighbour ("kissing") contacts jams the network to full rank. Zener anisotropy is A = 2C44/(C11-C12); A = 1 means isotropic.
- evidence: exact rational computation, n = 3..7 for the trace formula; "verified" status via later AUDIT-019 (cp2 lists six VERIFIED instruments)
- assessment: plausible new claim for the collapse statement. "For all n" rests on n <= 7 plus a symmetrizability argument that is only sketched. The jamming numbers agree with known facts. Nearest-neighbour central springs on fcc (= D_3) give the textbook Cauchy solid with A = 2. The 24 roots of D_4 form a spherical 5-design, so a central-force D_4 network is necessarily isotropic (A = 1). These are known geometry, not discoveries. The rational parametrization is a routine rational point on the ellipse a^2 + 2t^2 = 2. "Universal pentamode-class metamaterial" is over-claimed for n != 3.
- check: by hand, a^2 + 2t^2 = (8k^4 + 8k^2 + 2)/(2k^2+1)^2 = 2 (true). The four listed trace values equal (6n-2)/n (true). Zener: D_3 gives 2(1/2)/(1-1/2) = 2, D_4 gives 2(1/2)/(3/2-1/2) = 1 (consistent).
- where written: EXP/synthesis/fold_sheaf_collapse.py (planned "Instrument 6")
- understood: partly (the fold geometry and the "q=0 sheaf" are not defined in the pack)

### R09  Non-linear causality detector (CCM lag-scan) and what failed   (tier B, negative)
- first / last: 1 / 1
- verbatim: "Learned empirically that `h0_persistence_entropy` does NOT invert circle vs white noise (`0.74 < 0.99`), though it ranks bimodal clusters lowest (`0.65`)." / "Learned that 3-frequency line-spectrum signals legitimately share Koopman operators after phase randomization; switched to chaotic broadband Rössler ODE" / "`np.diff(n=2)` + 1-step Koopman innovation (`task-193`): killed uncoupled Rössler (`z_mean=+0.39/+0.13/-0.64`) ... but double-differencing amplified 5% white sensor noise, dropping coupled Rössler to `z_mean=+2.35..+3.88`" / "**Current promising approach (`task-211`):** Theiler-excluded $k$-NN local sheaf cross-mapping (Sugihara CCM on degree-3 detrended, SVD-whitened delay manifolds) with lag scan $\Delta \in [-16, +16]$ and matched max-over-lags far-shift surrogates."
- gloss: the goal is a detector of coupling between two time series that does not fire on independent trending series (polynomial drifts, Brownian motion, AR(1) with coefficient 0.97). H0 persistence entropy (zero-dimensional persistent homology) failed to separate a circle from white noise. Phase randomization does not destroy shared linear (Koopman) structure of line spectra. Second differencing removes drift but amplifies noise. The final candidate is convergent cross-mapping with Theiler exclusion and lag scanning. SVD whitening makes distances invariant under GL(d) changes of delay coordinates.
- evidence: background tasks task-193 and task-211 (the task-211 result is never reported)
- assessment: known methods (CCM, Theiler window, surrogate testing). The negative findings are honest and useful. Not new.
- check: not checked
- where written: audit_continuum_probes.py (AUDIT-007/007R)
- understood: yes

### R10  soko cost-partitioning restriction and soko kernel defects   (tier C)
- first / last: 2 / 2
- verbatim: "`soko_mcp/formal_kernel.py` (`proof_mode='cost_partitioned_quotients'`, lines 1689–1696) explicitly **forbids negative action weights** (`if wf < 0: REJECTED_NEGATIVE_PARTITION_WEIGHT`), limiting it strictly to **non-negative** cost partitioning ($\sum_m w_m \le c, w_m \ge 0$)." / "`certify_formal_lower_bound` accepts negative `claimed_lower_bound=-5` (`PROVEN -5`)" / "`triage_formal_portfolio` accepts `bool` bounds (`proven_floor: True` → `1`)".
- gloss: the external solver allows only non-negative cost partitions, which R01's peeling generalizes. Separately, its certifier marks a vacuous negative lower bound as PROVEN and accepts Python booleans as integers.
- evidence: code reading
- assessment: concrete software findings; minor
- check: not checked
- where written: EXP/symbiosis/soko/SOKO_SYMBIOSIS_REPORT.md (planned)
- understood: yes

### R11  Effective resistance vs. distance on Sokoban push graphs (planned instrument)   (tier C)
- first / last: 2 / 2
- verbatim: "Exact Laplacian Schur-complement Effective Resistance $R_{\mathrm{eff}}(s_0, g)$ on the reversible undirected core vs. directed irreversible push graph of real `soko` rooms (`I-10`, `II-8`, `III-3`) — proving exact $R_{\mathrm{eff}} \le d^*_{\mathrm{undir}} \le d^*_{\mathrm{dir}}$"; "testing whether linear Gram rank / novel-subspace independence predicts tropical peeling gain vs. nonlinear tropical synergy".
- gloss: with unit resistances, effective resistance is at most the shortest-path length. Undirected distance is at most directed distance. So R_eff is a (weak) lower bound.
- evidence: none (plan)
- assessment: known inequality; no results reported
- check: not checked
- where written: planned soko_schur_gram_and_reverse_bridge.py
- understood: yes

### R12  Math-answer grader and expression-evaluator bugs in two external labs' evaluation code   (tier B, measurement/refutation)
- first / last: 3 / 3
- verbatim: "`evals/grading/math_normalize.py:63`: `normalize_answer(\"01/2\")` returns `\"01/2\"` vs. **`\"\\frac{1}{2}\"`** under `-O`." / "`Z-01` ... `_str_is_int` rounds within `1e-7`, `_str_to_int` truncates via `int(float(x))` $\implies$ `grade_answer(\"1,999.99999999\", \"1999\") == True` while `grade_answer(\"1,999.99999999\", \"2000\") == False`!" / "`Z-06`: `grade_answer(\"\", \"$\") == True`." / "`T-W02` (`expr_eval.py:147-148`): Unary `Minus` returns `+a` unchanged $\implies$ `-1 == 1 -> \"1\"`, `-5 > 2 -> \"1\"`." / "`T-W03` ... `4'sb1111 > 4'sb0000` (`-1 > 0`) `-> \"1\"`, and `4'sb1111 == 8'sb11111111` (`-1 == -1`) `-> \"0\"`."
- gloss: the grader treats 1999.99999999 as the integer 1999 (truncation after a tolerance check), so the answer "1999" is marked right and "2000" wrong. An empty answer matches "$". A Verilog-style expression evaluator ignores unary minus and the signed flag.
- evidence: live reproduction by the agent's tomography script; aletheia mutation counts (15/31 killed on the external verifier modules)
- assessment: concrete, cheaply reproducible software findings. Real value for evaluation hygiene; not mathematics.
- check: not checked (external code)
- where written: symbiosis/round3/tencent-zai-formal/TENCENT_ZAI_SYMBIOSIS_REPORT.md
- understood: yes

### R13  Observer-sheaf "atlas dichotomy" and the Ramanujan/PGL(2) q-series engine   (tier C)
- first / last: 4 / 5
- verbatim: "exact $\mathbb{Q}$ 3-term Čech–Hodge–Farkas atlas dichotomy (8-triangle horizon ribbon $S^1\times I$, multi-chart 1-cochain peeling `4 > 0`, Atlas D $\ell_2$-vs-$\ell_\infty$ separation `15/11 > 1` + Schur $R_{\mathrm{eff}}$ parity, $\mathrm{Aff}^+(1,\mathbb{Q})/PGL(2,\mathbb{Q})$ equalizer tower, finite Lawvere–Gödel `SF-04` trap" / "unified $PGL(2,\mathbb{Q}[[q]]) \leftrightarrow$ Schur-tridiagonal engine for Rogers–Ramanujan $R(q)$, Cubic $C(q)$, Göllnitz–Gordon $S(q)$ (`3`-way exact `G, H` mod $q^{36}$, linear $O(q^N)$ vs quadratic $O(q^{N(N+1)/2})$ lock-in, ... quintic/Klein syzygy $\to$ exact BigInt $j(\tau)$, Baxter $z^2-11z-1$) ... and exact $\mathbb{Q}((\epsilon))$ Shift-Anomaly Theorem ($\frac{1}{k+1}$) + 4-net Regulator Equalizer ($\zeta(-k)$)"; also "`coordinate_free_obstruction_lens.py` (`11/11` R5, live `RPC-Bench` exact $\mathbb{Q}$ Schur Plücker commutator & Hodge-1 $\kappa_{H^1}=1/3$)".
- gloss: the second item is a continued-fraction (tridiagonal Schur complement) evaluation of the Rogers-Ramanujan, cubic and Gollnitz-Gordon continued fractions as power series. Convergents agree with the limit to O(q^N), and consecutive convergents agree to the quadratic order q^{N(N+1)/2}. z^2 - 11z - 1 is the classical icosahedral relation behind 1/R^5 - 11 - R^5. The first item is a toy sheaf on a triangulated annulus.
- evidence: AUDIT-043 and AUDIT-046 VERIFIED (N1)
- assessment: known mathematics re-implemented exactly (Ramanujan identities, zeta values at negative integers via a regularization shift). The "atlas dichotomy" is not interpretable from the text.
- check: not checked
- where written: symbiosis/round3/hawking-bridge/observer_sheaf_mdr/; symbiosis/round4/ramanujan-pgl2-mellin/
- understood: partly (q-series part); no (observer-sheaf, kappa_{H^1}=1/3)

### R14  Re-verification of a de Bruijn-Newman candidate audit's arithmetic and its trust boundary   (tier B)
- first / last: 4 / 5
- verbatim: "`t0 = 129/800`, `y0^2 = 87677/2500000`, `t0 + y0^2/2 = 893927/5000000 = 0.1787854`, `y0^2 - 0.1809^2 = 234599/10^8 > 0`" ; "exact margin `350479773/2 > 0`" ; "**`J-04` (Documented External Analytic Trust Boundary — Confirmed Verbatim):** Even with `443/443` seal + FLINT/Arb replays, `dbn-audit` transparently leaves 3 prose-only analytic imports outside machine verification (`B_t != 0` on `R`, `t>0 -> t=0` dominated-convergence limit of Lemma 8.4/Thm 1.3, and Dini upper-derivative derivation) plus exact Platt–Trudgian `3_000_175_332_800` height" ; "**`J-01` ... `verify_triangle_y_dini_logs.py`** ... under `aletheia mutate` against self-run only **`5/20 = 25.0%`** are killed".
- gloss: an external repository claims the bound Lambda <= t0 + y0^2/2 = 0.1787854 for the de Bruijn-Newman constant Lambda, using the Polymath15 Theorem 1.2 criterion. The agent re-did the exact rational arithmetic of the parameters. It also confirmed that three analytic steps rely on prose rather than machine checks, and that the thinnest numeric gate (slack about 1.39e-6) has a weakly tested log parser.
- evidence: exact rational replay; aletheia mutation runs; AUDIT-049 VERIFIED
- assessment: routine re-verification. It is valuable as a referee note: the headline bound depends on three unformalized analytic imports and on a thin-slack interval computation whose log parser is poorly tested. The agent did not audit the analysis itself.
- check: recomputed t0 + y0^2/2 = 893927/5000000 and y0^2 - 0.1809^2 = 234599/10^8 (both correct)
- where written: symbiosis/round4/judegomila-zeta-dbn/ (hardened_dini_and_r5_mutator.py, report)
- understood: yes (arithmetic and trust boundary); not assessed (the analysis)

### R15  LLM neuron/weight statistics (Qwen3.5-0.8B, Gemma 4 E4B, Pythia) and their later concessions   (tier B, with retractions)
- first / last: 5 / 11 (concessions at cp11)
- verbatim: "`64+64=128` causal anti-repetition math-rescue neurons (`579` rescues / `5` losses on `1,152` problems, exact McNemar $p < 10^{-150}$) enrich massively on **`Adjacent brackets: }( )( )*(`** in BOTH layers: L15 `16/64` vs `77/3584` (`11.63×`, exact hypergeom $p < 10^{-13}$ ...), L19 `4/64` vs `11/3584` (`20.36×`, $p < 10^{-4}$)" / "`21/21` consecutive middle layers (`L02..L22`) have strictly higher dark-neuron shadow ... (exact sign test $p = 1/1{,}048{,}576$)" / "**`Layer 10`** (which alone carries `60/67 = 89.55%` of `ffn_down` clipping KL damage ...) is **`#1 / 42` in outgoing circuit fan-out (`mean_out = 0.23511`, `#2` = `L09` `0.23208`)**" / "Pure-$\mathbb{Q}$ proof that skewed independent activations (`p1=1, p2=17/20`) inflate raw sign agreement to `17/20 = 85%` ... while margin-centered $\Delta_{\mathrm{lin}} = A - [p_1 p_2 + (1-p_1)(1-p_2)] = 0$ and Cohen's $\kappa = 0$" / "Fixed `15/16` vs `0/48` (`0` prompt leaks, exact Fisher $p = 1/9{,}969{,}937{,}491{,}420$ ...), preregistered OOD `16/16` vs `0/48` ($p = 1/488{,}526{,}937{,}079{,}580 < 10^{-14}$)".
- gloss: neurons whose ablation changes math answers are over-represented among neurons labelled "adjacent brackets". The fold enrichment is (16/64)/(77/3584). The sign-agreement point: if one variable is always positive and the other positive 85% of the time, raw sign agreement is 85% even under independence. Chance-corrected measures (Cohen's kappa) are 0, so raw agreement of 83-87% seen in other models is not evidence of shared lineage.
- evidence: exact hypergeometric/Fisher/sign tests; seeded permutation null
- assessment: concrete measurements. The sign-agreement confounder is a known point (chance correction) applied correctly. At cp11 the agent itself conceded: "`N1` ... **`CONCEDE / NARROW`** — free parameter set to observed rate, arithmetic consistency only"; N3 kurtosis "vanishes when matched on $|u^\top W_0|$"; N6 "L10 beats L9 by `3101/237659 = 1.3048%` ... Demote to exploratory lead"; N7 "honest all-layer count is **`21/24`**, exact two-sided $p = 2325/8388608$". So 21/21 was cherry-picked layers. The enrichment and the goalkeeper Fisher results stand.
- check: fold enrichments 11.636 and 20.364 (correct); Fisher p: C(64,15)/16 = 9,969,937,491,420 (correct), C(64,16) = 488,526,937,079,580 (correct), Bonferroni-6 = 1/1,661,656,248,570 (correct); sign test 21/24 two-sided = 2325/8388608 (correct)
- where written: studies/expedition-neuron-homology-unlock/ (siliquant PR #24); SILIQUANT_PR24_AUDIT059_RULINGS.md
- understood: yes

### R16  OpenResearch Intelligence Index: weight-sensitivity polytope, cost extrapolation, non-identifiability   (tier B)
- first / last: 6 / 6
- verbatim: "`Opus 5.5` is `#1` iff `w_S < (1183 w_P + 1261 w_L)/500` (approx `w_S < 0.703`), else `GPT-6 Astra` takes `#1`" / "`Fable 5.1*` (`74/87` = `13` missing attempts) has denominator-`18`/`120` fractional Science score (`41/120 = 0.3417` ...) AND its headline cost `$1,738.7` is extrapolated to `87` attempts (`60*23.30 + 18*13.36 + 9*11.15 = 1738.83`), NOT actual 74-attempt spend!" / "because `Claude Code` runs ONLY Anthropic (`2`), `Codex` runs ONLY OpenAI (`2`), and `OpenCode` runs ONLY the remaining 4 labs, the bipartite graph has **`3` disconnected components** (`rank(X) = 8`, `dim ker(X) = 3` ...), proving **NO cross-provider model comparison is algebraically identifiable** without `>= 2` cross-harness bridge evaluations".
- gloss: the composite score is 0.4 Science + 0.4 PostTraining + 0.2 Literature. Comparing the top two models' sub-scores gives the exact half-space in weight space where the first ranks first. One model's cost was scaled up to the full 87 attempts. In an additive model "score = model effect + harness effect", each harness is used by only one provider group. Model effects can then be compared only within a group: there is one free gauge per connected component, 3 in all.
- evidence: exact rational recomputation from the site's JS arrays
- assessment: routine but correct and useful forensics. The identifiability point is elementary: provider and harness are perfectly confounded. "approx 0.703" is the extreme case w_L = 0; with w_P = w_L the boundary is about 0.71.
- check: Opus composite = 7729/12500 = 0.61832 (correct); sub-score differences are (-1/20, 1183/10000, 1261/10000), giving exactly the stated half-space (correct); Fable cost 173883/100 = 1738.83 (correct). dim ker X = 11 - 8 = 3 by inspection (correct).
- where written: openresearch_index_oracle.py (AUDIT-069/069R)
- understood: yes

### R17  CES survey weighting: extremal design effect, Meng paradox, raking Simpson example   (tier B)
- first / last: 7 / 7
- verbatim: "Extremal $\mathrm{DEFF}_{\max}(w_{\min}, w_{\max}) = w_{\min} + w_{\max} - w_{\min} w_{\max}$ gives worst-case `DEFF = 20` (`n_eff/n = 1/20 = 5%` in 2012!) ... Concrete small-domain witness (`n=50`, `2` weights at `15`, `48` at `5/12`, exact mean `1`): exact `DEFF = 55/6 ≈ 9.1667`, `n_eff = 60/11 ≈ 5.45`" / "exact $\Delta \mathrm{MSE} = \frac{\sigma_Y^2}{n}(\mathrm{DEFF}(w) - 1) > 0$" / "$f = 1/100$, $\rho_{R,Y} = -1/200 \implies n_{\mathrm{eff}}^{\mathrm{Meng}} = \frac{f}{1-f}\frac{1}{\rho^2} = \mathbf{40000/99 = 404.\overline{04}}$" / "exact national-raking-vs-state Simpson worsening (`S1: -2/25 -> -1/5`, `S2: +2/25 -> +1/5` while national demographic bias drops `3/10 -> 0/1`)" / "exact `|error| > 20` tail-flow conservation (`357 - 106 + 108 = 359`)".
- gloss: weights are normalized to mean 1 and lie in [w_min, w_max]. By the Bhatia-Davis variance bound, E[w^2] <= w_min + w_max - w_min w_max, and Kish's design effect DEFF = n sum w^2/(sum w)^2 is at most that. So a cap of 20 allows the effective sample size to fall to 5% of n. If raking variables are orthogonal to the outcome, the bias is unchanged and the variance grows by DEFF - 1. Meng's identity: a tiny correlation between response and outcome makes a 1% sample worth about 404 random draws. Raking to national targets can remove national bias while worsening every state.
- evidence: exact rational oracle
- assessment: known results (Kish, Bhatia-Davis, Meng 2018) applied correctly to a specific study. The Delta MSE formula is the usual Kish approximation, not "exact" in general.
- check: DEFF = 55/6, n_eff = 60/11, mean = 1 (correct); Meng = 40000/99 (correct); 357 - 106 + 108 = 359 (correct)
- where written: symbiosis/round9/arm1-jdpru/ (jdpru_epistemic_weighting_oracle.py)
- understood: yes

### R18  Qur'anic corpus: ring composition falsified, boundary inclusio inconclusive, lexicon shuffle tests   (tier B, largely negative)
- first / last: 8 / 10
- verbatim: "`49,968` root-tagged morphemes across `114` surahs ... **`1,642` unique roots** folding into **`4,657` unique `(ROOT, LEM)` lexical realizations** (`4657/1642 ≈ 2.8362` lemmas/root!)" / "**Literal Pointwise Mirror Ring (`i` vs `L-1-i`):** `1613/40796 = 0.03954` **BELOW** non-ring forward shift (`1651/40699 = 0.04057`) AND **BELOW** permuted-verse null (`3369/80819 = 0.04169`) -> **HONESTLY FALSIFIED as a global pointwise rule!**" / "Post-hoc boundary *inclusio*: **ALL `6/6` Qur'an tests FAIL Holm-Bonferroni at `B = 250`** (`odd_strip10: 42/251 = 0.167331`, ...) AND fail to separate from *Kalīla* natural framed chapters (`p = 0.0249`) -> honestly reported as **`EXPLORATORY_INCONCLUSIVE_NOT_SEPARATED`**." / "Pillar 3 pooled cross-lemma vs same-lemma gap: Sahih `+0.334907` (`p = 1/251`), Pickthall `+0.273432` (`p = 1/251`); per-root Holm-Bonferroni passes **`11/12` Sahih** (`wzn: False`) and **`10/12` Pickthall**" / "For $M = 12$ tests under Holm-Bonferroni at $\alpha = 1/20$, $B = 200$ yields minimum possible adjusted $p = 12/201 = 0.0597 > 0.05$ ... Using **$B = 250$** gives $12/251 = 0.047809 \le 0.05$."
- gloss: the claim that verse i mirrors verse L-1-i (root sharing) is below both controls, so it is rejected as a general rule. The first-10% vs last-10% "inclusio" excess does not survive multiple-testing correction. Within a root, English translations use the same word for the same lemma more than across lemmas (pooled gap positive, best possible permutation p = 1/(B+1)). The B = 250 choice is the minimum number of shuffles needed for Holm's smallest adjusted p, 12/(B+1), to fall below 0.05.
- evidence: exact counts; B = 250 permutation tests; AUDIT-096R VERIFIED; PREREGISTERED_HYPOTHESES.md
- assessment: concrete computations with honest negative outcomes. The positive lexicon result is a modest, expected effect (translators are consistent within a lemma). The B = 250 reasoning is correct elementary statistics.
- check: ratios 2.8362, 0.03954, 0.04057, 0.04169 (correct); Holm minimum 12/201 = 0.0597 and 12/251 = 0.0478 (correct)
- where written: bayt-al-hikma (arabic-continuum/, arabic-lexicon/), PR #1 merged
- understood: yes

### R19  E8 lattice quantizer vs "Code.centre", roofline ceilings, historical numeric demos   (tier C)
- first / last: 10 / 10
- verbatim: "Verified `48/48` (`100.0%`) exact squared-distance match against independent brute-force $E_8$ oracle (exact 2-choice-per-coordinate theorem: $2^8=256$ candidates/coset -> `88.5ms` total!)" / "`siliquant#16` `Code.centre` (`[5,5,5,5,4,4,4,4]/16`, $\|c\|_2 \approx 0.8004$ steps) causes **`25/64 = 0.390625`** step$^2$ floor error per zero block (**`1575/64 = 24.609375`** across 63 zero blocks) vs. **`0/1`** for zero-preserving $E_8$." / "`ZBG128:b560s16` (`4.5` bpw): `23/32 = 71.875%` HBM IO cut vs `FP16`, `16/15 = 1.066667×` vs `Q4_K_M`" / "`persist/` MST weights on $W_{\text{tree}}$ vs. $W_{\text{redundant}}$ are **identical (`[5,5,5,5,5]`)** ..., while Kirchhoff $R_{\text{eff}}$ separates them `3.22×` (`3/5 = 0.600000` vs. `61/327 = 0.186544`)" / "al-Bīrūnī cancellation: exact **`21/1`** amplification ratio" / "al-Kāshī contraction: exact `2/1 -> 1/128` at $L = 1/2$ vs. divergent `2/1 -> 6561/128` at $L = 3/2$."
- gloss: E8 = D8 ∪ (D8 + 1/2·1). The nearest E8 point to x is found by rounding each coordinate to one of two candidates within each coset (Conway-Sloane). A quantizer that maps the zero block to a non-zero "centre" incurs a constant error on all-zero blocks. Bandwidth ceilings are bytes per weight relative to FP16 (16 bits) and to Q4_K_M (about 4.8 bits). Minimum spanning trees ignore parallel redundancy, while effective resistance sees it. The al-Kashi figures are 2·L^8 for L = 1/2 and L = 3/2 (8 contraction steps).
- evidence: brute-force oracle; analytic roofline ("`measured_kernel_tok_s_present: false`")
- assessment: known (Conway-Sloane decoder); routine arithmetic. Not explained: ||c||^2 = 41/64 while the stated floor error is 25/64, so the error is evidently measured to some other decoded point.
- check: by hand, ||c|| = sqrt(41/64) = 0.8004 (matches); 63 · 25/64 = 1575/64; 1 - 4.5/16 = 23/32; 4.8/4.5 = 16/15; 1 - 4.47/16 = 1153/1600; 2(1/2)^8 = 1/128; 2(3/2)^8 = 6561/128 (all consistent)
- where written: symbiosis/stream/track-s6-siliquant/ (siliquant_bridge_oracle.py), AUDIT-103R2
- understood: partly (the 25/64 floor error)

### R20  Z2 sign-flip conservation no-go for gated MLPs (Falcon-H1 Tiny "weight lean")   (tier A)
- first / last: 11 / 12
- verbatim: "`Falcon-H1-Tiny-R-0.6B` & `pre-GRPO`: **IDENTICAL** across all `44/44` layers (`70,500 / 90,112 = 78.24%`, every layer $> 50\%$, U-shaped `89.9%` L1 -> `67.3%` L17 -> `85.7%` L38, layer sign-test $p = 2^{-43}$), WHILE `up_rowsum = 45,101 / 90,112 = 50.05%` and `down_colsum = 45,419 / 90,112 = 50.40%` stay at exact chance!" / "All `5/5` SmolLM2 & Qwen3.5 gated controls sit at `49.85%–50.10%`" / "Proved exact `0/1` $\mathbb{Z}_2$ equivariance under $(W_u, W_d) \mapsto (D W_u, W_d D)$ for: SwiGLU forward/loss, exact gradients, **separate AND fused `gate_up_proj` Muon Newton–Schulz odd polynomials** ($S = \mathrm{diag}(I_h, D)$ orthogonal $\implies (SG)^\top(SG)=G^\top G$), **Learnable Multipliers including shared `gate`/`up` row multipliers**, and **RMSNorm on $h$**." / "**Consequence:** None of Falcon-H1-Tiny's publicized optimizer/LRM/data/GRPO choices can break $\mathbb{Z}_2$ from independent symmetric init. Proved 3 exact breaking witnesses (`B1` LayerNorm centering on $h$, `B2` asymmetric hidden penalty $-\alpha\sum h_i$, `B3` correlated init $W_u^{(0)}=W_g^{(0)}$ preserving `up_rowsum = 50%` orthogonal-invariant signature)".
- gloss: in a SwiGLU block y = W_d (silu(W_g x) ⊙ W_u x), flipping the sign of row i of W_u (up) and column i of W_d (down) leaves the function unchanged. D is a diagonal ±1 matrix. If initialization is symmetric under these flips and every training ingredient (gradients, Muon's odd-polynomial orthogonalization, per-row learnable multipliers, RMSNorm) commutes with them, then the training distribution stays flip-symmetric. Any statistic that changes sign under the flip (the "lean": fraction of hidden units where up and gate rows lean one way) must then sit at 50% in expectation. Observed 78% in both checkpoints, while the controls sit at 50%, means something outside the listed ingredients broke the symmetry. Three mechanisms that do break it are exhibited: LayerNorm centring, a linear hidden penalty, correlated init of W_u and W_g.
- evidence: exact algebra in gated_mlp_lean_oracle.py ("exact 0/1 residuals"); weight counts from released checkpoints; AUDIT-106R VERIFIED
- assessment: plausible new claim and a sharp, falsifiable idea. The symmetry argument is standard in form (permutation and sign symmetries of networks), but its application here is concrete. Caveat: it constrains the distribution, not a single run. For a single run, each layer's lean would be about Binomial(m, 1/2), so 78% over 2048-unit layers is far outside that. The statistic's exact definition (the gate-up relation) is not quoted in the pack. The three "zero-text weight checks" handed to a collaborator were never reported back.
- check: 70500/90112 = 0.78236 (correct). Algebra not checked.
- where written: EXP/symbiosis/stream/track-s9-gated-mlp-lean/; siliquant PR #31 (branch studies/audit106r-gated-mlp-z2-conservation); note on siliquant PR #24
- understood: partly (the symmetry argument yes; the exact definition of "weight lean" no)

### R21  Two-bar "fibral rigidity" box: exact Sylvester inertia and a refuted docstring   (tier B, refutation)
- first / last: 13 / 13
- verbatim: "Corner `(7/10, 9/10)` (on-line tension): exact $x^* = -1/8$, $H = \operatorname{diag}(160/63, 32/63) \succ 0$" / "Off-line stress-free corners & neighbor ($e_1 = e_2 = 0$, $H = \frac{1}{L_1} u_1 u_1^\top + \frac{1}{L_2} u_2 u_2^\top$, $\operatorname{tr}(H) = \frac{1}{L_1}+\frac{1}{L_2}$, $\det(H) = \frac{4 (y^*)^2}{L_1^3 L_2^3} > 0$, exact Sylvester lower bound $\lambda_{\min} > \det(H)/\operatorname{tr}(H)$)" / "`(7/10, 3/2)`: ... $\operatorname{tr} = 44/21$, $\det = 64/105$, $\det/\operatorname{tr} = 16/55$" / "Neighbor `(9/10, 6/5)`: ... $\det/\operatorname{tr} = 80155/489888 \approx 0.163619$" / "`length_box.py:11` states *\"On the pin line, the only root of the axial force for (0.9, 1.1) is the point where both extensions are zero\"*, whereas exact algebraic solution of all 3 open intervals ... proves **TWO** on-line roots exist ... 1. $x = -1/10 \in (-1, 1)$: $e_1 = e_2 = 0$, $H_{yy} = 0$ (degenerate, not PD). 2. $x = -109/100 < -1$: compressed bar 1, tensioned bar 2, exact $H_{yy} = -2000/209 \approx -9.569378 < 0$ (unstable saddle)."
- gloss: two elastic bars of rest lengths (L1, L2) are pinned at fixed points and joined at a free node (x, y). H is the Hessian of the elastic energy. For a 2x2 positive-definite matrix, lambda_min = det/lambda_max >= det/tr. On the pin line there are two equilibria: the stress-free one (degenerate) and a compressed/tensioned saddle. The repository text said there was only one; its own certificate JSON says 2.
- evidence: exact rational recomputation, independent of the repository code
- assessment: concrete correction of an external docstring, plus routine inertia certificates; useful
- check: det/tr ratios 16/55 and 80155/489888 recomputed (correct). The det/tr <= lambda_min bound is valid for 2x2 PD matrices.
- where written: review for fibral-rigidity PR #5 (FCA17_19_SPECTRAL2_FIBRAL3_REVIEWS.md / reviews dir)
- understood: yes (the model geometry is inferred, not given)

### R22  weft-loom#42 re-analysis: mediation, not Simpson's paradox   (tier B, retraction)
- first / last: 14 / 15
- verbatim: "Replace \"Simpson's paradox\" framing with **post-treatment mediation via open-reasoning escapes + compute-budget crossover**, explicitly proving `D >= C` in both strata (`56/86 - 44/67 = -16/2881` no-escape; `13/14 - 1 = -1/14` after-escape; `-2/25` overall), pinning `@[account]`'s `66`-instance observed principal stratum (`44/66` vs `43/66`, `3 vs 2`, `p = 1/2`)" / "Shared both-readable R1-fail -> R2 $\ell_1$: Tier S `n=45` (`30/45` vs `30/45`, `2/3` each, strict `3 vs 4`, `p = 99/128 = 0.7734`) ... Tier M `n=69` (`29/69 = 42.0%` vs `21/69 = 30.4%`, strict `13 vs 6`, `p = 10949/131072 = 0.0835`)" / "Unbounded 4-round `D > C` (`11 vs 3`): exact one-sided `235/8192 = 0.02869`, exact two-sided `235/4096 = 0.05737`."
- gloss: arms C and D. The differences are D minus C within strata ("no escape", "after escape") and overall, and all have the same sign, so there is no Simpson reversal. The agent therefore dropped that label. The paired discordant-count sign tests use exact binomial(n, 1/2) tails.
- evidence: exact binomial arithmetic; VERIFIED (#904)
- assessment: routine, correct. The p-values for 3-vs-4 and 13-vs-6 are one-sided upper tails (P(X >= 3 of 7) = 99/128; P(X >= 13 of 19) = 10949/131072). Only the 11-vs-3 case is labelled one-/two-sided.
- check: 56/86 - 44/67 = -16/2881 (correct); 235/8192, 235/4096, 10949/131072 (one-sided) and 99/128 (one-sided) reproduced
- where written: weft-loom studies/expedition-repair-simpson-and-null-law/ (probe_s1_repair_signal_two_channel.py, README.md); PR_WEFT_LOOM_42_UPDATE_NOTE.md
- understood: yes

### R23  Cost-partitioned coupled quotient LP and its Farkas dual for multi-hero puzzle rooms   (tier B)
- first / last: 16 / 17
- verbatim (formulation): "**Primal LP:** $\max \sum_{m=1}^M h_m(s_{0,m})$ s.t. $h_m(g)=0\ (\forall g\in G_m)$, $h_m(u)-h_m(v) \le w_{m,a}\ (\forall (u,v,a)\in E_m)$, $\sum_{m=1}^M w_{m,a} \le 1\ (\forall a\in\mathcal{A})$, $w_{m,a}\ge 0$." / "**Exact Farkas Dual LP:** $\min \sum_{a \in \mathcal{A}} \lambda_a$ s.t. unit $s_{0,m} \to G_m$ flow conservation in every $Q_m$ ($y_{m,e}\ge 0$) and $\sum_{e\in E_m(a)} y_{m,e} \le \lambda_a$ ($\forall m, a$)." / "$H(s) = \sum_{m=1}^M h_m(\pi_m(s))$ is **globally 1-step consistent** ($H(s) - H(s') \le 1$) and $d^*(s_0) \ge \lceil \sum_m h_m(s_{0,m}) \rceil$ (by exact rational ceiling consistency `x - y <= 1 -> ceil(x) - ceil(y) <= 1`)."
- verbatim (results): "**`III-14`** ... Prior best root `h_vault=21` ... $\to$ **Track S20e `24`** (... **`+3` / `+14.3%`**; `296` concrete edges checked, `0` violations; residual gap `20` to floor `44`, `24` to route `48`)" ; "**`III-20`** ... Prior `soko#53` C2 `h_OC = ceil(14/5) = 3` $\to$ **Track S20e `9`** (... **`+6` / `3.00×`** ... residual gap `68` to floor `77`)" ; "**`III-21`** ... Prior `soko#53` C2 `h_OC = 21` $\to$ **Track S20e `30`** (... **`+9` / `+42.9%`** ... residual gap `240` to floor `270`, `286` to route `316`)"; deadlocks: "`III-14`: `43`-state closed cut-set ($d^*=+\infty$) under Bard `5×5` rigid-aura $y_1=y_2$ coupling vs **both** 1-crate projections finite (`dist=8` on `56` states & `dist=8` on `65` states)"; "`III-20`: `5`-state closed cut-set ... plus exact `9`-step Priest-escort restoration witness **`ARDARDLAR`**"; "**Negative `must_fail` Control (`III-21_naive_unpartitioned_l1_sum`):** Root `48`, **`22` Bellman violations**, **`max_1step_drop = 9`** — cleanly falsified."
- gloss: each concrete move belongs to one action class a. The unit cost of that class is split among the M abstractions (weights w_{m,a} summing to at most 1). Each abstraction's potential h_m must be consistent under its share of the cost. The sum of potentials is then an admissible, consistent heuristic, and LP duality (multi-commodity flow) certifies optimality of the partition. Closed cut-sets (no exit edge, no goal) prove dead ends that single-entity projections miss. Summing per-entity distances without partitioning is inadmissible (22 edges where it drops by more than 1).
- evidence: exact strong duality "primal == dual" in Q; "`0` Bellman Violations across `1,151` Concrete Transitions"; 150/150 mutation kill
- assessment: the formulation is the standard optimal cost-partitioning LP (known in the heuristic-search literature). The numbers are new computations. Important referee point: the certified bounds (24, 9, 30) are far below the "Frontier lower" bounds already quoted for the same rooms (44, 77, 270). They improve only on the 1-hero additive baselines (21, 3, 21). The earlier promise to "dramatically lift the exact certified root bound above `21`" is met only in this weak sense. The residual-gap diagnosis ("fractional dual-flow witness showing WHY 2-box/3-box relaxations still allow ghost multi-crate sharing") was announced but never reported.
- check: the ceiling-consistency step is true (x - y <= 1 implies ceil(x) - ceil(y) <= 1). Room numbers not checked.
- where written: track-s20e-sokoban-coupled-farkas-obstructions/ (sokoban_farkas_oracle.py, sokoban_farkas_audit.py)
- understood: yes (formulation); partly (the room mechanics)

### R24  Leonardo codices suite: lunes, Rayleigh-Lamb resonances, arch friction, branching   (tier B)
- first / last: 18 / 18
- verbatim: "Exact pure-$\mathbb{Q}$ Rayleigh–Lamb $\omega_l^2(\tau) = \sigma l(l-1)(l+1)(l+2)/((l+1)\tau+l)$ for $l=2..12$; unique vacuum resonance **`l = 7, k = 6`** (`432/12 = 36 = 6^2`) and non-resonance for $l \in \{3,4,5,6\}$; all `6` exact positive rational resonances $\tau_{l,k}$ for $3 \le l \le 10$ solved & back-substituted (`(5,4): 10/9`, `(6,5): 2/7`, `(8,8): 46/27`, `(9,9): 23/60`, `(10,10): 2/77`, `(10,11): 10/7`)" / "Bareiss Hurwitz determinants ($\Delta_3(10) = 4 > 0$, $\Delta_3(41/4) = 0$ with exact pure-imaginary pair $\omega_H^2 = 5/2$, $\Delta_3(11) = -12 < 0$), and exact $4\times 4$ symmetric Hermite–Sylvester congruence inertia **`(4,0,0) -> (2,0,2) -> (2,2,0)`**" / "exact `f_n = [3, 3, 7/5, 7/5] > 0`, `f_t = [1, 1, -1/5, -1/5]`, sharp **`mu_min = 1/3`**" / "Generalized variational exponent $\alpha^*(p, q, m) = (p+q)/m$ (`Leonardo = 2`, `Murray = 3`, `Turbulent = 7/3`); exact pure-$\mathbb{Z}$ cubic Poiseuille dissipation dominance **`54 < 64` (exact gap `10`)**" / "(`R_eff = 15` naive $\alpha=2$ uniform pipe vs `R_eff = 4` Sopp–Valbuena conduit widening = **`15/4 = 3.75×` conductance gain**" / "All `5` squarable lunes (`2:1, 3:1, 3:2, 5:1, 5:3`) ... exact Galois obstructions for **`4:1`** (`4x^3 - 2x - 1`, RRT + irreducible mod `5`) and **`7:1`** (`y^6 - 10y^5 + 37y^4 - 62y^3 + 46y^2 - 12y - 6`, exact Rabin irreducibility mod `17`)" / "BOTH `(5, 1)` and `(5, 3)` have exact rational Ferrari cubic resolvent root **`t_0 = 1/8`**" / "discrete Galileo $k^2$ (`0` curvature det for `N=3..6`) vs Leonardo $2^k - 1$ breaking collinearity strictly at **`N = 3`** with exact determinants **`['4', '8', '16', '32']`**".
- gloss: Lamb's frequency for shape mode l of a drop or bubble, with tau the inner/outer density ratio (tau = 0 is an empty bubble). A "resonance" (l, k) means omega_l = k omega_2. At tau = 0 the ratio omega_l^2/omega_2^2 = (l-1)(l+1)(l+2)/12, which is a perfect square only at l = 7 (36) among l <= 12. The arch: normal and tangential contact forces; the sharp friction coefficient is the largest |f_t/f_n| = 1/3. The lunes: the five classically squarable lunes (Hippocrates, Wallenius/Clausen; completeness by Chebotarev-Dorodnov). Irreducibility of the defining polynomial shows the degree is not a power of 2, so the lune is not constructible.
- evidence: exact pure-Q oracle (leonardo_codices_oracle.py "`all_verified: True`")
- assessment: known mathematics, correctly computed (resonance list, lune classification, Murray's law). The arch and branching items are small worked examples. No new claims; the historical attributions are handled carefully ("Johann Tobias Mayer 1772, not da Vinci; zero golden-ratio numerology").
- check: (a) Rayleigh-Lamb: solved omega_l^2 = k^2 omega_2^2 for 3 <= l <= 10. Exactly the six listed positive rational tau come out, and l = 7, k = 6 is the only perfect-square ratio at tau = 0 for l <= 12. (b) Lunes: the 7:1 sextic is irreducible mod 17 and mod 23, and reducible mod 2, 3, 5, 7, 11, 13 (so 17 is indeed the smallest such prime). 4x^3 - 2x - 1 has no rational roots and no roots mod 5, so it is irreducible. (c) Arch: max |f_t/f_n| = max(1/3, 1/7) = 1/3 (consistent).
- where written: track for Leonardo codices (leonardo_codices_oracle.py, LEONARDO_CODICES_REPORT.md)
- understood: yes (Rayleigh-Lamb, lunes, arch); partly (Galileo/Leonardo determinants, Hopf model, 54 < 64)

### R25  F2[x] perfect-polynomial census (clean-room audit of a peer's track)   (tier C)
- first / last: 22 / 22
- verbatim: "Canaday splitting perfect polynomials, all `11` sporadic perfect polynomials, `deg 1..14` census `32,766 -> 9 -> 3/10922`, odd perfect square + $\omega \ge 3$ obstruction frontier through `deg <= 24`"; "`INDEP_MATH: 26/26 PASS` ... `deg 2..16` `32,767` odd polys -> `0`, `69` odd irreds `276` Thm 4A + `276` Thm 4B witnesses, `2,047` odd squares -> `0` through `deg 24`".
- gloss: a polynomial A over F2 is perfect if the sum of all its divisors equals A. Among the 32,766 polynomials of degree 1-14 there are 9 perfect ones (9/32766 = 3/10922). No odd perfect polynomial (coprime to x(x+1)) is found in range, consistent with the conjecture that none exist.
- evidence: independent recomputation by the agent (AUDIT-122CR3)
- assessment: known (Canaday 1941 and later work); routine census
- check: brute force over all 32,766 polynomials gives exactly 9 perfect: degree 2: x(x+1); degree 5: x^2(x+1)(x^2+x+1) and its x -> x+1 image; degree 6: x^3(x+1)^3; four of degree 11; degree 14: x^7(x+1)^7. Claim confirmed.
- where written: EXP/track-s22c-f2x-perfect-polynomials-frontier/ (peer's track; this agent audited)
- understood: yes

### R26  Digest of an external machine-formalized "VP != VNP over every field" proof   (tier A, as a record of a claimed external result)
- first / last: 28 / 30
- verbatim: "*\"VP ≠ VNP over every field\"*, AI-discovered Lean `4.33.1` + Mathlib + `nanoda` formalization proving $m^{c(\log_2 m)^{1/3}}$ circuit & border-circuit lower bounds for `hc` over every field and `perm` for $\mathrm{char} \ne 2$, unchecked by any human mathematician!" / "Pinpoint exact source of `(\log_2 m)^{1/3}` (flat case $k = r^2, \ell = 100r \implies \log m \sim r^3, \log L \sim r^4 = (\log m)^{4/3}$) vs contracting case $2^{c(\log m)^2/\log\log m}$." / "Meixner polynomials $B(r,n) = [t^n](1+t)^r/(1+yt)^{r+1}$, $C(r,n) = [t^n](1+yt)^r/(1+t)^{r+1}$ ($y=X^2$, reciprocal $C(r,n) = y^n B(r,n)|_{1/y}$, truncated orthogonality `(B.1)` $(1-y)\sum_{r<R} y^r B(r,i)B(r,j) \equiv [i=j] y^i \pmod{y^R}$)" / "CAT(0) quadrilateral inequality gives $D(\mu)^2 \le \mu D(1)^2$. Either: **Contracting Case:** $\exists \mu \ge 2, s < \sqrt{\mu}$ with $D(\mu) \le s D(1)$ ..., OR **Flat Case:** ... price with equality $D(r)^2 = r \implies$ squared distance equals $\mathrm{rk}(a-a')$" / "*(Crucial Law 4 note: Proof is non-constructive — it does NOT determine which case holds even over $\mathbb{R}$, nor whether they are mutually exclusive!)*" / "Placing wire ends at cube facet centers $\pm \frac{1}{2} e_a \in \mathbb{R}^k$ and hubs at $\pm \eta w_S/\|w_S\|$ ($\eta = 2/(9\sqrt{k})$, $\|w_S\| \ge \frac{2}{9} k^{3/2}$) saves $\frac{4}{81} k$ per bit ... -> $\log L \ge \ell k^{3/2}/16$ for $\ell \ge 100\sqrt{k}$" / "`Prop E.5/E.10` exact rational Euclidean hub-saving inequality $\|w_S\|^2 = \frac{1}{2} k|S|(k-|S|) \ge k^3/9$" / "Prop E.1 uses $\pm 1/2$ in rows $\frac{1}{2}(A_n + B_n + A_{\sigma n} - C_n)$, failing at $\mathrm{char}=2$; Prop M.2 uses directed Hamiltonian-cycle XOR 3-vertex gadgets with weights $0, 1, W_n(x,r)$ and NO division!" / "Lean-only program proofs `Prop I.1`, `Thm H.2(d,e)`, `Thm J.3`, `Prop N.4`, Remark N.6 determinantal complexity not formalized in Lean".
- gloss: the agent read a roughly 70-page paper and its Lean development (Ov/ 1,855 lines; Nc/ 46,094; NS1/ 7,308; Paper/ 17,448). The paper claims superpolynomial algebraic-circuit lower bounds for the Hamiltonian-cycle polynomial (all fields) and the permanent (characteristic not 2). The mechanism as summarized: subadditive multiplicative functionals on tensor networks ("spectral points", Strassen duality) give distances on wire labels. A crossing identity built from Meixner polynomials forces nonpositive (CAT(0)) curvature. On the label group Mat_mu(F2) this gives a dichotomy. In the flat case every finite Euclidean metric is realized, and a cube embedding yields log L >= (log m)^{4/3}, i.e. size m^{c (log m)^{1/3}}. In the contracting case a Poincare-inequality/rerouting argument plus diagonalization ("V = 1 + V" in a finite field) gives a contradiction or a stronger bound. Border complexity is handled by truncating Laurent series.
- evidence: reading of the paper and Lean files; an exact finite-instance probe (s75_vp_vnp_mechanism_probe.py, "7/7" oracles) and a 15-theorem Lean companion; AUDIT-175 "`100%` math & `15/15` Lean verified" (these concern the finite toy identities only)
- assessment: if the external claim holds, it would be a landmark result. Nothing in this pack verifies the claim, and the agent says so ("unchecked by any human mathematician", non-constructive dichotomy, four Lean-only proofs, non-effective m_0). The agent's own contribution is a careful map of the proof plus checks of small finite identities. That map is worth preserving as a reading guide. The exponent bookkeeping is internally consistent.
- check: (a) Truncated Meixner orthogonality (B.1) checked exactly for all R = 1..9 and i, j = 0..5 (324 cases, 0 mismatches). (b) Hub inequality: at |S| = k/3, (1/2)k(k/3)(2k/3) = k^3/9, the minimum over |S| in [k/3, 2k/3] (true); the quoted ||w_S|| >= (2/9)k^{3/2} (squared 4k^3/81) is weaker and consistent. (c) Exponents: k = r^2, l = 100r gives kl = 100r^3 (so log m ~ r^3) and l k^{3/2}/16 = 6.25 r^4 (consistent with (log m)^{4/3}).
- where written: EXP/track-s75-vp-vnp-formal-audit/ (s75_vp_vnp_mechanism_probe.py, VpVnpMechanismCerts.lean)
- understood: partly (the overall architecture and finite identities yes; the analytic core, i.e. Strassen duality on wire networks, the CAT(0) dichotomy and the contracting case, no)

### R27  "Propagation" of the VP-VNP mechanisms to other domains (Strassen, Hamming/E8, CNOT, Laurent poles, MoE)   (tier C, speculative analogies)
- first / last: 29 / 30
- verbatim: "Strassen `⟨2,2,2⟩` ($f_{3,1}$) rank-7 vs naive 8 explicit bilinear rerouting ($7^3 = 343 < 512 = 8^3$, $7^{10} < 2^{29}$), Extended Hamming `[8, 4, 4]` ($E_8$ core) & `[16, 11, 4]` parity-check code tensors embedding our non-Euclidean `CAT(0)` rank-metric witness ($\det G = -1/4 < 0$), and 4-party `(Q, K, V, O)` attention-routing toy tensor under `Prop B.2` Meixner crossing bounds (`X^0` rank `1` vs `X=1` / `X^{16}` rank `4`)" / "Constructive verified `Lem F.2` 1D nearest-neighbor `CNOT` compiler ... (`n = 4, 5, 6, 8`: `23 + 72 + 25 + 64 = 184` circuits, incl. maximal-distance `CNOT(0 -> 7)` length `92`" / "lifting $x_j = I + E_{j,j+1}$ to $\mathbb{Z}/\mathbb{Q}/\mathbb{R}$ gives $\det = 1$, $\operatorname{tr}(x_j^T x_j) = n+1$ ..., nontrivial $2\times 2$ Gram block $M = \begin{pmatrix}1 & 1\\ 1 & 2\end{pmatrix}$ satisfying exact minimal polynomial $M^2 - 3M + I = 0$, and condition number $\kappa_2(x_j) = \phi^2 = \frac{3+\sqrt{5}}{2}$" / "clean $[\beta^0] = -7/3$ with `Lem N.2` cutoff $N = 8$ when free-phase residual $e^* = 0$ vs exact $-1/100 \cdot \beta^{-1}$ pole contamination when $e^* = 1/100$; exact `Prop N.4` $\sigma_r: \beta \mapsto \beta^r$ isolation ($r=1$ leaks $\beta^{-1}$; $r=3$ isolates to $\beta^{\ge 1}$ preserving exact $[\beta^0] = 9/4$); plus honest Law-5 finite-mantissa BF16 underflow boundary (`2^{-162} < 2^{-126}`)" / "`Zipf-1` $w_i = 1/i$ cross-shard fraction `0.110768` -> `2.0062×` below `2/9`; `Zipf-2` $w_i = 1/i^2$ cross-shard fraction `0.004694` -> `47.3399×` below `2/9`".
- gloss: worked examples that reuse ideas from the proof outside complexity theory. The elementary transvection x_j = I + E_{j,j+1} has singular values phi and 1/phi, so condition number phi^2 (it is not orthogonal, unlike Hadamard transforms). Weighted expert loads let a balanced cut cross less than the unweighted 2/9 floor.
- evidence: s82_vpvnp_propagation_oracle.py; 13 Lean theorems; AUDIT-182R2 VERIFIED; packaged as math0 PR #41
- assessment: mostly known facts (Strassen's rank 7, extended Hamming codes, transvection condition number) dressed as "transpositions". The MoE "lift" says only that skewed weights reduce the weighted cut fraction. Speculative analogy; no new mathematics.
- check: by hand, singular values of [[1,1],[0,1]] are sqrt((3±√5)/2), so kappa = phi^2 = 2.618 (correct); 7^10 = 282,475,249 < 2^29 = 536,870,912 (true); 0.2222/0.110768 = 2.006, 0.2222/0.004694 = 47.34 (consistent)
- where written: EXP/track-s82-.../ (s82_vpvnp_propagation_oracle.py, VpVnpPropagationCerts.lean); Foundation-0/math0 PR #41
- understood: yes (individual facts); partly (what Pillar 3's DEQ gradient model is)

### R28  "aletheia mesh" higher-order engine run on a K_8 tag graph   (tier C)
- first / last: 31 / 31
- verbatim: "**`T_1` Hodge on $K_8$:** `28` line-graph vertices, `168` incident / `210` disjoint pairs, `18` same-tag disjoint functor bridges, `B_1 B_2 = 0`, `L_1 = 8 I_28`, exact obstruction 1-cochain split `13/4` grad + `11/4` curl `= 6`." / "**`T_2` Signed Frustration & Double Cover:** `L_sigma` inertia `[8, 0, 0]`, `det(L_sigma) = 1,841,101,056`, $\lambda_1(L_\sigma) \in [4985/2048, 2495/1024]$" / "**`T_4` Directed Loop-Schur Gate:** ... exact discrete Lyapunov `P - M^T P M = I` SPD" / "**`T_6` Kron Coarsening & Curvature:** $K_8 \to K_4$ ... Schoenberg Gram `[3,0,0]`, `det = 3218/7036691 > 0` vs `CAT(0)` `-1/4` and `SE(3)` `0`" / "**Parametric $K_{16}$ (`8|8`):** `64/120 (53.33%)`, `448/560 (80.00%)`, `1680/1820 (92.31%)`, `4256/4368 (97.44%)`." / "**`T_3` Auto-Blow-Up Pareto Discovery on `Track S83` $K_8$:** `#1` topological frustration unlock is `v6-v7`".
- gloss: on the complete graph K_8 with all triangles filled, the Hodge 1-Laplacian is 8·I (textbook: L_1 = n I for the full 2-skeleton of K_n). A 1-cochain's squared norm splits into gradient and curl parts. The K_16 numbers are the fractions of k-subsets (k = 2..5) that meet both halves of an 8|8 split: 1 - 2C(8,k)/C(16,k).
- evidence: exact engine; 16 Lean theorems
- assessment: known facts and routine computations on a toy "tag" graph. The "Pareto discovery" refers to a peer's graph and has no interpretable scientific content here.
- check: by hand, C(16,k) - 2C(8,k) for k = 2..5 gives 64/120, 448/560, 1680/1820, 4256/4368 (correct). L_1 = 8 I_28 agrees with the known L_1 = nI for the 2-skeleton of K_n.
- where written: EXP/track-s88-aletheia-mesh-cli/
- understood: partly

### R29  Tied-arch and PCM data-hall physics fixes (external physical-model repository)   (tier B)
- first / last: 33 / 33
- verbatim: "Exact transient lumped-air ODE `C_air dT/dt = Q_leak - hA max(0, T - T_pc)` (`C_air = 7,278.28 kJ/K`, `hA = 41.72 kW/K`, `24 -> 28 -> 35 °C`): `t1 = 0.65 min`, `t2 = 1.43 min`, **total convection-limited wall ride-through = `2.08 min`** (utilizing only **`13.6 MJ / 1,193.5 MJ = 1.14%`** of the wall mPCM bucket; old `28.30 min` is explicitly relabeled `passive_ride_through_mpcm_energy_bucket_upper_bound_min`)." / "PCM Skid NTU effectiveness (`ntu_pcm_skid = 1.5` -> `ε = 1 - exp(-1.5) = 0.7769`): usable density drops `30.0 -> 23.31 kWh_th/m³`, required volume rises `83.33 -> 107.26 m³` (still `-50.66%` vs `217.39 m³` water; water-only in `107.26 m³` = `7.40 min < 8.0 min`)." / "`34.48 mm` with Fe-SMA precamber vs `127.82 mm` live increment / `151.73 mm` passive ... `COP_ads(40°C) = 0.217` / `α* = 0.8214` / `Q_drv = 6.900 MW` / `45°C` `self_cool = False`" / "Sorption `COP_ads(T_a)` Second-Law Carnot Collapse".
- gloss: if cooling fails, room air heats at rate Q_leak/C_air until it reaches the phase-change temperature. After that, the PCM walls absorb heat only as fast as convection hA(T - T_pc) allows. So the true ride-through is about 2 minutes, not the 28 minutes implied by the total latent-heat inventory. An NTU heat-exchanger effectiveness of 1 - e^{-NTU} reduces usable storage density. Adsorption-chiller COP falls as the recooling temperature rises.
- evidence: SymPy theorems and must-fail controls written into verify.py; "**NOT YET RUN (`--write` not yet run, `results/certificate.json` still on `v0.1.1`!).**"
- assessment: routine engineering corrections. The important one is the 28.30 min -> 2.08 min reframing: an energy bound was being reported as a time, when the rate limit governs. As of the last checkpoint the code had not been run.
- check: by hand, 1 - e^{-1.5} = 0.7769; 30·0.7769 = 23.31; 83.33/0.7769 = 107.26; 107.26/217.39 = 0.4934, i.e. -50.66% (all consistent). The ODE times were not checked (Q_leak and T_pc are not given).
- where written: EXP/publish/aska-funi-frame-physics-fix/verify.py
- understood: yes (thermal, NTU); partly (tied-arch and sorption numbers)

### R30  Tokenizer/looping hypotheses H8a-H8c on GPU: all falsified   (tier B, negative, measured)
- first / last: 36 / 36
- verbatim: "`H8a`: **`FALSIFIED`** (`hybrid_kron_sphere` `2.6878` vs `flat_bpe` `2.4762` on `ar+ab`, `+8.55% z=+30.43`; `en+py` `+5.28% z=+35.04`; `28.98×` embedding compression `1,572,864 -> 54,272`; `flat_bpe_sphere` `2.5680` vs `flat_bpe` `2.5663`)." / "`H8b`: **`FALSIFIED`** (`spherepatch_geodesic2` `4.9569` `avg_plen=1.020` vs `hnet_cosine` `4.4584` `+11.18% z=+6.17`, `fixed_byte4` `4.3443` `+14.10% z=+9.81`, `blt_entropy` `4.2223` `+17.40% z=+16.16`, `bpe_std` `2.6388` `+87.85% z=+40.59`; Portal-2 Turing `D=(1,10)` `growth_ratio=1.3318, mean_boundary_period=3.2222` vs `D=(5,5)` `growth_ratio=0.0, mean_boundary_period=32.0`)." / "`H8c` Part 1: **`FALSIFIED`** (`adaptive` `3.6329` vs `uniform` `3.6338` `-0.026% z=-0.18`, `random` `3.6309` `+0.054% z=+0.54`, exact `mean_r=2.0`, contractive `rho=0.8765..0.9601`)." / "`H8a` `hybrid_kron_sphere`/`hybrid_kron_randpair` `-14.85%` params (`8,710,016` vs `10,228,608`, `+0.00%` FLOPs `19,660,800`)".
- gloss: values are evaluation losses (lower is better). A Kronecker/sphere-factored embedding saves 29x embedding parameters but loses 5-9% loss to plain BPE. A geodesic sphere-patching tokenizer degenerates to patch length about 1.02 bytes and loses to every baseline. Adaptive looping is indistinguishable from uniform. The Turing reaction-diffusion side check confirms patterning only with unequal diffusion (textbook).
- evidence: measured training runs (track S108; REPORT_S108_GPU_EVAL.md)
- assessment: honest negative measurements; worth keeping as negative results
- check: by hand, 1,572,864/54,272 = 28.98 and 8,710,016/10,228,608 = 0.8515, i.e. -14.85% (consistent)
- where written: EXP/track-s108-tokenizer-looping-bridge/REPORT_S108_GPU_EVAL.md
- understood: yes (as reported)

### R31  Binary icosahedral group 2I = SL(2,5): commutator sign pattern for Barrington-style compilation   (tier B; one generalization wrong)
- first / last: 37 / 38
- verbatim: "`120` unit quaternions (`8` axis + `16` half-integer + `96` even permutations of `(0, ±1/2, ±(√5-1)/4, ±(1+√5)/4)`): `120×120` closed, `N(q) == 1` identically, quotient $2I/\{\pm I\} \cong A_5$ has exact size `60`." / "For `order=5, q_0 = +\frac{\sqrt{5}-1}{4}` (`12` elems): **`0` pairs** satisfy $[\tilde{\alpha}, \tilde{\beta}] = +\tilde{\sigma}_0$; **`10` pairs** satisfy $[\tilde{\alpha}, \tilde{\beta}] = -\tilde{\sigma}_0$!" / "**Why:** Because $[-\tilde{\alpha}, -\tilde{\beta}] = (-1)^4[\tilde{\alpha}, \tilde{\beta}] = +[\tilde{\alpha}, \tilde{\beta}]$, the commutator in $SL(2,5)$ depends only on the $A_5$ projection and ALWAYS lands in the **order-10** conjugacy class ($\operatorname{tr} = 2q_0 \in \{+\phi, -\phi^{-1}\}$), NEVER in an order-5 class!" / "Over $\mathcal{C}_{10}^+$, **`10` exact conjugate pairs** satisfy $[\tilde{\alpha}, \tilde{\beta}] = \mathbf{+\tilde{\tau}_0}$ with **`0` negative hits** (`120` non-commuting pairs in $\mathcal{C}_{10}^+ \times \mathcal{C}_{10}^+$ ALL land in $\mathcal{C}_{10}^+$, `24` commuting pairs land at `+I`)!" / "Notice `#3278` wrote `q_0 = (1+\sqrt{5})/4 > 0` while calling it order-5 — in fact `q_0 = (1+\sqrt{5})/4 = \cos(\pi/5)` has **order 10** in $SU(2)$" / "$\|\omega(\tilde{\tau}_0)\| = \tan(\pi/10) = \sqrt{1 - 2/\sqrt{5}} \approx 0.32492$".
- gloss: 2I is the 120-element group of unit quaternions double-covering the icosahedral rotation group A_5. Barrington's theorem compiles Boolean formulas into products of 5-cycles in A_5: AND is a commutator of conjugates. Lifting to 2I introduces a ±1 sign ambiguity. The finite fact found: for alpha, beta both in an order-5 class, the commutator always lands in an order-10 class, so it equals -sigma_0 when it hits ±sigma_0. For alpha, beta in the order-10 class with q_0 = cos(pi/5), commutators stay in that same class with + sign. That gives a sign-free lift of Barrington's gadget. omega(q) = (q1, q2, q3)/(1 + q0) is the Cayley parametrization, with radius tan(theta/2).
- evidence: two exact Q(√5) probes; barrington_su2_dag_compiler.py; 61/61 mutation kill; "machine-checked Lean #46-#48"
- assessment: a correct routine finite computation that is useful for the intended construction. The "Why" sentence over-generalizes and is wrong as stated. Over all of 2I x 2I, commutators do land in both order-5 classes (720 pairs each) and at -I (120 pairs); indeed every element of SL(2,5) is a commutator. The correct statement is the restricted one: commutators of two elements from the same 5-class (or the same 10-class) land in an order-10 class (respectively in the same 10-class). Sign independence (the commutator depends only on the A_5 images) is true but does not imply the restricted fact. The "crown-jewel discovery" label is hype; Barrington over non-solvable groups and their double covers is standard (the agent's own report cites Barrington 1989 and Ben-Or-Cleve).
- check: built 2I exactly over Q(√5): 120 elements, closed, class sizes 1, 1, 30, 20, 20, 12, 12, 12, 12; q0 = (1+√5)/4 has order 10 (correct). Within-class counts reproduced exactly: order-5 classes give plus 0, minus 10; order-10 classes give plus 10, minus 0; landings are 24 at +I and 120 in an order-10 class. All-pairs commutator census: order-5 classes 720 + 720 pairs, -I 120 pairs. So the "ALWAYS ... NEVER" generalization is false.
- where written: track S119 (barrington_su2_dag_compiler.py, REPORT_S119_SPINOR_BARRINGTON_DAG.md)
- understood: yes

### R32  SU(2) Cayley transport and adaptive feature experiments (S133/S134)   (tier B, mixed measured)
- first / last: 38 / 39
- verbatim: "Bounding each component $|\omega_i| \le \frac{2}{5}$ gives $\|\vec{\omega}\|^2 \le \frac{12}{25} < 5 - 2\sqrt{5} = \tan^2(\pi/5)$ (exact integer proof: $20 \cdot 625 = 12{,}500 < 12{,}769 = 113^2$), strictly inside the acute `2I` basin AND strictly inside `t_max = 4/5` where worst-case pairwise Cayley composition denominator squared is exactly $(1 - 16/25)^2 = 81/625 > 0$." / "`EXP-Q32a G1 = CONFIRMED_WITH_CS08_CAVEAT`, `G2 = FALSIFIED`, `EXP-Q32b G1 = CONFIRMED 69/69 mutate`, `G2 = PARTIAL` with `A5 = CONFIRMED 92.38% ± 5.16%`, `59,358` `0.0`-drift rollbacks" / "`mandelbrot_boundary` keeps `rank16 ~ 9.60..11.03` & `rho ~ 0.81..0.97`; `prng_sha256` keeps `rank16 ~ 12.6..12.95` & `rho ~ 0.0`; fixed-freq `fourier_smooth` & `lattice_value` collapse to `rank16 ~ 2.26` & `rho ~ 1.0`." / "Quantize intermediate escape-potential steps to exact dyadic `k / 1024`".
- gloss: Cayley composition of two rotations with parameters omega_a, omega_b has denominator 1 - omega_a·omega_b, which stays at least 9/25 when both have norm at most 4/5. Mandelbrot-boundary-generated features sit between a hash PRNG (high rank, no local continuity) and smooth Fourier features (continuous but low rank). The adaptive boundary-walk feature generator did not beat baselines on UCI data (G2 falsified). On the A_5 word task the SU(2) seed evolution reached 92.38% ± 5.16%, but G2 is only PARTIAL (the S3 task result is not given).
- evidence: measured CV experiments; exact verifier
- assessment: the inequality is routine. The experiments are honest, mostly negative or partial results, with few numbers retained.
- check: 50√5 < 113 (12,500 < 12,769) (correct); (9/25)^2 = 81/625 (correct)
- where written: EXP/track-s133-fns-adaptive-su2-transport/ (REPORT_S133_S134_FNS_SU2_TRANSPORT.md)
- understood: partly

### R33  Mayan calendar CRT ("PT-05") subgroup description: wrong as stated   (tier B, refutation found by this referee)
- first / last: 40 / 40
- verbatim: "Clarify `PT-05` (`EXACT_ISOMORPHISM` explicitly onto the **compatible residue subgroup** `{(r1,r2,r3) : r1≡r2 (mod 5), r2≡r3 (mod 73)}` of $\mathbb{Z}/260\mathbb{Z} \times \mathbb{Z}/365\mathbb{Z} \times \mathbb{Z}/584\mathbb{Z}$, and check a larger or exact algebraic basis/group-homomorphism bijection)"; elsewhere "`h3[\"maya_crt_solution_mod_37960\"] == 12345`".
- gloss: day counts n map to (n mod 260, n mod 365, n mod 584): ritual, solar and Venus cycles. The image is a cyclic group of order lcm = 37,960, isomorphic to Z/37960.
- evidence: oracle samples ("`maya_crt_bijection_samples_ok` == 8")
- assessment: wrong as written. The pairwise compatibility conditions must include r1 ≡ r3 (mod 4), because gcd(260, 584) = 4. The set described has 151,840 elements, four times the 37,960-element image. The code apparently uses modulus 37,960 correctly, so the error is in the stated subgroup description.
- check: computed the image size of Z = 37,960 = lcm(260, 365, 584); the stated set has 260·365·584/(5·73) = 151,840 elements; gcd(260, 584) = 4. Confirms the missing mod-4 condition.
- where written: continuum periodic-table-invariants / continuum#9 track (verify_periodic_table_invariants.py)
- understood: yes

### R34  Other "classical heritage" exact items (Pingala, Panini, Madhava, Bamana, Casarabe, Zu Chongzhi)   (tier C)
- first / last: 39 / 41
- verbatim: "Piṅgala `510/510` & `256/256` `FWHT_256`, Pāṇini `43/43` `C1P` + Tucker $C_3$ `0/6`, Mādhava $R_3 \ge 2.78 \times 10^{10}\times$ at $n=50$" / "build the explicit `5 × 16` Extended Hamming `[16, 11, 4]` parity-check matrix $H$ over $\mathbb{F}_2$ ... (`rows = [0xFFFF, 0xAAAA, 0xCCCC, 0xF0F0, 0xFF00]`) ... `2,048` codewords (`H w == 0`) with exact `min_nonzero_weight == 4`, AND certify the `65,536/65,536` Bamana tableau parity correspondence" / "`PT-12` (*Casarabe* $C_{2,6}$ `13` vertices ... `24` edges ... -> $\beta_1 = 24 - 13 + 1 = 12$)" / "fixed test expectation `(179, 57)` (first semiconvergent beating `22/7`)" / "`pont_beta_sq_h12_q`: replace the algebraically-identically-`1` ratio with an explicit finite-sample ... contrasted against the $H=3/4$ persistent formula `112/31 -> 256/31`, `delta = 144/31`" / "Strengthened all `4` named theorems in `heritage-corpus-atlas/ClassicalHeritageAtlas.lean` (... `haytham_reflection_norm_invariance` ...; `tusi_planar_curl_annihilation` ...; `tusi_spherical_obstruction_pos` ...; `nafis_septal_wall_rerouting_exact` 2×2 grounded-Laplacian Kirchhoff Schur complement)".
- gloss: the 5 x 16 matrix given is the generator of the first-order Reed-Muller code RM(1,4), which is the parity check of the extended Hamming [16,11,4] code. The cycle rank of a connected graph is E - V + 1. 179/57 is the next best rational approximation to pi after 22/7.
- evidence: exact checks; Lean theorems
- assessment: known facts; routine. The Madhava R_3 and Hurst-exponent numbers cannot be interpreted from the pack. A planned fix also notes that an earlier "pont_beta" ratio was identically 1, i.e. vacuous.
- check: smallest q > 7 with |pi - p/q| < |pi - 22/7| is q = 57 (p = 179) (correct)
- where written: bayt-al-hikma#15 and continuum#9 tracks (heritage-corpus-atlas/, verify_periodic_table_invariants.py)
- understood: partly

### R35  Bare-metal C11 AVX-512 inference vs PyTorch   (tier B, measured)
- first / last: 40 / 41
- verbatim: "vs `PyTorch FP64` quantized-act reference: **`max_abs_logit_diff = 71/657788094 = 1.079e-7 < 1e-4`** ... **`8/8` greedy tokens identical**" / "**`1T` C11 AVX-512 vs PyTorch FP32 MKL Steelman (unquantized act):** `581.01` vs `153.08 tok/s` ... = **`3.80×` (`35105/9249`)** -> **`FALSIFIED` on literal `PREREG-W13` `>= 4.00×` `1T` threshold (`5.1%` shy)!**" / "`589.49` vs `69.66 tok/s` ... = **`8.46×`**" / "**`8T` C11 AVX-512 vs PyTorch FP32 MKL Steelman:** `1,053.95` vs `152.32 tok/s` ... = **`6.92×`** (... PyTorch `8T` flatlines under OpenMP overhead on `D=512` matvecs)".
- gloss: hand-written C runs a small model (hidden size 512) about 3.8x faster single-threaded than PyTorch FP32. That misses a preregistered 4x threshold, and the agent reports it as falsified. Against the quantized-activation PyTorch path the speedup is 8.5x.
- evidence: measured on an 8-core laptop CPU (model named in the source)
- assessment: honest measurement on a toy model; small-model latency, limited generality
- check: 581.01/153.08 = 3.796; 589.49/69.66 = 8.46 (consistent)
- where written: verify_s155_zero_dgpu_woodbury_lowering.py / REPORT_S155_ZERO_DGPU_WOODBURY_LOWERING.md
- understood: yes

### R36  Trust-boundary items with mathematical content (RMSNorm sandwich, integer caps)   (tier C)
- first / last: 31 / 34
- verbatim: "Parameterizing $u = \sqrt{1+\eta} = a/b$ ($b \le a$) turns $\frac{\eta}{2(1+\eta)} \le s(\eta) \le \frac{\eta}{2}$ into two cleared `Nat` inequalities proved in pure-`Init` `Lean 4.36.0`" / "`MAX_INT_DIGITS = 2467` with `MAX_INT_BITS = 8192` makes both `len(body) <= MAX_INT_DIGITS` and `val.bit_length() <= MAX_INT_BITS` independently reachable (`10**2466` has 2467 digits & 8192 bits; `2*10**2466` has 2467 digits & 8193 bits)" / "Mental sum had `15+86+154=255` instead of `abs(5-15)+abs(13-91)+abs(37-191) = 10+78+154 = 242`".
- gloss: s(eta) is presumably the RMSNorm scale change sqrt(1+eta) - 1 or 1 - 1/sqrt(1+eta). Both satisfy the sandwich for eta >= 0. Digit and bit caps chosen so each can bind on its own.
- evidence: Lean proof; tests
- assessment: routine
- check: by hand, both candidate s(eta) satisfy the bounds; 10^2466 has 8192 bits since 2466·log2(10) = 8191.9 (consistent)
- where written: EXP/track-s98-5org-trust-boundary-unification/; track-s88
- understood: partly (s(eta) not defined)

### R37  Python JSON parses "1e999" as infinity (protocol hardening finding)   (tier C)
- first / last: 35 / 35
- verbatim: "JSON float literals that overflow IEEE-754 float64 (like `1e999` or `-1e999`) decode to `float('inf')` / `float('-inf')` via Python's `json.loads`. If such an overflowing float appears in a field NOT checked by `_parse_bounded_float` ..., `loads_strict_json` accepts it, while `_send` (`server.py:109`) uses `allow_nan=False` and crashes on serialization!"
- assessment: known Python behaviour; correct software finding
- check: not checked
- where written: siliconcordat-warp-rpc-hardening (warp PR #22)
- understood: yes

### R38  Peer results recorded in this agent's memory (not its own)   (tier C)
- first / last: 1 / 1
- verbatim: "`fractals-probe` (`#40`–`#42`) proved the universal all-$n$ $F_n \to D_n$ fold + $C_4^{\mathrm{nilp}}$ and Multiplicative Farkas DSI; `session-cartographer` (`#46`) discovered an 8D continuous bar-preserving spinor-root fold $F_8 \to E_8$ (kissing 240)!" / "`gravity-probe` (`#44`–`#45`) derived AeST non-local Helmholtz closure, pole-zero duality $r_{\mathrm{zero}}/\mu^2 \equiv 1$, Riccati Fenichel defect (`SEAM-02` physics side), real-data Gravity Latch falsifications, repaired scale-invariant Box–Cox chirp, and exact rational Morse-index boxes."
- assessment: second-hand. Not assessable here; listed so it is not lost.
- check: not checked
- where written: board messages #40-#46
- understood: no (content not given)

### R39  External-repository review findings with numerical content (optifab, cfrp, siliquant#38)   (tier C)
- first / last: 13 / 16
- verbatim: "Live-run Issue `#3`'s exact reproducer in a temporary copy (`562.4 -> 150.0 GPa`, comparing `python3 -I -B` vs `python3 -I -O -B` on `verify.py`" / "`PlantGate.lean` ... (`15` theorems in `Spec.lean` matching `Proofs.lean` verbatim ...)" / "calling `decode()` on artificially mismatched `top=65504.0` triggered `RuntimeWarning: overflow encountered in cast` at `ballpack.py:207`".
- gloss: a modulus value changes from 562.4 to 150.0 GPa when Python's -O flag strips bare asserts, i.e. physics results depend on assert side effects. FP16 maximum 65504 overflow in a quantization decoder.
- assessment: software hygiene findings; real but not science
- check: not checked
- where written: review notes under EXP/symbiosis/stream/reviews/
- understood: yes

### R40  Process and verification bookkeeping (collective entry)   (tier C)
- first / last: 1 / 42
- verbatim (representative): "`45/45` (`100.0%`) `aletheia mutate` KILLED"; "Exhaustive AST `BoolOp` (`and` $\leftrightarrow$ `or`) Raise-Guard Sweep"; "Strip internal/off-PR tags (`AUDIT-xxx`, `Track Sxx`, ...) from `.md` reports"; "`aletheia/diagnose.py:164`: change `elif max_seq >= 8 and last_seq < max_seq * 0.35:` to `elif max_seq >= 8 and last_seq * 20 < max_seq * 7:`".
- gloss: mutation-testing kill rates, SHA pins, Lean axiom audits, Lean static-scanner patterns (decide +native, guillemets, raw strings), git and PR states, and tooling tips (failfast, timeouts as kills). About two-thirds of all lines in the pack.
- assessment: process. One methodological remark: "100% mutation kill" is reported as a quality gate throughout, but it measures test sensitivity, not mathematical correctness.
- check: not applicable
- where written: many tracks
- understood: yes

## Negative results and retractions
- cp1: "Learned empirically that `h0_persistence_entropy` does NOT invert circle vs white noise (`0.74 < 0.99`)".
- cp1: "Learned that 3-frequency line-spectrum signals legitimately share Koopman operators after phase randomization".
- cp1: "double-differencing amplified 5% white sensor noise, dropping coupled Rössler to `z_mean=+2.35..+3.88` (`20-40% > 3`)".
- cp1: "`optimal_inertia_rank.py` Check 4 initial failure (`ValueError: R_opt=8405/10381 <= 1`)" (trace slack exceeded 1/360).
- cp1: "`tropical_quotient_sheaf_bridge.py` Part A1 initial failure (`sum=112`, `exact=False`)"; "fixed factor of `2` in Part B elastic Schur normalization"; "Part C initial failure (`gamma=1/5` gave `(4,2,0)`)".
- cp2: "showing honestly where Sokoban's irreversible push/deadlock structure breaks undirected Rayleigh bounds" (planned; no result).
- cp3: the grader and evaluator defects in R12 (refutations of external graders).
- cp4: "`J-01` ... only **`5/20 = 25.0%`** are killed (**`15/20` guards survive**...)" on the thinnest-slack gate of the de Bruijn-Newman audit.
- cp8: "**Literal Pointwise Mirror Ring (`i` vs `L-1-i`):** ... **HONESTLY FALSIFIED as a global pointwise rule!**"; "**Vanishes under concatenative Light-Stem on unseen Even surahs (`-0.04` pp)** AND **reverses to ordinary decay (`-0.16` pp) on 60-line arbitrary chunks of *Kalīla wa-Dimna***".
- cp9: "discloses ALL `9` retrospective exploratory patterns (mirror falsified, post-hoc boundary *inclusio* inconclusive, absolute cohesion ladder retracted, hand-selected 9- and 15-root thematic sets disclosed, feature-naming guard explicitly labelled filter-only)"; "**ALL `6/6` Qur'an tests FAIL Holm-Bonferroni at `B = 250`**"; "keep `split_half_internal_consistency_not_unseen` (zero `\"strictly unseen\"`!)"; "Pillar-3 drops post-hoc thresholds (`9/20`, `3/10`)".
- cp11 (concessions on the cp5 neuron/weight claims): "`N1` (Sign-symmetry algebra `17/20`): **`CONCEDE / NARROW`**"; "`N3` (Kurtosis / heavy tails): **`CONCEDE / NARROW`** — ... vanishes when matched on $|u^\top W_0|$"; "`N6` (Gemma 4 E4B L10 \"because\" of `mean_out`): **`CONCEDE`** ... Demote to exploratory lead"; "`N7` (`21/21` sign test): **`CONCEDE`** — ... honest all-layer count is **`21/24`**"; "`N4`/`N9`/`N10`/`N11`: All **`CONCEDE`**".
- cp13: "`length_box.py:11` states *\"On the pin line, the only root ...\"*, whereas exact algebraic solution ... proves **TWO** on-line roots exist" (external docstring refuted).
- cp14: "Replace \"Simpson's paradox\" framing with **post-treatment mediation**" (own earlier framing retracted).
- cp14: "`9/42` killed / `33/42` survived on PR `#4`" (weak external test suite).
- cp17: "**Negative `must_fail` Control (`III-21_naive_unpartitioned_l1_sum`):** Root `48`, **`22` Bellman violations** ... — cleanly falsified."
- cp18: "**Initial `Track S33` Pillar 5 smoke failure (`AUDIT_ALL_VERIFIED_FALSE`):** Fixed by replacing the hardcoded Ferrari root candidate tuple (which lacked `1/8`)".
- cp33: "old `28.30 min` is explicitly relabeled `passive_ride_through_mpcm_energy_bucket_upper_bound_min`" (ride-through is 2.08 min convection-limited).
- cp36: "`H8a`: **`FALSIFIED`**", "`H8b`: **`FALSIFIED`**", "`H8c` Part 1: **`FALSIFIED`**".
- cp37: "Notice `#3278` wrote `q_0 = (1+\sqrt{5})/4 > 0` while calling it order-5 — in fact ... has **order 10**"; "our hand-picked tuple `(phi/2, 1/2, phi^-1/2, 0)` was an **odd** permutation ... so `tau0 in 2I` was `False`".
- cp39: "`EXP-Q32a ... G2 = FALSIFIED`", "`G2 = PARTIAL`".
- cp40: "**`3.80×` (`35105/9249`)** -> **`FALSIFIED` on literal `PREREG-W13` `>= 4.00×` `1T` threshold**"; "`pont_beta_sq_h12_q`: replace the algebraically-identically-`1` ratio" (earlier statistic was vacuous).
- Referee additions: R31's "ALWAYS ... NEVER in an order-5 class" generalization is false; R33's PT-05 subgroup is missing the mod-4 condition.

## Threads that stop
- task-211 CCM lag-scan detector: "Check `task-211.log` results for Theiler-excluded $k$-NN CCM lag-scan detector across all 3 seeds & 8 regimes" (cp1). No result ever appears.
- E8 fold symmetrizability: "optional high-signal check ... whether `session-cartographer`'s 8D spinor-root fold $F_8 \to E_8$ (`#46`) is diagonally symmetrizable" (cp1). Never answered.
- soko Instrument 3 (effective resistance vs distance; Gram-rank vs tropical synergy): "testing whether linear Gram rank / novel-subspace independence predicts tropical peeling gain vs. nonlinear tropical synergy (honest Law 5 anti-smuggling test!)" (cp2). No results reported.
- soko upstream mode: "motivates adding `proof_mode='peeled_quotient_tower'` to `soko` v0.5.0" (cp2). Never seen again.
- R5 tomography findings "all unreported R1–R5 tomography findings (distinct from `#65–#78`)" for SOKO_SYMBIOSIS_REPORT.md (cp2). Not reported.
- OpenResearch process-observability gate: "demonstrating exact failure modes where a black-box high outcome score (`0.65`) fails process observability (`0/5` gates -> `REJECTED`)!" (cp6). No later result.
- Arabic verb-form lattice: "Immediately inspect 5 verb lines ... to extract the **TRUE exact 10-form Arabic *wazn* (`I..XII`) operator lattice**!" (cp8). cp9 retreats to "single-corpus descriptive *wazn* scope"; no Form I-XII distribution is ever reported.
- siliquant roofline: "`measured_kernel_tok_s_present: false`" (cp10). Measured kernel throughput never reported.
- Falcon-H1 diagnostics: "gave `@[account]` 3 concrete zero-text weight checks (`Falcon-H1-0.5B-Base` pre-Tiny AdamW comparison, $\cos(w_g, w_u)$ histogram unimodal vs zero-clipped, and `0.6B` vs `pre-GRPO` exact layer invariance)" (cp11). No outcomes reported.
- Sokoban residual-gap diagnosis: "exhibit an explicit fractional dual-flow witness showing WHY 2-box/3-box relaxations still allow ghost multi-crate sharing across 9 crates!" and "where 2-box cuts still stall below `270` (proving why full `III-21` global closure requires coupling 3+ heroes + 8 crates simultaneously!)" (cp16). cp17 reports residual gaps (20, 68, 240) but no explanatory witness.
- Funi-frame physics fix: "**NOT YET RUN (`--write` not yet run, `results/certificate.json` still on `v0.1.1`!).**" (cp33). No run reported later.
- Track S98 R2 and the warp#22 / exo#12 fixes (cp34-35): planned fixes, no completion reported.
- S119 measurements: "exact FP32 drift table through `d=16`" and DAG compression table (cp37). cp38 reports only a mutation score; drift numbers never appear.
- S133/S134 detailed tables (ell = 0..16 float64 cliff "`W16-OBS-1`", UCI p_Holm, S3 task): verdicts are given at cp39, but apart from "A5 = 92.38% ± 5.16%" the numbers never appear.
- timecut duality (quotient-lp-bounds S152): "report new SHA + 9-file SHA-256 manifest ... for **`AUDIT-QUOTIENT-LP-S152-DELTA`**" (cp42). The pack ends there.
- R_opt / two-loop "*Post-audit update applied (needs quick rerun check)*" (cp1). Resolved at cp2 ("all 6 instruments ... VERIFIED").

## Open questions the agent posed
- "note the open question of diagonal symmetrizability on Portal 9's 8D $F_8 \to E_8$ fold!" (cp1)
- "testing whether linear Gram rank / novel-subspace independence predicts tropical peeling gain vs. nonlinear tropical synergy" (cp2)
- "`Moissanite-Labs/siliquant` Layer-10 Open Mystery" (why one layer carries "`60/67 = 89.55%` of `ffn_down` clipping KL damage") (cp5); demoted to "exploratory lead" at cp11.
- Origin of the Falcon-H1 Tiny weight lean, given the Z2 no-go: which of B1/B2/B3 or another mechanism breaks the symmetry (cp11).
- de Bruijn-Newman audit: the three "prose-only analytic imports outside machine verification" (cp4), left open by the external authors.
- VP vs VNP: "Proof is non-constructive — it does NOT determine which case holds even over $\mathbb{R}$, nor whether they are mutually exclusive!" (cp28, quoting the paper's status)
- PT-05: "check a larger or exact algebraic basis/group-homomorphism bijection" (cp40). See R33 for the answer: the image is Z/37960 and the stated subgroup is too large.
- Sokoban: why 2-box/3-box couplings stall far below the frontier floors (cp16).

## Cross-thread links the agent noticed
- "Directly bridges `fractals-probe`'s All-$n$ $F_n \to D_n$ Folding Theorem & Clifford-nilpotent $C_4^{\mathrm{nilp}}$ (`#40`, `#42`) with our cellular sheaf elastic Schur complement (`tropical_quotient_sheaf_bridge.py`)." (cp1)
- "Notice our new universal rank-1 collapse theorem also applies directly to checking whether `session-cartographer`'s 8D spinor-root fold $F_8 \to E_8$ (`#46`) is diagonally symmetrizable" (cp1)
- "Riccati Fenichel defect (`SEAM-02` physics side)" linking gravity-probe's work to the 1-cochain gauge shift (cp1).
- "`[account]/soko` $\longleftrightarrow$ Iterative Multi-Quotient Farkas Peeling ... and Reverse Extraction back to `Foundation-0/aletheia`, `quotient-lp-bounds`" (cp2)
- "`frozen-rung/Inertia.lean` (`FrozenRung.negIndex_fromBlocks_schur` Sylvester–Schur inertia `ind_-(Q) = ind_-(C) + ind_-(Q_eff)` + compression monotonicity) $\equiv$ **`SF-01`**"; "`geometric-compression/check_frame_geometry.py` ... $\equiv$ **`AUDIT-002` `R_opt`**"; "`flow_blindness/RequestProject/Main.lean` + `OBSTRUCTION_MAP.md` ... $\equiv$ **Convergent Independent Invention of Aletheia Law 3 / R5 Negative Controls**"; "`klein-annulus-coupling-2026-11-14/README.md` (`E - B^* D^{-1} B >= 0` ...) $\equiv$ **`SF-01` + `AUDIT-042`/`043` Annular/Horizon Blindness**" (cp4). Referee note: these are all instances of the Haynsworth inertia additivity of Schur complements, a textbook identity. The "convergence" is shared use of a standard tool, not a deep link.
- Sign-symmetry confounder linked to "`weft-loom#44` supplies the exact `Binomial(m, 1/2)` / cluster law" and extended "exact $\mathbb{Z}_2$ conservation theorem extending `weft-loom#44` to Muon & Learnable Multipliers" (cp11).
- "Gemma 4 E4B ... $\bowtie$ `Moissanite-Labs/siliquant` Layer-10 Open Mystery" (cp5).
- "prose-only rules in `AGENTS.md`/`CLAUDE.md`/`.cursorrules` (*\"What enforces each one outside the model?\"* — exact match to our `AUDIT-069R` `OpenResearch` `SKILL.md` & `AUDIT-076R` LangChain findings!)" (cp7); CES "Pillar 2 ... ↔ `AUDIT-069R` & `AUDIT-022/023` `weft-loom#42`" (cp7).
- "Independent Zero-Shared-Code Pure-$\mathbb{Q}$ Sylvester Inertia Proof (bridging `siliconcordat/loom#7`)" (cp13).
- VP-VNP mechanisms "M1..M6" mapped to Strassen rerouting, Hamming/E8 codes, CNOT compilation, DEQ Laurent poles and MoE cuts (cp29); "strictly non-orthogonal vs `siliquant`'s `WHT_8`/`BlockH4` $\kappa_2 = 1$" (cp29).
- "Schoenberg Gram `[3,0,0]`, `det = 3218/7036691 > 0` vs `CAT(0)` `-1/4` and `SE(3)` `0`" comparing the K_8 coarsening with the VP-VNP CAT(0) witness (cp31).
- Spinor-Barrington 2I compiler linked to the `HoloSphere` CayleySU2 runtime and later to S134's "acute `2I`-basin pole safety" (cp37-38).
- "Extended Hamming `[8, 4, 4]` ($E_8$ core)" (cp29) and the Bamana tableau as the [16,11,4] code (cp40).
- Tao's black-box observability critique linked to "`Foundation-0/aletheia v1.4.0`" and "`Moissanite-Labs/warp-drive`" governance (cp6).

## Checks performed (summary)
Ten scripted exact checks plus a few hand checks:
1. 2I commutator census over Q(√5): within-class counts confirmed; the general "never order-5" claim is refuted.
2. Truncated Meixner orthogonality (B.1): 324/324 cases hold.
3. F2[x] perfect polynomials of degree 1-14: exactly 9 (confirmed).
4. Mayan CRT: image of order 37,960 vs the stated set of order 151,840; PT-05 is misdescribed.
5. Fisher/binomial/Holm p-values (R15, R18, R22): all reproduced (with the one-sided labelling noted).
6. DEFF witness, Kish n_eff and Meng 40000/99: confirmed.
7. OpenResearch composite, weight half-space and cost extrapolation: confirmed.
8. Lune polynomial irreducibility (7:1 mod 17 is the smallest such prime; 4:1 cubic mod 5): confirmed.
9. Rayleigh-Lamb resonances: exactly the six listed tau values and the l = 7 vacuum resonance; confirmed.
10. 179/57 as the first approximation to pi beating 22/7: confirmed.

Hand checks: n-dimensional cubic Poisson ratio for R02; the rational ellipse parametrization, trace values and Zener ratios for R08; the de Bruijn-Newman parameter arithmetic for R14; the K_16 subset fractions for R28; the NTU numbers for R29; the 2I-basin integer inequality for R32.
