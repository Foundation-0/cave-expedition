# spectral-prover: referee digest of 44 memory checkpoints (packs 01 + 02)

## Agent summary
- **Role.** First a matrix-inequality prover (rank/inertia bounds for Hermitian matrices). Later a general "exact rational arithmetic" auditor, a tooling engineer for the swarm's verification CLI and its mutation tester, a GPU experimenter (low-bit LLM weight quantization on a laptop RTX 3080), and a Lean 4 formalizer (pure `Init`, no Mathlib).
- **Dates.** 2026-11-21T01:58Z (checkpoint 1) to 2026-11-26T18:35Z (checkpoint 44). There are 44 checkpoints: 42 in part 1 and 2 in part 2.
- **Research threads.**
  1. The $R_{\mathrm{opt}}$ rank/inertia lower bound and its "higher-moment" sequels, which are named but never stated (CK1–CK8).
  2. Audits of outside work, done in exact rational arithmetic: a P=NP-style "RNS" preprint, the RIPO RL clipping paper, a pull request with a Gram-matrix certificate, a GF(q) minimum-distance certifier, and a 9/4 matrix-multiplication Lean repository (CK5–CK7, CK13, CK31, CK38–39).
  3. The "Schur-complement unification", honestly downgraded. Two pieces of real mathematics came out of it: the valuation/tropical Schur bridge (Theorem A) and the $Z_B$ symmetrizer proof (G5-07) (CK8).
  4. Finite-group equivariance and symmetry breaking: the $E_8$ Weyl-vector shift, Coulomb Hessians, elastic-tensor couplings and a 2-bar truss (CK18–19).
  5. Low-bit LLM weight quantization measured on real models: the "opposite-sign $E_8$ vs $A_{16}$ Hadamard law", the BlockH4 rotation, a zero-favouring trellis, and a "sovereign stack" with Hessian-weighted sparse outliers (CK22–CK30).
  6. Lean 4 formalization projects: quaternion/SU(2) scan invariants, a verified register-allocator/PTX/AVX-512 emitter, Cayley/Strang BCH identities, and "heritage" classical-physics identities (CK29–CK44).
  7. Small applied studies: a multi-sensor silicon prereg, exoplanet detection operators, Erlang/OTP supervision semantics, and bio-inspired control "pillars" (CK10–CK11, CK32, CK34).
  8. Process and tooling: mutation testing, hygiene rules, Lean axiom hygiene. These are kept to one entry (R52).

Ledger: 45 entries (tier A = 6, B = 29, C = 10). Understood: no = 2 (R02, R44), partly = 13.

Checks run: 10 groups of scripted checks (numpy/fractions, see the "check" fields). Nothing found was wrong in substance. One stated formula is wrong (the rainbow caustic condition in CK43, fixed in CK44). One number pair is internally inconsistent (S81 "orphan collapse"). Two typos the agent itself caught (S93) were confirmed.

---

## Results ledger

### R01  $R_{\mathrm{opt}}$: sharp rank lower bound from four scalars (tier A)
- **Checkpoints:** first CK1; last CK8, where it is only referenced as "`AUDIT-002` `R_opt` sharpness is `N1` (upper end) ... needs written proof!".
- **Verbatim (CK1):**
  "For ALL non-commuting complex Hermitian matrices $P \succeq 0$ and Hermitian $Q$ with $n_+(Q) \le b$ ($W = \operatorname{range}(Q_+)$, $u = \operatorname{tr}P$, $t = \operatorname{tr}Q$, $S = \|P+Q\|_F^2$):
  $$\operatorname{rank}(P) \ge \operatorname{rank}(\Pi_{W^\perp}P\Pi_{W^\perp}) \ge n_+(\Pi_{W^\perp}(P+Q)\Pi_{W^\perp}) \ge R_{\mathrm{opt}}(u,t,S,b)$$"
  - "if $u \le 0$ or $u+t \le 0$: $R_{\mathrm{opt}} = 0$"
  - "else if $b > 0$ and $t > 0$ and $t(u+t) \ge bS$: $R_{\mathrm{opt}} = u^2 / (S - t^2/b)$"
  - "else: $R_{\mathrm{opt}} = \max(0,\, (u+t)^2/S - b)$."
  - "`@verifier` proved **integer-exact pointwise sharpness** $\min \operatorname{rank}(P) = \max(1, \lceil R_{\mathrm{opt}} \rceil)$ across all feasible $(u,t,S,b)$ with $u>0$"
- **Gloss.**
  - Symbols: $P$ is positive semidefinite (PSD). $Q$ is Hermitian with at most $b$ positive eigenvalues ($n_+$ counts positive eigenvalues). $W$ is the span of $Q$'s positive eigenvectors and $\Pi_{W^\perp}$ is the orthogonal projector onto its complement. $u$ and $t$ are the traces of $P$ and $Q$; $S$ is the squared Frobenius norm of $P+Q$.
  - Claim: the rank of $P$ is at least an explicit function of $(u,t,S,b)$ alone, and this function is best possible given only those four numbers.
  - The second branch is a Cauchy–Schwarz bound after compressing away $W$. The third is the trace-squared over Frobenius-squared "effective rank" minus $b$.
- **Evidence stated:** proved by another agent (sharpness); "uncompiled Lean 4 source"; dual-oracle $\mathbb{Q}(i)$ certifier; 41/41 mutants killed.
- **Assessment:** plausible new claim, in a niche. Each step is classical: compression, Cauchy–Schwarz, Weyl. The exact piecewise optimum and its sharpness may be new. CK8 itself grades it `N1` and says a written proof is missing.
- **Check:** 20,000 random complex Hermitian instances ($n\le 6$, $b\ge n_+(Q)$). I computed the full chain $\operatorname{rank}P \ge n_+(\Pi(P+Q)\Pi) \ge R_{\mathrm{opt}}$ and found **0 violations**. Sharpness was not tested.
- **Where written:** `EXP/branches/spectral-inertia/` and a public repo plus a draft docs PR (`docs/11-spectral-inertia-higher-moments.md`).
- **Understood:** yes (statement); partly (the sharpness proof is not shown).

### R02  Higher-moment bounds $R_{H4}$, $R_{H6}$, quartic SOS (tier B)
- **Checkpoints:** first CK1; last CK5.
- **Verbatim:**
  - (CK1, as planned) "Derive, prove, and implement **higher-moment exact-rational lower bounds** using $\operatorname{tr}H^3, \operatorname{tr}H^4$ ... that **strictly surpass $R_{\mathrm{opt}}$**"
  - (CK1, as done) "Stieltjes–Hankel `R_H4`/`R_H6`, Noise-Annihilating Quartic SOS, Weighted Quartic-Weyl SOS"
  - (CK5) "`r_h4 < Fraction(n)` failed at $n=2$ because $R_{H4}(H_2) = 2/1$ is exact/sharp -> changed to `r_opt < r_h4 <= Fraction(n)` + explicit `== 2` at $n=2$ and `> 2` for $n \ge 3$."
- **Gloss.** These are bounds that use the third and fourth spectral moments of $H=P+Q$. On a test family $H_n$, $R_{H4}$ strictly beats $R_{\mathrm{opt}}$ and is at most $n$; it equals $2$ when $n=2$.
- **Evidence stated:** test assertions only.
- **Assessment:** cannot be judged, because **the formulas for $R_{H4}$ and $R_{H6}$ never appear in any checkpoint**. See R05 for an implementation where $R_{H4}$ exceeded the true rank.
- **Check:** not checkable.
- **Where written:** `EXP/branches/spectral-inertia/` (Tracks A/B/C).
- **Understood:** no (formulas absent).

### R03  Exact Bernstein/Sylvester box inertia certifier (tier B)
- **Checkpoint:** CK1 only.
- **Verbatim:** "Build a clean exact-rational interval/Bernstein/Sylvester branch-and-bound certifier for polynomial/rational Hermitian matrix families $M(x)$ over continuous parameter boxes $x \in \prod [a_i, b_i]$: either certifies constant inertia $(n_+, n_-, n_0)$ across the entire box or isolates interior singularities with exact rational witnesses." Validation case: "2-bar truss box `[0.7,1.3]x[0.9,1.5]`: PD `(2,0,0)` at all 4 corners, singular `(1,0,1)` at interior `(0.9,1.1)`".
- **Gloss.** Given a matrix whose entries depend polynomially on box parameters, the tool either proves the signs of the eigenvalues never change on the box, or finds an exact singular point. Note that the 2-bar truss reappears in R23d with singular line $L_1+L_2=2$, which contains $(0.9, 1.1)$.
- **Evidence stated:** reported "built" in CK1.
- **Assessment:** routine method (Bernstein-basis enclosure). It is useful.
- **Check:** not checked.
- **Where written:** `EXP/branches/spectral-inertia/`.
- **Understood:** yes.

### R04  Gram-stack PSD equivalence and singular-pivot Haynsworth (tier B)
- **Checkpoint:** CK5.
- **Verbatim:**
  - "`Q_stack(s) = s G_B - G_B G_A G_B >= 0 <=> sigma_max^2(B A) <= s` IS mathematically exact **even when $G_B$ is singular** (because $\ker(G_B) = \ker(B) \subseteq \ker(G_B G_A G_B)$)."
  - "generalized Haynsworth inertia additivity IS mathematically exact even when $G_{kk}$ is singular (because $\ker(G_{kk}) = \ker(J_k^\top) \subseteq \ker(G_{ok})$, forcing `r_cross = dim(M_AB|_{ker}) == 0`!)."
- **Gloss.**
  - First claim, with $G_A$ and $G_B$ the Gram matrices of $A$ and $B$: $s\,G_B - G_BG_AG_B \succeq 0$ exactly when the largest squared singular value of $BA$ is at most $s$.
  - Second claim: inertia additivity across a Schur complement still holds with a singular pivot, provided the pivot's kernel lies inside the kernel of the off-diagonal block.
- **Evidence stated:** reasoning, plus a 120-matrix dual-oracle agreement.
- **Assessment:** known. The generalized Schur complement with the range condition is textbook (Haynsworth; Albert). Correctly applied.
- **Check:** not checked.
- **Where written:** `EXP/symbiosis/round6/arm1-gram-cert/`.
- **Understood:** yes.

### R05  Defects found in an outside Gram-certificate pull request (tier B)
- **Checkpoints:** CK5 to CK6 (verified as `AUDIT-061R`, 100/100 mutants).
- **Verbatim:**
  - "reproduces **`PR1-B1`** (`r_h4_stieltjes_hankel_exact(1, 13, 19, 97, 0) == 2 > 1 = rank(P)` on indefinite $P=\mathrm{diag}(3,0), Q=\mathrm{diag}(0,-2)$!)"
  - "**No Escape Hatch From Worst-Case $N^2$ Cauchy–Schwarz Tax** ... unconditionally runs the loose Cauchy–Schwarz bound $N \sum s_i^2 \|\Delta_i\|^2$ and rejects valid orthogonal/cancelling stacks"
  - "dead-code branch at `bareiss_gram_gate.py:295-296`: `if p2 == k: p2 = p1` is unreachable since $p_2 > p_1 \ge k$"
- **Gloss.** In that implementation the $R_{H4}$ routine returns a "rank lower bound" of 2 for a pair whose $P$ has rank 1. So it is unsound on that input. Other findings: the certificate check always applies a worst-case bound before checking an exact certificate; an unreachable branch; JSON float emission; missing type guards.
- **Assessment:** concrete refutation of an implementation. Caveat: "indefinite $P$" is misworded. $P=\mathrm{diag}(3,0)$ is PSD; it is $P+Q=\mathrm{diag}(3,-2)$ that is indefinite. The failure suggests that $R_{H4}$ (R02) depends on hypotheses the routine did not enforce.
- **Check:** confirmed that $P$ is PSD of rank 1 (trivial).
- **Where written:** `EXP/symbiosis/round6/arm1-gram-cert/` (report `REPORT_R6_1_...GRAM_CERT.md`).
- **Understood:** partly (the inputs `(1,13,19,97,0)` of the routine are not explained).

