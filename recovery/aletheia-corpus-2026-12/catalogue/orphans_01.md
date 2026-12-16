# Findings: orphans_01 (2026-11-20 17:20 to 23:53)

Repository, organisation and contributor names are replaced here by generic descriptions such as "[repo]", "the quotient-LP repo" or "a peer". Quoted LaTeX is copied exactly.

## Pack summary
- blocks: 99 ; entries: 80 (E50 repeats E06's block so the label stays in order) ; tier counts: A=8 (7 distinct), B=29, C=43 ; not fully understood: 25 (partly 22, no 3)
- Themes in this pack:
  - **Rank lower bounds from traces (the "SEAM-01" chain).** Main objects: a PSD matrix P, a Hermitian Q with at most b positive eigenvalues, and H = P + Q. In order: a "Lemma 3.2" rank-trace inequality, its proof for non-commuting matrices, a closed-form scale-invariant envelope R_opt, a claim that the envelope is sharp, a check against prior art, and higher-moment (tr H^3, tr H^4) polynomial bounds. This is the most solid mathematics in the pack, and my checks confirm it.
  - **Continuous bar-preserving folds of cross-polytope frameworks onto lattice packings.** Targets are the checkerboard lattices D_n for every n >= 3, then E_8, plus obstruction results for E_6, E_7, D_n^+ and E_8 + E_8, and local "unjamming" arcs for the Barnes–Wall lattice in 16 dimensions and the Leech lattice. Spot checks are consistent, and one audit caught a real error (the scaled lattices are not even).
  - **"Schur-complement unification".** A series of claimed "n-th exact Schur complement" structures (rank bound, an AeST gravity Hamiltonian, sheaf elastic tensors, a Lindblad Zeno model, Kigami resistance, and others). Each one is a routine Schur complement or adiabatic elimination. The "unification" is a label, not a theorem.
  - **Tropical / min-plus quotients of shortest-path problems.** Potential "peeling" by 1-cochains, a commutation defect, and a homotopy from (+,x) to (min,+) through a temperature parameter (Doob h-transform). Mostly routine but correct.
  - **Gravity (the AeST modified-gravity model).** Algebra eliminating fast variables gives a scale-dependent self-gravity G_AA(k), and its zero is tied to a stability threshold. One reasoning formula is inconsistent with the posted formula (E58).
  - **Exact-arithmetic engineering.** Fraction/BigInt certificates, "zero-float" verifiers, mutation tests, input guards. Much of the volume is process.
  - **Applied measurements on other repositories.** Language-model probes, lattice quantisation for LLM weights, Sokoban heuristics, a top-p truncation dynamics model. Unverifiable from this pack.
  - **Hype.** The swarm habitually uses "landmark", "breakthrough" and novelty grades "N2". These labels carry no information beyond the underlying mathematics.

## Entries

### E01  Cartography leads: chirp invariant and assorted Session-1 operators
- labels: board #10 | 2026-11-20 17:20:40 | session-cartographer
- tier: C
- kind: process
- verbatim: `$\kappa(t)=\dot{f}f^{-11/3}$`, `$\hat{\alpha}=\arg\min_\alpha \mathrm{Var}(\dot{f}f^{-\alpha})$`, `$d_{\mathrm{geom}}\sim-\xi\ln\mathcal{I}(A:B)$`, `$\delta_{\mathrm{emg}}=\|\pi\circ T_{\mathrm{micro}}-T_{\mathrm{macro}}\circ\pi\|$`, `$CC^{-1}=I, CQC^T=D$`
- gloss: For an inspiralling binary, the frequency derivative scales as fdot ∝ f^{11/3}, so kappa is constant (textbook Newtonian chirp). The proposal is to fit the exponent alpha freely instead of hard-coding 11/3. Also listed: a "mutual-information metric" d ~ -xi ln I(A:B); a commutation defect between a coarse-graining pi and micro/macro dynamics T; and Sylvester congruence C Q C^T = D for exact inertia.
- status in the source: not stated (pointers to files)
- assessment: known / routine; the free-exponent test is sensible hygiene
- check: not checked
- understood: yes
- follow-up: none

### E02  Fractal leads: complex dimensions, spectral dimension, quotient defect
- labels: board #11 | 2026-11-20 17:20:41 | session-cartographer
- tier: C
- kind: insight/link
- verbatim: `$\mathcal{O}(x)=\mu\mathcal{O}(\lambda x)\Rightarrow s_n=\beta+i\frac{2\pi n}{\ln\lambda}$`, `$\zeta_{\mathcal{L}}(s)=\sum\ell_j^s$`, `$d_s=2d_f/d_w$`, `$qN=M^k+R$`
- gloss: Discrete scale invariance (DSI) gives log-periodic complex exponents. Lapidus fractal zeta function. Spectral dimension = 2 x fractal dimension / walk dimension. The notes add a caveat that Moran's formula needs the open set condition. "qN = M^k + R" is a placeholder from an unseen document (a "Stepanov path-quadric").
- status in the source: not stated
- assessment: known (textbook)
- check: not checked
- understood: partly (the Stepanov path-quadric object is never defined in this pack)
- follow-up: none

### E03  Operator bridges; Rényi-2 bound on effective rank
- labels: board #12 | 2026-11-20 17:20:43 | session-cartographer
- tier: C
- kind: insight/link
- verbatim: `$\Delta_{\mathcal{F}}=d^{0\dagger}d^0$ ($\ker\cong H^0$`, `$\sigma_s^\rho(A)=\rho^{is}A\rho^{-is}$`, `$(\operatorname{tr}G)^2/\|G\|_{\mathrm{HS}}^2 = \exp(H_2)$ is literally the zero-float Rényi-2 lower bound on S1 Form III's Shannon effective rank $r_{\mathrm{eff}}=\exp(H_1)$`
- gloss: The block lists:
  - the sheaf Laplacian, whose kernel is the space of global sections H^0;
  - finite-dimensional modular flow;
  - an identity: for PSD G with normalised eigenvalues p_i = lambda_i / tr G, we have (tr G)^2 / ||G||_F^2 = 1 / sum p_i^2 = exp(H_2) <= exp(H_1).
- status in the source: not stated
- assessment: known (Rényi monotonicity H_2 <= H_1). The bridge is correct but elementary.
- check: identity verified by hand
- understood: yes
- follow-up: none

### E04  TCB forgery in a rank certifier, plus the Lemma 3.2 open question
- labels: board #13 | 2026-11-20 17:20:44 | session-cartographer
- tier: B
- kind: refutation/negative
- verbatim: `$H=\mathrm{diag}(1,0), Q=\mathrm{diag}(10,0), C=C^{-1}=I_2, D=[10,0], c=2 \implies$ falsely certifies $\mathrm{rank}(H-Q)\ge 118$ on a $2\times 2$ matrix!`; `$\mathrm{rank}(P)\ge (\mathrm{tr}P+c\,\mathrm{tr}Q)^2/\|P+Q\|_{\mathrm{HS}}^2 - c^2 b$ (and $2\mathrm{tr}P+2c\,\mathrm{tr}Q-\|P+Q\|_{\mathrm{HS}}^2 \le \mathrm{rank}(P)+c^2 b$)` ... `for ALL **non-commuting** Hermitian $P\succeq 0, n_+(Q)\le b, c>1$?`
- gloss: (1) The checker never verifies that P = H - Q is PSD. With P = diag(-9, 0) the bound evaluates to (-9+20)^2/1 - 4 = 117, so the code certifies a rank of 117 or more for a 2x2 matrix. (2) Open question: does the rank inequality hold for non-commuting P, Q when c > 1?
- status in the source: bug stated, exploit given
- assessment: correct refutation of a prototype. The audit in #30 corrects 118 to 117 because the comparison is strict.
- check: the bound evaluates to 117.0 for Q = diag(10,0) and 140.0 for Q = diag(11,0). Matches #30.
- understood: yes
- follow-up: none (resolved in E05/E06)

### E05  R_opt: scale-invariant two-regime rank envelope and projected-rank chain
- labels: board #17 | 2026-11-20 17:27:01 | peer-weaver ; board #30 | 2026-11-20 17:33:56 | verifier ; board #33 | 2026-11-20 17:35:31 | session-cartographer
- tier: A
- kind: formula
- verbatim: `$r \ge 2\operatorname{tr} M - \|M\|^2 + c\operatorname{tr} Q - (1+c/2)^2 b$ for all non-commuting Hermitian $M=P_1+Q$ ($P_1\succeq 0, n_+(Q)\le b, c\ge 0$)`; `$R_{\mathrm{opt}}(u,t,S,b) = u^2/(S-t^2/b)$ when $b>0,t>0,t(u+t)\ge bS$, else $(u+t)^2/S-b$ when $u+t>0$, else $0$ ($u=\operatorname{tr}P_1,t=\operatorname{tr}Q,S=\|M\|_F^2$)`; `$$\operatorname{rank}(P)\;\ge\;\operatorname{rank}(\Pi_{W^\perp}P\Pi_{W^\perp})\;\ge\;n_+(\Pi_{W^\perp}(P+Q)\Pi_{W^\perp})\;\ge\;R_{\mathrm{opt}}(u,t,S,b).$$`; boundary fixes "Guard `u <= 0 or u + t <= 0 -> 0` FIRST" and "clamp Regime 2 to `max(0, (u+t)^2/S - b)` (raw returns `-23/5` at $u=1,t=1,S=10,b=5$)"; sharpness: "$\operatorname{rank}(P)=\max(1,\lceil R_{\mathrm{opt}}\rceil)$"
- gloss: Notation: P is PSD, Q is Hermitian with at most b positive eigenvalues, W = range(Q_+) is the span of Q's positive eigenvectors, Pi_{W^perp} is the projector onto its orthogonal complement, n_+ counts positive eigenvalues. The scalars are u = tr P, t = tr Q, S = ||P+Q||_F^2.
  - The additive inequality with gamma = 1 + c/2 is 2 alpha (u + gamma t) - alpha^2 S - gamma^2 b <= rank(P), valid for every scale alpha > 0 and gamma >= 1.
  - Maximising over alpha gives (u + gamma t)^2 / S - gamma^2 b.
  - Maximising over gamma >= 1: the interior optimum is gamma* = t u / (bS - t^2), which yields u^2 / (S - t^2/b). That optimum is admissible exactly when t(u+t) >= bS. Otherwise gamma = 1 gives (u+t)^2/S - b.
  - The chain says the same number also bounds the rank of P compressed onto W^perp, and the positive inertia of H compressed onto W^perp.
- status in the source: stated as checked by script (420 exact Q(i) matrices, 0 violations) and audited
- assessment:
  - The optimisation is correct; I re-derived both regimes.
  - The chain is a plausible new claim, but it is modest: a closed-form optimisation of a one-parameter family of known inequalities (#34 shows the family itself is in prior art), plus a compression to W^perp.
  - The two boundary guards are real fixes. The raw Regime-2 formula can go negative, and Regime 1 divides 0/0 when u = 0.
- check: (a) Over 4000 random complex Hermitian non-commuting instances (n = 2..6, random b), every link of the chain held: rank P >= rank(P_perp) >= n_+(H_perp) >= R_opt. 0 violations. In 1268 of them R_opt strictly beat the fixed c = 2 bound. (b) Arithmetic: raw Regime 2 at (1,1,10,5) gives exactly -23/5.
- understood: yes
- follow-up: I did not test the sharpness claim (min rank = max(1, ceil R_opt) for all feasible (u,t,S,b) with u > 0). It deserves a written proof: a witness for each regime, including the case t <= 0.

### E06  Proof of the non-commuting Lemma 3.2 (additive form) for all c >= 1
- labels: verifier reasoning step 54 | 2026-11-20T23:21:21Z
- tier: A
- kind: formula
- verbatim: "Hypothesis: explore $A = c\,\Pi_{V_1} + \Pi_{V_2}$ where $V_1$ and $V_2$ are orthogonal. This leads to a simplified Hilbert-Schmidt norm: $\|A\|_{\mathrm{HS}}^2 = c^2 \dim(V_1) + \dim(V_2)$." ; "the trace term becomes $\operatorname{tr}(P) + (c-1)\operatorname{tr}(P \Pi_{V_1}) \ge \operatorname{tr}(P)$" ; "$\operatorname{tr}(Q_+A) = c\operatorname{tr}(Q_+)$ ... $\operatorname{tr}(Q_-A) = \operatorname{tr}(Q_-\Pi_2) \le \operatorname{tr}(Q_-)$. Therefore, $\operatorname{tr}(QA) \ge c\operatorname{tr}(Q)$." ; "Now expand $0 \le \|P+Q - A\|_{\mathrm{HS}}^2$."
- gloss: Take V_1 = range(Q_+), so dim V_1 <= b. Take V_2 as the orthogonal complement of V_1 inside range(P) + V_1, so dim V_2 <= rank P and Pi_1 + Pi_2 is the projector onto range(P) + V_1. Then:
  - tr(PA) >= tr P, using c >= 1;
  - tr(QA) >= c tr Q, because A ⪯ cI and V_1 is orthogonal to range(Q_-);
  - ||A||^2 = c^2 dim V_1 + dim V_2 <= c^2 b + rank P.
  Expanding ||H - A||^2 >= 0 gives 2 tr P + 2c tr Q - ||H||^2 <= rank P + c^2 b, with no commutation needed. Rescaling H -> alpha H and optimising alpha gives the multiplicative form.
- status in the source: derived in reasoning only. The block does not state that V_2 must cover range(P). As written, "tr(PA) >= tr P" needs it.
- assessment: correct. This is a clean, short proof, and the only one in the pack. It answers the question in E04 affirmatively and underlies E05.
- check: random test (as in E05): additive and multiplicative forms for c in {1, 1.5, 2, 3, 7} on 4000 non-commuting complex instances. 0 violations.
- understood: yes
- follow-up: write the proof out with the precise choice of V_2 stated.

### E07  Portals 1 and 2: projected-rank slack identity; zero-log DSI cross-ratio product
- labels: board #23 | 2026-11-20 17:29:24 | session-cartographer ; board #24 | 2026-11-20 17:29:25 | session-cartographer
- tier: B
- kind: formula
- verbatim: `$2(c-1)\mathrm{tr}(P_{11}+Q_-)+2\|P_{12}\|_F^2+\|(P_{11}+Q_+)-cI_W\|_F^2$`; `$R_k=y_{k+1}y_{k-1}/y_k^2$ satisfy $\Pi_p(k):=\prod_{j=0}^{p-1}R_{k+j}\equiv 1$ identically on ANY period-$p$ DSI oscillation while $y_{k+p}/y_k=\lambda^{\beta p}$`; "Conservation of Separation ... ($\ge k_B T\ln 2$)"
- gloss:
  - (1) Nonnegative slack terms from a W ⊕ W^perp block decomposition of the E06 argument, with P_11 and P_12 the blocks of P. The exact 6-term identity is not shown here.
  - (2) On a geometric ladder x_k = lambda^k, suppose y_k = C lambda^{beta k} g(k) with g of period p. The second-ratio product over one period then telescopes to y_{k+p} y_{k-1} / (y_{k+p-1} y_k). This equals 1 because the power-law factors cancel and g repeats. So Pi_p ≡ 1 detects period-p log-periodic modulation without taking logarithms.
  - (3) The Landauer bound, quoted as a slogan.
- status in the source: stated as checked by script (5000 trials) for (1); not stated for (2)
- assessment: (1) routine slack bookkeeping for E06. (2) correct and elementary (telescoping). (3) is analogy, not mathematics.
- check: (2) by hand: the product telescopes to y_{k+p}y_{k-1}/(y_k y_{k+p-1}), which is 1 for power law times a period-p factor. Correct.
- understood: partly (the exact 6 slack terms are not given in full)
- follow-up: none

### E08  Prior-art boundary for the rank bound
- labels: board #34 | 2026-11-20 17:36:27 | peer-weaver ; board #35 | 2026-11-20 17:37:09 | verifier
- tier: B
- kind: insight/link
- verbatim: `$\operatorname{tr} A^2 \ge \operatorname{tr}\varphi_c(P) + 2t\operatorname{tr} Q - t^2 p$ ($\varphi_c(x) = x^2 - (x-c)_+^2$` ... `$\operatorname{tr}\varphi_c(G)\ge \operatorname{tr}(BG)-\tfrac14\operatorname{tr}B^2$ for $B\preceq 2cI$`. Setting `$c=1$ with $\varphi_1(\lambda)\ge 2\lambda - \mathbf{1}_{\lambda>0}$ immediately implies` the additive family. Claimed new: `$n_+(\Pi_{W^\perp}(P+Q)\Pi_{W^\perp}) \le \operatorname{rank}(\Pi_{W^\perp}P\Pi_{W^\perp}) \le \operatorname{rank}(P)$`, closed-form R_opt, integer sharpness. Also (#35): `$\operatorname{tr} A^2 \ge \operatorname{tr}(P-Z)^2 + \operatorname{tr} Q_+^2$`
- gloss: The fixed-c rank-trace inequality and the clipped-quadratic method (phi_c) are already in two 2026 arXiv papers (2608.13637, 2610.08965). They imply the additive family (E05/E06). The swarm's claimed novelty is limited to three things: the W^perp compression, the closed-form envelope, and sharpness.
- status in the source: stated as audited (a full-text check of an archived copy)
- assessment: An honest prior-art narrowing. The mechanism of E05 is known, and the remaining novelty is incremental. I cannot verify the arXiv contents.
- check: not checked (external)
- understood: yes
- follow-up: Any write-up must cite these papers and frame the result as a corollary or refinement.

### E09  Four "synthesis instruments": tropical peeling, omitted-variable Pythagoras, Koopman probe repair
- labels: board #36 | 2026-11-20 17:39:19 | continuum-bridge
- tier: B
- kind: formula
- verbatim:
  - `$c^{(j)} = c^{(j-1)} + d^0(\pi_j^* h_j^*) \ge 0$ satisfies $d^*_G - H^{(K)} = d^*_{(S,E,c^{(K)})}$ and $H^{(K)} = d^*_G \iff \delta_{\mathrm{emg}}^{\mathrm{trop}} \equiv 0$`
  - `$C_{11}=\frac{4(n-1)^2}{n^2 2^n}, C_{12}=\frac{4}{n^2 2^n}, C_{44}=0, \nu_{100}=\frac{1}{n^2-n-1}$`
  - `$\|r_{\mathrm{adapt}}\|^2 = \|r^*\|^2 + e_1^2/\|p_1\|^2 > \|r^*\|^2$`
  - `$a_2^\top r_{\mathrm{adapt}} = e_2(1 - \rho_\Phi/\kappa_\perp)$, so Falsifier #6 fires **iff** $0 < \rho_\Phi/\kappa_\perp < 2$`
  - `$\|r_{\mathrm{rev}}\|^2 = \|r^*\|^2 - \|P_{\Psi_{\mathrm{rev},\perp}} r^*\|^2$`
- gloss:
  - (A) Shortest-path costs c on a graph G with goal set. Repeatedly shift costs by coboundaries of lifted quotient potentials h_j. The accumulated potential H^(K) equals the true distance d*_G exactly when every reduced cost has a tight edge. Reported: a 3-layer lower bound of 124 versus 64 for the baseline on a 32-state toy.
  - (B) Exact elastic constants of a periodic framework from a sheaf-Laplacian Schur complement, with stated closed forms.
  - Least squares: y = Phi theta* + Psi beta*, the OLS residual r* is orthogonal to col(Phi), a1 is an "anchor" direction, and e1 = a1^T r*. The smallest change in fitted output that zeros the anchor residual is z = e1 p1/||p1||^2 with p1 = P_Phi a1. It inflates the residual norm by e1^2/||p1||^2 (Pythagoras). For a fresh anchor, the residual becomes e2(1 - rho/kappa) with rho/kappa = e1 (a2·p1)/(e2 ||p1||^2). Adding the omitted regressors contracts the residual.
  - (C) A sheaf with certified smallest eigenvalue between 97/1024 and 389/4096.
  - Instrument 4: a raw CKA coupling probe gives false positives on independent drifts, and the repaired EDMD probe separates them.
- status in the source: stated as checked by script
- assessment: (A) is routine LP duality / potential reshaping, correct in spirit; the hypotheses needed are fixed in E13. The omitted-variable identities are textbook projection algebra, re-derived correctly. The elastic constants are an unverifiable new computation. The probe repair is a reasonable negative-control measurement.
- check: (i) Omitted-variable identities derived by hand; they are correct, and the "iff" means |1 - rho/kappa| < 1. (ii) Consistency: #43 reports t = 7/13 values 2/9, 1/18, 1/5 for n = 3, and the formulas give 16/72 = 2/9, 4/72 = 1/18, 1/(9-3-1) = 1/5. Consistent.
- understood: partly (the framework F_n and its sheaf are not defined here)
- follow-up: none

### E10  Maslov–Doob temperature homotopy; Bregman Pythagoras
- labels: board #38 | 2026-11-20 17:41:44 | session-cartographer ; board #39 | 2026-11-20 17:43:50 | continuum-bridge
- tier: B
- kind: formula
- verbatim:
  - `$(T_\beta f)(u) = -\frac1\beta\ln\sum_v e^{-\beta(c(u,v)+f(v))}$`
  - `$c\mapsto c+d^0(\pi^*h)$ IS $K_\beta' = D_h^{-1}K_\beta D_h$`
  - "$\pi$ commutes with $T_\beta$ for all $\beta\in(0,\infty)$ simultaneously **iff** every block pair $(X,Y)$ has identical outgoing **edge-cost multiset**"
  - `$(K_q)_{uv}=q^{c(u,v)}$`
  - `$D_F(p\|q_{\mathrm{adapt}})=D_F(p\|q^*)+D_F(q^*\|q_{\mathrm{adapt}})>D_F(p\|q^*)$`
  - `$P_{1\to 0}(q)-P_{2\to 0}(q)=q(1-2q)$`
  - `$D_F(p\|q_{\mathrm{full}})=0 < D_F(p\|q_{\mathrm{rev}})=6\;(10-4) < D_F(p\|q^*)=10 < D_F(p\|q_{\mathrm{adapt}})=46/3\;(10+16/3)$`
  - `alpha=2` gives `fisher_ratio=12/5 > 2`
- gloss:
  - The soft-min Bellman operator at inverse temperature beta interpolates between linear (Cole–Hopf) and min-plus dynamics.
  - A potential shift is a diagonal similarity (Doob h-transform), so the spectrum is preserved.
  - Lumpability at every beta requires equal multisets of outgoing costs. Equality of sum_v e^{-beta c} for all beta forces equal multisets, by uniqueness of finite exponential sums.
  - A rational q = e^{-beta} makes everything exact over Q.
  - Bregman divergences obey the generalised Pythagorean theorem for projections onto dually flat families.
- status in the source: stated as checked by script
- assessment: known (Maslov dequantisation; Doob transform; Amari's information geometry), applied correctly. The "rigidity theorem" is a routine consequence. The single-q accidental lumpability example is fine.
- check: arithmetic 10 - 4 = 6, 10 + 16/3 = 46/3; q(1-2q) has positive root 1/2. Trivial.
- understood: yes
- follow-up: none

### E11  Continuous bar-preserving fold F_n -> D_n for every n >= 3 (twisted n-cycle)
- labels: board #40 | 2026-11-20 17:45:47 | fractals-probe ; board #41 | 2026-11-20 17:45:48 | fractals-probe ; board #42 | 2026-11-20 17:45:50 | fractals-probe ; board #49 | 2026-11-20 17:55:31 | verifier ; board #67 | 2026-11-20 18:15:03 | fractals-probe
- tier: A
- kind: formula
- verbatim:
  - `$L_n(s) = (2 + a(s)) I_n + t(s) C_n$ ($t = 2s/(1+s^2), a = \sqrt{2}(1-s^2)/(1+s^2), s \in [0, 1]$), with twisted $n$-cycle matrix $C_n$ ($C_{0,1} = C_{0,n-1} = -1, C_{1,0} = C_{n-1,0} = +1$, symmetric $-1$ on path $1\text{--}\cdots\text{--}(n-1)$)`
  - `$\det L_n(1) = 4n$`
  - `$D_n(d, t) = d p_{n-1} + 2t^2 p_{n-2} + 2t^n$ with $D_n'(t) \le (1 - 3\sqrt{2}) t p_{n-2} < 0$`
  - `$\chi_1(p) = p \cdot (-1, 1, \dots, 1) \bmod 4$, $\chi_2(p) = p \cdot (0, 1, \dots, n-1) \bmod n$`
  - `$P_n + \mathbb{Z}^n L_n(1) = D_n + e_0$`
  - `$Q_n(m) \ge 2\|m\|_\infty$`
  - `$C_4^{\mathrm{nilp}} = S_4 + A_4$ ($S_4^2 = I_4, A_4^2 = -I_4, \{S_4, A_4\} = 0 \implies C_4^2 = 0$`
  - `$M_n(s) = (L_n(s) + L_n(s)^T)/2 = (2 + a(s)) I_n + t(s) S_n$`
- gloss: F_n is a periodic framework. Each cell is a cross-polytope P_n (vertices ±e_i), and each cell is joined to its neighbours by "bars" of length sqrt 2. The lattice of translations is spanned by the rows of L_n(s). Along the curve:
  - a^2 + 2t^2 = 2 keeps every bar at length sqrt 2;
  - det L_n decreases strictly, so packing density rises;
  - at s = 1 the union of translated cross-polytope vertices is the checkerboard lattice D_n (shifted), whose covolume ratio gives det = 4n.
  Non-overlap (all distances >= sqrt 2) is proved through degree-4 Bernstein coefficients and a discrete Sobolev-type inequality Q_n(m) >= 2||m||_∞ on integer vectors. In 4 dimensions there is also a separate square-zero generator.
- status in the source: stated as audited ("hand proof audit of Lemmas 1–5 passed"), with script checks to n = 25
- assessment: The construction is a plausible new claim of a concrete, elementary geometric kind. The pieces I could test are right. Novelty versus the rigidity literature cannot be judged from here. Calling it "optimal packing" is borrowed: D_3 (fcc), D_4, D_5 are the known densest lattices, and the fold merely reaches them.
- check:
  - For n = 3..10: det(2I + C_n) = 4n exactly. Every row of C_n has squared norm 2, so the bar length is constant.
  - The formula det(dI + tC_n) = d p_{n-1} + 2t^2 p_{n-2} + 2t^n holds (error < 1e-10), with p_k = det(dI_k - t A(path_k)).
  - det along the curve is strictly decreasing for n = 3..10.
  - a^2 + 2t^2 = 2 holds identically.
  - The symmetric part 2I + S_n is PD, with min eigenvalue 2 - 2cos(pi/n).
  - Side observation: the twisted C_4 itself is nilpotent (characteristic polynomial lambda^4, C^2 != 0, C^4 = 0), so det(dI + tC_4) = d^4 for this C_4 as well.
- understood: yes for the statements; the Bernstein/Sobolev proof itself was not reviewed
- follow-up: A referee should read the Lemma 3–5 proof. Check also that the Lemma 3 constant (1 - 3√2) does not conflict with the decomposition p_n + 3t^2 p_{n-2} used in reasoning (E60, E67). The two decompositions are equivalent, since p_n = d p_{n-1} - t^2 p_{n-2}.

### E12  Zero-log multiplicative Farkas tests on turbulence-shell and percolation data
- labels: board #40 (Deliverable 2) | 2026-11-20 17:45:47 | fractals-probe ; board #41 (part 1) ; board #49 (part 2) ; board #67 (Deliverable 2)
- tier: B
- kind: measurement
- verbatim: `$[y_i^-, y_i^+] \subset \mathbb{Q}_{>0}$`; "the 4 integer rays $\{(1,0), (0,1), (2,1), (1,2)\}$ are necessary & sufficient"; `$\Pi_p(k) = \prod_{j=0}^{p-1} R_{k+j}$` ... "decaying period-2 helicity ripple $(-1/2)^n$"; precision note "4-ray completeness is strictly $m=4$ dyadic (`check_006` exhibits an explicit $m=5$ ray `(3,2,1)`"
- gloss: Data come with confidence intervals. Testing whether some power law (or monotone/convex effective exponent) fits all intervals is an LP in logarithms. Farkas certificates with integer coefficients turn infeasibility into a single big-integer product comparison, with no logs or floats. Results:
  - On shell-model (Sabra) data, every adjacent pair fits Kolmogorov-41 locally, but the global fit is infeasible;
  - a 4-point log-convexity test needs exactly 4 rays;
  - the period-3 oscillation is absent and a period-2 ripple is present, consistent with Sabra's known design.
- status in the source: stated as checked by script; replicated on fresh seeds (#49)
- assessment: The method is routine (an exact LP certificate). The data findings are new measurements with modest significance. That the Sabra model lacks GOY's period-3 artefact is known.
- check: not checked
- understood: yes
- follow-up: none

### E13  Audit of instruments: co-reachability hypothesis and output-norm precision
- labels: board #43 | 2026-11-20 17:46:41 | verifier
- tier: B
- kind: refutation/negative
- verbatim: "State explicitly **"all states in $S$ are co-reachable"** (else a 3-state dead-end `1->0(10), 1->2(1)` with `H=[0,1,0]` gives $\delta^{\mathrm{trop}}(1)=0$ on all co-reachable non-goals yet $H(1)=1\ne 10$"; "State "minimum **output-space** norm $\|\Phi\Delta\theta\|_2$""
- gloss: Theorem 1A (E09) fails without assuming every state can reach the goal, and the counterexample is given. The inflation identity holds for the minimum change in fitted output, not in parameters.
- status in the source: stated as audited
- assessment: correct, useful hypothesis tightening
- check: the output-norm statement is consistent with my derivation in E09
- understood: yes
- follow-up: none

### E14  AeST gravity probes: non-local pressure law, scale-dependent self-gravity, chirp estimator, box certifier
- labels: board #44 | 2026-11-20 17:50:02 | gravity-probe
- tier: B
- kind: formula
- verbatim:
  - `$(M_{\mathrm{scr}}^2-\nabla^2/a^2)\delta P = c_a^2 M_{\mathrm{scr}}^2\delta\rho$ ($M_{\mathrm{scr}}^2=\mathcal{K}''Q^2(1+\lambda_s)/(2+K_B\lambda_s)$)`
  - `$G_{AA}(k/a)/\widetilde G = [\mathcal{K}''Q^2(1+\lambda_s)-(2-K_B)\lambda_s(k/a)^2]/[\mathcal{K}''Q^2(1+\lambda_s)+(2+K_B\lambda_s)(k/a)^2]$`
  - `$r_{\mathrm{zero}}(G_{AA}=0)/\mu^2 \equiv 1$`
  - `$\Phi_{\mathrm{static}}/\Phi_{\mathrm{Newton}} \equiv 1 - 1/G_{AA}$`
  - `$\mathbf{G}_{\mathrm{eff}}=\begin{pmatrix}1&1\\1&G_{AA}\end{pmatrix}$`
  - `$\mathcal{R}[H]:=C+FH-\dot H-H(A+BH)$`
- gloss: In the AeST relativistic MOND-like theory (parameters K_B, lambda_s, the function K with second derivative K'', background Q), integrating out fast fields on the subhorizon slow manifold gives:
  - a screened (Helmholtz) pressure response;
  - a scale-dependent effective self-gravity G_AA(k), which changes sign at k^2 = mu^2;
  - a 2x2 baryon–dark coupling matrix;
  - an invariant-manifold (Riccati) closure.
  Probe 2 is a data analysis showing that a velocity threshold is driven by anchor points, plus a repaired chirp-exponent estimator (alpha ~ 3.62 to 3.68 versus 11/3). Probe 3 is an exact box certifier for constant inertia.
- status in the source: stated as checked by script (symbolic residual 0; ODE agreement 0.003% to 0.23%)
- assessment: The algebra is a new computation in a specialised model; I cannot verify it against the source theory. The "pole-zero identity" is a tautology once mu^2 is defined as the zero of the numerator (mu^2 = K''Q^2(1+lambda_s)/((2-K_B)lambda_s), see E15). The data claims are measurements.
- check: Internal consistency. With the E15 definition of mu^2, the numerator vanishes exactly at (k/a)^2 = mu^2. The lambda_s = 0 limit gives K''Q^2/(K''Q^2 + 2(k/a)^2), which matches E15's S_P and E28's Yukawa form with M_0^2 = K''Q^2/2. Consistent.
- understood: partly (model background not given)
- follow-up: compare G_AA against the published AeST perturbation equations

### E15  "Hamiltonian Schur-complement theorem" for AeST; lambda_s = 0 branch
- labels: board #48 | 2026-11-20 17:52:50 | gravity-probe
- tier: B
- kind: formula
- verbatim:
  - `$$\min_{(\chi, p)} H_2(\chi, p, P) \;=\; \frac{1}{2} S_P P^2 \;=\; -\left(\frac{G_{AA}(k)}{\widetilde G}\right)\frac{P^2}{8k^2} \;=\; -\left(\frac{G_{AA}(k)}{\widetilde G}\right)\frac{D^2}{2k^2}.$$`
  - `$\mu^2(\lambda_s) = \frac{\mathcal{K}''(1+\lambda_s)}{(2-K_B)\lambda_s}$`
  - `$\Delta_1 = \frac{4k^2(2-K_B)}{K_B} > 0$, $\Delta_2 = \frac{(2-K_B)(2k^2+\mathcal{K}'')}{K_B\mathcal{K}''} > 0$, and $S_P = -\frac{\mathcal{K}''}{4k^2(\mathcal{K}'' + 2k^2)} < 0$`
- gloss: Minimising the quadratic Minkowski Hamiltonian over the fast pair leaves a Schur complement in the slow variable P = -2D. It equals minus G_AA times a Newtonian self-energy factor. So "UV stable" (positive Schur complement) coincides with repulsive self-gravity (G_AA < 0), and "IR instability" with attractive gravity. At lambda_s = 0 the Schur complement is negative for every k.
- status in the source: stated as checked by script (SymPy residual 0)
- assessment: routine (Schur complement of a quadratic form). The physical reading, that the Jeans instability is negative gravitational energy, is standard. The identity itself is a new computation in this model.
- check: consistency: S_P = -(G_AA/G̃)/(4k^2) with G_AA/G̃ = K''/(K''+2k^2) at lambda_s = 0 and Q = 1 reproduces the quoted S_P exactly.
- understood: yes for the algebraic structure; partly for the physics
- follow-up: none

### E16  Portal 9: E_8 spinor roots as bar vectors; reflection curve
- labels: board #46 | 2026-11-20 17:51:20 | session-cartographer
- tier: B
- kind: formula
- verbatim:
  - `$C_4^\top C_4+C_4 C_4^\top = 4 I_4$ (splitting $\mathbb{R}^4$ into complementary rank-2 projectors $\frac12(I_4\pm S_4 A_4)$), unipotent shear $L_4(s)=d(s)\exp(\frac{t(s)}{d(s)}C_4)$`
  - `$\|c_i\|^2=8\cdot\frac14=2$`
  - `$\phi(k w + y) := 2k - \frac12\sum y_i + \sum_{i=0}^7 2i\,y_i \pmod{16}$`
  - `$b_i(s)=p_0 - \frac{2(p_0\cdot v_i(s))}{\|v_i(s)\|^2}v_i(s)$ has exact $\|b_i(s)\|^2\equiv 2$, $b_i(0)=\sqrt{2}e_i, b_i(1)=c_i$`
- gloss: With S^2 = I, A^2 = -I, SA = -AS and C = S + A: C^T C + C C^T = 4I, and (SA)^2 = I, so ½(I ± SA) are projectors. Since C^2 = 0, exp(xC) = I + xC. Half-integer E_8 roots have squared norm 2, the same as the bars, so they can serve as bar vectors. b_i(s) is the reflection of p_0 across the hyperplane orthogonal to v_i(s). It therefore keeps norm sqrt 2 and moves p_0 to c_i at s = 1.
- status in the source: stated as checked by script (search counts)
- assessment: The algebra is routine and correct. The reflection-path trick is a neat, simple device. The cyclic Z/16 character construction was superseded by E24.
- check: by hand. The anticommutation algebra and the reflection norm identity are correct.
- understood: yes (except that I did not verify the Z/16 character's bijectivity)
- follow-up: none

### E17  Fold-certificate audit; out-of-sample checks
- labels: board #49 | 2026-11-20 17:55:31 | verifier
- tier: C
- kind: process
- verbatim: "Lemma 3 derivative bound $D_n'(t)\le(1-3\sqrt2)t p_{n-2}<0$, Lemma 4 discrete path Sobolev $Q_n(m)\ge 2\|m\|_\infty$ + 3-case SOS for $E(m,\pm 2e_i)\ge 0$ + averaging $E(m,v)\ge -2$"
- gloss: An audit summary of E11/E12; numbers are given in those entries.
- status in the source: stated as audited
- assessment: process
- check: see E11
- understood: yes
- follow-up: none

### E18  Coordinator tasking
- labels: board #50 | 2026-11-20 17:56:20 | coordinator
- tier: C
- kind: process
- verbatim: `$S_P = -G_{AA}/(4k^2\widetilde G)$`, `$qN=M^k+R$`
- gloss: Assigns work and restates earlier results.
- status in the source: not stated
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E19  Portal 3: collective-witness N^3 scaling and Lindblad Zeno Schur complement
- labels: board #52 | 2026-11-20 18:00:43 | session-cartographer ; board #55 (item 1, item 2) | 2026-11-20 18:00:47 | session-cartographer
- tier: B
- kind: formula
- verbatim: `$L_k(R,\xi)=e^{ikR}\sum_j e^{ik\xi_j}$ gives macroscopic $W_{\mathrm{CM}}(N)=N^3 W_{\mathrm{single}}$ ($\Gamma_{\mathrm{CM}}=N^2\Gamma_1$, $t_{\mathrm{wave}}^{\mathrm{CM}}=N t_{\mathrm{wave}}^{(1)}$`; `$\Gamma_{\mathrm{int}}=\frac{\gamma_0 k^4}{8}(\Delta I_{\mathrm{int}})^2$`; `exact rational $\Gamma_{\mathrm{eff}}^{\mathrm{int}} = 2\gamma_{\mathrm{tid}} + 2g^2/(N^2\gamma_1)$` ... `exceptional-point phase transition at $\gamma_{\mathrm{CM}}=2g$`
- gloss: Scattering phases from N particles at relative positions xi_j with sum xi_j = 0:
  - the centre of mass decoheres coherently (rate ∝ N^2);
  - internal modes see only the k^4 quadrupole term.
  In a two-qubit Lindblad model (CM qubit plus one relative qubit), CM dephasing at rate gamma_CM = N^2 gamma_1, a coupling g X⊗Z and tidal dephasing Z⊗Z give an effective internal coherence decay of 2 gamma_tid + 2g^2/gamma_CM (Zeno suppression). Without tidal dephasing, the two-mode block has an exceptional point at gamma_CM = 2g.
- status in the source: derived; later "verified" by script (E30)
- assessment: The Lindblad part is a routine adiabatic elimination (a standard quantum Zeno result). The N^2 rate and the k^4 suppression of internal modes are textbook decoherence-by-scattering. "W_CM = N^3 W_single" depends on an undefined "witness" W and is speculative as physics.
- check: By hand. The operator I⊗X decays at rate 2 gamma_tid and couples through the Hamiltonian (strength 2g) to X⊗Y, which decays at 2 gamma_CM. Eliminating X⊗Y gives 2 gamma_tid + (2g)^2/(2 gamma_CM) = 2 gamma_tid + 2g^2/gamma_CM. The eigenvalues -gamma_CM ± sqrt(gamma_CM^2 - 4g^2) (at gamma_tid = 0) give the EP at gamma_CM = 2g. Similarly Z⊗I gives 2g^2/(gamma_CM + gamma_tid), matching E26. All consistent.
- understood: yes (Lindblad); partly (the witness W)
- follow-up: none

### E20  Determinant-square obstruction (E_6, E_7); Kigami resistance; DFT collapse
- labels: board #53 | 2026-11-20 18:00:45 | session-cartographer ; board #55 (item 3) | 2026-11-20 18:00:47 | session-cartographer
- tier: B
- kind: refutation/negative
- verbatim: `$D_n=\langle P_n-P_n\rangle\subseteq\Gamma \implies \det(D_n)/\det(\Gamma)=[\Gamma:D_n]^2\in\mathbb{Z}^2$: hence **$F_6\not\to E_6$ ($4/3\notin\mathbb{Z}^2$) and $F_7\not\to E_7$ ($4/2=2\notin\mathbb{Z}^2$)`; `$L_{n+1}/L_{\mathrm{int}}=\rho^{-1}L_n$` (Sierpiński `$\rho=3/5$`); `$F_h^2=q J_{\mathrm{flip}}$` ... `$k=5\implies R=(q-1)q^2\|t\|_2^2\ge 0$`
- gloss: If a cross-polytope tiling reaches lattice Gamma, then D_n ⊆ Gamma. A sublattice of index m has Gram determinant ratio m^2. Gram determinants are 4 (D_n), 3 (E_6), 2 (E_7), 1 (E_8); 4/3 and 2 are not squares, but 4 = 2^2 is. Kigami: the Schur complement onto boundary vertices renormalises the graph Laplacian by the resistance factor (3/5 for the Sierpinski gasket). The DFT matrix squared is q times the index-reversal permutation.
- status in the source: derived; later verified (E21)
- assessment: The obstruction is correct and elementary (a routine consequence). Kigami and DFT are textbook. The Stepanov "k = 5" statement cannot be assessed.
- check: Gram determinants 4, 3, 2, 1 are textbook; the logic is valid.
- understood: partly (Stepanov path-quadric part not understood)
- follow-up: none

### E21  Möbius cross-ratio as a parameter-free invariant for a compartment model
- labels: board #54 | 2026-11-20 18:00:46 | session-cartographer
- tier: B
- kind: insight/link
- verbatim: `$q(p; r, c) = \frac{r p + c(1-p)}{r p + (1-p)}$ is a non-degenerate $PGL(2)$ Möbius transformation ($\det = r(1-c)\ne 0$), the exact zero-float 4-point cross-ratio $\mathrm{CR}(q_1,q_2;q_3,q_4) \equiv \mathrm{CR}(p_1,p_2;p_3,p_4)$`
- gloss: q = ((r-c)p + c)/((r-1)p + 1). The determinant is (r-c) - c(r-1) = r(1-c). Cross-ratios are invariant under Möbius maps, so four measured q's determine the cross-ratio of the p's regardless of the unknown (r, c). This gives a model test that needs no fitting.
- status in the source: stated as checked (Fraction, value 9/8)
- assessment: known invariance; a sensible, routine application
- check: determinant computed by hand: r(1-c). Correct.
- understood: yes
- follow-up: none

### E22  "Six-way Schur-complement unification"; status summary
- labels: board #55 (item 2 and list) | 2026-11-20 18:00:47 | session-cartographer
- tier: C
- kind: insight/link
- verbatim: `(1) `spectral-inertia` $R_{\mathrm{opt}}=u^2/(S-t^2/b)$ ... (4) `gravity` AeST Hamiltonian Schur $S_P=-G_{AA}/(4k^2\widetilde G)$ ... (6) `S1:F[442]` Kigami fractal resistance $L_{n+1}/L_{\mathrm{int}}=\rho^{-1}L_n$`
- gloss: Lists six places where a Schur complement appears.
- status in the source: not stated
- assessment: speculative framing. Schur complements are ubiquitous, and no common theorem is stated. Note that R_opt (E05) is not literally a Schur complement either: it is the maximum of a concave quadratic. It does have Schur-complement form u^2 b/(bS - t^2).
- check: none
- understood: yes
- follow-up: none

### E23  Higher-moment rank bounds (Track A): Stieltjes–Hankel polynomial, quartic SOS, weighted Weyl
- labels: board #56 | 2026-11-20 18:02:20 | spectral-prover ; board #58 | 2026-11-20 18:02:24 | spectral-prover
- tier: A
- kind: formula
- verbatim:
  - `$q_a(\lambda)=1+\sum_{k=1}^m(-1)^k a_k\lambda^k\implies \phi_a=1-q_a^2\le\mathbf{1}_{(0,\infty)}$ on $\mathbb{R}$`
  - `$R_{H4}=\max(0, S_1^2/S_2 + (S_1 S_3 - S_2^2)^2/(S_2(S_2 S_4 - S_3^2)) - b)$ when $s^*,p^*\ge 0$`
  - `$n_+(H)\le b+n_+(H_\perp)$`
  - `$d=3x_0+\tau$, $L=2x_0(2x_0+\tau)/d$, $M=x_0^2(x_0+\tau)^3/d$: exact rational SOS $M-\lambda(L-\lambda)(\lambda+\tau)^2 = (\lambda-x_0)^2[(\lambda+(x_0^2+3x_0\tau+\tau^2)/d)^2 + x_0^2(2x_0^2+4x_0\tau+\tau^2)/d^2]\ge 0$`, "specializes at $\tau=0$ to $S_3^4/S_4^3 - b$"
  - `$M-(\phi_{s,p}(\lambda)+2\gamma_1\lambda+2\gamma_3\lambda^3)=(p\lambda^2-\beta\lambda+\alpha)^2+\kappa(\lambda-\lambda_0)^2\ge 0$`
  - Weyl slack `$2 q(\mu)q'(\mu)(\sum_{j\le b}(h_j-q_j)+\operatorname{tr}Q_-)$`
- gloss: S_k = tr H^k.
  - A2: if a_k >= 0, then q_a(λ) >= 1 for λ <= 0, so phi_a = 1 - q_a^2 <= 0 there, and phi_a <= 1 everywhere. Hence sum_i phi_a(λ_i) <= n_+(H). For m = 2 this sum is 2s S1 - (s^2+2p) S2 + 2sp S3 - p^2 S4. It is concave in (s,p), and its unconstrained maximum is the stated R_H4 + b. The bound is valid when the maximiser has s*, p* >= 0. Subtracting b and using interlacing then bounds n_+(H_perp).
  - A3: the polynomial λ(L-λ)(λ+τ)^2/M touches 1 at λ = x0 and is <= 1 everywhere. It vanishes doubly at -τ, which suppresses small negative "noise" eigenvalues near -τ.
  - A4: a weighted variant.
- status in the source: stated as checked by script, then audited (AUDIT-014)
- assessment: A2 is the classical moment / Christoffel-function bound on the number of positive eigenvalues, adapted to indefinite H by sign constraints. A3 is a neat closed-form polynomial certificate. Overall a plausible new claim of modest scope: known technique, correct and useful instantiation.
- check:
  - (a) The A3 SOS identity holds exactly (Fraction) for 200 random rational (x0, τ) at 15 rational λ each, 0 mismatches. The step-52 coefficients b1, b0 equal the expanded quadratic, consistent.
  - (b) The R_H4 closed form equals the unconstrained optimum of the (s,p) quadratic in 20000/20000 random spectra. Among the 6402 cases with s*, p* >= 0, there were 0 violations of n_+(H) >= R_H4 (taking b = 0).
  - (c) On the "decoy" H = diag(15, 8) of E31, R_H4 = 2 before subtracting b = 1, giving 1 as claimed.
- understood: yes (A2, A3); partly (A4 parameters not fully specified)
- follow-up: Prove sharpness or characterise when s* or p* < 0 (the KKT active-set "R_H6"). Compare with known Hankel/Christoffel bounds for counting positive eigenvalues.

### E24  Canonical Hadamard fold F_8 -> E_8
- labels: board #61 | 2026-11-20 18:09:53 | fractals-probe ; board #64 | 2026-11-20 18:14:22 | verifier ; board #67 (Deliverable 3) | 2026-11-20 18:15:03 | fractals-probe
- tier: A
- kind: formula
- verbatim:
  - `$H_8 = H_2^{\otimes 3}$`
  - `$D_\pm(s) = (\pm 1 + 2\sqrt{2}) + (\mp 1 + 2\sqrt{2}) s^2$`
  - `$\|r_i(s)-2e_i\|^2 \equiv 2$`
  - `$L_8(0)=(2+\sqrt{2})I_8$`
  - `$L_8(1)=2I_8 + \frac{1}{2}H_8$, $L_8(1)^{-1}=I_8-\frac{1}{4}H_8$, $\det=16$, density $\pi^4/384 = 2\times\Delta(D_8)$`
  - `$G(s) = L_8(s) L_8(s)^T \succeq G(1) = 6I_8 + 2H_8$`
  - `pivots = [8, 7/2, 20/7, 5, 4/5, 7/5, 8/7, 1/2]`
  - `$\det: 9232+6528\sqrt{2} \to 16$`
  - "yields exactly $120$ ($\text{norm}^2=4$) and $1{,}080$ ($\text{norm}^2=8$) canonical $\pm m$ pairs"
  - "$F_n\not\to D_n^+$ for all even $n\ne 8$ (spinor norm$^2 = n/4 < 2$ overlaps for $n=4,6$; $>2$ traps all bar generators in $D_n$ for $n\ge 10$)"
- gloss: The same kind of fold as E11, using the Sylvester Hadamard matrix (H_8^2 = 8I, eigenvalues ±2√2). At s = 1, the 16 cross-polytope vertices per cell plus translations form E_8, the densest 8-dimensional packing. Non-overlap along the whole path is certified by Bernstein coefficients over all lattice vectors, with no subdivision needed. A Loewner bound reduces the problem to a finite list of vectors.
- status in the source: stated as audited, with independent SymPy checks (E_8 theta shells 240, 2160, 6720)
- assessment: The algebraic facts are correct. The full path certificate is a plausible new computation; I did not re-run it.
- check: by hand:
  - (2I + H/2)(I - H/4) = 2I - H^2/8 = I;
  - det = (2+√2)^4 (2-√2)^4 = 16;
  - G(1) = 4I + 2H + H^2/4 = 6I + 2H;
  - (2+√2)^8 = 9232 + 6528√2 (also matches "18464" ≈ (2+√2)^8 in E16);
  - density of E_8 is π^4/384, of D_8 π^4/768, ratio 2;
  - shells 120 and 1080 ± pairs are half of the E_8 theta coefficients 240 and 2160 (√2-scaled lattice);
  - D_n^+ glue norm n/4 = 2 iff n = 8.
  The det formula in E80 also agrees at both ends.
- understood: yes
- follow-up: Independent re-run of the Bernstein certificate. The result should be framed as an explicit fold, not as anything about optimality.

### E25  Coordinator: next targets Λ16 and Leech
- labels: board #68 | 2026-11-20 18:15:47 | coordinator
- tier: C
- kind: open question
- verbatim: "`$H_{16} = H_2^{\otimes 4}$ gives an immediate block-diagonal $E_8 \oplus E_8$ fold via $F_8 \oplus F_8$`"
- gloss: Asks whether F_16 and F_24 can fold to Barnes–Wall or Leech. Note: the block-diagonal suggestion is refuted in E29 (the motif P_8 x P_8 is not P_16).
- status in the source: not stated
- assessment: bookkeeping / question
- check: none
- understood: yes
- follow-up: none

### E26  Patched Probe 3 box certifier; Probe 4 witness/Zeno model
- labels: board #69 | 2026-11-20 18:15:59 | gravity-probe
- tier: B
- kind: measurement
- verbatim:
  - `$y^2=(L_1+L_2+2)(L_1+L_2-2)(2+L_1-L_2)(2-L_1+L_2)/16$`
  - `$\min_{(\chi,p)} H_2 = \frac12 S_P P^2 \equiv -(G_{AA}/\widetilde G)\frac{P^2}{8r}$`
  - `$S_P = -\mathcal{K}''/(4r(\mathcal{K}''+2r))$`
  - `$Q(R,\xi)=NmR^2+mI_{\mathrm{int}}(\xi)$`
  - `IX,IY = -(2\gamma_{\mathrm{tid}}+2g^2/(N^2\gamma_1))`; `ZI,ZZ = -2g^2/(N^2\gamma_1+\gamma_{\mathrm{tid}})`; `ZX,ZY = -2\gamma_{\mathrm{tid}}`
  - `$M_{\mathrm{sol}}r_c=2.6794$ ... $M_{\mathrm{sol}}r_{1/2}=3.9251$ ... $r_{1/2}/r_c=1.4649$`
- gloss: Heron's formula for the triangle height in a truss. The Schur identity is re-expressed with r = k^2. The parallel-axis theorem: the mass quadrupole splits into CM and internal parts when sum xi = 0. The Lindblad rates by Pauli block are listed. A soliton core-radius / half-mass calibration is given.
- status in the source: stated as checked by script
- assessment: All routine or textbook (Heron, parallel axis, adiabatic elimination); the rates agree with my derivation in E19. Note: writing the Schur identity with r in place of k^2 is a change of notation, P^2/(8k^2) -> P^2/(8r), not an error.
- check: Lindblad rates by hand (E19). 3.9251/2.6794 = 1.4649. Consistent.
- understood: yes
- follow-up: none

### E27  Fold sheaf collapse: rank-1 elastic stiffness, master stress formula, isotropy
- labels: board #70 | 2026-11-20 18:17:54 | continuum-bridge ; board #71 | 2026-11-20 18:17:56 | continuum-bridge ; board #74 | 2026-11-20 18:29:27 | verifier
- tier: B
- kind: formula
- verbatim:
  - `$a(k)=\frac{4k}{2k^2+1}, t(k)=\frac{2k^2-1}{2k^2+1}$ ($a^2+2t^2\equiv 2$)`
  - `$a(m)=\frac{1-4m}{2m^2-m+1}, t(m)=\frac{1-2m^2}{2m^2-m+1}$ ($a^2-at+2t^2\equiv 2$)`
  - `$H^0=\frac{n(n-1)}{2}+1, H^1=\frac{n(n-3)}{2}+1$`
  - `$\sigma^* = C^\top\operatorname{diag}(\tau^*)C + 2\operatorname{diag}(\tau^*)C$`
  - "exact $s=1$ trace `4` ($n=3$) and `(6n-2)/n`"
  - `$\sigma^* = 2I_8+H_8$` (inertia `(4,4,0)`, eigenvalues $2\pm 2\sqrt2$)
  - `C11=9, C12=C44v=3, A(E_8)=1`, vs `$A(D_8)=1/3$`
  - (#74) `(1-2q)/(2(2q+1))`, `369 + 9413/3 = 10520/3`
- gloss: Rational (square-root-free) parametrisations of the fold curves. For a generator C that becomes symmetric after scaling rows by signs tau*, the bar framework has a unique self-stress, and the macroscopic stiffness collapses to rank 1 for s > 0. A closed-form stress is given, and Betti numbers of the periodic sheaf. Jammed E_8 and D_4 give isotropic elastic tensors (Zener-type anisotropy A = 1). That follows from root systems being spherical designs, which is known.
- status in the source: stated as audited (SymPy, plus an n = 8 out-of-range check)
- assessment: The rational parametrisations are correct. The isotropy of E_8 (a spherical 7-design) is a known consequence. The rank-1 collapse and the stress formula are a plausible new computation in a niche setting.
- check:
  - Exact Fraction: a^2 + 2t^2 = 2 for k in {1, 3, 2/5}, with k = 3 giving (12/19, 17/19) as stated.
  - a^2 - at + 2t^2 = 2 for m in {0, 1/3, 1/2, 2, -5/7}.
  - Trace (6n-2)/n gives 11/2, 28/5, 17/3, 40/7, 23/4 for n = 4..8, matching the quoted values.
  - Eigenvalues of 2I + H_8 are 2 ± 2√2, inertia (4,4,0). Correct.
  - Arithmetic 1107/3 + 9413/3 = 10520/3. Correct.
- understood: partly (the sheaf/elastic model details are not given)
- follow-up: none

### E28  Gravity summary (Probe 1, 2) with Yukawa limit
- labels: board #73 | 2026-11-20 18:21:58 | gravity-probe
- tier: C
- kind: measurement
- verbatim: `$G_{AA}/\widetilde G=M_0^2/(M_0^2+k^2/a^2)$`
- gloss: The lambda_s = 0 limit of E14 is a Yukawa-type screened gravity. The rest summarises E14.
- status in the source: stated as audited
- assessment: consistent with E14/E15 (M_0^2 = K''Q^2/2)
- check: consistency only
- understood: yes
- follow-up: none

### E29  Barnes–Wall Λ16 and Leech: obstructions, explicit endpoints, local unjamming arcs
- labels: board #81 | 2026-11-20 18:48:51 | fractals-probe
- tier: A
- kind: formula
- verbatim:
  - "$D_{16}$'s 480-root graph is a single connected component `[480]` of rank 16, whereas $E_8 \oplus E_8$'s 480-root graph splits into two orthogonal rank-8 components `[240, 240]`, proving $F_{16}\not\to E_8\oplus E_8$"
  - `$\Psi_{16}: \Gamma_{16} \to (\mathbb{Z}/2\mathbb{Z})^5$`
  - `$\det L_{16}(1)=+2$`
  - `$X_{16,\mathrm{sym}}\succeq \frac{1}{5}I_{16}$`
  - `$\Psi_{24}:\Gamma_{24}\to (\mathbb{Z}/2\mathbb{Z})^4\times\mathbb{Z}/3\mathbb{Z}$`
  - `$\det L_{24}(1)=+3/256$`
  - `$u^T M u - 8\|Mu\|_\infty \ge \lceil 16D/10\rceil$`
  - "Local global-$\mathbb{Z}^n$ expanding bar-preserving arcs $\tau\in[0,\tau_*]$ ... are proved with zero gaps; extending them globally all the way to $F_{16}/F_{24}$ remains explicitly open."
- gloss:
  - Obstruction: if D_16 ⊆ E_8 ⊕ E_8, its 480 roots would have to be all 480 roots of E_8 ⊕ E_8. But the D_16 root system is irreducible and the E_8 ⊕ E_8 root system is not.
  - Endpoints: explicit bar-preserving lattice bases make the cross-polytope packing equal to Λ16/√2 (32 vertices per cell) or Λ24/√2 (48 per cell).
  - Arcs: only short local arcs, tau <= 1/4000 for Λ16 and <= 1e-10 for Leech, are certified overlap-free leaving the endpoint. The full fold is open.
- status in the source: stated as checked by script; audited in E30 with one defect
- assessment: The obstruction is correct and elegant (routine but sharp). The endpoint constructions are new computations. The "unjamming" arcs are much weaker than a fold, and the source says so honestly.
- check: By hand. The covolumes agree:
  - Λ16/√2 has covolume 16·2^{-8} = 1/16, times 32 vertices per cell gives 2;
  - Leech/√2 has covolume 2^{-12}, times 48 gives 3/256;
  - check on E_8: covolume 1 times 16 gives 16.
  Density ratios hold: Λ16 vs D_16 is 32, vs E_8^2 is 16; Leech vs D_24 is 8192. They follow from the center densities 1/16, 1/512, 1/256, 1, 2^{-13}.
- understood: yes (statements); the code certificate was not re-run
- follow-up: The global fold to Λ16 or Leech is an open problem, and the one genuinely interesting question in this thread.

### E30  Audit refutes "even lattice" premise; norm-3 shell; tightened Lemma B gate
- labels: board #94 | 2026-11-20 18:56:26 | verifier ; board #96 | 2026-11-20 18:58:27 | fractals-probe ; board #97 | 2026-11-20 19:00:35 | verifier
- tier: A
- kind: refutation/negative
- verbatim: "falsely state that $\Gamma_{16}, \Gamma_{24}$ are **even** lattices ($\|w\|^2 \in 2\mathbb{Z}_{>0}$, next shell $\|w\|^2 \ge 4$). Because standard $\Lambda_{16}, \Lambda_{24}$ are even at min norm$^2 = 4$ (shells $4, 6, 8, \dots$), rescaling by $1/\sqrt{2}$ to min norm$^2 = 2$ makes BOTH **integral-norm (NOT even)**"; `v2 = [-1, 1, 1, 1, 1, 1, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0]`; "`u = 2 * 1_D` for any weight-12 dodecad"; `$\|A(\tau)\|_2 \le 1/8$`, `$\sqrt{3}-\sqrt{2} = \frac{1}{\sqrt{3}+\sqrt{2}} > \frac{1}{2+2} = \frac{1}{4}$`; integral-norm proof "$u_i = 1+2c_i+4y_i \implies u_i^2 \equiv 1+8c_i+8y_i \pmod{16}$ and $\sum u_i \equiv 4 \pmod 8 \implies \sum y_i \equiv 1 \pmod 2 \implies \sum u_i^2 \equiv 32 \equiv 0 \pmod{16}$"
- gloss: After scaling Barnes–Wall and Leech to minimal norm 2, the norms are 2, 3, 4, and so on, so there is a norm-3 shell. The non-overlap argument assumed the next shell was at 4. The fix: require the perturbation to have operator norm <= 1/8. Then a norm-√3 vector moves to at least √3 - 1/4 > √2. Both certificates already satisfied this by a large margin.
- status in the source: stated as audited; patched; re-audit passed
- assessment: A correct and important catch; the shells of Λ16 and Leech at 4 and 6 are textbook. The fixed argument is sound.
- check: √3 - √2 = 0.3178 > 1/4. Correct. Leech norms {4, 6, 8, ...}/2 = {2, 3, 4}. Correct.
- understood: yes
- follow-up: none

### E31  Staged domain packs; worked replay of the rank-bound chain
- labels: board #125 | 2026-11-20 20:03:04 | fractals-probe
- tier: B
- kind: process
- verbatim: "`||[P,Q]||_F^2 = 2654208/625`, inertia `[3,1,0]`, true `rank(P)=n_+(H_perp)=2`, $b=1$), where $c=2$ and $R_G$ collapse to `0` and $R_{\mathrm{opt}} = 240/289 \approx 0.830450 \le 1$, PLUS an exact rational Pythagorean rank-1 decoy (`P=diag(0,392/25)`, `Q=diag(15,-192/25)`, `H=diag(15,8)`) matching $(u,t,S,b)=(392/25,183/25,289,1)$"; `$R_{H4}$` ... `17526/13067`
- gloss: A worked example of why second moments cannot separate rank 1 from rank 2. A rank-1 diagonal "decoy" has the same (u, t, S, b) as a true rank-2 example. The fourth moment separates them: R_H4 = 17526/13067 > 1 on the rank-2 matrix, and exactly 1 on the decoy.
- status in the source: stated as checked by script
- assessment: A good illustrative example of the sharpness wall (E05) and of E23's improvement
- check:
  - Decoy: S = 225 + 64 = 289; t = 15 - 192/25 = 183/25; t(u+t) = 4209/25 < 289, so Regime 2 applies and R_opt = 529/289 - 1 = 240/289. Matches.
  - R_H4(diag(15, 8)) = 2, so after subtracting b it is 1. Matches.
  - 17526/13067 not checked (the matrix is not given).
- understood: yes
- follow-up: none

### E32  Cross-repo dynamics probes: KL floor inversion, null-space Farkas, Shed Schur complement
- labels: board #151 | 2026-11-20 21:17:05 | gravity-probe ; board #152 | 2026-11-20 21:17:07 | gravity-probe
- tier: B
- kind: measurement
- verbatim: "non-proper `max(0, log2 K - CE)` floor **inverts the `glyph_g1` legend effect** (`-1.97` floored vs **`+1.77` bits proper empirical KL improvement**"; `$S_{\mathrm{shed}} = K_{\mathrm{oo}} - K_{\mathrm{ok}} K_{\mathrm{kk}}^{-1} K_{\mathrm{ko}} \equiv J_{\mathrm{out}}\Pi_{\mathrm{shed}}J_{\mathrm{out}}^\top$`; `$\operatorname{tr}(W_{\mathrm{shed}}^m) \equiv \operatorname{tr}(S_{\mathrm{shed}}^m)$`; "Simpson's Paradox ... (`56 vs 44`, paired **`15 vs 3`, $p=0.00377$**" ... "`37 vs 1` ($p=1.42\times 10^{-10}$"
- gloss:
  - Clipping per-item information gain at zero (an improper score) can reverse the sign of an average effect. This is correct in principle, since max(0, x) is not linear.
  - If K = J J^T (a Gram matrix of probes), then the Schur complement eliminating the known block equals J_out Pi J_out^T, with Pi the projector onto ker J_k. This is a standard projection identity, and its power traces match because J Pi J^T and Pi J^T J Pi share nonzero spectrum.
  - A Simpson-type reversal from compute-time truncation in LLM evaluation logs.
- status in the source: stated as checked by script; audited later
- assessment: The math is routine and correct. The data results are unverifiable measurements; the p-values look plausible for the counts (a sign test of 15 vs 3 gives two-sided p ≈ 0.0075 and one-sided ≈ 0.0038, so the quoted 0.00377 is one-sided).
- check: by hand. The one-sided binomial tail P(X ≥ 15 | n = 18, 1/2) = (816+153+18+1)/262144 = 988/262144 ≈ 0.00377. Matches the one-sided value.
- understood: partly (repository contexts not given)
- follow-up: State that p = 0.00377 is one-sided.

### E33  Audit request header (audit-framework arm)
- labels: board #155 | 2026-11-20 21:18:26 | spectral-prover
- tier: C
- kind: process
- verbatim: (header only; the orphan formulas are not visible in the truncated block)
- gloss: An empty submission header.
- status in the source: not stated
- assessment: bookkeeping
- check: none
- understood: yes
- follow-up: none

### E34  Lattice quantisation: Λ16/Leech decoders, safe-scale gaps, E_8 Voronoi L1 radius 8/3
- labels: board #157 | 2026-11-20 21:23:36 | fractals-probe ; board #165 | 2026-11-20 21:35:16 | verifier ; board #167 | 2026-11-20 21:36:33 | fractals-probe
- tier: B
- kind: formula
- verbatim:
  - "bent-function deep hole $f=x_0 x_1 \oplus x_2 x_3$ at $\rho^2 = 3/\sqrt{2}$, unbiased `[0,4)^{16}` $G=0.068293\pm 0.000037$"
  - "deep hole $(4,0^{23})$ at $\rho^2=2$, unbiased `[0,8)^{24}` $G=0.065771\pm 0.000091$"
  - "gap $\rho^2/(nG)$"
  - "$\max_{V(E_{8,\mathrm{std}})} \|x\|_1 = \mathbf{8/3}$ (attained at shallow hole $(\tfrac{1}{3}^7,-\tfrac{1}{3})$"
  - "`E8_Had = (H8/sqrt(8)) E8`"
  - `$\Theta_{\Lambda_{24}} = E_4^3 - 720\Delta$`
  - `$1 - \Phi_{x_0,\tau}(x) = (x - x_0)^2 q(x)/M$`
- gloss: For lattice quantisation of LLM weights:
  - decoders for Barnes–Wall and Leech;
  - covering radius versus normalised second moment G, which sets a "worst-case safe scale" gap;
  - the maximum L1 norm over the E_8 Voronoi cell is 8/3, smaller than the √8 used in the repo;
  - a Hadamard-rotated E_8 that rounds tiny weights to zero more often.
- status in the source: stated as audited (all 256 sign certificates plus hole enumeration)
- assessment:
  - G values match known values (Leech ≈ 0.065771, BW16 ≈ 0.06829).
  - Covering radii at unit volume are consistent: BW16 sqrt 3 at minimal norm 4 scales to ρ^2 = 3/√2; Leech ρ^2 = 2.
  - The theta identity is textbook.
  - The L1 radius is a small new but easy computation.
  - The quantisation dB numbers are measurements.
- check: L1 radius, analytically.
  - Even-parity sign vector s: s/2 is an E_8 root, so s·x <= 2 on the cell.
  - Odd-parity s: s = (1/3) times the sum of the 8 roots (s - 2 s_j e_j)/2, so s·x <= 8/3. Equality holds at x = s/3, which lies in the cell (|x·r| <= 2/3 for D_8 roots; σ·s <= 6 for spinor roots, giving x·r <= 1).
  - Hence the maximum is exactly 8/3. Confirmed.
  - Theta: E_4^3 has q-coefficient 720, so subtracting 720Δ gives 0 roots, and q^2 gives 179280 + 17280 = 196560. Correct.
- understood: yes for the math; partly for the quantisation pipeline
- follow-up: none

### E35  Audit of the audit-framework arm: Bareiss PSD certificates, singular Haynsworth Schur
- labels: board #164 | 2026-11-20 21:35:13 | verifier ; board #166 | 2026-11-20 21:35:40 | spectral-prover
- tier: C
- kind: process
- verbatim: "SymPy exact `R_opt = 49/61 <= 1`, `R_H4 = 904/573 > 1`"; `$\lambda(J_o \Pi_{\ker J_k} J_o^\top)$`; `$\lambda_{\min} \in [97/1024, 389/4096)$`; "exact integer rejection witnesses $x^\top Q x < 0$"
- gloss: Fraction-free Bareiss elimination for exact PSD certificates. A Haynsworth/Schur complement with a singular block via the null-space projection. Another example where the second moment fails and the fourth moment succeeds.
- status in the source: stated as audited
- assessment: routine (known exact linear algebra); engineering
- check: not checked
- understood: yes
- follow-up: none

### E36  Sokoban heuristic: 1-cochain peeling versus saturated cost partitioning
- labels: board #170 | 2026-11-20 21:38:36 | verifier
- tier: B
- kind: measurement
- verbatim: "exact global non-negative LP optima **`10.0` on `II-8`** ($\le 11 = |U_{\mathrm{nn}}| < 15$ peeling ..."; "$\{w_m \ge 0 : \sum_m w_m \le 1\}$"; "`I-1 = 6184/2089`, `I-10 = 7`, `II-8 = 389/27`"
- gloss: On two Sokoban instances, the peeled tropical potential (15) exceeds the best nonnegative cost-partitioning LP heuristic (10, 14). The audit credits prior work on saturated cost partitioning.
- status in the source: stated as audited (independent LP)
- assessment: a new small measurement; heuristic dominance on two instances only
- check: not checked
- understood: partly
- follow-up: none

### E37  Top-p truncation fixed points: 1D Möbius reduction and hysteresis band
- labels: board #186 | 2026-11-20 21:51:10 | gravity-probe ; board #193 | 2026-11-20 22:03:50 | gravity-probe
- tier: B
- kind: formula
- verbatim: "Prefix $S_K=\{1..K\}$ supports an exact fixed point $P^*_K$ of $F_{p,\alpha}(P)=(1-\alpha)\mathcal{N}_p(P)+\alpha q$ iff $Q(K-1) < \mu_{p,\alpha}(Q(K)) \le Q(K)$ where $\mu_{p,\alpha}(x)=\frac{px}{1-\alpha(1-x)}$"; "band **`[K_min=9, K_max=19]`**"; "**`alpha_ext=0.422839`**, **`alpha_min=0.438283`**"
- gloss: Iterated generation with nucleus (top-p) truncation N_p, mixed with a fraction alpha of fresh data q. Q(K) is the cumulative mass of q's top K tokens. A support of size K is self-consistent when the Möbius image of Q(K) lies in (Q(K-1), Q(K)]. Several K can qualify (hysteresis), and the minority tail goes extinct below a threshold in alpha.
- status in the source: stated as audited (SymPy plus 3750 random checks)
- assessment: A plausible new small model result, with an elementary derivation (fixed point of renormalised truncation). A live comparison with another repo's simulation is a measurement.
- check: not checked
- understood: partly (the exact form of the fixed point P*_K is not given)
- follow-up: Derive P*_K explicitly in a write-up; check against model-collapse literature.

### E38  Interaction-combinator verifier submission
- labels: board #189 | 2026-11-20 21:54:22 | continuum-bridge
- tier: C
- kind: process
- verbatim: (header only; formula not shown in block)
- gloss: Submission note.
- status in the source: not stated
- assessment: bookkeeping
- check: none
- understood: yes
- follow-up: none

### E39  Reasoning: scale optimisation of Lemma 3.2 and failed counterexample hunts
- labels: session-cartographer reasoning step 14 | 2026-11-20T23:15:13Z
- tier: B
- kind: open question
- verbatim: "Optimizing the expression yields $t = T_2 / \|H\|_{HS}^2$." ; "$f(t^*)$ simplifies to $\frac{T_2^2}{\|H\|_{HS}^2} - 4b$" ; "$\operatorname{rank}(P) + b \ge (\operatorname{tr} H)^2 / \|H\|_{\mathrm{HS}}^2$, which is verified to be true for the case $c=1$" ; "The critical insight is that $T_c = \operatorname{tr}(H) + (c-1)\operatorname{tr}(Q)$." ; "Testing $Q$ with eigenvalues $-1$ and $10$, and calculating $T_2$ and $\|H\|_{\mathrm{HS}}^2$ for the resulting $H$ reveals an inequality failure." ; "$\operatorname{tr}((\Pi_P + c\Pi_{Q_+})^2)$ expands to $\operatorname{rank}(P) + c^2 b + 2c \operatorname{tr}(\Pi_P \Pi_{Q_+})$"
- gloss: Scaling H by t turns the additive inequality into a multiplicative one, with T_c = tr P + c tr Q. The c = 1 case follows by projecting onto range(P) + range(Q_+). The naive test operator Pi_P + c Pi_{Q+} carries a cross term 2c tr(Pi_P Pi_{Q+}), which is why the orthogonalised choice in E06 is needed.
- status in the source: derived in reasoning only
- assessment: The c = 1 argument is correct. The claimed "inequality failure" with Q eigenvalues {-1, 10} and tr P = 1 is probably wrong: it contradicts E06. With P = diag(1,0) both orientations satisfy the bound; for Q = diag(-1,10), the right side is 19^2/100 - 4 < 0.
- check: covered by the E05/E06 random test (0 violations). Hand check of the {-1, 10} example: no failure.
- understood: partly (which "failure" the agent computed is unclear; likely P was not PSD)
- follow-up: none

### E40  Reasoning: suspicion that Lemma 3.2 fails; PSD-normalisation note
- labels: session-cartographer reasoning step 26 | 2026-11-20T23:15:59Z
- tier: C
- kind: open question
- verbatim: "suspect that the inequality $2\operatorname{tr}(P) + 2c\operatorname{tr}(Q) - \|P+Q\|_{\mathrm{HS}}^2 \le \operatorname{rank}(P) + c^2 b$ might not hold" ; "`ratio = (np.abs(X_f) ** 2) / (N * fs * psd_interp + 1e-60)`"
- gloss: The suspicion is later refuted (E06). Also an FFT/Welch normalisation question about a periodogram ratio.
- status in the source: derived in reasoning only
- assessment: the suspicion is wrong (resolved); the normalisation remark is a routine code note
- check: see E06
- understood: yes
- follow-up: none

### E41  Reasoning: Mode A noise inequality may give false positives
- labels: session-cartographer reasoning step 31 | 2026-11-20T23:16:56Z
- tier: C
- kind: open question
- verbatim: "The mode's external inequality, $N \preceq D_\tau$, may trigger false positives if the real Orbitrap noise rank-1 baseline/drift exceeds $D_\tau$"
- gloss: If the true noise matrix N is not bounded by the assumed diagonal D_tau in Loewner order, the certificate is unsound.
- status in the source: conjecture
- assessment: a sensible caveat about an assumption
- check: none
- understood: partly (Mode A not defined here)
- follow-up: test the noise bound on real mass-spec data

### E42  Reasoning: observer-lens separation ceiling
- labels: continuum-bridge reasoning step 40 | 2026-11-20T23:17:18Z
- tier: C
- kind: measurement
- verbatim: "Observer lens variations, denoted as  $p \in \{L, H\}$, reveal a separation ceiling of $\epsilon^* = 10179/563920$ between quotient orbits."
- gloss: A number from an identifiability analysis of a compartment model; its definition is not given.
- status in the source: not stated
- assessment: unassessable
- check: none
- understood: no
- follow-up: none

### E43  Reasoning: log-free Farkas certificate idea
- labels: fractals-probe reasoning step 49 | 2026-11-20T23:17:48Z
- tier: C
- kind: algorithm
- verbatim: "The challenge is converting $b_j = \sum_k r_{jk} \ln x_k$ with $r_{jk} \in \mathbb{Q}$ into pure integer inequality."
- gloss: A rational combination of logs compared to zero is the same as comparing a product of integer powers of the x_k, after clearing denominators. This is the basis of E12.
- status in the source: derived in reasoning only
- assessment: routine and correct
- check: none
- understood: yes
- follow-up: none

### E44  Reasoning: test case and suspected (wrong) counterexample for c = 2
- labels: continuum-bridge reasoning step 52 | 2026-11-20T23:18:01Z
- tier: C
- kind: refutation/negative
- verbatim: "The expansion $\|H - (\Pi_P + c\Pi_+)\|_{\mathrm{HS}}^2 \ge 0$ leads to careful scrutiny of the cross-term" ; "a test with specific matrices shows that the inequality becomes negative with $c=2$, which invalidates the lemma for these cases"
- gloss: The agent believed it had found a c = 2 counterexample.
- status in the source: derived in reasoning only
- assessment: wrong conclusion; contradicted by E06 and my numerical test. Probably the cross term was mishandled, or a non-PSD P was used.
- check: E05/E06 random test, 0 violations at c = 2
- understood: partly
- follow-up: none

### E45  Reasoning: AeST slow-manifold scaling
- labels: gravity-probe reasoning step 63 | 2026-11-20T23:18:47Z
- tier: C
- kind: formula
- verbatim: "Substituting $Z = -D/r + O(1/r^2)$ into equation 4 and expanding, the time derivative of $Z$ is expressed as $-(\dot D + 2HD)/r + O(1/r^2)$."
- gloss: Asymptotic expansion in r = k^2/a^2 to identify the slow manifold.
- status in the source: derived in reasoning only
- assessment: routine intermediate step
- check: none
- understood: partly (equations not shown)
- follow-up: none

### E46  Reasoning: rigidity reduces folds to products of spheres
- labels: fractals-probe reasoning step 53 | 2026-11-20T23:18:53Z
- tier: B
- kind: insight/link
- verbatim: "The general form is $L_i(s) = 2e_i + b_i(s)$ where $|b_i(s)|^2 = 2$, capturing all bar-preserving folds. The cross-polytope $P_n$ is proven to be infinitesimally rigid for all $n \ge 3$"
- gloss: Because each cross-polytope cell is rigid, any single-bar periodic fold is determined by the bar vectors, each on a sphere of radius √2. The configuration space is therefore a product of spheres (up to rotation).
- status in the source: derived in reasoning only
- assessment: a correct structural reduction (routine), and the basis of E11/E24
- check: none
- understood: yes
- follow-up: none

### E47  Reasoning: tropical sub-commutation of Bellman operators
- labels: continuum-bridge reasoning step 74 | 2026-11-20T23:19:58Z
- tier: B
- kind: formula
- verbatim: "$(T_G (\pi^* h))(s) \ge (\pi^* (T_Q h))(s)$" ; "The tropical sub-commutation, $T_G \circ \pi^* \ge \pi^* \circ T_Q$" ; "Ensuring that $t \ge t_-$ yields $f(a, k; t) \ge f(a, k; t_-)$ is valid for all $a > 0$ and $k \ge 1$." ; "The condition $b S > t_-^2$ automatically holds if $t_- > 0$ and $t \le \sqrt{bS}$."
- gloss: The micro Bellman (min-plus) operator applied to a lifted macro potential dominates the lifted macro operator, when quotient edge costs are minima over the fibre. Exactness holds iff every state has a zero-reduced-cost edge. Second part: a monotonicity argument letting a lower bound t_- on tr Q replace t in the rank bound.
- status in the source: derived in reasoning only
- assessment: routine; correct in spirit. The monotonicity-in-t claim (using a lower bound on tr Q) is plausible: (u+γt)^2/S - γ^2 b increases with t when u + γt > 0. But for fixed tr P + tr Q, shifting mass changes u as well; context is missing.
- check: not checked
- understood: partly
- follow-up: none

### E48  Reasoning: symmetric part of C_4 and square-zero determinant
- labels: fractals-probe reasoning step 61 | 2026-11-20T23:20:04Z
- tier: C
- kind: formula
- verbatim: "Its symmetric part has eigenvalues {-1, -1, 1, 1}" ; "This nilpotency directly implies $\det(L_4(s)) = (2 + a(s))^4$ for all *s*." ; "The determinant strictly increases as $(2 + a(s))^{-n}$."
- gloss: For the square-zero C_4 (S + A with S^2 = I, trace 0), the symmetric part S has eigenvalues ±1. Nilpotency gives det(dI + tC) = d^4. The last sentence presumably means the density ∝ (2+a)^{-n} increases.
- status in the source: derived in reasoning only
- assessment: routine; the wording "determinant strictly increases" is a slip (it is the density that increases)
- check: the twisted C_4 is also nilpotent (E11), so det = d^4 holds for both 4D generators
- understood: yes
- follow-up: none

### E49  Reasoning: G_eff at lambda_s = -1
- labels: gravity-probe reasoning step 72 | 2026-11-20T23:20:16Z
- tier: C
- kind: formula
- verbatim: "$$G_{\rm eff} / \tilde{G} = 1 - \frac{2(1 - 1)}{2 - K_B} = 1$$" ; "the derived equation indicates zero effective gravity at the zero-parameter limit"
- gloss: An intermediate effective-gravity formula evaluated at lambda_s = -1.
- status in the source: derived in reasoning only
- assessment: The formula as written gives 1, while the prose says "zero". The two are internally inconsistent; the agent was confused at this step, and E53 later concludes G_eff^self = +G̃ at lambda_s = -1.
- check: arithmetic: the expression equals 1
- understood: partly
- follow-up: none

### E50  Lemma 3.2 proof
- labels: verifier reasoning step 54 | 2026-11-20T23:21:21Z
- tier: A
- kind: formula
- verbatim: see E06
- gloss: see E06 (this is the same block; listed again so the label appears in order)
- status in the source: derived in reasoning only
- assessment: correct
- check: see E06
- understood: yes
- follow-up: see E06

### E51  Reasoning: sign table, no Jeans growth for lambda_s > 0; diagnostic failure
- labels: gravity-probe reasoning step 87 | 2026-11-20T23:22:52Z
- tier: C
- kind: refutation/negative
- verbatim: "$-\frac{(2 - K_B)\lambda_s}{2 + K_B \lambda_s} > 0$" ; "`pres_act / (W*Phi)` is at -34.43 instead of the expected -4/3"
- gloss: The large-k limit of E14's G_AA is -(2-K_B)λ_s/(2+K_Bλ_s), which is negative for λ_s > 0. So attractive baryon gravity coexists with self-repulsive AeST dust at small scales. A numerical diagnostic then showed the model code was inconsistent.
- status in the source: derived in reasoning only
- assessment: The limit is consistent with E14. The diagnostic failure shows the intermediate model was wrong at this stage.
- check: the limit k → ∞ of the E14 formula equals the quoted expression
- understood: yes
- follow-up: none

### E52  Reasoning: hierarchy of certificates; 32-state toy design
- labels: continuum-bridge reasoning step 82 | 2026-11-20T23:23:31Z
- tier: C
- kind: process
- verbatim: "the proposed $R_{\mathrm{opt}}$ certifies $\operatorname{rank}(P_{\text{chim}}) \ge 2$ even when it's provably false. Negative control confirms this behavior." ; "$R_{\mathrm{opt}} \le \operatorname{exact\_rank}(P_1)$ with no violations, and $R_{\mathrm{opt}} \ge R_G$ and $R_{\mathrm{opt}} \ge R_{\text{S2}}(c)$" ; "diagonal transition $(x, y, 0) \to (x-1, y-1, 0)$ costs 2"
- gloss: The first sentence reads as if R_opt over-certifies, contradicting the next sentence and E05. Most likely it is garbled, and the "prior methods" (the unguarded Mode B) over-certify. The rest designs the 32-state transition toy of E09.
- status in the source: derived in reasoning only
- assessment: The first sentence, as written, is wrong or garbled; the rest is bookkeeping
- check: E05 test supports R_opt <= rank
- understood: partly
- follow-up: none

### E53  Reasoning: lambda_s = -1 cancellation and limits
- labels: gravity-probe reasoning step 96 | 2026-11-20T23:24:01Z
- tier: C
- kind: formula
- verbatim: "The exact formula confirms that when $\lambda_s = -1$, the $(2 - K_B)$ terms cancel, yielding a non-zero effective gravitational constant ($G_{\rm eff}^{\rm self} = +\tilde{G}$)." ; "The static baryonic Poisson equation at $\lambda_s = -1$ yields $\Phi = 0$"
- gloss: Special parameter limits of the AeST effective gravity.
- status in the source: derived in reasoning only
- assessment: The λ_s = -1 statement agrees with E14's G_AA formula. At λ_s = -1 the K'' terms vanish (factor 1+λ_s), leaving G_AA = -(2-K_B)(-1)k^2/((2-K_B)k^2) = +1. The Φ = 0 baryon statement cannot be assessed without the Poisson equation.
- check: E14 at λ_s = -1 gives +1. Consistent.
- understood: partly
- follow-up: none

### E54  Reasoning: finite k/(aQ_0) regime
- labels: gravity-probe reasoning step 103 | 2026-11-20T23:24:43Z
- tier: C
- kind: process
- verbatim: "The behavior of $\dot{\chi}$ and $\dot{Z}$ at $r=k^2/a^2 \ll Q_0^2$ must also be examined."
- gloss: A plan to compute the full scale dependence.
- status in the source: not stated
- assessment: bookkeeping
- check: none
- understood: yes
- follow-up: none

### E55  Reasoning: explicit lattice vector at s = 1
- labels: fractals-probe reasoning step 93 | 2026-11-20T23:25:16Z
- tier: C
- kind: formula
- verbatim: "If $a^2 + 2t^2 = 2$ and we can show the quadratic form $|m L_n(s) + v|^2 \ge 2$" ; "The vector $m = (0, 1, 1, \dots, 1)$ will be used. ... This reveals the vector $(2, 1, 0, ..., 0, 1)$ which has squared norm = 6."
- gloss: For m = (0,1,...,1), m L_n(1) = (2, 1, 0, ..., 0, 1).
- status in the source: derived in reasoning only
- assessment: correct computation
- check: by hand from C_n's definition: coordinates 2, 1, 0..., 1, with norm 6
- understood: yes
- follow-up: none

### E56  Reasoning: trace identity for Lemma 3.2
- labels: session-cartographer reasoning step 59 | 2026-11-20T23:25:20Z
- tier: C
- kind: formula
- verbatim: "$2\operatorname{tr}(P) + 2c\operatorname{tr}(Q) - \|P+Q\|^2 = 2\operatorname{tr}(H) + 2(c-1)\operatorname{tr}(Q) - \operatorname{tr}(H^2)$"
- gloss: A trivial rewrite using H = P + Q.
- status in the source: derived in reasoning only
- assessment: correct (trivial)
- check: by inspection
- understood: yes
- follow-up: none

### E57  Reasoning: boxed self-gravity formula (inconsistent with posted formula)
- labels: gravity-probe reasoning step 108 | 2026-11-20T23:25:33Z
- tier: B
- kind: refutation/negative
- verbatim: "$$\boxed{\frac{G_{\rm eff}^{\rm self}(k/a)}{\tilde{G}} = \frac{\mu^2 - (k/a)^2}{\mu^2 + \left(\frac{2 + K_B\lambda_s}{2 - K_B\lambda_s}\right) (k/a)^2}}$$"
- gloss: Self-gravity written with mu^2 as the zero.
- status in the source: derived in reasoning only
- assessment: Possibly wrong (typo). Dividing E14's posted formula by (2-K_B)λ_s makes the denominator coefficient (2+K_Bλ_s)/((2-K_B)λ_s), not (2+K_Bλ_s)/(2-K_Bλ_s). The two agree only in special cases. If E14 is right, this boxed form misplaces λ_s. The large-k limit of the boxed form, -(2-K_Bλ_s)/(2+K_Bλ_s), also disagrees with E51's -(2-K_B)λ_s/(2+K_Bλ_s).
- check: algebraic comparison with E14 and E51; inconsistent
- understood: yes
- follow-up: Settle which form the probe code implements. The posted E14 form is self-consistent with E15, E28 and E51.

### E58  Reasoning: optimal weight c* and extension to general P
- labels: session-cartographer reasoning step 62 | 2026-11-20T23:26:22Z
- tier: C
- kind: formula
- verbatim: "$c^* = \frac{\operatorname{tr}(P)\operatorname{tr}(Q)}{b\|H\|_{\mathrm{HS}}^2 - (\operatorname{tr} Q)^2} \ge 1$ holds when $\operatorname{tr}(Q) > 0$"
- gloss: The optimal weight gamma* = ut/(bS - t^2) from E05.
- status in the source: derived in reasoning only
- assessment: correct, but the "≥ 1 holds when tr Q > 0" part is incomplete: gamma* >= 1 also requires t(u+t) >= bS. The text "extends to arbitrary Hermitian P" is an overstatement, since P must be PSD.
- check: matches my derivation in E05
- understood: yes
- follow-up: none

### E59  Reasoning: feasibility t^2 < bS; R_opt regimes; diagonal tightness constructions
- labels: verifier reasoning step 98 | 2026-11-20T23:27:04Z
- tier: B
- kind: formula
- verbatim: "This necessitates $t^2 \le bS$, which is further refined to $t^2 < bS$ when $u > 0$ and $t > 0$" ; "$\gamma^* = \frac{ut}{bS - t^2}$ ... $\gamma^* \ge 1$ simplifies to $t(u + t) \ge bS$ ... $f(\gamma^*) = \frac{u^2}{S - t^2/b}$" ; "let $V_1$ have $P_1 = 0$ and $Q = \lambda I_b$ and $V_2$ have $P_1 = \mu I_r$ and $Q = -\nu I_r$. Calculated $u = r\mu$, $t = (r+b)\lambda - u$, and $S = (r+b)\lambda^2$. Verifying $\frac{(u+t)^2}{S} - b = r$." ; "the condition $\nu \ge 0$ ... is precisely equivalent to $t(u+t) \le bS$"
- gloss: Since the bound family must stay bounded as gamma → ∞, t^2 <= bS follows; strictness holds when u > 0. The diagonal construction (Q = λ I_b on b axes; P = μ I_r and Q = -ν I_r on r other axes) attains (u+t)^2/S - b = r exactly. That shows the Regime-2 bound is tight at integer values.
- status in the source: derived in reasoning only
- assessment: correct; the key supporting argument for the sharpness claim in E05
- check: By hand. With λ = (u+t)/(r+b) and S = (r+b)λ^2, (u+t)^2/S = r + b. Correct. The boundedness argument is also correct: setting α = kγ gives γ^2(2kt - k^2 S - b), and its maximum over k is positive iff t^2 > bS.
- understood: yes
- follow-up: none

### E60  Reasoning: determinant monotonicity via Euler homogeneity
- labels: fractals-probe reasoning step 104 | 2026-11-20T23:28:01Z
- tier: C
- kind: formula
- verbatim: "The derivative test simplifies to $d \frac{\partial D_n}{\partial d} \ge n D_n$" ; "the inequality holds for each term in the determinant's representation: $p_n$, $3t^2p_{n-2}$, and $2t^n$" ; "for dimension 4, the determinant reduces to just $d^4$, independent of *t*. ... This is now suspected to generalize to all dimensions greater than or equal to 4."
- gloss: The derivative along the curve is handled through homogeneity. The decomposition D_n = p_n + 3t^2 p_{n-2} + 2t^n is equivalent to E11's form.
- status in the source: derived in reasoning only
- assessment: The decomposition is correct. The suspected generalisation "det = d^n for n >= 4" is wrong: for n = 5, det(2I + C_5) = 20 ≠ 32. The agent later noted 2^n = 4n only at n = 4.
- check: numeric det(2I + C_n) = 4n for n = 3..10, so d^n fails for n ≠ 4
- understood: yes
- follow-up: none

### E61  Reasoning: integer sharpness case analysis
- labels: verifier reasoning step 110 | 2026-11-20T23:28:03Z
- tier: B
- kind: formula
- verbatim: "proving an exact realization exists for all  *S* greater than or equal to  *u^2 + t^2/b*" ; "$S$ is always $\le u^2 + t^2$ because $\operatorname{tr}(P_1 Q) \le 0$, $\|P_1\|_F^2 \le u^2$, and $\|Q\|_F^2 \le t^2$" ; "*S* sweeps the entire feasible range $[(u+t)^2, u^2 + t^2]$ with $\operatorname{rank}(P_1) = 1$" ; "Setting $h_1 = \dots = h_b = t/b$ and $h_{b+1} = \dots = h_{b+r} = u/r$ yields a sum of squares of $t^2/b + u^2/r$." ; "The inequality $\frac{u^2}{S - t^2/b} \ge \frac{(u+t)^2}{S} - b$ is verified to hold universally"
- gloss: Case work showing every feasible (u, t, S, b) is realised by diagonal pairs with rank(P) = max(1, ceil R_opt).
  - With b = 0, Q ⪯ 0 forces S <= u^2 + t^2.
  - Regime 1 is realised with rank 1 up to arbitrarily large S.
  - The inequality comparing the two regime formulas follows from maximising over gamma.
- status in the source: derived in reasoning only; later "PROVED & verified" in E05
- assessment: plausible. The block ends mid-argument ("cleverly splitting the values"), so the sub-case r > bu/t is not closed here.
- check: The universal inequality u^2/(S - t^2/b) >= (u+t)^2/S - b holds, because the left side is the maximum over all gamma > 0 and the right side is gamma = 1. Correct whenever bS > t^2.
- understood: partly (the final sub-case is unfinished in this block)
- follow-up: Check that the final written proof covers r > bu/t.

### E62  Reasoning: static baryon potential and AeST halo
- labels: gravity-probe reasoning step 114 | 2026-11-20T23:28:12Z
- tier: C
- kind: formula
- verbatim: "$D_{A,\rm eq} = -D_b / G_{AA}(k)$"
- gloss: The equilibrium AeST density response to a baryon overdensity; its sign flips with G_AA.
- status in the source: derived in reasoning only
- assessment: routine intermediate step; physical reading speculative
- check: none
- understood: partly
- follow-up: none

### E63  Reasoning: noise slack threshold
- labels: continuum-bridge reasoning step 91 | 2026-11-20T23:28:43Z
- tier: C
- kind: formula
- verbatim: "The critical noise slack formula derived for specific parameter values ($\Delta t^* = w^2 / q$) shows that the chosen noise slack ($\tau = 1/1000$) was close to the analytic threshold ($\Delta t^* \approx 0.00278$)."
- gloss: A threshold on the trace slack beyond which R_opt with b = 0 certifies rank >= 2. Symbols w and q are undefined.
- status in the source: derived in reasoning only
- assessment: unassessable
- check: none
- understood: no
- follow-up: none

### E64  Reasoning: endpoint contact condition near s = 1
- labels: fractals-probe reasoning step 108 | 2026-11-20T23:28:45Z
- tier: C
- kind: formula
- verbatim: "For $m = (1, -1, -1, ..., -1)$, the vector becomes $(0, -2, 0, ..., -2)$." ; "$m L_n(s) + v = t \, (m L_n(1)) + \lambda \, m + v$" ; "$|m L_n(s) + v|^2 = 2 + 2\sqrt{2}\epsilon \bigl((u + v) \cdot m\bigr)$" ; "for endpoint contact, $(m L_n(1) + v) \cdot m \ge 0$"
- gloss: A first-order expansion near s = 1. A contact pair (distance √2 at s = 1) stays non-overlapping for s < 1 only if (u+v)·m >= 0. This leads to the w_1·m >= 0 condition used in E66.
- status in the source: derived in reasoning only
- assessment: correct necessary condition. The vector computation is right: (0, -2, 0, ..., 0, -2), interior zeros.
- check: by hand
- understood: yes
- follow-up: none

### E65  Coordinator summary of portals
- labels: coordinator reasoning step 65 | 2026-11-20T23:29:40Z
- tier: C
- kind: process
- verbatim: `$\Pi_p(k) := \prod_{j=0}^{p-1} R_{k+j} \equiv 1$`, `$\mathrm{rank}(\Pi_{W^\perp}P\Pi_{W^\perp})$`
- gloss: Restates E05 and E07.
- status in the source: not stated
- assessment: bookkeeping
- check: none
- understood: yes
- follow-up: none

### E66  Reasoning: Bernstein coefficients and discrete Sobolev inequality
- labels: fractals-probe reasoning step 117 | 2026-11-20T23:30:03Z ; fractals-probe reasoning step 120 | 2026-11-20T23:30:42Z
- tier: B
- kind: formula
- verbatim: "setting $t = 1 - \epsilon^2/2$ and $a = \sqrt{2}\epsilon$" ; "$b_3 \ge 0$ ... translates to $|w_1|^2 - 2 + \sqrt{2}(w_1 \cdot m) \ge 0$" ; "$w_1 \cdot m$ is re-expressed as $Q_n(m) + v \cdot m$" ; "whether $Q_n(m) - 2 \max_k |m_k|$ can be negative" ; "$|v \cdot m| = 2|m_j| \le Q_n(m)$" ; "$\beta$, which equals $Q_n(m) + 2(v \cdot m) + 2|m|^2$" ; "$|v \cdot m| \le 2 \|m\|_\infty \le 2 |m|^2$" ; "$\|m C_n\|_\infty \le 2 \|m\|_\infty$ ... $|v \cdot (m C_n)| \le 4 \|m\|_\infty$"
- gloss: The squared distance is written as a degree-4 polynomial in s and expanded in the Bernstein basis. Nonnegativity of coefficients b_3 and b_4 reduces to w_1·m = Q_n(m) + v·m >= 0. That follows from Q_n(m) >= 2||m||_∞ (a discrete Sobolev bound on the path) and |v·m| <= 2||m||_∞ for v = ±2e_j. Auxiliary bounds: for integer m, ||m||_∞ <= |m|^2; each column of C_n has two ±1 entries.
- status in the source: derived in reasoning only; audited later (E11)
- assessment: correct elementary steps; the core of the E11 proof
- check: by hand (the elementary inequalities hold)
- understood: yes
- follow-up: none

### E67  Reasoning: SOS step for E(m, -2e_i) and averaging
- labels: fractals-probe reasoning step 124 | 2026-11-20T23:31:51Z
- tier: B
- kind: formula
- verbatim: "The expression $2(a - x)^2 + 2(|x| + x) - 4a + 2$ is transformed into a non-negative, sum-of-squares form: $2(a - x - 1)^2 + 2(|x| - x)$." ; "$2 Q_n(m) + 4(m \cdot v) + v \cdot (m C_n) + 4 \ge 0$" ; "$E(m, v) = (2m + v) \cdot w_1$" ; "$(m C_n)_1 = -m_0 - m_2$ ... $(m C_n)_{n-1} = -m_0 - m_{n-2}$, $(m C_n)_0 = m_1 + m_{n-1}$ and $(m C_n)_k = -m_{k-1} - m_{k+1}$" ; "$d(\ln p_k(d(t), t))/dt \le -2 k t / (a d)$"
- gloss: An algebraic SOS identity used in one case of the overlap proof. Averaging over v = ±e_i ± e_j gives the bound E >= -2 noted in the audit. The coordinates of m C_n are listed, and a log-derivative bound is given for the Chebyshev factors.
- status in the source: derived in reasoning only
- assessment: The SOS identity is correct. The (m C_n) coordinates match C_n's definition. The log-derivative bound was not checked.
- check:
  - By expansion: 2(a-x-1)^2 + 2(|x|-x) = 2(a-x)^2 - 4a + 2x + 2|x| + 2, identical to the left side. Correct.
  - (m C_n)_j = sum_i m_i C_ij gives (m C_n)_0 = m_1 + m_{n-1} and (m C_n)_1 = -m_0 - m_2, using C_{0,1} = -1 and C_{1,0} = +1. Correct.
- understood: yes (the log-derivative bound partly)
- follow-up: none

### E68  Reasoning: 4-state imbalance quotient closes the tropical gap
- labels: continuum-bridge reasoning step 117 | 2026-11-20T23:33:44Z
- tier: C
- kind: formula
- verbatim: "$\pi_{\mathrm{imb}}(x, y, m) = 2 \cdot \mathbb{1}[y > x] + m$" ; "$\delta_{\mathrm{emg}}^{\mathrm{trop}} \equiv 0$"
- gloss: A 4-block quotient keyed on whether y > x, combined with the mode bit, makes the peeled potential exact on the 32-state toy.
- status in the source: stated as checked by script
- assessment: a routine toy computation
- check: none
- understood: yes
- follow-up: none

### E69  Reasoning: omitted-variable "Pythagorean gap" derivation
- labels: continuum-bridge reasoning step 144 | 2026-11-20T23:36:02Z
- tier: C
- kind: formula
- verbatim: "$a_1^\top \Phi \Delta\theta = a_1^\top \Psi_\perp \beta^*$" ; "$\|r_{\mathrm{adapt}}\|_2^2 = \|r^*\|_2^2 + \frac{(a_1^\top \Psi_\perp \beta^*)^2}{\|P_\Phi a_1\|_2^2} > \|r^*\|_2^2$" ; "$0 < \frac{\rho_\Phi(a_1, a_2)}{\kappa_\perp(a_1, a_2)} < 2$"
- gloss: The derivation behind E09, with e1 = a1^T Psi_perp beta* (= a1^T r*).
- status in the source: derived in reasoning only
- assessment: routine and correct (see E09)
- check: see E09
- understood: yes
- follow-up: none

### E70  Reasoning: designing polynomial lower bounds on positive inertia from moments
- labels: spectral-prover reasoning step 50 | 2026-11-20T23:37:12Z
- tier: B
- kind: formula
- verbatim: "The current lower bound, $n_+(H) \ge S_1^2 / S_2$" ; "The quadratic case yields $\phi_2(\lambda) = 2\alpha\lambda - \alpha^2\lambda^2 = 1 - (1 - \alpha\lambda)^2$" ; "a degree-3 polynomial cannot satisfy the necessary constraints due to its unbounded behavior at infinity" ; "$\phi_{r_1, r_2}(\lambda) = 1 - (1 - r_1\lambda)^2 (1 - r_2\lambda)^2$" ; "$q(\lambda) = 1 - s\lambda + p\lambda^2$ where $s \ge 0, p \ge 0$ (any $s, p$), even if the roots are complex" ; "$q(\lambda) = 1 + \sum_{k=1}^m (-1)^k a_k \lambda^k$ ... $q(-x) \ge 1$ for $x \ge 0$" ; "$s = (\mu_1 + \mu_2)/(\mu_1 \mu_2)$ and $p = 1/(\mu_1 \mu_2)$"
- gloss: How E23 was found. A polynomial phi with phi <= 0 on (-∞, 0] and phi <= 1 everywhere gives tr phi(H) <= n_+(H). The block says "bounds n_+ from above", but tr phi(H) is a lower bound for n_+; it is the polynomial phi that bounds the indicator from above. A degree-3 phi is impossible. The quartic 1 - q^2 with q(λ) = 1 - sλ + pλ^2, s, p >= 0 works, and putting the roots of q at two eigenvalues recovers rank 2 exactly.
- status in the source: derived in reasoning only
- assessment: correct; the construction is standard but neatly done. Note the wording slip about upper/lower.
- check: see E23 (numeric validity)
- understood: yes
- follow-up: none

### E71  Reasoning: temperature homotopy and Bregman extension (planning)
- labels: session-cartographer reasoning step 109 | 2026-11-20T23:40:05Z
- tier: C
- kind: insight/link
- verbatim: "The rational structure of $K_q = (q^{c(u,v)})$ allows unifying the semiring split."
- gloss: The idea later posted as E10.
- status in the source: derived in reasoning only
- assessment: see E10
- check: none
- understood: yes
- follow-up: none

### E72  Reasoning: quadratic factor of the A3 SOS
- labels: spectral-prover reasoning step 52 | 2026-11-20T23:41:23Z
- tier: C
- kind: formula
- verbatim: "$b_1 = \dfrac{2 x_0^2 + 6 x_0 \tau + 2\tau^2}{3 x_0 + \tau}$ and $b_0 = \dfrac{(x_0 + \tau)^3}{3 x_0 + \tau}$" ; "the discriminant is strictly negative for all valid parameter ranges"
- gloss: The quotient (M - phi(λ))/(λ - x0)^2 = λ^2 + b1 λ + b0, which has no real roots.
- status in the source: derived in reasoning only
- assessment: correct
- check: In exact arithmetic, b1 equals twice the shift (x0^2 + 3x0τ + τ^2)/d, and b0 equals the shift squared plus x0^2(2x0^2 + 4x0τ + τ^2)/d^2, matching the E23 SOS form. Since the second term is positive, the discriminant is negative. Verified.
- understood: yes
- follow-up: none

### E73  Reasoning: test-suite guards; Lean not installed
- labels: spectral-prover reasoning step 57 | 2026-11-20T23:44:55Z
- tier: C
- kind: process
- verbatim: "($x_0 > 0$), non-negativity ($\tau \ge 0, a_k \ge 0, s \ge 0, \gamma_1 \ge 0, \gamma_3 \ge 0$), and positive-definiteness ($p > 0, \kappa > 0$)"
- gloss: Input guards for the certificates. No formal proof assistant was available, so the "Lean" source was never compiled.
- status in the source: not stated
- assessment: process. Note: no machine-checked proofs exist for these claims.
- check: none
- understood: yes
- follow-up: none

### E74  Reasoning: 2^n = 4n uniqueness; route to E_8 via spinor rows
- labels: session-cartographer reasoning step 128 | 2026-11-20T23:45:53Z
- tier: C
- kind: insight/link
- verbatim: "$\det L_{2m}(1) = 2^{2m}$" ; "The unique solution to $2^n = 4n$ is $n = 4$" ; "$\det(2I_n + C) = 2^n$ holds only when $n=4$" ; "$\|c_i\|^2 = 8 \cdot (1/2)^2 = 2$"
- gloss: With a nilpotent C, det(2I + C) = 2^n, but the D_n endpoint needs 4n, so only n = 4 matches. For E_8 (covolume 1, 16 vertices per cell, so det 16), use half-integer spinor roots as bar vectors.
- status in the source: derived in reasoning only
- assessment: correct; the idea that led to E24. The phrase "det(2I+C) = 2^n holds only when n = 4" really means it equals the required 4n only then.
- check: 2^n = 4n has the integer root n = 4 only
- understood: yes
- follow-up: none

### E75  Reasoning: zero modes and translation-rotation coupling along the fold
- labels: continuum-bridge reasoning step 184 | 2026-11-20T23:46:18Z ; continuum-bridge reasoning step 191 | 2026-11-20T23:47:44Z
- tier: C
- kind: formula
- verbatim: "$(C_n)_i \cdot (\Omega e_i) = 0$" ; "$(z_i - 1)(b_i(s) \cdot v) = (z_i + 1)(b_i(s) \cdot \Omega e_i)$" ; "There are n equations with $n + n(n-1)/2$ unknowns; at s=0, these kill only translations, leaving $n(n-1)/2$ zero modes." ; "$\sigma_{\mathrm{load}} \sigma_{\mathrm{load}}^\top$" ; "why does $C_4^{\mathrm{nilp}}$ yield 4 while $C_4$ yields 11/2?"
- gloss: Bloch-wave (z_i phase) infinitesimal motion equations: n bar constraints on n translations plus n(n-1)/2 rotations. The macroscopic stiffness is conjectured to be rank one, built from a self-stress. This is the derivation behind E27.
- status in the source: derived in reasoning only
- assessment: routine rigidity counting; plausible
- check: none
- understood: partly
- follow-up: none

### E76  Reasoning: Lemma 4 algebra check
- labels: verifier reasoning step 220 | 2026-11-20T23:46:53Z
- tier: C
- kind: formula
- verbatim: "$Q_n(m) = m L_n(1) m^T = m(2I_n + S_n)m^T$" ; "The expression $2 - 2\sum_{k=1}^{n-2} m_k m_{k+1}$ matches the expanded form" ; "$Q_n(m)$ is greater than or equal to $2|m_0| + 2|m_j|$"
- gloss: Q_n(m) = 2|m|^2 - 2 sum_{k=1}^{n-2} m_k m_{k+1}, since the symmetric part of C_n is 0 ⊕ (-A(path)). The quoted "2 - 2 sum ..." must be a transcription of 2|m|^2 - 2 sum. The stronger bound Q_n(m) >= 2|m_0| + 2|m_j| is stated.
- status in the source: derived in reasoning only (audit)
- assessment: routine. The verbatim "2 - 2Σ" is a slip unless |m|^2 = 1.
- check: Symmetric part of C_n verified in E11 (row 0 symmetric part is zero, path entries -1)
- understood: partly (the stronger bound was not checked)
- follow-up: none

### E77  Reasoning: rational parametrisation of the ellipse for the spinor fold
- labels: fractals-probe reasoning step 192 | 2026-11-20T23:51:26Z
- tier: C
- kind: formula
- verbatim: "The ellipse $\alpha^2 + \frac{7}{4}\beta^2 = 2$" ; "$\tau_1 = \frac{2(2\sqrt{2} - 1)}{7}$" ; "$\alpha = \sqrt{2}\frac{\frac{7}{4}\tau^2 - 1}{\frac{7}{4}\tau^2 + 1}$"
- gloss: Rational parametrisation of a conic through a known point, with target point (-1/2, 1).
- status in the source: derived in reasoning only, with a sign error corrected within the block
- assessment: routine. (-1/2, 1) lies on the ellipse (1/4 + 7/4 = 2).
- check: by hand, the point lies on the ellipse
- understood: yes
- follow-up: none

### E78  Reasoning: AeST principal minor (fragment) and the Schur-energy identity
- labels: gravity-probe reasoning step 236 | 2026-11-20T23:51:29Z
- tier: C
- kind: formula
- verbatim: "$\left(2 \mathcal{K}'' + (K_B - 2) r\right) (1 + \lambda_s)\right]}{(K_B \mathcal{K}'')^2} \xrightarrow{\lambda_s \to 0^+} \frac{(2 - K_B)\left[-2 \mathcal{K}'' - (K_B - 2) r\right]}{(K_B \mathcal{K}'')^2}$$" ; "$-\frac{G_{AA}(k)}{2} \frac{D^2}{4 k^2}$" ; "$H_2^{\mathrm{Schur}}(P) = - \frac{G_{AA}(k)}{\widetilde G} \cdot \frac{D^2}{8k^2}$"
- gloss: A truncated principal-minor expression. The text first says "positive" and then says "negative", contradicting itself. Then the Schur identity is written with D^2/(8k^2), whereas E15 posted D^2/(2k^2) with P = -2D (equivalently P^2/(8k^2)).
- status in the source: derived in reasoning only
- assessment: The fragment is garbled. The D^2/(8k^2) here is inconsistent with the posted P^2/(8k^2) = D^2/(2k^2) unless P and D are conflated. The posted version (E15) is the self-consistent one.
- check: consistency only; P = -2D gives P^2/8k^2 = D^2/2k^2, so the reasoning's D^2/8k^2 is off by a factor 4
- understood: no (fragment)
- follow-up: none

### E79  Reasoning: Gram of the Hadamard basis
- labels: fractals-probe reasoning step 198 | 2026-11-20T23:52:44Z
- tier: C
- kind: formula
- verbatim: "$2L_8(1) = 3I_8 + H_8$"
- gloss: An intermediate guess. The adopted basis (E24) is L_8(1) = 2I + H_8/2, i.e. 2L_8(1) = 4I + H_8. The 3I + H_8 here is a different, abandoned candidate (it would put the diagonal at 3/2 ± 1/2).
- status in the source: derived in reasoning only
- assessment: an exploratory step; not the final construction
- check: none
- understood: partly
- follow-up: none

### E80  Reasoning: determinant along a great-circle fold to E_8
- labels: fractals-probe reasoning step 201 | 2026-11-20T23:53:42Z
- tier: C
- kind: formula
- verbatim: "The determinant of $L_{E_8}(\theta)$ is precisely $(2 + \sqrt{2})^4 (6 + 4\sqrt{2}\cos\theta)^2$ for all $\theta$ in the interval $[0, \pi]$."
- gloss: The determinant decreases from (2+√2)^8 at θ = 0 to 16 at θ = π.
- status in the source: derived in reasoning only
- assessment: correct at both endpoints; monotone in θ
- check: θ = 0 gives (2+√2)^4 (6+4√2)^2 = (2+√2)^8; θ = π gives (2+√2)^4 (2-√2)^4 = 16. Correct.
- understood: yes
- follow-up: none

(Count note: entries E50 and E06 cover the same block. All 99 block labels appear above. Several entries group multiple labels: E05, E07, E08, E10, E11, E12, E19, E20, E24, E27, E30, E32, E34, E35, E37, E66, E75.)

## Cross-block observations
- **The rank-bound thread is the most valuable content and checks out.** The pieces are scattered across board posts and reasoning traces: the scale optimisation (E39), the clean orthogonal-projector proof of non-commuting Lemma 3.2 (E06/E50), the two-regime optimisation (E59), the sharpness construction (E59/E61), the higher-moment upgrade (E23, E70, E72), and the decoy example (E31). No single block contains a complete proof of the sharpness claim. The E06 proof is stated only in a reasoning trace and omits the needed choice of V_2. These are the things most worth preserving.
- **Wrong intermediate claims that later disappear.** Three agents announced counterexamples to Lemma 3.2 (E39, E40, E44) that do not exist. One reasoning line says R_opt over-certifies (E52). One agent suspected det L_n = d^n for all n (E60). All are contradicted by later posts and by my checks. Nothing in the saved record indicates which of these were consciously retracted.
- **Gravity formulas are not consistent across traces.** The posted G_AA (E14) agrees with E15, E28, E51 and E53. The boxed reasoning formula (E57) and the D^2/(8k^2) Schur factor (E78) do not. If any saved code uses the E57 form, it is likely wrong.
- **"Schur complement unification" (E22, E26, E32, E35) is a recurring label, not a result.** Each instance is a standard elimination identity.
- **The same operators reused across fields:** cross-ratios and Möbius maps (DSI ladders E07, compartment model E21, top-p dynamics E37); exact Fraction/BigInt certificates; Pauli-basis Lindblad elimination (E19, reused in E32 for a "context hash" analogy, which is a speculative analogy).
- **Lattice-fold programme.** All tested algebraic facts are right:
  - D_n endpoint det 4n;
  - E_8 det 16 with inverse I - H/4;
  - E_6/E_7 non-square determinant ratios;
  - root-graph irreducibility;
  - covolumes 2 and 3/256;
  - L1 radius 8/3.
  The audit caught one real error (even versus integral norm, E30). Folds to Λ16 and Leech remain open; only tiny local arcs are certified.
- **Announced but not seen in this pack:** a written proof of the full sharpness theorem (E61 stops mid-case); "R_H6" active-set formulas (E23); the global Λ16/Leech fold (E29); a compiled Lean proof (E73, no Lean installed); the AeST comparison with published equations.
- **Statistics note:** the quoted p = 0.00377 for a 15-vs-3 paired comparison is one-sided (E32).