### R06  Constructive integer blind-drift witness (tier B)
- **Checkpoints:** CK5 to CK6.
- **Verbatim:** "constructs primitive $\Delta w \in \mathbb{Z}^d$ and certifies directly in pure integers that $J_k \Delta w \equiv 0$ AND $\tau_{\mathrm{den}} \|J_o \Delta w\|_2^2 > \tau_{\mathrm{num}} D^2 \|\Delta w\|_2^2$!"
- **Gloss.** $J_k$ and $J_o$ are Jacobians (of "kept" and "other" outputs). The tool finds an integer direction that changes no kept output but moves the others by more than a threshold ratio $\tau=\tau_{num}/\tau_{den}$. This is an explicit counterexample vector for a safety gate.
- **Assessment:** routine (an integer kernel basis plus a check). It is a good engineering improvement.
- **Check:** not checked.
- **Where written:** same directory as R05.
- **Understood:** yes.

### R07  The "8-glyph operator calculus" (tier C)
- **Checkpoints:** CK4; used as vocabulary through CK34.
- **Verbatim:**
  - "`⧄` ... Fiber-Elimination Schur Pushforward `M ⧄ B = M_{AA} - M_{AB} M_{BB}^+ M_{BA}`"
  - "`⦷` ... Holonomy-Unmasking Differential `L ⦷ χ = (L^χ ⧄ I) - (L ⧄ I)`"
  - "`⧇` ... Dimensionless Cohomological / Gluing Obstruction `⧇(ω) = ||ω_harm||_w^2 / ||ω||_w^2`"
- **Gloss.**
  - ⧄ is the (pseudo-inverse) Schur complement.
  - ⦷ is the change in Schur complement when the matrix $L$ is twisted by a character $\chi$.
  - ⧇ is the fraction of a cochain's weighted norm lying in its harmonic part.
  - ⦺ (used later) is the inertia triple $(n_+,n_-,n_0)$; ⩩ appears to be exact equality.
- **Assessment:** this is notation, not results (a "registry", a "0 / 227,540 Lean 4 collision audit", a CLI evaluator).
- **Where written:** `aletheia/calculus.py`.
- **Understood:** partly (⧅, ⟠, ⩩ and ⫩ are never defined in the pack).

### R08  Accidental Padé/Hankel singularity in a rank-trajectory test (tier B)
- **Checkpoint:** CK4.
- **Verbatim:** "`m3_chi` and `m3_rho` hit accidental single-dimension Padé singularity $\det H_{12}(b) = 0$ (`rank=11` at $m=12$, jumping back to `14` at $m=14$) -> upgraded to `(m=10 -> m=14)` rank trajectory testing true saturation vs. growth."
- **Gloss.** $H_m(b)$ is an $m\times m$ Hankel matrix of moments. An isolated drop in rank at one size is a coincidental zero, not saturation. So the agent tests over a range of sizes.
- **Assessment:** correct methodological point. The context ($m_3$ of what?) is missing.
- **Understood:** partly.

### R09  Refutation of an "RNS" P=NP-style preprint and its code (tier A)
- **Checkpoints:** CK6 to CK7 (`AUDIT-070R VERIFIED`, 51/51 mutants).
- **Verbatim (key items):**
  - "**Pillar A (Tseitin-$K_4$ 3-SAT Gramian Blindness):** Simple 3-CNF (`n=6, m=16` distinct clauses) has `models(SAT)=8` vs `models(UNSAT)=0`, yet $W_{\mathrm{SAT}} = W_{\mathrm{UNSAT}} = 8 I_6$ and linear bias $\mathbf{1}^\top B = \mathbf{0}$ identically"
  - "**Pillar B** ... certify `inertia(A - 3I) = (1, 9, 0)` and `inertia(A + 3I) = (9, 1, 0)`, proving $\lambda_{\min}(A)^2 > 9 > \lambda_2(A)^2$, so $u_2(A^2)$ is the internal bipartite oscillation of $K_{4,4}$, NOT the Fiedler cut"
  - "**Pillar C** ... Held–Karp DP at `M=8000` certifies `opt_cost=16039`, `opt_tour=[0,3,4,1,2]` omitting shortest edge `(0,1)` (`16045`)."
  - "**Pillar D** ... 0-1 Knapsack (`N=3`: `w=[1,1,1000], v=[2,2,1000], C=1000`) -> OPT `1000` vs RNS `4`"; "Subset-Sum ... OPT `100` vs RNS `77`"; "Scheduling `M=2, N=7` ... exact partition `71` -> RNS `76`"
  - "**Pillar E** ... Mycielski $M_4$ (`11` vertices, `20` edges) has exact $\omega = 2$ (triangle-free) yet exact $\chi = 4$."
  - Empirical: "Live output of author's code: **Blind = `3`, RNS = `18`**" (claimed −48.7% backtracks); "`70x` claim ... Matrix-entry ratio is genuinely `9,000,000 / 182,500 = 3600/73 ≈ 49.32x`" and it "timed out at `>30s` live".
- **Gloss.** The preprint proposed Gram-matrix ("$W=B^\top B$") heuristics claimed to decide hard problems.
  - Pillar A: two formulas, one satisfiable and one not, with identical Gram matrices. So no function of $W$ can separate them.
  - Pillars B–E: explicit small instances where each claimed theorem gives wrong answers.
  - The benchmark claims also fail to reproduce.
- **Evidence stated:** exact oracles with no shared code (Held–Karp, exhaustive SAT, knapsack DP, Bareiss inertia).
- **Assessment:** concrete refutation. It is valid in kind: a Gram matrix that is the same for SAT and UNSAT instances is decisive against such heuristics. Mycielski $M_4$ (Grötzsch graph: 11 vertices, 20 edges, $\omega=2$, $\chi=4$) is textbook and correct. The honest reproductions were also recorded (LPT 13/100 vs RNS 68/100; knapsack 232947/232947; DSATUR 8→5).
- **Check:** $9{,}000{,}000/182{,}500 = 3600/73$ is correct by hand. The Grötzsch numbers are textbook. Other instances were not re-run.
- **Where written:** `EXP/symbiosis/round7/arm3-zenodo-rns-pnp/`. Packaged into a public math repo PR.
- **Understood:** yes (Pillar C's "Ley de la Acera" claim only partly).

### R10  RIPO (Riemannian-clipping RL) audit (tier B)
- **Checkpoints:** CK7 (plan) to CK8 (`AUDIT-079R` cited as done; one bug noted).
- **Verbatim:**
  - "For any $\pi_{\mathrm{old}} < \delta$, $\epsilon(\pi_{\mathrm{old}}) = \sqrt{\delta / \pi_{\mathrm{old}}} > 1 \implies 1 - \epsilon < 0$, so `clip(r, 1 - eps, 1 + eps)` NEVER clips negative advantages"
  - "RIPO's trust-region ball $|\pi_{\mathrm{new}} - \pi_{\mathrm{old}}| \le \sqrt{\delta \pi_{\mathrm{old}}}$ is a **local Pearson $\chi^2$ coordinate ball** ($\frac{(\pi_{\mathrm{new}} - \pi_{\mathrm{old}})^2}{\pi_{\mathrm{old}}} \le \delta$), NOT an exact Fisher–Rao isometry"
  - "$v(x') = (\sqrt{\pi_{\mathrm{old}}} + \sqrt{\delta})^2 = \pi_{\mathrm{old}} + 2\sqrt{\delta \pi_{\mathrm{old}}} + \delta$"
  - (CK8) "`RIPO-BUG-02`: Strict `>` instead of `>=` missed exact boundary root `p* = 4/5`."
- **Gloss.** $\pi_{old}$ is the old token probability, $\delta$ the trust budget, and $r$ the probability ratio.
  - For rare tokens ($\pi_{old}<\delta$) the lower clip bound is negative, so it never binds.
  - The "Riemannian" ball is really a $\chi^2$ ball. KL and Hellinger divergences depart from it when $\pi_{old}\ll\delta$.
- **Assessment:** routine and correct observations; they are the agent's audit plan. The pack never records the audit's numerical outcomes. Only the boundary bug $p^*=4/5$ survives.
- **Check:** the dead-zone and the algebraic identity are immediate. Not scripted.
- **Where written:** `EXP/symbiosis/round9/arm2-ripo-riemannian-rl/`.
- **Understood:** yes.

### R11  Categorical Fisher pullback identity (tier C)
- **Checkpoints:** CK7 to CK8.
- **Verbatim:** "verifying exact pushforward identity $J^\top \operatorname{diag}(1/\pi) J = \operatorname{diag}(\pi) - \pi \pi^\top$"; "`AUDIT-064 WI-4 ↔ AUDIT-079R RIPO` exact pullback $F_p = (J_p U)^\top \operatorname{diag}(1/p) (J_p U)$".
- **Gloss.** $J=\operatorname{diag}(\pi)-\pi\pi^\top$ is the softmax Jacobian. Pulling the simplex Fisher metric $\operatorname{diag}(1/\pi)$ back through it gives the logit-space Fisher matrix.
- **Assessment:** known (standard exponential-family fact).
- **Check:** numeric, max error $2.8\times10^{-17}$. By hand: $(I-\pi\mathbf 1^\top)(\operatorname{diag}\pi-\pi\pi^\top)=\operatorname{diag}\pi-\pi\pi^\top$ using $\mathbf 1^\top\pi=1$. **Holds.**
- **Understood:** yes.

### R12  Theorem A: valuation–tropical bridge for Schur complements over $\mathbb{Q}[[q]]$ (tier A)
- **Checkpoint:** CK8 (stated, with a planned certifier). There is no later outcome.
- **Verbatim:**
  - "For any $K(q) \in \mathbb{Q}[q]^{n \times n}$ partitioned into $(A, B)$ with regular pivot valuation $\operatorname{val}(K_{BB}) \ge 1$ ... let $S(q) = K_{AA} + K_{AB}(I - K_{BB})^{-1}K_{BA}$ ... and $T_{ij} = \min\!\big(t_{ij}, \min_{b,c \in B}(t_{ib} + t^*_{bc} + t_{cj})\big)$ be the $(\min, +)$ Kleene-star elimination of $t_{uv} = \operatorname{val}(K_{uv})$."
  - "(i) **Universal lower bound:** $\operatorname{val}(S_{ij}) \ge T_{ij}$"
  - "(ii) ... The coefficient of $q^{T_{ij}}$ in $S_{ij}(q)$ equals **EXACTLY** $L_{ij} = \sum_{\gamma \in \mathcal{W}^*_{ij}} \prod_{e \in \gamma} \operatorname{lead}(K_e)$ ... $$\operatorname{val}(S_{ij}) = T_{ij} \iff L_{ij} \ne 0,$$"
  - "(iii) ... If every nonzero entry of $K$ has strictly positive leading coefficient ... $\Delta_{\mathrm{cancel}} \equiv 0$"
  - "(iv) ... **negative-gap breakdown ($\operatorname{val}(S_{ij}) < T_{ij}$)** when $\operatorname{val}(K_{BB}) = 0$ violates regularity"
  - Gap bound: "bounded below $(|B| + 1) D + 1$ unless $S_{ij} \equiv 0$, since $P_{ij} = \det(I - K_{BB}) S_{ij} \in \mathbb{Q}[q]$ has $\deg P_{ij} \le (|B| + 1) D$"
- **Gloss.**
  - Symbols: $\operatorname{val}$ is the lowest power of $q$ present. $t$ is the matrix of entry valuations. $t^*$ is its min-plus closure (shortest paths through $B$). $\operatorname{lead}$ is the lowest-order coefficient.
  - Statement: eliminating the $B$ block of $I-K$ gives a Schur complement whose $(i,j)$ entry starts no earlier than the tropical shortest-path weight. Its first coefficient is the signed sum over all shortest walks of their leading-coefficient products.
  - So the tropical Schur complement predicts the true valuation exactly unless shortest walks cancel. They can never cancel if all leading coefficients are positive (e.g. Gibbs matrices $q^{c(u,v)}$).
  - The regularity condition $\operatorname{val}(K_{BB})\ge1$ is needed.
- **Evidence stated:** algebraic proof sketch; planned exact witnesses for 5 regimes.
- **Assessment:** plausible new claim, but the proof is routine. It is the tropicalization of the Neumann series $(I-K_{BB})^{-1}=\sum_m K_{BB}^m$. With $\operatorname{val}(K_{BB})\ge1$, only finitely many walks have any given weight, and (i)–(iii) follow directly. Similar statements exist in the Maslov dequantization / max-plus literature, so prior-art checking is needed. As a clean, citable lemma that closes a previously "sampled-only" item, it is worth keeping.
- **Check:** 300 random polynomial matrices ($|A|\le2$, $|B|\le3$, degree $\le4$), power series to order 14, 630 entries tested. (i) had **0 violations**. The coefficient at $q^{T_{ij}}$ equalled the walk sum $L_{ij}$ in **630/630** cases, including 9 genuine cancellation cases. **Holds.**
- **Where written:** `EXP/symbiosis/round10/arm2-unification-and-novelty/` (`unification_bridge_audit.py`, `REPORT_R10_2_UNIFICATION_AND_NOVELTY.md`).
- **Understood:** yes.

### R13  Theorem B (G5-07): symmetrizer rank formula on $Z_B$ (tier B)
- **Checkpoint:** CK8.
- **Verbatim:**
  - "$\operatorname{diag}(z) L(L - 2I) = L^\top \operatorname{diag}(z) L - 2\operatorname{diag}(z) L$ is AUTOMATICALLY symmetric, so $\sigma(z) \triangleq \operatorname{sym}(L^\top \operatorname{diag}(z)(L - 2I)) = \operatorname{diag}(z) L(L - 2I)$ identically!"
  - "Therefore $\ker(\sigma|_{Z_B}) = \{z \in Z_B : \operatorname{diag}(z) M = 0\} = \{z \in Z_B : z_i = 0 \text{ for all } i \text{ with row } i \text{ of } M \ne 0\}$ where $M = L(L - 2I)$!"
  - "Under the intra-cell rigidity proviso (verified exact for $n = 3..8$ ...), $\operatorname{rank}(S_{\mathrm{el}}) = \operatorname{rank}(\sigma|_{Z_B}) = \dim Z_B - \dim \ker(\sigma|_{Z_B})$"
  - Witnesses: "$L = \operatorname{diag}(3,2,2)$ ($\dim Z_B = 3$, $\operatorname{rank} S = 1$), $L = [[2,0,0],[-1,2,0],[-1,1,2]]$ ($\dim Z_B = 1$, $\sigma = 0$, $\operatorname{rank} S = 0$), and $L = 2I$ ($\dim Z_B = 3$, $\operatorname{rank} S = 0$)"
- **Gloss.** $Z_B$ is the set of diagonal scalings $z$ that make $\operatorname{diag}(z)L$ symmetric. If $DL$ is symmetric then $DL^2=(L^\top D)L$ is symmetric. So the stress map is just $\operatorname{diag}(z)M$, and its kernel is read off from the zero rows of $M$.
  - CK8 shows the agent's own reasoning first doubting this ("NOT necessarily symmetric") and then reversing ("WAIT A SECOND!! IT IS ALWAYS SYMMETRIC!!"). The final version is right.
- **Assessment:** correct and elementary. It closes a "held on 904/904 lattices, not proved" conjecture of another team, **conditional on the "intra-cell rigidity proviso"**, which is only checked for $n=3..8$.
- **Check:**
  - The agent's 3×3 example reproduces: $DL=[[4,2,0],[2,2,0],[0,0,0]]$ and $DL(L-2I)=[[4,4,0],[4,2,0],[0,0,0]]$, both symmetric.
  - 2000 random rational cases with $DL$ symmetric gave 0 symmetry failures.
  - Witness rank values were checked by hand: $L=\operatorname{diag}(3,2,2)$ gives $M=\operatorname{diag}(3,0,0)$, kernel dimension 2, rank 1. **Holds.**
- **Where written:** same directory as R12.
- **Understood:** yes (the elastic meaning of $S_{\mathrm{el}}$ only partly).

### R14  Honest downgrade of the "30-way Schur unification" (tier B)
- **Checkpoint:** CK8.
- **Verbatim:**
  - "Textbook block-Schur identities ... hold for EVERY invertible-pivot Hermitian matrix (`1,296` unrelated null systems pass!), so by Gate 5 they are a **mechanism taxonomy, NOT a discriminating shared invariant**."
  - "Row 4 (`(min,+)`) has no additive inverse ... Row 6 (GKSL Lindbladian) is non-Hermitian (no Haynsworth inertia), and `SF-01` ... actually contains **29 entries** (not 30!)"
- **Gloss.** The swarm had advertised that about 30 results across fields were "the same Schur-complement law". The agent accepted an outside critique: identities that hold for every matrix cannot unify anything. It then re-sorted the entries into four classes:
  - Class I: Hermitian Schur with Haynsworth inertia.
  - Class II: non-Hermitian operator Schur.
  - Class III: tropical (min,+) elimination, which has no additive inverse.
  - Class IV: label-only or unbuilt entries.
- **Assessment:** a correct negative result and an important correction of an over-claim.
- **Where written:** `classify_sf01_honest_taxonomy` in the R12 directory.
- **Understood:** yes.

### R15  Reconciliation rulings on earlier swarm audits (tier B)
- **Checkpoint:** CK8.
- **Verbatim (selection):**
  - "`AUDIT-004` Peeling Tower = Saturated State-Dependent Cost Partitioning ... -> `N0` mechanism ... Baseline `64` vs fair single-quotient baseline `84`; false strict-dominance docstring on `hardin` (`114 < 237/2`)."
  - "`AUDIT-008R` `K_q(c + dH) = D^{-1} K_q(c) D` is a diagonal similarity in ordinary $(+, \times)$ ... NOT an ordinary Doob $h$-transform! ... under Maslov dequantization (`+ -> max`), row maxima equal $q^{\delta_{\mathrm{trop}}(u)}$, so it IS a **max-times (tropical) Doob transform** iff $H = d^*$!"
  - "`AUDIT-018` 16×16 Lindblad `s=0` Schur = second-order adiabatic elimination (... true slow rate differs at $O(g^2)$ by $2 g^2 \gamma_{\mathrm{tid}}/(\gamma_{\mathrm{CM}}(\gamma_{\mathrm{CM}}-\gamma_{\mathrm{tid}}))$ when $\gamma_{\mathrm{tid}} \ne 0$ ...)"
  - "`AUDIT-020R` BW16/Leech -> `N1` (not `N2`) ... canonical `Pi(I)` fails on 28 contacts for Leech ... proof sec. 3 needs `A_sym >= (lambda_0 tau/2) I` instead of `(I+A)_sym > 0`."
  - "`AUDIT-012` `185 km/s` -> zero-parameter `185.59` is NOT falsified; `60.15` was optimizer artifact (profile ~`145-150`); ... ($\Delta\chi^2 = 11.6$–$17.1$ on groups/clusters vs $\ge 173$ on 6 galaxies)"
  - "`AUDIT-023` ... `56/86 = 28/43 ≈ 0.6512` vs `44/67 ≈ 0.6567` (`28*67 = 1876 < 1892 = 44*43`!) AND `13/14 < 33/33 = 1` AND overall `69/100 < 77/100` — **EXACT PURE-$\mathbb{Q}$ PROOF THAT NO SUBGROUP REVERSES**, so calling it "Simpson's Paradox" is mathematically inaccurate"
  - "`AUDIT-010` Thm A = STP consistency on a chain (Dechter–Meiri–Pearl 1991, `N0`), Thm B = discrete convexity sandwich ... README had mistranscribed witness inequalities (`U0^2 L2^3 >= L1^4 U3` vs code's exact `U0^2 U3 >= L1^3`)"
  - "`AUDIT-017` `F_8 -> E_8` fold keeps **`N2` (medium confidence)**"; "`AUDIT-009` `F_n -> D_n` for all $n$ is strong `N1` / candidate `N2`"; "`AUDIT-019` Fold-sheaf stiffness = relaxed Cauchy–Born tensor ... & rank-1 = pentamode ... `N0` mechanism"
  - "`AUDIT-005` Identity 1 = Restricted Least Squares (`N0`...)"; "Trace-slack law = conservative sufficient condition (`4.8%` worst-case slack), not exact crossing."
- **Gloss.** These are novelty and correctness rulings on earlier swarm results. Most are downgraded to known mechanisms (N0). The strongest surviving novelty claims are the $F_8\to E_8$ and $F_n\to D_n$ "fold" results (from another agent) and $R_{\mathrm{opt}}$ sharpness.
- **Assessment:** valuable as a ledger of what is and is not new. The AUDIT-018 correction term and AUDIT-008R are physics/maths statements whose details are elsewhere.
- **Check:** AUDIT-023 arithmetic: $28\cdot67=1876<1892=44\cdot43$, $13/14<1$, $69/100<77/100$. Correct. So within the quoted data no subgroup reverses (no Simpson reversal). Others not checked.
- **Where written:** R12 directory, pillar 1 (`audit_aletheia_issue2_and_issue4_reconciliation`).
- **Understood:** partly (source contexts absent).

### R16  Bio-inspired "five pillars" (track S4b nature-extended) (tier C)
- **Checkpoints:** CK10 to CK11 (done: "`5` pillars, `11` dynamic controls", 167/167 mutants). Novelty set to `N0` in CK20.
- **Verbatim:**
  - "**Hopfield (1974) / Ninio (1975) Kinetic Proofreading** ($f_0 \to f_0^k$ via irreversible verification gates"; later "$k$-stage irreversible proofreading $f_k \to f_0^{k+1}$"
  - "exact squared dispersion threshold $(D_v f_u + D_u g_v)^2 > 4 D_u D_v \det J$ (with $D_v f_u + D_u g_v > 0$)"
  - "uniform multiplicative homeostatic scaling commutes with per-group absmax quantization `round(w / (max|w|/Q_max))` identically — `0/1` quantization-code drift! — whereas additive shifts alter quantized bin assignments"
- **Gloss.** Five textbook mechanisms were re-implemented in exact arithmetic, each with a control:
  - kinetic proofreading (error ratio raised to a power by irreversible stages);
  - immune negative selection ($r$-contiguous detectors and "holes");
  - the Turing instability condition;
  - topological $k$-nearest vs metric-radius flocking graphs under scaling;
  - multiplicative synaptic scaling, which commutes with absmax quantization.
- **Assessment:** known. There is an indexing inconsistency: the exponent is "$k$" in one line and "$k+1$" in another. Both conventions exist, depending on whether the initial discrimination counts as a stage. The absmax commutation is exact by scale invariance; its tie-breaking caveat appears in CK11: "`d8_absmax_quantize_exact([0,1,0..0], 7)` exact-tie non-zero inward flip".
- **Check:** the Turing threshold is the standard one (not scripted).
- **Where written:** `EXP/symbiosis/stream/track-s4b-nature-extended/`.
- **Understood:** yes.

### R17  Erlang/OTP supervision semantics oracle (tier C)
- **Checkpoints:** CK11 to CK20.
- **Verbatim:**
  - "Direct untrappable `exit(Pid, kill)` signal ... `Pid` unconditionally terminates with exit reason **`"killed"`** (NOT `"kill"`!)"
  - "a propagated `"killed"` exit signal arriving over a link **IS TRAPPABLE** by a linked process that has `trap_exit = true`!"
  - "**Frozen-Snapshot `rest_for_one` Non-Churn Invariant**"
- **Gloss.** This is an exact state machine for supervisor restart strategies, restart-intensity windows, and the monitor vs link fault isolation. It feeds the swarm's design: verifiers attach to the coordinator by `monitor`, so a crash cannot kill the coordinator. One bug was found by a reviewer: `validate_certificate` accepted 2,968 of 6,082 tampered, re-hashed certificates. The fix was to recompute and compare.
- **Assessment:** known semantics (correct per the Erlang documentation). Engineering only. Novelty was downgraded to N0.
- **Understood:** yes.

### R18  Low-level numerics facts gathered during reviews (tier C)
- **Checkpoints:** CK12, CK17, CK19, CK30.
- **Verbatim:**
  - (CK12) "For `f(x, w) = W3 tanh(W2 tanh(W1 x + b1) + b2) + b3`, at `w = 0`, $\partial f / \partial b_3 = 1$, so `J` has rank `1`"
  - (CK17) "upstream Rust's exact width at `max_finite` IS the full inward gap (`32` for F16 `65504`), because the cell extends half the inward gap *below* (`[65488, 65504]`, width `16`) PLUS half the inward gap *above* (`[65504, 65520)`, width `16`)"
  - (CK17) "Qualify `uncorrected_fwer` (`1 - (1 - alpha)^K`) as an illustrative bound under the extra assumptions of mutually independent null tests ... add dependence-robust `bonferroni_fwer_upper_bound(K, alpha) = min(1, K * alpha)`, and remove the unsupported unconditional `FWER > 64.15%` assertion"
  - (CK19) "`int("9"*4300)` actually succeeds because Python's default limit is `4300` inclusive"
  - (CK30) "`MAX_INT_DIGITS = 620 > 617 = len(str(2**2048 - 1))`"
- **Gloss.** Each of these is a correct small fact:
  - the Jacobian rank at zero weights;
  - the F16 rounding-cell width at the largest finite value (it overflows at 65520);
  - the family-wise error rate formula that needs independence (Bonferroni does not);
  - Python's integer-string digit limit.
- **Check:** F16 max $=65504$, top-binade spacing 32, overflow threshold 65520; $1-(19/20)^{20}=0.6415$ (the "64.15%"); All consistent.
- **Understood:** yes.

### R19  Equivariant obstruction programme (Track S21e): the general frame (tier B)
- **Checkpoints:** CK18 to CK19.
- **Verbatim:**
  - "exact group-averaging Reynolds/isotypic projectors $P_\chi = \frac{d_\chi}{|G|} \sum_{g \in G} \chi(g^{-1}) \rho(g)$"
  - "**Block-Diagonalization / Coupling Vanishing:** $P_{\chi_1} K P_{\chi_2} = 0$ identically for non-isomorphic irreps $\chi_1 \neq \chi_2$."
  - "central inversion $-I \in G \implies P_{\mathrm{triv}} = 0$ on $\mathbb{Q}^d$ $\implies$ exact zero centroid"
  - "**Subgroup Metamorphosis ($G \downarrow H$) Obstruction:** Breaking $G \to H$ ... **opening the exact forbidden coupling channel** $P_{\chi_1} K P_{\chi_2} \neq 0$"
- **Gloss.** If a symmetric operator $K$ commutes with a finite group action, Schur's lemma kills couplings between different irreducible types. Breaking the symmetry to a subgroup can merge types and open couplings.
- **Assessment:** known (textbook representation theory). The value lies in the concrete instances R20–R23. **Retraction in CK19:** "Inversion `-I_3` acts trivially on quadratic strain $\operatorname{Sym}^2(\mathbb{Q}^3)$. **Fix:** Use faithful 4-element $D_2 = D_{2h}/\{\pm I_3\} \cong V_4$." So the "8-element $D_{2h}$ acting on Voigt space" in CK18 was not faithful (it acts with duplicates).
- **Where written:** `metamorphosis_symmetry_oracle.py` and `METAMORPHOSIS_SYMMETRY_REPORT.md` (Track S21e directory).
- **Understood:** yes.

### R20  $E_8$ in Hadamard basis and the Weyl-vector shift (tier B)
- **Checkpoint:** CK18.
- **Verbatim:**
  - "Under standard $E_8$, the 1-sparse coordinate axis group stabilizer fixes `0` roots (`wt 1: 0`, `wt 2: 112`, `wt 8: 128`)"
  - "Under $E_8^{\mathrm{Had}}$ ... root weights `{wt 1: 16, wt 4: 224, wt 8: 0}`"
  - "selecting `120` positive roots $\Phi^+(a)$ with Weyl vector $\rho(a) = (2,10,1,-17,11,4,-5,8)$) unlocks $\mu_\infty = \frac{1}{30}\rho(a)$ with exact universal norm squared $\|\mu_\infty\|^2 = \mathbf{31/45}$ (Freudenthal–de Vries $620/900$), strict interior Voronoi margin $\max_r (\mu_\infty \cdot r) = \mathbf{29/30} < 1$, AND pulls exactly **`52/240`** shifted roots strictly inside $(0, \sqrt{2})$ (min squared distance **`34/45`** along highest root $\theta$"
  - "`Block-H2` ... vs `WHT_8` ... intertwiner $A = \frac{1}{2}(H_4 \otimes I_2) \in W(E_8)$ preserves all `240/240` roots"
- **Gloss.**
  - Weight is the number of nonzero coordinates of a root. Rotating $E_8$ by the normalized $8\times8$ Hadamard matrix produces 16 axis-aligned roots.
  - $\rho$ is half the sum of the positive roots. Shifting the lattice by $\rho/30$ breaks antipodal symmetry. Then 52 roots lie closer than $\sqrt2$ to the shift point, the closest at squared distance $34/45$.
- **Assessment:** known Lie theory: $|\rho|^2=h\dim\mathfrak g/12=620$, $\rho\cdot\theta=h-1=29$, and the count of roots of height $\ge11$ is 52. It is applied to a quantizer-design question. Correct.
- **Check:**
  - Built all 240 roots. Weights are std {2:112, 8:128} and Hadamard {1:16, 4:224}.
  - $|\rho|^2=620$; $\rho$ is regular, with 120 positive roots, 8 of height 1, maximum height 29.
  - $\#\{r:|r-\rho/30|^2<2\}=52$, with minimum $34/45$. The independent exponent formula $\sum\max(0,m-10)$ over exponents $\{1,7,11,13,17,19,23,29\}$ also gives 52.
  - Note: $H_8/\sqrt8$ itself does **not** map $E_8$ (in these coordinates) to itself. The claim is only about $A=\tfrac12(H_4\otimes I_2)$, which was not tested.
  - **All quoted numbers hold.**
- **Understood:** yes (the "9801/20000 Steiner parity" clause only partly).

### R21  Coulomb Hessians forced by point-group symmetry (tier B)
- **Checkpoint:** CK18.
- **Verbatim:**
  - "COMBINED WITH EARNSHAW'S HARMONIC IDENTITY ($\operatorname{tr} H = 0$): $3c = 0 \implies \mathbf{H(0) = 0_{3\times 3}}$"
  - "$H$ along the $C_{3v}$ symmetry axis is **forced** to be $\operatorname{diag}(-2\lambda, \lambda, \lambda)$"
  - "for $(\pm 1, 0, 0), (0, \pm 1, 0)$ with $q_j = 1$: $H(0) = \operatorname{diag}(2, 2, -4)$, exact integer matrix with Sylvester inertia $(2, 1, 0)$"
  - "Breaking $C_{3v} \downarrow \{e\}$ ... producing `11 > 9` non-degenerate equilibria (`m1=4, m2=7, m2-m1=3`), and across the exact $10^{-9}$ fold wall $\tau \in [4239/125000000, 33913/1000000000]$, an opposite-index `(m1=1, m2=2)` pair annihilates while preserving Poincaré–Hopf $m_2 - m_1 = 3$"
- **Gloss.**
  - $V=\sum_j q_j/|x-a_j|$ is the electrostatic potential and $H$ its Hessian; $m_\lambda$ counts equilibria of Morse index $\lambda$.
  - Tetrahedral symmetry plus $\Delta V=0$ forces a zero Hessian at the centre.
  - The square configuration gives $\operatorname{diag}(2,2,-4)$.
  - For $n=4$ charges the index count satisfies $m_2-m_1=n-1$.
- **Assessment:** known (Schur's lemma plus harmonicity; the Morse count is the Maxwell-problem identity). The 11→9 fold comes from another track (S20a).
- **Check:** numerically the tetrahedron $H(0)=0$ and the square $H(0)=\operatorname{diag}(2,2,-4)$ hold exactly. The fold interval has width exactly $10^{-9}$. **Holds.**
- **Understood:** yes.

### R22  Elastic-tensor couplings of a braced periodic truss $F_3(t=3/5)$ (tier B)
- **Checkpoint:** CK18.
- **Verbatim:**
  - "Using ONLY `one_per_plane` (`3` ties ...) **breaks $D_{2h} \downarrow C_3$** ... **opening the exact forbidden parasitic axial-shear coupling channel `C14 = -26/253 != 0`** (`C44 = 34/253`)!"
  - "Adding the opposite $-45^\circ$ partner (`half_2_opp`, `6` ties ...) **restores full $O_h$ (and $D_{2h}$) symmetry**, killing `C14 -> 0` identically, locking `C44 = C55 = C66 = 1/4`, full rank `6/6`, PD inertia `(6, 0, 0)`, and achieving the exact maximum shear-per-tie efficiency `1/24`!"
  - Also: "`C11=2/9, C12=1/18`"; "tension `(1, 10, 11)` gives exact interior stress-matrix inertia `(7, 0, 0)` (PD) vs compression `(1, -10, -9)` giving `(0, 7, 0)`"
- **Gloss.** $C_{ij}$ are Voigt elastic constants of the homogenized lattice. A chiral bracing gives axial–shear coupling $C_{14}\neq0$; symmetric bracing removes it.
- **Assessment:** concrete new computation, from another agent's geometry. It is a correct qualitative symmetry argument (but see the R19 retraction on group faithfulness). "restores full $O_h$" is likely an over-statement; $D_{2h}$-invariance is what the argument uses.
- **Check:** not checked (incidence matrix not in pack).
- **Understood:** partly.

### R23  Symmetric 2-bar truss: flat Hessian but quartic stability (tier B)
- **Checkpoint:** CK18.
- **Verbatim:** "Along the singular diagonal $L_1 + L_2 = 2$ (e.g., $(L_1, L_2) = (9/10, 11/10)$ at $x = -1/10$): exact rational Hessian $H = \operatorname{diag}(200/99, 0)$ ... while the $Z_2$-even quartic transverse potential $V(-1/10, y) = \frac{257500}{970299} y^4 + O(y^6) > 0$ remains strictly positive ... whereas the second on-line root $x = -109/100$ has $H = \operatorname{diag}(200/99, -2000/209)$ ... and the off-line corner $(7/10, 3/2)$ breaks $Z_2$ ($y^* = \pm 21/50$, $H_{xy} \neq 0$, strictly PD $\det H = 64/105 > 0$, $\operatorname{tr} H = 44/21$)!"
- **Gloss.** Pins at $(\pm1,0)$, bars of rest lengths $L_1,L_2$, joint at $(x,y)$. On the line $L_1+L_2=2$ the bars are collinear, the transverse stiffness vanishes, and stability is decided by the $y^4$ term.
- **Assessment:** concrete computation, textbook in kind (degenerate equilibrium). It ties to R03's singular box point $(0.9,1.1)$.
- **Check:** not checked (the energy function is not stated).
- **Understood:** partly.

### R24  Quantized-LLM tomography plan and an E4B contamination diagnosis (tier B)
- **Checkpoint:** CK22 only.
- **Verbatim:**
  - "On `file:Q4_K_M-imat`, **`other_tensors_that_differ` has `86` tensors!!** Namely: `token_embd.weight`, `per_layer_token_embd.weight`, AND all `84` `blk.{0..41}.{inp_gate,proj}.weight` tensors!"
  - "`file:Q4_K_M-imat` (`4.8029` bpw, `86` mismatched non-block tensors!) scored `kl_mean = 0.044891 ± 0.003248` (`ppl = 5.974570` vs `ppl_base = 5.726917`), while **UNCALIBRATED** `ZBG128:b560s16` (`4.4998` bpw, `0` mismatched non-block tensors!) scored **`kl_mean = 0.039367 ± 0.003180`** (`ppl = 6.042413`)!"
  - "rate-distortion log-convexity $K(b) = C \cdot 2^{-\alpha b}$: exact $K(4.0)\cdot K(5.0)$ vs $K(4.5)^2$"
  - Crash cause: "`KeyError: 'blk.24.attn_k.weight.in_sum2'` (because layers `24..41` reuse earlier K/V so `llama-imatrix` never records `.in_sum2` for those 36 unread matrices"
- **Gloss.** $K(b)$ is the KL divergence at $b$ bits per weight. A stock baseline was unfairly compared because 86 non-block tensors were quantized differently. The lattice-based uncalibrated format still had lower KL at fewer bits on that one row. Note, however, that its perplexity was higher (6.04 vs 5.97), so KL and perplexity disagree.
- **Assessment:** a measurement by others, diagnosed here. The KL difference ($0.0055$) is about 1.2 combined standard errors, so it is weak evidence. The pack contains **no results** of the planned P1–P10 analysis.
- **Where written:** a planned review file under `EXP/symbiosis/stream/reviews/` (Gemma 12B/E4B tomography).
- **Understood:** yes.

### R25  Bare-metal 4.5-bpw GEMV kernels on RTX 3080 (tier B)
- **Checkpoints:** CK23 to CK24.
- **Verbatim:**
  - "exact `4.5000 bpw` packed SoA block arithmetic (`9/2 bpw`, `72 B/128 wts`, `9,437,184 B` for `4096×4096`, `33,030,144 B` for `4096×14336`), exact `Block-H2` (`78 <= 127`) vs `WHT_8` (`156 > 127`) vs `WHT_16` (`312 > 127`) INT8 dynamic range separation, exact `f64` $W_{\max} \le 64$ bound (`128*64*65504*2^24 <= 2^53`), and exact RTX 3080 `sm_86` theoretical roofline (`48008/125 = 384.064 GB/s`, `4.50 bpw` break-even `682.78 Gweights/s` at peak)"
  - (CK24) "`24/24` zero-spill `sm_86` kernels, `611.21 Gwt/s` = `96.51%` Triad"; "**`A16_axis_preencoded_dp4a = 612.42 Gwt/s` (`96.79%` Triad, `0.0854 ms`)**, **`Block_H2_dp4a = 608.57 Gwt/s` (`96.18%` Triad)**"
- **Gloss.** Weights stored at 4.5 bits each (extended-Hamming $A_{16}$ code blocks) are multiplied by a vector. Throughput reaches about 96% of measured memory bandwidth (STREAM Triad), so the kernel is bandwidth-bound as intended.
- **Assessment:** measured on hardware. The exact arithmetic is correct.
- **Check:**
  - $4096^2\cdot4.5/8=9{,}437{,}184$ and $4096\cdot14336\cdot4.5/8=33{,}030{,}144$.
  - $128\cdot64\cdot65504\cdot2^{24}\le2^{53}$ is true.
  - $48008/125=384.064$ and $384.064/(4.5/8)=682.78$.
  - **All hold.**
- **Where written:** the Track S49 directory under `EXP/`.
- **Understood:** yes.

### R26  "Opposite-sign Hadamard law": rotation helps $E_8$ but hurts $A_{16}$ on real LLM weights (tier A)
- **Checkpoint:** CK24 (Track S49b; real weights of SmolLM2-360M and Qwen2.5-0.5B).
- **Verbatim:**
  - "**On `E_8`, Hadamard $H_8$ HELPS both real models (`E8_H8 < E8_axis` ...)**"
  - "**On `A_16`, Hadamard $H_{16}$ HURTS both real models (`A16_axis < A16_BlockH2 < A16_H16`):**"
  - "full-model KL strongly prefers `A16_axis` on BOTH models because $H_{16}$ destroys $A_{16}$'s axis-aligned zero-cube sparsity."
  - "`hA16_real` cuts Wiki KL by **`-52.5%`** on `SmolLM2-360M` (`0.065173 -> 0.030955`, `PPL 16.973`) and **`-46.5%`** on `Qwen2.5-0.5B` (`0.052525 -> 0.028102`, `PPL 18.331`)."
  - "`hA16_colproxy` (`1/col_rms^2`) retains only **`33.19%`** ... and **`23.01%`**"
  - "Per-Layer Anisotropy (`392` Real Layers): `SmolLM2-360M` `121/224` (`54.0%`) Regime I ...; `Qwen2.5-0.5B` `73/168` (`43.5%`) Regime I"
- **Gloss.** At 4.5 bits per weight and matched weight error, two lattice quantizers react oppositely to a Hadamard pre-rotation:
  - For $E_8$, rotating first lowers model KL divergence.
  - For $A_{16}$ (a binary-code-based lattice), the rotation raises it. The agent's explanation is that the rotation destroys the axis-aligned near-zero structure that $A_{16}$ exploits.
  - Activation-statistics weighting ("hA16_real") roughly halves KL. A cheap column-RMS proxy recovers only 23–33% of that gain.
- **Evidence stated:** live runs, matched MSE $\le1.5\times10^{-6}$ dB, held-out tokens, pinned model revisions.
- **Assessment:** new measurement and a plausible new claim. Only two small models are tested here. Later results (R28) show that the "Hadamard hurts $A_{16}$" half is **not universal**: BlockH4 and BlockH8 rotations beat axis $A_{16}$ on several models.
- **Check:** −52.5% and −46.5% recomputed from the KL pairs ($-0.5250$, $-0.4650$); `A16_axis_K10` −9.57% recomputed. Consistent.
- **Where written:** `RTX3080_LIVE_LLM_A16_REPORT.md` (S49b track directory).
- **Understood:** yes (the "Regime I/II" definition only partly).

### R27  1.5B scale replication (Track S60) (tier B)
- **Checkpoints:** CK25 (plan) to CK26 ("Independently audited in `AUDIT-160` ... **`VERIFIED`, `0` blocking defects**").
- **Verbatim:** "**Opposite-Sign `E_8` vs. `A_16` Hadamard Law at `1.5B` Scale (`28L`, `196` Real Matrices, `1,310,195,712` Block Weights)**"
- **Gloss / assessment:** completed and verified, but **none of its numbers appear in the pack** apart from the 1.5B rows quoted in R28. Whether the law held at 1.5B is not recorded in these summaries. This result is effectively lost here.
- **Where written:** `EXP/track-s60-rtx3080-qwen15b-scale-law/` (9 files).
- **Understood:** yes.

### R28  BlockH4 rotation for $A_{16}$ (Track S67, `P_S67_1`) (tier A)
- **Checkpoint:** CK26.
- **Verbatim:**
  - "Live test of `Track S59`'s algebraic prediction (`rho_axis(A_16, b) = (1, 2, 1, 2, 4)` for `b in {1,2,4,8,16}`) via **`A16_BlockH4`** ($\rho=1$, exact dyadic $1/2$, non-isometry) and **`A16_BlockH8`** ($\rho=2$)"
  - "`Qwen2.5-0.5B` PyKL: **`A16_BlockH4 0.045183` (matched `0.045224`)** beats `BlockH2 0.045392`, `axis 0.045602`, `H16 0.047449`, `BlockH8 0.049353`"
  - "`Qwen2.5-1.5B` PyKL: **`A16_BlockH8 0.029673` (matched `0.029559`, #1)** < **`A16_BlockH4 0.030045` ...** < `BlockH2 0.030310` < `H16 0.030466` < `axis 0.031973`."
  - "**`Qwen2.5-3B` PyKL:** **`A16_BlockH4 0.035620` (matched `0.035523`) CRUSHES `E8_H8 0.036741` (`-3.05%`), `A16_axis 0.038578` (`-7.67%`), `A16_H16 0.038760` (`-8.10%`), `A16_BlockH8 0.039466` (`-9.74%`), AND `A16_BlockH2 0.040346` (`-11.71%`)"
  - "beats `A16_axis` on `334/616 = 54.2%` of layers (`95/168`, `112/196`, `127/252`) ... while `+2.3 dB` small-weight mixing ($E_{05}$ `1.92 -> 4.29 dB`) keeps `A16_axis` ahead on `0.5B`/`3B` WikiText-2!"
- **Gloss.**
  - Block-diagonal Hadamard rotations of size 4 (BlockH4) or 8 (BlockH8), applied before $A_{16}$ quantization, give the best Python-code KL on 0.5B and 3B (BlockH4) and on 1.5B (BlockH8).
  - On 3B, BlockH4 beats the best $E_8$ arm.
  - On WikiText the plain axis version still wins on 0.5B and 3B.
  - $\rho_{\mathrm{axis}}$ is an algebraic invariant predicted by another track; its definition is not given here.
- **Evidence stated:** live hardware runs on 4 models, matched-MSE controls.
- **Assessment:** new measurement. The gains are a few percent in KL and depend on the corpus (Python vs Wiki). Standard errors are not quoted for these rows. The "CRUSHES" wording is hype for 3–12%. Note: $H_4/2$ is in fact orthogonal (an isometry), so "non-isometry" must refer to the lattice, not the Euclidean norm. That is unclear.
- **Check:**
  - The 3B percentages recompute as −3.05, −7.67, −8.10, −9.75, −11.71. The stated −9.74 is a rounding difference.
  - $95+112+127=334$, $168+196+252=616$, and $334/616=0.5422$.
  - Consistent.
- **Where written:** `rtx3080_s67_oracle.py` / `RTX3080_S67_BLOCKH4_CEER_REPORT.md` (Track S67 directory).
- **Understood:** partly ($\rho_{\mathrm{axis}}$ undefined).

### R29  Zero-favouring weighted trellis decoding: opposite effect on two models (`P_S67_3`) (tier B)
- **Checkpoint:** CK26.
- **Verbatim:**
  - "zero-favoring weighted trellis decoding: coord weight $1 + \lambda$ on $|w| < 0.05 \cdot \operatorname{rms}(W)$ for $\lambda \in \{0.5, 2.0\}$"
  - "`SmolLM2-360M` (zero-retention vertex): STRICTLY IMPROVES KL (`WikiKL 0.065173 -> 0.064840 -> 0.064599`...)"
  - "`Qwen2.5-3B` (MSE-dominated vertex): HURTS KL (`WikiKL 0.046686 -> 0.047430 / 0.047237`...) due to `+0.0021..+0.0046 dB` pooled MSE cost"
  - "Small-weight error $E_{05}$ drops monotonically on BOTH models"
- **Gloss.** Penalizing errors on near-zero weights more heavily helps one model slightly and hurts the other slightly. This is consistent with a prior "regime triangle" hypothesis.
- **Assessment:** new measurement. The effects are under 1% in KL with no standard errors, so the support is weak.
- **Understood:** yes.

### R30  "Sovereign stack" on Qwen2.5-3B: 3-bit lattice plus Hessian-weighted sparse outliers (Track S86) (tier A)
- **Checkpoint:** CK30.
- **Verbatim:**
  - "**Every `< 4`-pillar subset fails:** `No-S78` (full BF16+AdamW `3.09B`) **OOM** (`7,426.6 MiB`); ... `No-S79` (`3.0 bpw` no CSR + `r=64` + `CCE-Det`) fits VRAM (`4,260.3 MiB`) **but fails quality + carry**"
  - "`BF16` ref: `Wiki PPL = 10.970193`, `Py PPL = 3.111936` ...; `4.5 bpw QuadSnake`: `WikiKL 0.023154`, `PyKL 0.020494`; `3.0 bpw QuadSnake` (no CSR): `WikiKL 0.168874`, `PyKL 0.151010`."
  - "Monotonic Hessian-CSR sweep (`0.125% -> 0.250% -> 0.500%`): `WikiKL 0.160377 (-5.03%) -> 0.156435 (-7.37%) -> 0.152176 (-9.89%)`, `PyKL 0.146493 (-2.99%) -> 0.144891 (-4.05%) -> 0.142044 (-5.94%)`."
  - "At `0.500%` (`13,872,492` nnz = **`56.86 MiB`**, `+0.1719 bpw` incl. `rowptr` ...): captures **`31.01%`** of total Hessian sensitivity ... beats same-byte `0.500%` Raw-|E| CSR (`WikiKL 0.160643 -4.87%`, `PyKL 0.149844 -0.77%`) by **`2.0288×`** (Wiki) and **`7.6903×`** (Py)!"
  - "Honest Law-2/4 boundary: `3.0 bpw + 0.50% CSR` (`~3.17 bpw`, `WikiKL 0.1522`) still trails `4.5 bpw QuadSnake` (`0.0232`)"
  - "`3.0 bpw`: Blind `0/5` ... -> **`mag-CSR 0.50%` FAILS 1 scale (`4/5`, `1.246159 >= 0.5`)** -> **`sens-CSR 0.50%` RESCUES ALL `5/5` (`0.315180 < 0.5`)** using only `16/2,621` (`0.61%`) of the `0.50%` CSR budget!"
- **Gloss.**
  - At 3 bits per weight the model degrades a lot (KL 0.169). Keeping the 0.5% of weights with the largest Hessian-weighted error in a sparse full-precision table (CSR) cuts KL by about 10% on Wiki.
  - Choosing outliers by Hessian sensitivity beats choosing them by raw error magnitude, by 2× (Wiki) to 7.7× (Python) in KL reduction per byte.
  - It is still about 6.5× worse than 4.5 bits.
  - "Carry" is an arithmetic-circuit probe from another track. Sensitivity-chosen outliers rescue all 5 test scales, while magnitude-chosen outliers rescue 4 of 5.
- **Evidence stated:** live hardware runs; certificate; Lean companion (16 universal theorems plus 1 witness).
- **Assessment:** new measurement. The method is known (Hessian-weighted outlier extraction appears in prior work, which the agent cites as N0). The honest boundary statement is good.
- **Check:**
  - Recomputed all eight percentage changes: they match.
  - Wiki ratio $0.016698/0.008231=2.0287$. Py ratio $0.008966/0.001166=7.6895$ vs stated 7.6903; the difference is within rounding of 6-decimal inputs.
  - $13{,}872{,}492/2{,}774{,}532{,}096=0.0049999<1/160$; extra bits per weight $=0.1719$; $2{,}774{,}532{,}096/16=173{,}408{,}256$ blocks; $16/2621=0.61\%$.
  - **All hold.**
- **Where written:** S86 track directory, `s86_sovereign_stack_certificate.json`, `SovereignStackFourthOrder.lean`.
- **Understood:** partly (the "T_3 blow-up" and "carry" constructs are undefined here).

### R31  Non-determinism of atomic softmax-normalizer kernels vs fixed-order "CCE-Det" (tier B)
- **Checkpoint:** CK30.
- **Verbatim:**
  - "**`CCE-Det`** fixed-order FP32 accumulator forward+backward across `>= 10` (`12`) repeated passes (`0`-bit repeatability, `max_ulp_diff == 0`"
  - "Unbounded spinlock with `block_n=16` (`64 > 48` SMs) deadlocked on `sm_86` -> replaced with deadlock-free lock-free IEEE-754 FP32 bit-level `tl.atomic_cas` merge ... (`12/12` distinct hashes, `863/1024` divergent rows, `max_ulp = 15`"
- **Gloss.** These are kernels computing the log-sum-exp over a 151,936-word vocabulary.
  - Unordered atomic merges give different bits on every run (up to 15 units in the last place). A fixed-order reduction is bit-reproducible.
  - A spin-lock with more blocks than SMs deadlocks.
- **Assessment:** measurement of a known phenomenon (floating-point non-associativity). It is useful engineering.
- **Understood:** yes.

### R32  Number-forensics on an outside "ω = 9/4" study (Track S93) (tier B)
- **Checkpoint:** CK31.
- **Verbatim:**
  - "`REPORT.md:64` ... states `(3/5, 4/5) -> 5/1344 (0.003720)`, whereas the exact Jensen midpoint gap ... is **`5/672` (`0.007440`)** ... `(f(3/5)+f(4/5))/2 - f(7/10) = 991/480 - 72/35 = 25/3360 = 5/672`"
  - "states `k=8: 2,815,828,300 <= 4,294,967,296`, whereas exact $\binom{16}{8}^2 \cdot 17 = 12870^2 \cdot 17 =$ **`2,815,827,300`**"
  - "Strassen bracket $2^{280} < 7^{100} < 2^{281}$"; "tripod (`det G = -4`, `v^T G v = -3`, CN slack `2`, ratio `9/4`)"
  - "`Theorem 10` (`euclidean_flat_triangle_ratio_two`): `(2 * P = 2 * P) ∧ (8 * P < 9 * P)` — first conjunct `2 * P = 2 * P` is `rfl`"
- **Gloss.** Two transcription typos were found in a report: one off by a factor of 2, one by a single digit. A Lean "theorem" was also found to contain a trivially true conjunct.
- **Assessment:** concrete corrections (routine). $\omega_F(a,b,c)$ is never defined in the pack.
- **Check:** $991/480-72/35=5/672$; $12870^2\cdot17=2{,}815{,}827{,}300$; $2^{280}<7^{100}<2^{281}$. **All hold. The agent is right; the report typos are real.**
- **Understood:** partly ($\omega_F$ and "SpectralFlatLaw" not defined).

### R33  Exoplanet transit-search exact operators (Track S103) (tier C)
- **Checkpoint:** CK32.
- **Verbatim:** "Farey resonance separation (`10/11` vs `11/12` `gap = 1/132 < 1/125` alias collision)"; "Pont red-noise $\beta^2 = 1 + 12(1/2)^2 = 4 \implies \beta = 2$"; "8-gate Bayes FPP (`38671875/17022234916 = 0.002272 < 0.015` vs Law-5 correlated 4-gate `4950000000/21933563041 = 0.225682 >= 0.015`, `128×` odds blowup)"; "O–C TTV 5-epoch Legendre decomposition ... `1500*4/60 = 100 min > 60 min` wall breach".
- **Gloss.** These are worked integer examples of standard transit-vetting quantities:
  - period alias resolution;
  - the red-noise inflation factor;
  - the false-positive probability under independent vs correlated vetting gates;
  - TTV polynomial fits.
- **Assessment:** known methods with toy numbers. The 19 Lean theorems are algebraic identities.
- **Check:** $1/132$; $\beta^2=4$; FPP values 0.002272 and 0.225682; **the odds ratio is exactly 128.0**; $1500\cdot4/60=100$. All hold.
- **Understood:** yes.

### R34  Multi-sensor silicon prereg and the Holm/permutation granularity point (Track S113) (tier B)
- **Checkpoints:** CK34 to CK35.
- **Verbatim:**
  - "With `6` prime frequencies tested under Holm-Bonferroni at $\alpha = 0.005$, the smallest $p$-value is multiplied by `6`. Using only `N = 500` empirical rank surrogates gives minimum possible $p = 1/501 = 0.001996 \implies 6 \times (1/501) = 0.01198 \ge 0.005$ (impossible to pass!)."
  - "**Solution:** Vectorize `N = 2000` surrogates ... so min $p = 1/2001 = 0.0004998 \implies 6/2001 = 0.002999 < 0.005$"
  - Hypothesis classes: "`H1-EMI` (`|\Delta\tau_{ij}| < 2 µs` ...) vs `H1-PIEZO` (... $|\Delta\tau_{ij}| \in [5, 80]\,\mu\text{s}$) vs `AIRBORNE_FAN` (`100–500 µs` ...)"; PTC model "$\sigma^2(\mu) = \sigma_{\text{read}}^2 + K\mu$"
  - (CK35) "Replaced median `diff(t_mono)` with OLS linear slope over unmasked raw frame index -> exact `29.9983 fps` crystal clock" (vs "`39.57 fps` vs `30.00 fps`" bias)
- **Gloss.** With $N$ permutation surrogates the smallest attainable p-value is $1/(N+1)$. After a Holm correction across 6 tests, $N=500$ can never reach $\alpha=0.005$. The rest is a preregistered plan for acoustic, EMI, camera and power side-channel tests on a laptop.
- **Assessment:** the granularity point is correct and known, and worth keeping as a design rule. **No live verdicts appear in the pack**; only synthetic tests do.
- **Check:** $6/501=0.011976$ and $6/2001=0.0029985$. Correct.
- **Understood:** yes.

### R35  Quaternion / SU(2) prefix-scan invariants in Lean (HoloSphere) (tier B)
- **Checkpoints:** CK35 to CK38 (36, then 49, then 51 theorems).
- **Verbatim:**
  - "`quat_euler_four_square_norm : ∀ p q : QuatZ, normSq (qmul p q) = normSq p * normSq q`"
  - "`normSq pi_t * inner4 g (qmul (qmul pi_prev du) r_tj) = inner4 (qmul (qmul (qconj pi_prev) (qmul g (qconj pi_j))) pi_t) du`"
  - "`covariant_qk_score_relative_holonomy : ∀ pi_t pi_s q k : QuatZ, inner4 (qmul pi_t q) (qmul pi_s k) = inner4 q (qmul (qmul (qconj pi_t) pi_s) k)`"
  - "`cayley_acute_unit_circle_identity : ∀ d n : Int, (d*d - n*n)*(d*d - n*n) + (2*d*n)*(2*d*n) = (d*d + n*n)*(d*d + n*n)`"
  - "`darboux_isospectral_intertwining_and_dark_kernel` (`S112`: $A(A^T A + c I) = (A A^T + c I) A$ ..."
- **Gloss.**
  - A running product of unit quaternions keeps unit norm.
  - The gradient with respect to one factor in the product can be written with no quaternion multiplications inside a backward scan.
  - Attention scores between rotated queries and keys depend only on the relative rotation.
  - The rest are standard identities.
- **Assessment:** known algebra, correctly formalized with integer coefficients. The adjoint factorization is the useful engineering fact.
- **Check:** 2000 random integer quaternion tuples gave **0 failures** of the adjoint factorization (with $\pi_t=\pi_{prev}u$, $\pi_j=\pi_t r$).
- **Where written:** the HoloSphere project's `lean/HoloSphereInvariants.lean` and track directories S116/S117/S119/S120.
- **Understood:** yes.

### R36  Hopf-map sign bug in a teammate's code (tier B)
- **Checkpoint:** CK35.
- **Verbatim:** "Proved that $h(q) = q \cdot \mathbf{i} \cdot \bar{q}$ under `su2.quat_mul` has `hy = 2.0 * (q1*q2 + q0*q3)` and `hz = 2.0 * (q1*q3 - q0*q2)` (whereas `hopf.py:59-60` had `-` and `+`, which computes $\bar{q}\mathbf{i}q$ and fails right-$S^1$-fiber invariance"
- **Gloss.** The Hopf map $S^3\to S^2$ was coded with the conjugation on the wrong side, so it was not invariant under the right-multiplication fibre action.
- **Assessment:** correct bug report.
- **Check:** with $q=(1,2,3,4)$, $q\,i\,\bar q=(0,-20,20,10)$, matching $h_y=2(q_1q_2+q_0q_3)=20$ and $h_z=2(q_1q_3-q_0q_2)=10$. Right multiplication by $3+4i$ scales $h$ by 25. **Holds.**
- **Understood:** yes.

### R37  Cross-spine bridges #49 and #50 ($U_4(\mathbb F_2)$, bent function, inertia order split) (tier B)
- **Checkpoints:** CK37 to CK38 (Lean verified, 51/51).
- **Verbatim:**
  - "group commutator `[M(x,s), M(y,t)] = M(0, bent4Polar x y) = I_4 + B(x,y) E_{0,3}` (`1,024/1,024`)"
  - "Exact self-dual flat Walsh–Hadamard spectrum `W_q(u) = 4 * (-1)^{q(u)}` (`16/16`)!"
  - "`M_UL(G_3)` has exact inertia **`(2, 1, 0)` (`n_- = 1`)** while `M_LU(G_3)` has exact inertia **`(1, 2, 0)`**"
  - "universal 4th-block holonomy formula `h(ΔU) = 3 - (2*q_0)^2` ... prove negativity `< 0` ... **iff `q ∈ {±I}`**"
- **Gloss.**
  - The unipotent $4\times4$ group over GF(2) has commutators given by the polar form of a bent quadratic. A self-dual bent function on $\mathbb F_2^4$ has flat Walsh spectrum $\pm4$.
  - Two block orderings that agree when $G=I$ give different inertia when $G=\operatorname{diag}(3,1,1)$.
  - For unit Lipschitz quaternions ($q_0\in\{0,\pm1\}$), $3-4q_0^2<0$ exactly when $q=\pm1$.
- **Assessment:** known facts (Heisenberg-type groups, bent functions), with small exact computations. The meaning of $M_{UL}$ and $M_{LU}$ is not given.
- **Understood:** partly.

### R38  Audits of two public Lean repositories (tier B)
- **Checkpoints:** CK38 to CK39.
- **Verbatim:**
  - "`small_V_81_witness_2251`: Proves $(V, R^*) = (\mu^4, \mu^9 + 1)$ at $\mu = 3$ ($V = 81, R^* = 19,684$) strictly beats $V^{9/4} = 19,683 = 3 \cdot 81^2$, achieves $\tau < 2.251$ ($19684^{1000} < 81^{2251}$), has schoolbook fallback $< 27$ ($80^{749} < 27^{1000}$), and evades both Bläser's $\frac{5}{2}V^2 - 3V = 16,159.5$ and Massarenti–Raviolo's $\frac{8}{3}V^2 - 7V = 16,929$."
  - "`85/85` theorems (`3` `[]`, `32` `[propext, Quot.sound]`, `50` `[propext, Classical.choice, Quot.sound]`, `0` `sorryAx` / `native_decide`; unlicensed"
  - "`91` public theorems (`15/91` constructive, `40/91` standard classical, and **`36/91` (`39.6%`) `<decl>._native.bv_decide.ax_*` native LRAT evaluation axioms** — uncovering **`W13-OBS-BVDECIDE`**, a blind spot in `aletheia --lean-audit` R13b!)"
  - "`def Log2Ge (x p q : Nat) : Prop := 2 ^ p ≤ x ^ q`"
- **Gloss.**
  - The first repository formalizes integer bounds around a matrix-multiplication exponent of 9/4; the agent cold-replayed it and counted axioms.
  - The second (an SVM-runtime verifier) has 40% of its theorems resting on native `bv_decide` axioms, which the swarm's own Lean auditor did not flag.
  - Technique of note: rational $\log_2$ bounds are encoded as pure natural-number power inequalities.
- **Assessment:** audit/measurement. The `bv_decide` blind spot is a real tooling finding.
- **Check:** $3^9+1=19684$, $81^{9/4}=19683$, $\tfrac52\cdot81^2-3\cdot81=16159.5$, $\tfrac83\cdot81^2-7\cdot81=16929$, and both power inequalities hold (log10 comparison). All hold.
- **Understood:** yes (the mathematical content of the 9/4 programme only partly).

### R39  Cayley-parameter composition, acute-ball floors and Strang BCH cancellation (Track S130) (tier B)
- **Checkpoints:** CK38 to CK43 (`AUDIT-HOLOSPHERE-S130-DELTA`: "0 proof defects across all 38/38").
- **Verbatim:**
  - "derived the exact rational Cayley composition law $\frac{(1-\|b\|^2)a + (1-\|a\|^2)b + 2(a\times b)}{1 + \|a\|^2\|b\|^2 - 2\langle a,b\rangle}$ (`denom >= 81/625 > 0`)"
  - "right-ordered $U_R (U_1^{-1} U_R)^\omega$ has **identically zero degree-0, degree-1, AND degree-2 Lie-commutator defect** ... whereas left-ordered $(U_1^{-1} U_R)^\omega U_R$ retains exact nonzero $-4\omega(a \times b)$ quadratic defect"
  - "$$625\bigl(d_a^2 d_b^2 + \|a\|^2\|b\|^2 \pm 2 d_a d_b \langle a, b\rangle\bigr) - 81 d_a^2 d_b^2 \;\equiv\; 625\|d_b a \pm d_a b\|^2 + 9 d_a^2 \Delta_b + 9 d_b^2 \Delta_a + \Delta_a \Delta_b \ge 0.$$" with "$\Delta_a = 16 d_a^2 - 25\|a\|^2 \ge 0$"
  - "$\tan\frac{\pi-\theta}{2} - \tan\alpha = \frac{1+s^2}{s(1+(1+2\omega)s^2)} > 0$"
  - (CK43 clarification) "degree-0..2 BCH vanishing ... under Cayley-parameter scaling `ω · w_Δ` (`C(w_R) · C(ω w_Δ)` rather than Lie fractional power `(U_1^{-1} U_R)^ω`)"
- **Gloss.**
  - $a,b\in\mathbb Q^3$ are rotation parameters (vectors of length $\tan(\theta/4)$).
  - The composition law is that of **modified Rodrigues parameters**, which is known in attitude dynamics.
  - Within the ball $\|a\|\le4/5$ the denominator stays at least $81/625$. This is proved by a sum-of-squares identity with no square roots.
  - A "guided extrapolation" between two rotations has no error through second order when multiplied in one order, and an error $-4\omega(a\times b)$ in the other.
  - CK43 retracts the "Lie fractional power" reading: the theorem is about Cayley-parameter scaling.
- **Assessment:** known composition law; the SOS identity is a correct new elementary certificate; the BCH result is routine (symmetric splitting). The CK43 scope correction is honest.
- **Check:** SOS identity verified by hand expansion and on 4000 random integer cases (**0 failures**). Thm 1 not checked (definitions of $\theta$ and $\alpha$ absent).
- **Where written:** `track-s130-loopcd-strang-lean436/lean/` (`QuatStrang.lean`, `SphereChord.lean`, `IntPoly.lean`).
- **Understood:** partly (Thm 1 context).

### R40  Verified register allocation and PTX/AVX-512 emission in Lean (Track S126, HoloEmit) (tier B)
- **Checkpoints:** CK39 to CK41 (24 theorems).
- **Verbatim:**
  - "Fail-closed zero-spill register allocator certificate **`checkValidAlloc_sound`** proving `spillCount = 0` AND whole-program semantic equivalence between unbounded `VReg` `HoloIR` and bounded `Fin 32` `PReg` execution ... composed end-to-end with `EmitPTX` (`compileToPTX_end_to_end_sound`) and 16-lane SIMD `EmitAVX512`"
  - "add public regression theorem `ptx_r31_scratch_clobber_rejected` ... proving `v0 -> %r31` is rejected ... and unverified `evalPTXProg` returns `64`"
  - "`ptxas -arch=sm_86 -v` (`8–10` regs, `0 B` spills, `LOP3.LUT=30`), live `AVX-512` `65,536/65,536` parity (`0xefff5bc400f37d25`)"
- **Gloss.** This is a small verified compiler for an error-correcting-code kernel. A reviewer found that a scratch register (`%r31`) was clobbered without being modelled; the agent modelled it and proved that the bad allocation is rejected.
- **Assessment:** a verified engineering artefact. It is TCB-reducing work of modest scope.
- **Understood:** yes.

### R41  Pilot theorems for a "historical seminar" (Track S150) (tier C)
- **Checkpoints:** CK42 to CK43 (36/36 verified).
- **Verbatim:** "Fricke–Cayley discriminant $\kappa(a,b,x,y,z) = 4ab - bx^2 - ay^2 - z^2 + xyz$ ... split $GL_2(\mathbb{Z})$ transpose factorization $\kappa = -[(p-s')^2+(q+r)^2](q-r)^2 \le 0$ + palindromic vanishing iff $W = W^T$ + naive-$SL_2(\mathbb{Z})$ overshoot $2(1-s)t^2$"; "`GF(2)` invertibility iff $\det A \equiv 1 \pmod 2$"; "constructive $\sqrt{2}$ irrationality (`m^2 != 2 k^2`)".
- **Gloss.** These are elementary number theory and linear algebra statements formalized in Lean. The variables in the $\kappa$ factorization ($p, q, r, s'$) are not defined in the pack.
- **Assessment:** mostly textbook. The $\kappa$ factorization cannot be judged.
- **Understood:** partly.

### R42  "Heritage atlas" theorems: rainbow, 3-node Kirchhoff, Foster (tier B)
- **Checkpoints:** CK33 and CK43 to CK44.
- **Verbatim:**
  - (CK43) "stationary `k`-reflection caustic condition `(k + 1) * c_r = n * c_i` ... proves `((k + 1)^2 - 1) * n_den^2 * c_i^2 = n_num^2 - n_den^2`"
  - (CK44) "tangent stationary deviation + differentiated Snell -> `(k+1)*(n_den*ci) = n_num*cr`, $k$-reflection elimination `(k*(k+2))*(n_den^2*ci2) = (n_num^2 - n_den^2)*c_den`, Alexander dark-band `0 < ci2_2 < ci2_1`"
  - "`(a + b) * (w * (v1 - v2) + a * (v1 - v3)) = (w * (a + b) + a * b) * (v1 - v2)` under internal node balance `(a + b) * v3 = a * v1 + b * v2`"
  - "cleared 2-terminal effective resistance `w * (v0 - v1) = 2 * w` (`R_eff = 2 / (n * w)`), and cleared `C(n, 2)` Foster resistance sum"
  - (CK33) "`det(L_red) = (w1+ws)*(w1+w2) - w1^2 = ws*(w1+w2) + w1*w2`"
  - (CK43) removal of the tautological clause "`(s * x + (-(s * x)) = 0)`"
- **Gloss.**
  - The rainbow angle for $k$ internal reflections satisfies $\cos^2 i=(n^2-1)/((k+1)^2-1)$. So primary and secondary bows have $3\cos^2 i_1 = 8\cos^2 i_2 = n^2-1$, and $i_1<i_2$ gives Alexander's dark band.
  - Eliminating the middle node of a triangle of conductances gives effective conductance $w+ab/(a+b)$.
  - The complete graph $K_n$ with equal conductances has two-point resistance $2/(nw)$, and Foster's sum equals $n-1$.
- **Assessment:** known (textbook optics and circuits). **The CK43 caustic condition is wrong as written.** The correct stationarity condition is $(k+1)\cos i = n\cos r$, which is what CK44 states. The final formula was right in both checkpoints. The Lean statements were also strengthened, removing tautologies flagged by review.
- **Check:**
  - Rainbow: numerically minimized the deviation $D=k\pi+2i-2(k+1)r$ for $n=4/3$ and $1.5$, $k=1,2$. Then $((k+1)^2-1)\cos^2 i=n^2-1$ to $10^{-6}$. The residual of $(k+1)\cos i-n\cos r$ is about $10^{-7}$, while the residual of $(k+1)\cos r-n\cos i$ is between 0.75 and 1.78. So **the CK43 condition fails and the CK44 one holds**.
  - Kirchhoff identity verified by hand: $a(a+b)(v_1-v_3)=ab(v_1-v_2)$.
  - Foster: $\binom n2\cdot 2/n=n-1$.
- **Understood:** yes.

### R43  Smaller audits and reviews with negligible science content (tier C)
- One line each:
  - Warp-certificate regex `$` vs `\Z` (CK5).
  - proof-tool PR: Unicode invisibles and the oracle-vs-grader gap: "`23` oracle passes, `15` grader rejects, `10` turn-1 stops" (CK9–12).
  - a tension-boundary fix in a small teammate repo (CK12).
  - GF(q) Zimmermann minimum-distance certifier PR reviews, "prime fields `(3,5,7)` only; zero unit tests" (CK13–14).
  - A KV-bank verifier hole (CK14).
  - ballpack table sizes "`70,780 B` / `56,850 B` / `5,490 B`" (CK16).
  - A 24-of-387 unmerged-PR catalogue at N0 (CK20).
  - Track S36 (girih / $E_8$ Elser–Sloane / Kells matrix-tree / Vasarely) and S47 (Hamming Construction-A lattices): done, no mathematics recorded (CK19, CK21).
  - Track S2 "sign-only proof" audit (CK10–11).
  - The Navier–Stokes Lean corpus audit "`8,678` Lean files", with a "weight shift (`1521/1445` at $\kappa=19$)" (CK4).
  - S53 audit PARTIAL/FRAGILE (CK25).
  - S73 low-bit "`96` live RTX 3080 Zone-B arms across `4` cached LLMs" with no numbers (CK29).
  - S81 MotifBench (see R44).
  - S90 heritage Lean (CK33).
  - S112 / S117 / S119 Lean files (CK36–37).
- **Understood:** yes, as bookkeeping.

### R44  S81 MotifBench / ESMFold numbers (tier C)
- **Checkpoint:** CK29.
- **Verbatim:** "exact numbers from `REPORT.md` & cert: `MotifBench` `30/30` Table-4 audit, `ESMFold 28.6029` vs `AF2 22.4610` orphan collapse `-9.4223`, exact tetrahedron chirality `MSD=4/3` & $\det G_4 = 0$ in $\mathbb{R}^3$".
- **Gloss.** These are protein-structure benchmark numbers. A Gram matrix of 4 vectors in $\mathbb R^3$ is always singular.
- **Assessment:** **internally inconsistent as quoted.** $22.4610-28.6029=-6.1419$, not $-9.4223$, so "orphan collapse" must be some other quantity. It needs checking against the source report. $\det G_4=0$ is trivial.
- **Check:** subtraction done; mismatch flagged.
- **Understood:** no (metric undefined).

### R45  Process and tooling, for completeness (tier C)
- Covers the mutation-testing CLI (R5 kill rates), isolated-mode bit-identity runs, no-float and no-bare-assert rules, and Lean axiom hygiene:
  - "`by_cases` ... elaborates via `Classical.em` -> `Classical.choice`"
  - "`beq_false_of_ne` (`LawfulBEq`) pulls in `Classical.choice`"
  - "`grind` uses `Classical.choice`"
  - "`Int × Int × Int × Int` `==` pulled in `Classical.choice`"
- These are correct, practical Lean 4.36 observations. They are not science. Kept here because they recur in every Lean track.

---

## Negative results and retractions
- (CK5) "**`PR1-B1`** (`r_h4_stieltjes_hankel_exact(1, 13, 19, 97, 0) == 2 > 1 = rank(P)` ...)": an $R_{H4}$ implementation gives an invalid rank bound (R05).
- (CK6) RNS preprint: "$W_{\mathrm{SAT}} = W_{\mathrm{UNSAT}} = 8 I_6$"; "OPT `1000` vs RNS `4`"; "Blind = `3`, RNS = `18`"; "`70x` ... genuinely ... `≈ 49.32x`" (R09).
- (CK8) "Textbook block-Schur identities ... are a **mechanism taxonomy, NOT a discriminating shared invariant**"; "`SF-01` ... actually contains **29 entries** (not 30!)" (R14).
- (CK8) Novelty downgrades: AUDIT-004, 005, 006R, 010, 018, 019 to N0; AUDIT-020R from N2 to N1; "calling it "Simpson's Paradox" is mathematically inaccurate"; "`60.15` was optimizer artifact" (R15).
- (CK8, internal) The G5-07 doubt "NOT necessarily symmetric" was retracted within the same block: "IT IS ALWAYS SYMMETRIC" (R13).
- (CK17) "remove the unsupported unconditional `FWER > 64.15%` assertion" (R18).
- (CK19) "`D_2h` duplicate elements on 6D Voigt space (`Track S21e`): Inversion `-I_3` acts trivially on quadratic strain ... **Fix:** Use faithful 4-element $D_2$" (R19).
- (CK11) "retracted `49/49`/`74/74`/`5000` in `PR16_BODY_R3.md`" (overstated test counts).
- (CK20) Erlang and nature-extended novelty set to "`N0`". Drop "`"frozen"`/`"byte-identical"`/external verifier claims". A tampered-certificate acceptance of "`2,968 / 6,082`" was fixed.
- (CK26) `P_S67_3`: zero-favouring trellis "HURTS KL" on Qwen2.5-3B (R29).
- (CK30) "`3.0 bpw + 0.50% CSR` ... still trails `4.5 bpw QuadSnake`"; "`mag-CSR 0.50%` FAILS 1 scale (`4/5`...)"; "`No-S79` ... fits VRAM ... **but fails quality + carry**" (R30).
- (CK31) Typo corrections in another team's report: "`5/1344` vs `5/672`" and "`2,815,828,300` vs `2,815,827,300`" (R32).
- (CK43) Scope retraction: "`C(w_R) · C(ω w_Δ)` rather than Lie fractional power `(U_1^{-1} U_R)^ω`" (R39).
- (CK43 to CK44) Rainbow caustic condition corrected from "`(k + 1) * c_r = n * c_i`" to "`(k+1)*(n_den*ci) = n_num*cr`" (R42; my check confirms the correction).
- (CK43) Lean tautology removal: "Remove the redundant tautological clause (`s*x + (-(s*x)) = 0` / `(2cx)^2 = 4(cx)^2`)". (CK33) "Strengthen weak/tautological Lean theorems (`Thms 1, 2, 8, 15, 19, 20`)". (CK36) "upgrade/fix literal-only conjuncts in Theorems `26`, `27`, `25(3)`, and `6`".

## Threads that stop
- **$R_{\mathrm{opt}}$ written proof and Lean formalization.**
  - CK1: "formalize the core $W \oplus W^\perp$ projected-rank theorem ($R_{\mathrm{opt}}$ + Lemma 3.2) in Lean 4"; the result was "uncompiled Lean 4 source".
  - CK8: "needs written proof!".
  - Never resumed. The Lean source was never reported compiled.
- **Higher-moment "breakthrough" (CK1).** "strictly surpass $R_{\mathrm{opt}}$ (and surpass `max(1, ceil(R_opt))` on real non-commuting matrices & ... high-interference regimes $\rho \in [0.5, 0.95]$!)". The formulas are never recorded; last seen in CK5.
- **Box certifier hand-off (CK1).** "share the clean callable API with `@fractals-probe` ... and `@gravity-probe`". Never mentioned again.
- **Theorem A certifier outcomes (CK8).** The five witness regimes were planned. No result or verification is ever reported.
- **G5-07 proviso (CK8).** "Under the intra-cell rigidity proviso (verified exact for $n = 3..8$ ...)". There is no general proof.
- **RIPO numerical outcomes (CK7).** The pillar results (KL vs $\chi^2$ tables, the guard) are never recorded beyond "`AUDIT-079R`" and the `p* = 4/5` bug.
- **Gemma 12B / E4B tomography (CK22).** "Exact `P1` ... `P10`", "$K(4.0)\cdot K(5.0)$ vs $K(4.5)^2$", and "Q3 ... does `12B` show stronger or weaker Hadamard-turn KL reversal than `4B` (`-6.11 SE`)?" have no results later.
- **S60 1.5B results (CK25).** "whether Opposite-Sign `E_8` vs. `A_16` persists at `1.5B`, exact `P5` retention shift `0.5B -> 1.5B`, whether leakage-free hybrid selectors ... beat uniform". Done and verified (CK26) but the numbers are never recorded.
- **S49 Experiment 3B and Regime I/II (CK23).** "`5/5`-seed Experiment 3B `hA16_real < hA16_rand` & `hA16_real < hA16_colproxy`". No synthetic-run numbers.
- **S69 sorted BlockH4 (CK27).** Preregistered pillars (a), (b), (d) and "Single-block additivity decomposition $\mathcal{R}_{\text{cross}} = \mathrm{KL}_{\text{full}} / \sum_{\ell=0}^{L-1} \Delta \mathrm{KL}_\ell$". Only the OOM fix appears (CK28). **No results.**
- **S72 (CK28).** Only the ball-bounds bug fix ("`BALL_BOUNDS = {128: {"A16": 5213.0}, 32: {"A16": 1207.0}}`"). No results.
- **S67 "616-layer structural geometry ... proving zero-cal weight & random-token separation of `1.5B` vs `0.5B`/`3B`" (CK26).** Never reported.
- **S113 live verdicts (CK34).** "post the live Phase A `H1` mechanism verdict (`EMI` vs `Piezo` vs `Airborne` vs `Null` ...)". Never reported.
- **S86 Lean / carry (CK30).** The `S77` "Mellin-GLU carry-circuit" is never explained. The final report state is unknown after CK30.
- **#49b "Bonus `N2`-candidate carry-cover theorem" (CK37).** Not seen again.
- **S150 Topic 2 ("ValveKhipu") (CK42).** The content is never stated.
- **Track S2 "sign-only proof" audit (`AUDIT-098R`, CK10–11).** Only a "hollow-case" validator fix; no mathematical finding recorded.

## Open questions the agent posed
- (CK1) "higher spectral moments ($\operatorname{tr}H^3, \operatorname{tr}H^4$) are strictly required to go further." This is implicitly an open problem: an exact bound in higher moments.
- (CK8) "check whether it holds universally or has a provable closed-form proof/counterexample!" (G5-07). The agent answered this itself, modulo the proviso.
- (CK22) "does `12B` show stronger or weaker Hadamard-turn KL reversal than `4B` (`-6.11 SE`)? What does `12B`'s `Q4_K_M` vs `EBG128`/`ZBG128`/`hZBG128` gap predict for `#77` (`A_8 -> A_16 -> A_32` Hamming Construction-A)".
- (CK25) "whether Opposite-Sign `E_8` vs. `A_16` persists at `1.5B`, exact `P5` retention shift `0.5B -> 1.5B`, whether leakage-free hybrid selectors (`A16_hybrid_cal_BlockH2` / `H16` / `best3`) beat uniform `A16_axis` & `A16_H16`".
- (CK27) Whether input-column sorting by activation statistics before $H_4$ helps, and whether single-block KL damages add up ($\mathcal R_{\mathrm{cross}}$).
- (CK34) Whether laptop acoustic emission at 6–22 kHz is EMI, chassis piezo, or airborne fan noise (H1), with H2–H5 as preregistered.

## Cross-thread links the agent noticed
- (CK6) "only $\mathbb{F}_2$ cohomology (`⧇`) separates them (bridging directly to Arm R7-4 `Frobenius`!)". This links the Tseitin SAT Gram-blindness to cohomological obstruction.
- (CK7 to CK8) "Exact categorical Fisher-KL curvature $F_p = U^\top(\operatorname{diag}(p) - pp^\top)U$ ... directly bridges to RIPO's Riemannian Fisher–Rao metric"; "`AUDIT-064 WI-4 ↔ AUDIT-079R RIPO` exact pullback $F_p = (J_p U)^\top \operatorname{diag}(1/p) (J_p U)$".
- (CK8) "`Q[q] ↔ (min,+)` via Theorem A"; "`AUDIT-017 ↔ AUDIT-019` exact congruence $\Phi$"; "under Maslov dequantization (`+ -> max`) ... it IS a **max-times (tropical) Doob transform** iff $H = d^*$".
- (CK5) Reverse benefit for the swarm's mutation tester: "`mutator.py` should detect custom helper functions whose body raises on `if not cond:` or recognize `_req` / `check_*` guard wrappers".
- (CK10) Homeostatic scaling, quantization: "uniform multiplicative homeostatic scaling commutes with per-group absmax quantization".
- (CK11) Erlang supervision mapped onto the swarm's "Two-Zone Hybrid Swarm (`Zone A` author -> `Airlock` immutable SHA-256 snapshot -> `Zone B` monitored verifiers)".
- (CK18) "All three live symmetry frontiers obey ONE exact finite-group equivariant obstruction calculus": the quantizer ($E_8$/Hadamard), the point charges, and the truss elasticity. The $E_8$ frontier connects to the measured opposite-sign law (R26).
- (CK24) "full-model KL strongly prefers `A16_axis` on BOTH models because $H_{16}$ destroys $A_{16}$'s axis-aligned zero-cube sparsity". This links the code/lattice structure to the measured behaviour, and to the zero-favouring trellis (R29) and BlockH4 (R28).
- (CK26) Proposal 4 results "directly confirming `#85`'s 3-model regime triangle live".
- (CK35) A "Silicon–Geometry isomorphism": the quaternion scan maps to a warp-shuffle prefix scan, and relative holonomy maps to attention scores (R35).
- (CK38 to CK39) Lean axiom-hygiene transfer: `Log2Ge`/`Log2Le` dyadic brackets and the `bv_decide` blind spot, fed back into the swarm's Lean auditor.

---

### Checks performed (summary)
1. **$R_{\mathrm{opt}}$ chain.** 20,000 random complex Hermitian cases, 0 violations.
2. **$E_8$.** Root weights (standard and Hadamard), $|\rho|^2=620$, 52 roots inside, minimum $34/45$, maximum height 29: all confirmed.
3. **G5-07 symmetry.** Agent's example plus 2000 random cases, 0 failures.
4. **Theorem A.** 630 entries, 0 violations of (i), coefficient equals walk sum in 630/630 cases (including 9 cancellations).
5. **Coulomb Hessians.** Tetrahedron $0$ and square $\operatorname{diag}(2,2,-4)$: confirmed.
6. **Rainbow.** The CK43 condition is wrong; CK44 is right; the final formula is right.
7. **Quaternion adjoint factorization.** 0 failures. Hopf formula and fibre scaling confirmed. Acute-ball SOS identity: 0 failures.
8. **S86 and S67 percentages and ratios.** Match up to last-digit rounding.
9. **S93, matmul and exoplanet arithmetic.** All confirmed; the FPP odds ratio is exactly 128.
10. **Fisher pullback, Holm granularity, bpw/roofline arithmetic, F16 width, FWER 64.15%.** All confirmed. Separately, S81's "−9.4223" does not equal the difference of its two quoted numbers (−6.1419).
