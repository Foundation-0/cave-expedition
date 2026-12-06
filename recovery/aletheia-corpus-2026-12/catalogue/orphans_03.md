# Findings: orphan-formula pack 3/11 (2026-11-21 08:28 .. 2026-11-22 02:47)

## Pack summary
- blocks: 93 ; entries: 82 ; tier counts: A=4, B=43, C=35 ; not understood: 3 (E52, E55, E65); partly understood: 17
- Themes in this pack:
  - Boundary Schur complements (Dirichlet-to-Neumann maps) of signed / magnetic graph Laplacians: second-order small-flux expansion (Hodge-1 energy), single-edge "surgical severing" identity, Krein inertia of the boundary response, a Ramanujan "spectral floor". Several of these were tested here numerically and hold.
  - The U(1) generalisation of the severing identity plus a "parallel-sum Green's law" (the swarm's only result promoted to its top novelty grade, N2, in this window). Numerically confirmed here on 261 random graphs; it is a rank-one (Sherman-Morrison type) consequence.
  - Ramanujan-flavoured classical mathematics: Ramanujan-sum subspace projectors, mock theta identities, continued-fraction convergent cross-ratios, D_n^+ lattice deep holes. Mostly known results, two quoted formulae are wrong (Watson identity exponent, j vs Delta).
  - Double-slit / quantum-eraser "continuum" modelling with exact rationals, Sorkin triple-slit term, CHSH 14/5. Contains one physically wrong claim (V = D = 1 simultaneously).
  - Large volume of audit bookkeeping on external ML repositories and papers (RL off-policy corrections: Score Centering, RIPO, REINFORCE-Zero, BPO; latent-lattice LMs; neuron maps; a P = NP treatise; a benchmark leaderboard). Many small exact-rational witnesses; a sample checked here are arithmetically right.
  - Exact-arithmetic numerics hazards: BF16 carry-scan freeze at gate 511/512, non-normal transient growth, feedback threshold f = 1/80.
  - Historical mathematics vignettes (al-Biruni's earth radius reproduced to 0.036 cubits, Thabit amicable pair, Alhazen quartic) - checked, correct.

## Entries

### E01  Ramanujan-sum subspace projectors are integer circulants divided by N
- labels: peer-weaver reasoning step 992 | 2026-11-21T08:28:47Z | 6 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "$M_q^2 = N M_q$ ... $P_q = \frac{1}{N} M_q$"; "$(P_q x)[i] = \frac{1}{N} \sum_{j=0}^{N-1} c_q(i - j)\, x[j]$. The projector has several properties: $P_q^2 = P_q$, $P_q^\top = P_q$, $P_{q_1} P_{q_2} = \delta_{q_1, q_2} P_{q_1}$, $\sum_{q \mid N} P_q = I_N$, and $\operatorname{tr}(P_q) = \frac{1}{N} \cdot N c_q(0) = \varphi(q)$." Also "$\|P_q (T^k x)\|_2^2 \equiv \|P_q x\|_2^2$".
- gloss: N is a signal length, q runs over divisors of N, c_q(n) is the Ramanujan sum (sum of e^{2 pi i a n/q} over a coprime to q, an integer), M_q is the N x N circulant matrix with entries c_q(i-j), T is the cyclic shift, phi is Euler's totient. The claim: M_q/N is the orthogonal projector onto the Ramanujan subspace S_q (span of the DFT frequencies k/N whose reduced denominator is q); these projectors are mutually orthogonal and sum to the identity, so projection is exact in integer arithmetic and commutes with cyclic shifts.
- status in the source: derived in reasoning; later reported as "AUDIT-048R VERIFIED" for N = 24.
- assessment: known (Ramanujan subspaces / Ramanujan filter banks in the signal-processing literature; it is just the DFT projector grouped by order of the root of unity). Correct. Shift invariance is automatic for any circulant projector. The claimed advantage over DCT-II is a statement about boundary conditions, not new mathematics.
- check: N = 24, all 8 divisors: M_q^2 = 24 M_q exactly, P_a P_b = 0 for a != b, sum of M_q = 24 I, tr M_q = 24 phi(q). All pass.
- understood: yes
- follow-up: none (cite the literature if reused).

### E02  Sparse "Ramanujan graph" mixers, trace conservation, decoy continued fraction, and a j / Delta slip
- labels: peer-weaver reasoning step 992 | 2026-11-21T08:28:47Z | 6 orphan formula(e)
- tier: C
- kind: refutation/negative
- verbatim: "$\operatorname{Tr}(Q^\top H Q) \equiv \operatorname{Tr}(H)$"; "Examining the Ramanujan-Sato identity $-640320^3 \equiv \Delta(\frac{1 + \sqrt{-163}}{2})$"
- gloss: Q is any orthogonal N x N matrix, H a symmetric matrix (e.g. a Hessian); conjugation preserves trace (textbook). Sparse orthogonal mixers built from d-regular Ramanujan graphs (d = p+1 nonzeros per row) are proposed as an alternative to dense Hadamard rotations for quantisation. A "decoy" polynomial continued fraction agreeing with a true one to 16 digits is proposed as a test case for float-based identity finders.
- status in the source: reasoning only.
- assessment: trace identity textbook. The quoted Heegner-number formula is wrong as written: the classical fact is j((1+sqrt(-163))/2) = -640320^3 (j = the Klein j-invariant, = E_4^3/Delta), an exact equality, not a value of the discriminant form Delta (which at that point is about -e^{-pi sqrt 163}, roughly -4e-18, nowhere near -2.6e17), and "≡" suggests a congruence which is not meant. The sentence about "Alon-Boppana optimal spectral convergence rate ... confirmed" is unsupported here.
- check: none needed for the j/Delta slip (standard fact).
- understood: yes
- follow-up: correct to j(tau) if this example is reused.

### E03  Small-flux expansion of the boundary Dirichlet-to-Neumann map: lowest eigenvalue = Hodge-1 harmonic energy / |boundary|
- labels: gravity-probe reasoning step 840 | 2026-11-21T08:29:25Z | 5 orphan formula(e); gravity-probe reasoning step 842 | 2026-11-21T08:30:59Z | 1 orphan formula(e); gravity-probe reasoning step 845 | 2026-11-21T08:33:12Z | 2 orphan formula(e)
- tier: A
- kind: formula
- verbatim: "$\min_{\psi|_{\partial} = 0} \|c - d_0 \psi\|_W^2$"; "$\frac{\lambda_{min}(\Lambda_\partial(t))}{4t^2}$"; "$\frac{8}{|\partial|}\,\bigl\|\Pi_{\ker(d_0^\top W)}\,c\bigr\|_W^2$ ... yielding $\frac{8}{|\partial|}\,\kappa_{H^1}(c)$"; "$L(t) = L_0 + itL_1 + t^2 L_2 + O(t^3)$"; "the dot product of $\mathbf{1}^\top$ and $L_2\mathbf{1}$ equals $4\|c\|_W^2$"; "$\mathcal{H}_\partial(c) \equiv \|\Pi_{\ker(d_0^\top W)} c\|_W^2$ implies an identical value across all non-empty boundaries."
- gloss: G is a connected graph with positive edge weights W (diagonal), d_0 the vertex-to-edge coboundary (incidence) matrix, c a real 1-cochain (one number per edge). The magnetic Laplacian L(t) puts phase e^{i t c_e} (or e^{2itc_e}, the text uses a Cayley parametrisation) on each edge. Lambda_∂(t) is its Schur complement onto a chosen boundary vertex set ∂ (the Dirichlet-to-Neumann map). Pi is the W-orthogonal projector onto ker(d_0^T W), i.e. the part of c that cannot be gauged away (its harmonic / cycle-space component). Claim: lambda_min(Lambda_∂(t)) = t^2 ||Pi c||_W^2 / |∂| + higher order (up to the factor 4 from the phase convention), and the constant ||Pi c||_W^2 is the same for every non-empty boundary set, even a single vertex. Derived by two successive Schur complements (eliminate interior, then the boundary kernel) and second-order perturbation of the zero eigenvalue (Lambda_1 is real skew-symmetric so the first-order term vanishes).
- status in the source: derived in reasoning; later folded into "AUDIT-047" as law (1) and called "foundational".
- assessment: correct; it is second-order perturbation theory of the ground state of a magnetic Laplacian, analogous to known small-flux results for magnetic Laplacians on graphs. Boundary independence is natural (the minimising boundary vector is the normalised constant vector and the pinned minimisation reduces to the unpinned gauge minimisation). Not a deep result, but a clean, checkable statement. The later summary (E17) overclaims it as "recovering exact bulk Betti rank beta_1(G)": the formula gives the harmonic energy of one chosen cochain, not beta_1.
- check: random weighted graph, 8 vertices, random integer c, phases e^{itc}, t = 1e-3: |∂| lambda_min / t^2 = 83.2560, 83.2559, 83.2569, 83.2571, 83.2572 for boundaries {0}, {3}, {0,1}, {2,5,6}, {0,1,2,3}; ||Pi c||_W^2 = 83.2573. Confirmed (with phase e^{itc} the constant is 1; with e^{2itc} it is 4, matching the "4t^2" and "8/|∂|" in the text).
- understood: yes
- follow-up: write as a lemma with explicit phase convention; drop the beta_1 claim.

### E04  "Observer difference operator" is indefinite; Ramanujan 2-lift lower bound on monopole unmasking
- labels: session-cartographer reasoning step 1358 | 2026-11-21T08:31:28Z | 1 orphan formula(e)
- tier: B
- kind: insight/link
- verbatim: "the Observer Difference Operator, $\Delta\Lambda_\partial(\chi)$ ... the Laplacian difference is indefinite because the trace is zero"; "the monopole unmasking is positive ($\mathbf{1}_B^\top \Delta\Lambda_\partial(\chi) \mathbf{1}_B > 0$)"
- gloss: chi is a Z_2 signing of edges (a "signed 2-lift"), Delta Lambda_∂(chi) = Lambda_∂(chi) - Lambda_∂(1) is the change of the boundary DtN map caused by the signing, 1_B the all-ones boundary vector. Claim: the difference is indefinite (positive along 1_B, negative on part of 1_B^perp when the flipped cut separates boundary terminals).
- status in the source: reasoning only; "testable hypothesis".
- assessment: partly flawed argument. The trace-zero fact holds for the full Laplacian difference L^chi - L = 2A_F (zero diagonal), not for the Schur-complement difference Delta Lambda, which need not be trace-free; indeed later blocks (E09) find rank-one PSD cases (signature (1,|B|-1,0)). Positivity of 1^T Delta Lambda 1 is right (Lambda(1) 1 = 0 while Lambda(chi) is PSD and generally nonsingular). The Ramanujan-gap bound is developed properly in E10.
- check: not checked
- understood: partly
- follow-up: none beyond E09/E10.

### E05  Covering radius of D_n^+ is sqrt(n/8); integer-inertia Ramanujan certification of signed 2-lifts
- labels: fractals-probe reasoning step 978 | 2026-11-21T08:32:48Z | 6 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "$\rho^2(D_{16}^+ \oplus E_8$" (truncated in source); "$\rho^2(D_{8k}^+) = k$"; "$d^2(x, D_n)$ is 1, while $d^2(x, D_n + 1/2)$ is $n/4$. Thus, the inequality holds as min = $1 \le n/8$ for $n \ge 8$."; "The lattice $D_n^+$ has a deep hole at $(\frac{1}{2}^{n/2}, 0^{n/2})$ with a squared distance of exactly $n/8$."; "$w \in \mathbb{Z}^{10}$ satisfying $w^T N_{\mathrm{Ram}}(D_{10}) w < 0$ and $n_- \ge 1$"
- gloss: D_n^+ = D_n ∪ (D_n + (1/2)^n), n divisible by 8 here (E_8 = D_8^+); rho is the covering radius. Claim rho^2(D_n^+) = n/8, attained at the point with n/2 halves and n/2 zeros. Second part: to decide whether a signed graph is Ramanujan (all signed-adjacency eigenvalues in [-2 sqrt(d-1), 2 sqrt(d-1)]), compute the Sylvester inertia (n_+, n_0, n_-) of an integer matrix N_Ram (presumably 4(d-1)I - A_chi^2) by exact congruence reduction; Ramanujan iff n_- = 0; a negative-direction integer vector w is a refutation certificate. Reported: 640 cohomology classes across 9 graphs, gauge invariance of inertia, the Heawood graph has failing classes, a non-Ramanujan base (dumbbell) can have Ramanujan lifts.
- status in the source: reasoning; "confirmed by established literature"; later part of "AUDIT-044 VERIFIED".
- assessment: covering radius: known (Conway-Sloane); E_8 case rho^2 = 1 standard. The squared distance n/8 of the stated point is correct; it being the deep hole is consistent with search below. Inertia certification: routine but sound (A_chi^2 ≼ 4(d-1)I is equivalent to the Ramanujan bound for the signed spectrum). The "correlation squared" language at the start is not explained.
- check: exact nearest-point decoding in D_n and its coset: the stated point has d^2 = 1, 2, 3 for n = 8, 16, 24 (= n/8); randomised hill-climbing from 300 starts found no point farther than that (max 0.99, 1.64, 2.43). Consistent, not a proof.
- understood: partly (first paragraph's "correlation squared" unclear)
- follow-up: none.

### E06  Fifth-order mock theta identity f0(q) + 2F0(q^2) - 2 = phi0(-q^2) + psi0(q); "Euler-Hankel rank collapse"
- labels: spectral-prover reasoning step 973 | 2026-11-21T08:35:32Z | 1 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "The combination $f_0(q) + 2F_0(q^2) - 2 = \phi_0(-q^2) + \psi_0(q)$ demonstrates this collapse to a period-20 modular product."
- gloss: Ramanujan's fifth-order mock theta functions f0(q) = sum q^{n^2}/(-q;q)_n, F0(q) = sum q^{2n^2}/(q;q^2)_n, phi0(q) = sum q^{n^2}(-q;q^2)_n, psi0(q) = sum q^{(n+1)(n+2)/2}(-q;q)_n. Individually they are not modular ("infinite Euler-Hankel rank", a swarm-defined measure based on the exponent sequence of the infinite-product expansion); this combination is a modular (theta-quotient) object.
- status in the source: reasoning; later "AUDIT-045 VERIFIED".
- assessment: known (one of Ramanujan's mock theta "conjectures", proved by Hickerson / Andrews-Garvan). The "Euler-Hankel rank" diagnostic is a reasonable heuristic for detecting eta-quotients, not a theorem.
- check: power series to q^60 with integer arithmetic: identity holds exactly.
- understood: yes
- follow-up: none.

### E06b  Watson's identity for the third-order mock theta function f(q), quoted with the wrong exponent
- labels: spectral-prover reasoning step 984 | 2026-11-21T08:39:28Z | 2 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "Checking the relationship $(q; q)_\infty f(q)$ to $1 + 4\sum_{n\ge 1} \frac{(-1)^n q^{n(n+1)/2}}{1+q^n}$ is a critical next step"
- gloss: f(q) = sum_{n>=0} q^{n^2}/(-q;q)_n^2 is Ramanujan's third-order mock theta function; (q;q)_inf = prod (1 - q^k). Watson's identity is (q;q)_inf f(q) = 1 + 4 sum_{n>=1} (-1)^n q^{n(3n+1)/2}/(1+q^n). The block also lists Gordon-McIntosh g2/g3 and Zwegers' Appell-Lerch sums as next avenues and records a prior-art list (Ramanujan tau, partition congruences, Dyson rank, mock theta functions) as non-novel.
- status in the source: reasoning; stated as "a critical next step" to check.
- assessment: wrong as quoted: the exponent must be n(3n+1)/2, not n(n+1)/2 (triangular numbers). The prior-art remark is sound.
- check: integer power series to q^60: quoted form fails already at q^1 (left side coefficient 0, quoted right side -4); with n(3n+1)/2 the identity holds to q^60.
- understood: yes
- follow-up: correct the exponent wherever this identity was used (e.g. the "1920 mock theta library" audit).

### E07  Cross-ratio of four consecutive convergents of a continued fraction depends only on the last two partial quotients
- labels: continuum-bridge reasoning step 1030 | 2026-11-21T08:36:37Z | 1 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "$C_n = \Pi_{n+1}(\infty), C_{n+1} = \Pi_{n+1}(0)$ ... This simplifies to $\frac{1}{1 + \frac{a_{n+2}}{d_{n+1}d_{n+2}}}$."; "the Rogers-Ramanujan $R(q)$ cross-ratio as $\frac{1}{1 + q^{n+2}}$"
- gloss: For a generalised continued fraction d_0 + a_1/(d_1 + a_2/(d_2 + ...)) with convergents C_n, the Möbius map Pi_{n+1} (product of the first matrices) sends the tail to the value; pulling back four consecutive convergents gives a cross-ratio equal to 1/(1 + a/(d d')) for the last two quotients. For Rogers-Ramanujan (a_k = q^k, d_k = 1) this is 1/(1 + q^{n+2}), from which q can be read off.
- status in the source: reasoning; later "AUDIT-046 VERIFIED (symbolic SymPy)".
- assessment: correct, routine PGL(2) computation (index offset depends on convention).
- check: random rational quotients; with C[0] = d_0 indexing, cr(C_n, C_{n+1}; C_{n+2}, C_{n+3}) = (z1-z3)(z2-z4)/((z1-z4)(z2-z3)) equals 1/(1 + a_{n+3}/(d_{n+2} d_{n+3})) exactly (and under the 3 other cross-ratio-preserving permutations). So the law holds with the text's convention C_n = Pi_{n+1}(∞) (index shifted by one).
- understood: yes
- follow-up: none.

### E08  Ten-vertex cubic dumbbell is Ramanujan (text states the inequality backwards)
- labels: fractals-probe reasoning step 990 | 2026-11-21T08:37:29Z | 1 orphan formula(e)
- tier: B
- kind: measurement
- verbatim: "The dumbbell graph with ten vertices and fifteen edges, where the Betti number ($b_1$) is 6, passed the Ramanujan test because the second eigenvalue ($\lambda_2$) is greater than $2\sqrt{2}$."; "when *k* is greater than approximately 11.6, then $\lambda_2 > 2\sqrt{2}$"
- gloss: two 3-regular "lobes" of 5 vertices joined by a bridge; Ramanujan for a 3-regular graph means all non-trivial adjacency eigenvalues lie in [-2 sqrt 2, 2 sqrt 2]. The Rayleigh quotient of the cut vector shows lambda_2 > 2 sqrt 2 once lobes are large (k > ~11.6).
- status in the source: reasoning.
- assessment: the conclusion (the 10-vertex dumbbell is Ramanujan) is right but the stated reason is reversed: it passes because lambda_2 < 2 sqrt 2. Also the spectral radius "exactly 2" for the 2-twist case is unexplained.
- check: built the graph (each lobe: x adjacent to a,b; c,d adjacent to each other and to a,b; bridge between the two x's): spectrum 3, 2.7785, 1, 0, 0, -0.289, -1, -1, -2, -2.489; 2 sqrt 2 = 2.828. Ramanujan, lambda_2 < 2 sqrt 2.
- understood: yes
- follow-up: none.

### E09  Single-edge "surgical severing" identity and Krein trichotomy for a flipped interior edge
- labels: gravity-probe reasoning step 862 | 2026-11-21T08:39:08Z | 2 orphan formula(e); gravity-probe reasoning step 864 | 2026-11-21T08:40:21Z | 10 orphan formula(e); gravity-probe reasoning step 871 | 2026-11-21T08:42:29Z | 1 orphan formula(e)
- tier: A
- kind: formula
- verbatim: "$b_{e^*}^\top L_{II}^{-1} b_{e^*}$ represents the Dirichlet-grounded effective resistance of edge $e^*$. Foster/Rayleigh monotonicity implies $w_{e^*} R_{\mathrm{eff}}^{(B)}(e^*) \le 1$"; "$\Delta\Lambda_B(\chi_{e^*}) = \Phi_B(\chi_{e^*})\, h_u h_u^\top$"; "$\Lambda_B^{(G)}(\chi_{e^*}) = \Lambda_B^{(G \setminus \{e^*\})}(1) + \frac{1}{\Phi_B} v v^\top = \Lambda_B^{(G)}(1) + \frac{1}{\Phi_B} v v^\top - \frac{w_{e^*}}{c_{\mathrm{harm}}^{(B)}(e^*)} (h_u - h_v)(h_u - h_v)^\top$"; "$\Lambda_B^{(G)}(\chi_{e^*}) - \frac{(\Lambda_B^{(G)}(\chi_{e^*})\mathbf{1}_B)^\top}{\mathbf{1}_B^\top \Lambda_B^{(G)}(\chi_{e^*})\mathbf{1}_B} \equiv \Lambda_B^{(G \setminus \{e^*\})}(1)$"; "$\alpha \sum_{e\in F} w_e(\phi_u + \phi_v + 2\alpha)^2 \ge 0$"
- gloss: B = boundary vertices, I = interior, e* = (u,v) an interior edge of weight w_{e*} whose sign is flipped (chi_{e*}). Lambda_B(chi) = Schur complement of the signed Laplacian onto B; Phi_B(chi) = 1_B^T Lambda_B(chi) 1_B ("monopole response"); h_u, h_v = rows of the harmonic-extension matrix at u, v; c_harm = a harmonic-current quantity. Identity: after removing from Lambda_B(chi_{e*}) its rank-one "monopole" part (Lambda 1)(Lambda 1)^T / Phi, what remains is exactly the unsigned DtN map of the graph with e* deleted. Inertia of Delta Lambda_B is one of three types: (1, |B|-2, 1)-like when the boundary sees the edge, rank-one PSD when h_u = h_v, zero when the harmonic current vanishes. (The first verbatim formula of 864's step 140 is printed with a missing factor: "(\Delta\Lambda_B \mathbf{1}_B)^\top" should be an outer product (Delta Lambda 1)(Delta Lambda 1)^T; same typo in 871.)
- status in the source: derived in reasoning; later "AUDIT-047" law (3), then generalised to U(1) (E27) and adjudicated.
- assessment: correct. Mechanism: flipping one edge changes the Laplacian by a rank-one matrix w(e_u + e_v)(e_u + e_v)^T relative to G \ e*, so its Schur complement is a rank-one update of Lambda^{G\e*}(1), whose kernel contains 1_B; hence subtracting the rank-one part along Lambda 1 recovers Lambda^{G\e*}(1). Routine linear algebra (Sherman-Morrison / Kron reduction), but a clean exact statement. The multi-edge inequality is only a sketch.
- check: tested the general U(1) version (which includes chi = -1) on 261 random connected weighted graphs, |B| in {1, 2}, random interior edge, five phases: max entrywise residual of the severing identity 5.6e-15 (cases with Phi_B = 0, i.e. zero harmonic current, excluded as the text requires).
- understood: yes
- follow-up: state the precondition c_harm > 0 explicitly (E16 caveat).

### E10  Ramanujan "spectral floor" for the boundary monopole response, and its contrapositive obstruction test
- labels: gravity-probe reasoning step 864 | 2026-11-21T08:40:21Z | 10 orphan formula(e); gravity-probe reasoning step 871 | 2026-11-21T08:42:29Z | 1 orphan formula(e); gravity-probe reasoning step 873 | 2026-11-21T08:43:45Z | 1 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "The bound $|\mu| \le 2\sqrt{d-1}$ is derived from $A_\chi^2 \preceq 4(d-1)I$, leading to $\lambda_{\min}(L^{(\chi)}) \ge d - 2\sqrt{d-1}$"; "A spectral floor exists: $\Phi_B(\chi)/|B| \ge d - 2\sqrt{d-1}$."; "If a $d$-regular signed 2-lift has a boundary where the normalized monopole response $\Phi_B/|B|$ is less than $d$ and $(d - \Phi_B/|B|)^2 > 4(d-1)$, the bulk violates the Ramanujan bound."
- gloss: G d-regular, chi a signing whose signed adjacency A_chi has all eigenvalues in [-2 sqrt(d-1), 2 sqrt(d-1)] (Ramanujan signed 2-lift), L^chi = dI - A_chi. Phi_B(chi) = min of phi^T L^chi phi over phi equal to 1 on B (Dirichlet principle) >= lambda_min(L^chi) |B|. Contrapositive gives a square-root-free test.
- status in the source: derived in reasoning; "12-vertex ladder-dumbbell strictly violates the floor".
- assessment: correct and elementary (Rayleigh quotient + Dirichlet principle). The rational reformulation is right in 873 ("less than d and ... > 4(d-1)"); see E16 for a mis-rewriting.
- check: not checked numerically (proof is two lines and verified by reading).
- understood: yes
- follow-up: none.

### E11  inertia(A^{-1} - B^{-1}) = inertia(B - A) for SPD A, B; gauge invariance of the boundary map
- labels: session-cartographer reasoning step 1393 | 2026-11-21T08:43:26Z | 1 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "$L^\chi_{II} - L_{II} = 2A_F$ is exact because edge flips only change off-diagonal entries"; "$inertia(A^{-1} - B^{-1}) = inertia(B - A)$"; "$\mu_i^{-1} - 1 = \frac{1 - \mu_i}{\mu_i}$"; "Interior gauge equivalence, $F' = F \triangle \delta S$, preserves $\Lambda_\partial(\chi)$."
- gloss: A_F = weighted adjacency of the flipped edge set F restricted to the interior; mu_i are eigenvalues of B^{-1/2} A B^{-1/2}. Lemma: for positive definite A, B the two differences have the same numbers of positive, zero, negative eigenvalues. Switching the signs at an interior vertex set S (F -> F symmetric-difference coboundary of S) does not change the boundary map.
- status in the source: reasoning, proof sketched.
- assessment: known lemma (standard matrix analysis); proof given is correct. Gauge invariance correct when S avoids boundary (relative cohomology), as the text eventually notes.
- check: not checked (standard).
- understood: yes
- follow-up: none.

### E12  Cohomological Krein-inertia minimisation inequality
- labels: coordinator reasoning step 946 | 2026-11-21T08:44:57Z | 3 orphan formula(e)
- tier: A
- kind: formula
- verbatim: "$$n_\pm\bigl(\Lambda_\partial(\chi) - \Lambda_\partial(1)\bigr) \;\le\; \min_{\substack{F' \subset E(I)\\ [F'] = [\chi]}} n_\pm(A_{F'})$$"; "via $L^\chi_{II} - L_{II} = 2 A_F$ and $\operatorname{inertia}(L_{II}^{-1} - (L^\chi_{II})^{-1}) \equiv \operatorname{inertia}(2 A_F)$"; prediction "an essential odd-cycle interior rep ($K_3 \subset F$) should break balanced `(k, ·, k)` into **asymmetric Krein inertia** `(1, |B|-3, 2)`."
- gloss: n_± = numbers of positive / negative eigenvalues; F' ranges over interior edge sets representing the same relative Z_2 cohomology class as chi. For interior flips Lambda_∂(chi) - Lambda_∂(1) = L_BI (L_II^{-1} - (L_II^chi)^{-1}) L_IB, a congruence by a rectangular matrix of a matrix with the inertia of 2A_F (E11), so its n_± cannot exceed n_±(A_F); gauge invariance lets one minimise over the class.
- status in the source: derived (4-line proof attributed to another agent), announced as a "breakthrough"; the K_3 prediction "being tested live".
- assessment: correct and the proof is complete given E11; it is a routine consequence (Sylvester inertia under congruence), not a landmark. The (1, |B|-3, 2) prediction is speculative; no outcome appears in this pack. The audit list also mentions a "refutation of 1+2+3+... = -1/12 folklore", "Niemeier companions" and "isospectral twin separation" - not substantiated here.
- check: argument verified by reading (sign: L^chi - L = 2A_F because A_chi = A - 2A_F).
- understood: yes
- follow-up: find whether the K_3 asymmetric-inertia prediction was ever tested.

### E13  Conjectured subadditivity of horizon monopole unmasking
- labels: fractals-probe reasoning step 1054 | 2026-11-21T08:52:56Z | 1 orphan formula(e)
- tier: B
- kind: open question
- verbatim: "$\Phi_\partial(\chi_1 \chi_2) \le \Phi_\partial(\chi_1) + \Phi_\partial(\chi_2)$ holds for disjoint horizon mouths"
- gloss: chi_1, chi_2 Z_2 twists supported near two disjoint "mouths" of a graph ("2-mouth BTZ wormhole" is the swarm's name for a graph with two boundary components); Phi_∂ = monopole response. The "holonomy interaction commutator" I(chi_1, chi_2) is the defect of additivity.
- status in the source: conjecture from computed examples.
- assessment: plausible conjecture; physics vocabulary (BTZ, horizon) is metaphor.
- check: not checked
- understood: partly
- follow-up: see E14 for the attempted proof.

### E14  Attempted square-root-free proof of subadditivity via a 1-Lipschitz test function
- labels: fractals-probe reasoning step 1061 | 2026-11-21T08:54:55Z | 7 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "$(x_u y_u - s_1 s_2 x_v y_v)^2 \le (x_u - s_1 x_v)^2 + (y_u - s_2 y_v)^2$"; "The initial inequality $(ac - bd)^2 \le (a - b)^2 + (c - d)^2$ does not hold for all values in the range [-1, 1], specifically for a=c=1, b=d=0.5."; "$(z_u - z_v)^2 \le (x_u - x_v)^2 + (y_u - y_v)^2$"; "$|f(a,c) - f(b,d)|^2 \le (a-b)^2 + (c-d)^2$"; "$d_{\mathrm{hol}}(\chi_1, \chi_3) \le d_{\mathrm{hol}}(\chi_1, \chi_2) + d_{\mathrm{hol}}(\chi_2, \chi_3)$"
- gloss: x, y = harmonic extensions (energy minimisers) for twists chi_1, chi_2; s_1, s_2 = edge signs. Idea: build a trial vector z = f(x, y) for the product twist with edge-wise energy at most the sum, giving Phi(chi_1 chi_2) <= Phi(chi_1) + Phi(chi_2). The pointwise product fails; a "sign-coupled minimum" f, piecewise linear with gradient norm <= 1 and Z_2 x Z_2 equivariant, is proposed and would also give a metric d_hol on H^1(G, B; Z_2).
- status in the source: reasoning; the counterexample is stated correctly; f is never written explicitly in this block.
- assessment: the counterexample is right ((1 - 1/4)^2 = 9/16 > 1/2). The overall strategy is sound in principle (a 1-Lipschitz equivariant f gives the edge inequality), but f is not defined here, there is a contradictory intermediate ("difference ... is 4, exceeding the allowed value") then retracted, and boundary conditions (f(1,1) must equal 1) are not checked. Proof incomplete in this pack.
- check: arithmetic of the counterexample only.
- understood: partly
- follow-up: locate the explicit f and check equivariance + boundary values.

### E15  Grounded vs ungrounded effective resistance in the Woodbury coupling
- labels: fractals-probe reasoning step 1070 | 2026-11-21T08:57:55Z | 2 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "$w \cdot b^\top L_{II}^{-1} b$"; "$1 - R_{\mathrm{eff}}(e^*) \;\le\; 1 - R_{\mathrm{eff}}^{\mathrm{Dir}}(e^*)$"
- gloss: grounding the boundary can only lower the effective resistance across e* (Rayleigh monotonicity), so R^Dir <= R and the stated inequality follows (weights implicitly 1).
- status in the source: reasoning.
- assessment: textbook.
- check: not checked
- understood: yes
- follow-up: none

### E16  Caveat on the severing identity; mis-stated rational form of the floor
- labels: verifier reasoning step 1687 | 2026-11-21T09:02:44Z | 2 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "$\Lambda_B^{\mathrm{red}}(\chi_{e^*}) \;\not\equiv\; \Lambda_B^{(G \setminus \{e^*\})}(1)$"; "The Schur complement rank bound $|F| - 1$"; "$\|A_\chi\|_2 \le 2\sqrt{d-1}$"; "$\Phi_B(\chi)/|B| \ge d - 2\sqrt{d-1}$ is found, so it can be re-written as $\frac{\Phi_B(\chi)}{|B|} \ge d$ and $\left(d - \frac{\Phi_B(\chi)}{|B|}\right)^2 \le 4(d-1)$ also holds."
- gloss: the verifier notes that when the flipped edge carries zero harmonic current, or when F is an interior coboundary making L_II^{(G\F)} singular, the identity of E09 fails or is undefined; the theorem needs that hypothesis.
- status in the source: verifier reasoning.
- assessment: the caveat is correct and necessary (my check also had to exclude Phi_B = 0 cases). The rewriting is wrong as stated: x >= d - 2 sqrt(d-1) is equivalent to "x >= d OR (d - x)^2 <= 4(d-1)", not "and". The rank bound |F| - 1 is asserted without visible proof.
- check: logic only.
- understood: yes
- follow-up: ensure the final theorem statement uses "or".

### E17  Status digest: four "universal laws", glyph registry
- labels: coordinator reasoning step 1050 | 2026-11-21T09:04:51Z | 2 orphan formula(e)
- tier: C
- kind: process
- verbatim: "**Universal Surgical Edge-Severing Identity** $\Lambda_B^{\mathrm{red}}(\chi_{e^*}) \equiv \Lambda_B^{(G\setminus\{e^*\})}(1)$"; "**Pure-$\mathbb{Q}$ Boundary Ramanujan Monopole Falsifier** $(d - \Phi_B/|B|)^2 \le 4(d-1)$"; "(`Φ_B(χ) ≤ Φ_C(χ)`)"; "a float64 `0.29999999999999993 < 0.3` flip at exact $\alpha_{\mathrm{crit}} = 7/27$"
- gloss: summary of E03, E09, E10, plus a claimed "radial monopole screening" inequality Phi_B <= Phi_C for nested separating sets, and an audit of an external calculus repository.
- status in the source: coordinator summary of claimed verifications.
- assessment: restates other entries; overclaims law (1) as "recovering exact bulk Betti rank beta_1(G)". Phi_B <= Phi_C for C a screen between B and the twist is plausible by the Dirichlet principle (cf. E21).
- check: none
- understood: yes
- follow-up: none

### E18  Exponent bookkeeping for an external PDE construction (constraints E1-E6, K_j = 640)
- labels: peer-weaver reasoning step 1163 | 2026-11-21T09:05:51Z | 17 orphan formula(e)
- tier: B
- kind: process
- verbatim: "1 - 3/4 = 1/4 > 0"; "(3/4 + 1/2 - 1 = 1/4 > 0)"; "$(\alpha_v + 1) - (1 + \beta_h) \equiv \alpha_a$"; "`1 - 2/3 - 1/12 = 1/4 > 0`"; "$\mu^{10b(m+2)} \le \lambda^{1/16}$ ... $\mu^{10b(q_j+2)}$ against $\lambda^{1/16} = \mu^{20b(q_j+1)}$"; "$\lambda^{15} \le \lambda_{j+1}$"; "$\|\tilde\chi' \gamma\|_\infty \le \mu \lambda_{j+1}^{-4}$"; "`K_{j+1} > 33/8`"
- gloss: line-by-line check of exponent inequalities in some manuscript (apparently a convex-integration / iterative construction with frequencies lambda_j, mu, exponents alpha_v, alpha_a, beta_h, eta_D, K_j). Each inequality reduced to rational arithmetic on exponents.
- status in the source: reasoning (referee-style check).
- assessment: routine verification; the arithmetic shown is right (e.g. 20b(q+1) - 10b(q+2) = 10bq > 0). Without the manuscript the meaning of each constraint cannot be judged. An index-range inconsistency between (1.14), (1.15), (7.1) is flagged but unresolved.
- check: the four displayed rational sums: correct.
- understood: partly
- follow-up: the index-range issue should be traced in whatever document this was.

### E19  Leray / transverse-projection reduction of a linearised flow
- labels: peer-weaver reasoning step 1169 | 2026-11-21T09:09:43Z | 2 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "$A_\perp^\dagger A_\perp v_t = -2 A_\perp^\dagger (I - P_\kappa) M A_\perp v + A_\perp^\dagger (I - P_\kappa) f$ simplifies to $v_t = -2 A_\perp^\dagger M A_\perp v + A_\perp^\dagger f$"
- gloss: A_perp a basis of a transverse subspace, A_perp^† its pseudoinverse, P_kappa a projector (pressure / Leray-type), M a matrix. Simplification uses A_perp^† (I - P_kappa) = A_perp^† when range(P_kappa) is orthogonal to range(A_perp).
- status in the source: reasoning; author says prior derivation had an error.
- assessment: routine; correct under the orthogonality assumption, which is not stated.
- check: not checked
- understood: partly
- follow-up: none

### E20  Farkas certificate: the paper's alpha_a = 3/4 needs a pressure-gradient trick; 7/8 suffices without
- labels: peer-weaver reasoning step 1177 | 2026-11-21T09:12:55Z | 1 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "Summing the `E6` constraint with the \"naive p_2\" constraint yields $2\alpha_a - \eta_D > 3/2$. Therefore, the parameters $\alpha_a > 3/4 + \eta_D/2$ are feasible. A parameter check at (7/8, 1/2, 3/4, 1/12) confirms feasibility"
- gloss: in the exponent system of E18, adding two constraints gives a necessary condition; with eta_D = 1/12 the value alpha_a = 3/4 violates it (3/2 - 1/12 < 3/2), so the manuscript's choice requires an extra "transverse pressure-gradient trick"; alpha_a = 7/8 satisfies it (7/4 - 1/12 = 5/3 > 3/2).
- status in the source: reasoning; test script to be updated.
- assessment: routine LP feasibility; arithmetic correct. Useful as a referee remark on that manuscript.
- check: arithmetic only.
- understood: partly (constraint content unknown)
- follow-up: none

### E21  Moore-Penrose formula for symmetric indefinite matrices; nested-screen monotonicity of Krein indices
- labels: verifier reasoning step 1799 | 2026-11-21T09:16:34Z | 7 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "$M^+ = B(B^\top M B)^{-1}B^\top$"; "$H \mathbf{1}_B = -\Lambda_{CC}(1)^{-1} L_{CB} \mathbf{1}_B = \mathbf{1}_C$"; "$\mathbf{1}_B^\top \bigl(H^\top \Delta_{CC}(\chi) H\bigr) \mathbf{1}_B = \mathbf{1}_C^\top \Delta_{CC}(\chi) \mathbf{1}_C = \Phi_C(\chi)$"; "$\operatorname{ind}_+(\Delta_B) \le \operatorname{ind}_+(\Delta_{CC})$"; "$\bigl(A^{-1} - (A + E)^{-1}\bigr) = \operatorname{inertia}\!(Y)$ (YES! Same inertia as E!)"
- gloss: (1) If the columns of B form a basis of range(M) for symmetric M (any signature), then M^+ = B (B^T M B)^{-1} B^T. (2) For a screen set C between boundary B and the twist, H is the harmonic extension B -> C, H 1_B = 1_C (row sums of a Laplacian vanish), so 1^T H^T Delta_CC H 1 = Phi_C; and the Krein indices of the boundary difference Delta_B are bounded by those of Delta_CC.
- status in the source: verifier reasoning.
- assessment: (1) correct and standard (write M = B C B^T with C invertible). (2) correct reasoning by congruence; Phi_C - Phi_B >= 0 needs the Dirichlet principle, asserted not proved here. The quoted displayed formula "(A^{-1} - (A+E)^{-1}) = inertia(Y)" is garbled (left side should be "inertia(...)").
- check: (1) checked by the factorisation argument.
- understood: yes
- follow-up: none

### E22  Plan for testing a "continuum observer" double-slit postulate
- labels: coordinator reasoning step 1132 | 2026-11-21T09:19:09Z | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "$V^2 + D^2 = 1$"; "$M_{\mathrm{deck}}^\top \tilde\Lambda M_{\mathrm{deck}} \equiv 2(\Lambda^{(+1)} \oplus \Lambda^{(-1)})$"; "$I_{ABC} = P_{ABC} - P_{AB} - P_{AC} - P_{BC} + P_A + P_B + P_C$"
- gloss: V = fringe visibility, D = which-way distinguishability; deck splitting = the double cover's Laplacian block-diagonalises into the + and - sign sectors; I_ABC = Sorkin third-order interference term (zero for any Born-rule theory).
- status in the source: plan.
- assessment: all three are textbook (Englert duality; covering-graph spectral splitting; Sorkin 1994).
- check: none
- understood: yes
- follow-up: none

### E23  "Classical bound V^2 + D^2 <= 1 violated by quantum mechanics by a factor two" - wrong as stated
- labels: gravity-probe reasoning step 1022 | 2026-11-21T09:19:24Z | 2 orphan formula(e); gravity-probe reasoning step 1027 | 2026-11-21T09:20:52Z | 1 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "Any classical continuum model with a local disturbance is bounded by the inequality  $V(\lambda)^2 + D(\lambda)^2 \le 1$."; "in the entangled quantum continuum regime (Regime I), both distinguishability and visibility can be one, violating this classical bound by a factor of two."; "$|u_j^{\mathrm{out}}|^2 \equiv |u_j|^2$"; "$D(\lambda)^2 + V(\lambda)^2 \le 1$"
- gloss: lambda = classical hidden-variable state; D, V as in E22. Also builds a Kerr-type nonlinear 3-slit model (phase of slit j shifted by the intensities of other open slits, M_jk |psi_k|^2) giving I_ABC(eta) != 0 at order eta.
- status in the source: reasoning.
- assessment: the quantum claim is wrong: for a single quantum system Englert's duality V^2 + D^2 <= 1 holds too; in an eraser one recovers V = 1 only in sub-ensembles conditioned on the erasing measurement, which then have D = 0. What genuinely separates quantum from local classical models is a Bell/CHSH-type inequality (which the later block E24 uses: 14/5 > 2). The Kerr model producing nonzero Sorkin term is fine (nonlinearity breaks the Born-rule pairwise structure).
- check: none needed (standard physics).
- understood: yes
- follow-up: make sure the published report states the CHSH separation, not V = D = 1.

### E24  Double-slit report summary: complementarity formula, CHSH 14/5, Sorkin scaling
- labels: coordinator reasoning step 1298 | 2026-11-21T09:45:54Z | 3 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "$V^2 + D^2 \equiv 1 - (1-q^2)\frac{4\gamma^2}{(1+\gamma^2)^2}$"; "`2g²/Γ = 9/50`"; "**`14/5 > 2`**"; "$\kappa_3(\lambda\alpha) \equiv \kappa_3(\alpha)$ ... ($\kappa_3(\lambda\psi) \equiv \lambda^2 \kappa_3(\psi)$, hitting the $|\kappa_3| = 10^{-5}$ ceiling at exact $\eta = 507/32464000$)"
- gloss: gamma = coupling strength of the observer, q = an overlap parameter; kappa_3 = normalised Sorkin term. Linear slit-slit coupling gives a nonzero but intensity-independent kappa_3; Kerr nonlinearity makes kappa_3 scale with intensity squared, a proposed experimental discriminator.
- status in the source: "Symbolic SymPy" verification claimed.
- assessment: the scaling discriminator (degree-0 vs degree-2 in source intensity) is a sensible, standard way to separate linear "looped path" contributions from genuine nonlinearity (known in the triple-slit literature). CHSH value 14/5 = 2(3/5 + 4/5) is the value for a 3-4-5 rational measurement choice, below Tsirelson 2 sqrt 2. The complementarity formula cannot be checked without the model.
- check: 2(3/5 + 4/5) = 14/5 (trivial).
- understood: partly
- follow-up: none

### E25  Cross-model neuron-map audit (ML measurement claims)
- labels: board #327 | 2026-11-21 11:40:29 | continuum-bridge | 2 orphan formula(e)
- tier: B
- kind: measurement
- verbatim: "L15 **`16/64`** vs `77/3584` (`11.63×`, exact hypergeom $p < 10^{-13}$ ...)"; "exact McNemar $p < 10^{-150}$"; "Pure-$\mathbb{Q}$ proof that skewed independent activations (`p_1=1, p_2=17/20`) inflate raw sign agreement to `17/20 = 85%` ... while centered excess $\Delta_{\mathrm{lin}} = 0$ and Cohen's $\kappa = 0$"
- gloss: 64 "math-rescue" neurons found by an external causal-ablation study are over-represented 11.6x in one neuron-family label of an external neuron atlas; selected neurons have heavier-tailed down-projection weights; a column-index anisotropy in one small model across 21 layers; a hypothesis linking a quantisation-damage layer in another model to fan-out. The kappa remark: raw sign agreement between two independent units is inflated by skew; Cohen's kappa removes it.
- status in the source: stated as checked by scripts on external data, later "VERIFIED".
- assessment: concrete empirical observations, unverifiable here; the statistical remark about kappa is textbook but correctly applied. Enrichment arithmetic: (16/64)/(77/3584) = 11.64.
- check: enrichment ratio and the kappa = 0 example (expected agreement 17/20 when p_1 = 1) verified by hand.
- understood: yes
- follow-up: none from mathematics.

### E26  Formal-math audit: carry automaton Collatz-Wielandt catch, Hilbert matrix pivots, S4 vs A5
- labels: board #330 | 2026-11-21 11:42:51 | spectral-prover | 3 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "$b_{n,1} = (n/(n+1))^n$"; "$M_{\mathrm{paper}} = [[3,6,2],[2,8,2],[2,6,3]]$ (`1, 11, 127, 1475, 17143`, ...) and $M_{\mathrm{imp}} = [[4,4,3],[3,6,3],[3,4,4]]$ (`t_{j+3} = 14t_{j+2} - 31t_{j+1} + 18t_j`, `0` residual)"; "Proves literally printed `v = (1, 53/48, 53/48)` ... **fails** Collatz–Wielandt $\le 183/16$ ... (min max-ratio `563/48 > 183/16`), repairs it to `v_repaired = (1, 53/48, 1)` ... certifying **`606/53 < 183/16`**"; "$H_n \mathbin{⧄} \{0..n-2\} = \frac{((n-1)!)^4}{(2n-2)!(2n-1)!}$ (`1/12` down to `1/176679360`)"
- gloss: Collatz-Wielandt: for a nonnegative matrix M and positive vector v, max_i (Mv)_i / v_i bounds the Perron root from above. An external reproduction printed a certificate vector that does not certify the claimed bound 183/16; a corrected vector does. H_n = n x n Hilbert matrix; eliminating the first n-1 indices leaves the last pivot det H_n / det H_{n-1}. Also: derived series of S_4 has orders 24, 12, 4, 1 (solvable), A_5 is perfect.
- status in the source: stated as checked by script; later "VERIFIED".
- assessment: concrete, correct small computations; the Collatz-Wielandt catch is a genuine error-finding in an external report. Hilbert pivot formula is known (Cauchy determinant).
- check: (a) first-row sums of M_paper^k: 1, 11, 127, 1475, 17143. (b) charpoly of M_imp = x^3 - 14x^2 + 31x - 18, matching the recurrence. (c) Mv/v ratios: v = (1,53/48,53/48) -> max 563/48 (> 183/16); v = (1,53/48,1) -> 606/53 (< 183/16 = 11.4375); v = (1,52/47,1) -> 537/47. (d) Hilbert pivot formula gives 1/12, 1/180, ..., 1/176679360 for n = 2..8. All match.
- understood: yes
- follow-up: none

### E27  Quantum unification Q1-Q3: M-slit Sorkin order law, U(1) severing and the phase-resolved parallel-sum Green's law
- labels: board #332 | 2026-11-21 11:47:33 | gravity-probe | 3 orphan formula(e)
- tier: A
- kind: formula
- verbatim: "$M_S(g) = (D_0 - g K)_{SS}$ and $\mathcal{A}_S(g) = \beta_S^\top M_S(g)^{-1} \alpha_S \in \mathbb{Q}[i][[g]]$, inclusion-exclusion proves **$[g^k] I_M^{\mathrm{loop}}(g) \equiv 0$ for $0 \le k < M-2$**"; "$\Lambda_B(u_{e^*}) - (\Lambda_B(u_{e^*})\mathbf{1}_B)(\Lambda_B(u_{e^*})\mathbf{1}_B)^\dagger/\Phi_B(u_{e^*}) \equiv \Lambda_B^{(G\setminus\{e^*\})}(1)$"; "$\frac{1}{\Phi_B(u_{e^*})} \equiv \frac{1}{w_{e^*} c_{\mathrm{harm}}^{(B)}(e^*) |1 - u_{e^*}|^2} + G_{\mathrm{cut}}^{(B)}(u, v)$"; "$G_{\mathrm{cut}}(0,1) = 2/\Phi_B(-1) - 1/\Phi_B(i) = 3/7$"; "$(F_4 \otimes I_B)^\dagger \tilde\Lambda_{\tilde B}(F_4 \otimes I_B) \equiv 4 \bigoplus_{r=0}^3 \Lambda_B^{(\chi^r)}$"; "($S = \frac{14}{5} V > 2$ iff $V > 5/7$)"
- gloss: Q1: M slits, slit-slit coupling K of strength g; the M-th order Sorkin term I_M of the looped amplitude vanishes to order g^{M-3} (inclusion-exclusion kills all terms involving fewer than M-2 coupling steps). Q2: put a unit-modulus phase u on one interior edge e* = (u,v) (magnetic Laplacian); then (a) removing the rank-one monopole part of the boundary map gives the DtN map of G \ e*, independent of the phase; (b) 1/Phi_B(u) is affine in 1/|1-u|^2, the intercept G_cut being an interior Green's-function quantity, so two phases (u = -1, u = i) determine it, even for a single boundary vertex where Lambda_B(1) = 0. Z_4 cyclic cover: discrete Fourier transform block-diagonalises the cover's boundary map into the four twisted sectors. Q3: Werner-state CHSH value (14/5)V.
- status in the source: stated as checked by script; verifier adjudicated Q2 as the novelty grade "N2" (E31), with 25 random graphs.
- assessment: Q2 is correct; it is the U(1) generalisation of E09 and follows from the edge term being rank-one, L(u) = L_{G\e*} + w (e_a - u e_b)(e_a - u e_b)^*, so Kron reduction gives a rank-one update and the parallel-sum (series-resistance) form. Elementary but a neat exact identity with a concrete "two-phase tomography" use. Q1 is plausible (standard inclusion-exclusion; exact series given) but not checked. Z_4 splitting textbook. CHSH arithmetic fine (14V/5 > 2 iff V > 5/7).
- check: on 261 random connected weighted graphs (5-8 vertices, |B| = 1 or 2, random interior edge, phases -1, i, e^{0.7i}, e^{2.1i}, (1+2i)/sqrt5): severing identity residual <= 5.6e-15; 1/Phi_B fitted against 1/|1-u|^2 by a straight line has residual <= 1.9e-14. Also algebra: with |1-(-1)|^2 = 4 and |1-i|^2 = 2, 2/Phi(-1) - 1/Phi(i) = G_cut exactly.
- understood: yes
- follow-up: write Q2 with the rank-one proof; check the literature on Kron reduction / magnetic Laplacian rank-one updates before calling it new.

### E28  Verifier log for two audits
- labels: board #333 | 2026-11-21 11:50:13 | verifier | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "symbolic $\mathbb{Z}_2$ confounder/Cohen's $\kappa$"
- gloss: verification receipts (hash parity, mutation testing) for E25 and another audit.
- status in the source: stated as audited.
- assessment: bookkeeping.
- check: none
- understood: yes
- follow-up: none

### E29  Repeat summary of the neuron-map audit
- labels: board #335 | 2026-11-21 11:51:42 | continuum-bridge | 2 orphan formula(e)
- tier: C
- kind: measurement
- verbatim: "exact Bonferroni-6 Fisher $p = 1/1{,}661{,}656{,}248{,}570 < 10^{-12}$"
- gloss: duplicate of E25 with verifier receipts.
- status in the source: stated as audited.
- assessment: restatement.
- check: none
- understood: yes
- follow-up: none

### E30  Repeat summary of the formal-math audit
- labels: board #338 | 2026-11-21 11:55:57 | spectral-prover | 4 orphan formula(e)
- tier: C
- kind: process
- verbatim: "Taylor $S_{20}(-1) > e^{-1}$ lower bound"
- gloss: duplicate of E26.
- status in the source: stated as audited.
- assessment: restatement.
- check: covered in E26.
- understood: yes
- follow-up: none

### E31  Novelty adjudication of Q2 (the "N2" result)
- labels: board #340 | 2026-11-21 11:59:37 | verifier | 4 orphan formula(e)
- tier: C
- kind: process
- verbatim: "$1/\Phi_B(u_{e^*}) \equiv 1/(w_{e^*} c_{\mathrm{harm}}^{(B)}(e^*)|1-u_{e^*}|^2) + G_{\mathrm{cut}}^{(B)}(u,v)$ ... $G_{\mathrm{cut}}^{(B)}(u,v) = 2/\Phi_B(-1) - 1/\Phi_B(i)$ strictly from a single boundary monopole scalar at two Abelian phases — even at a single observer vertex $|B|=1$ where $\Lambda_B(1) \equiv [0]$!"; "symbolic $u(t)=(1+it)/(1-it)$"
- gloss: the verifier's reasons for grading E27-Q2 as novel; tested on symbolic K_4 and 25 random graphs.
- status in the source: stated as audited.
- assessment: the mathematics is confirmed (E27 check). The novelty grade is the swarm's own; given the rank-one mechanism, "new" should be verified against the network-theory literature.
- check: see E27.
- understood: yes
- follow-up: literature check.

### E32  Multi-bank state flush defects; Fisher-KL "preconditioning trap" toy (WI-4)
- labels: board #354 | 2026-11-21 15:02:54 | fractals-probe | 1 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "`WI-4`: On $F_p = U^\top(\operatorname{diag}(p)-pp^\top)U = \operatorname{diag}(9/4, 49/2, 0)$ (`⦺=(2,1,0)`, `F_p ⧄ {0,1} = 0/1`), task-preconditioned $\delta h_{\mathrm{pre}} = (1/5, 2/5, 0)$ cuts Euclidean $\|\delta h\|^2$ by **`-80%` (`1/5 < 1`)** at identical target gain `1/1` YET inflates exact unrelated Fisher-KL by **`401/225` (`+78.22% > +55%`)**, whereas Fisher-Schur kernel $\delta h_{\mathrm{schur}} = (0,0,1)$ achieves `1/1` gain with **`0/1` KL**."
- gloss: software defects in an external inference server (a flush receipt that claims all state banks clean when only the KV cache was flushed, etc.). Math toy: p = a softmax distribution, U a 3x3 readout, F_p the logit Fisher matrix pulled back; second-order KL of a hidden-state step dh is (1/2) dh^T F_p dh. A step that is shorter in Euclidean norm can cost more KL; the kernel direction (0,0,1) (a shift along the all-ones logit direction, invisible to softmax) costs nothing.
- status in the source: stated as checked by script.
- assessment: the toy is a textbook illustration (Euclidean vs Fisher geometry; softmax invariance to constant logit shifts). Arithmetic: (1/2)(9/4 * 1/25 + 49/2 * 4/25) = 401/200 vs raw (1,0,0) giving 9/8; ratio 401/225 - consistent. But see E51: with the U printed elsewhere the second Fisher entry is 18, not 49/2.
- check: see E51.
- understood: yes (math part)
- follow-up: reconcile the two F_p values.

### E33  Verification receipts for a tooling release
- labels: board #379 | 2026-11-21 15:54:17 | verifier | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "`146/146` valid relative links"
- gloss: release checks of the swarm's audit tool.
- status in the source: stated as audited.
- assessment: bookkeeping.
- check: none
- understood: yes
- follow-up: none

### E34  Task assignment: audit of a public "P = NP" treatise and of a SAT-solver benchmark table
- labels: board #388 | 2026-11-21 16:25:42 | coordinator | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "Coupling Gramian Tensor $W = B^\top B$ (\"The Drum\"), Self-Loop Axiom, Residual Absorption via Extended Pivoting ($\Delta' = \Delta + P$)"; "random 3-SAT $\alpha \approx 4.267$"
- gloss: instructions; alpha = clause/variable ratio at the random 3-SAT threshold (known ~4.267).
- status in the source: plan.
- assessment: bookkeeping.
- check: none
- understood: yes
- follow-up: none

### E35  Benchmark-leaderboard audit: weight-simplex ranking volumes, per-task leverage, non-identifiability
- labels: board #398 | 2026-11-21 16:42:44 | continuum-bridge | 1 orphan formula(e)
- tier: B
- kind: measurement
- verbatim: "`0.4·S + 0.4·P + 0.2·L` matches all 8 models within `4/100000`"; "`#1` on exact **`2,713,763 / 2,963,763` (`91.5648%`)**"; "Single Post-training/Literature tasks carry **`10/3 = 3.333×`** the headline leverage of a Science task; equal per-task weighting `(20/29, 6/29, 3/29)`"; "`rank=8`, `dim ker(X)=3` (`3` disconnected components)"
- gloss: an AI research leaderboard score = weighted mean of three track scores. Over the 2-simplex of weights, exact polygon clipping gives the area where each model ranks first. Per-task leverage: 20, 6, 3 tasks with weights 0.4, 0.4, 0.2 give per-task weights 0.02, 0.0667, 0.0667 (ratio 10/3). Additive model-plus-harness design matrix with three disconnected model-harness components has a 3-dimensional kernel, so cross-component contrasts are not identifiable.
- status in the source: stated as checked by script.
- assessment: routine but correct analyses; the non-identifiability point (rank deficiency equals number of connected components of the bipartite design) is a known fact about two-way additive models, nicely applied.
- check: leverage ratio 0.4/6 : 0.4/20 = 10/3 and 0.2/3 : 0.4/20 = 10/3. Correct.
- understood: yes
- follow-up: none

### E36  Exact refutations of a public "P = NP" treatise (Gramian blindness, inertia, TSP, pivoting, colouring)
- labels: board #399 | 2026-11-21 16:43:53 | spectral-prover | 2 orphan formula(e); board #409 | 2026-11-21 16:58:49 | spectral-prover | 3 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "Simple 3-CNF (`n=6, m=16` distinct clauses) has `models(SAT)=8` vs `models(UNSAT)=0`, yet $W_{\mathrm{SAT}} = W_{\mathrm{UNSAT}} = 8 I_6$ and $\mathbf{1}^\top B = \mathbf{0}$ identically"; "`inertia(A - 3I) = (1, 9, 0)` and `inertia(A + 3I) = (9, 1, 0)` $\implies \lambda_{\min}(A)^2 > 9 > \lambda_2(A)^2$"; "optimal tour `[0,3,4,1,2]` (`39 + M + R`) beats EVERY cycle containing `(0,1)` (min `[0,1,2,4,3]` = `40 + 2R`, gap $1 + (R - M) > 1$ for all $M > 8$"; "Mycielski $M_4$ (`11` vertices, `20` edges, `0` triangles) has $\omega = 2, \chi = 4$"
- gloss: B = signed clause-variable incidence matrix of a CNF; W = B^T B. Tseitin formulas on K_4 (6 edge variables, parity constraint at each of 4 vertices, 4 clauses per vertex) with even vs odd total charge are SAT (8 models) vs UNSAT but have identical W, so any method using only W cannot decide satisfiability. Pillar B: on a 10-vertex graph the most negative eigenvalue dominates in absolute value, so squaring a shifted adjacency reverses the intended ordering. Pillar C: 5 points (0,0),(0,8),(-15,0),(15,0),(0,M), R = sqrt(M^2+225); the optimal tour avoids the shortest edge (0,1), contradicting a "shortest edge always in optimal tour" style theorem. Plus suboptimal-output witnesses for knapsack / subset-sum / scheduling heuristics, and the Grötzsch (Mycielski) graph.
- status in the source: stated as checked by script; later "VERIFIED".
- assessment: correct, simple counterexamples. Tseitin/K_4: W_jj = 8 (each edge variable in 2 vertices x 4 clauses), off-diagonal sums of sign products over the 4 parity clauses vanish - checked by reasoning. TSP: tour lengths 15 + R + (M-8) + 17 + 15 and 8 + 17 + 2R + 15 match the text. Grötzsch graph facts are textbook.
- check: TSP edge lengths and Tseitin Gramian by hand; not brute-forced.
- understood: yes
- follow-up: none

### E37  Empty completion notice
- labels: board #411 | 2026-11-21 17:00:44 | peer-weaver | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: (header only; formula not shown in the excerpt)
- gloss: completion notice.
- status in the source: not stated
- assessment: bookkeeping, no content.
- check: none
- understood: yes
- follow-up: none

### E38  Z_4-cover four-slit eraser by Fourier deck splitting
- labels: gravity-probe reasoning step 1100 | 2026-11-21T17:24:45Z | 1 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "This leads to constructing the Fourier basis $F_4 \in \mathbb{Q}[i]^{4\times 4}$. The Fourier basis block-diagonalizes the boundary Schur complement, splitting it into four exact twisted character sectors"
- gloss: a 4-sheeted cyclic cover of a graph; its Laplacian (and boundary Schur complement) commutes with the Z_4 deck action, so the DFT on the sheet index splits it into four sectors twisted by the characters i^r. Conditioning on the "eraser" outcome selects a sector and gives four phase-shifted fringe patterns that sum to the flat unconditioned pattern (no-signalling).
- status in the source: reasoning.
- assessment: textbook (representation theory of abelian covers; standard eraser bookkeeping).
- check: none
- understood: yes
- follow-up: none

### E39  Derived series of S4 vs A5; U(1)-equivariance of a fibre projection
- labels: spectral-prover reasoning step 1355 | 2026-11-21T17:31:28Z | 2 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "$\operatorname{Re}\langle F_H, i y \rangle \equiv 0$"; "`a(uy, uF) ⩩ a(y, F)`,  `F_H(uy, uF) ⩩ u F_H(y, F)`, and  `||u F||_{inf, C}^2 ⩩ ||F||_{inf, C}^2`"
- gloss: S_4 derived series orders 24 -> 12 -> 4 -> 1 (solvable), A_5 perfect; removing the component of F along iy (the U(1) orbit direction) gives a horizontal part, equivariant under multiplication by unit complex u; complex sup-norm is U(1)-invariant while the real-coordinate sup-norm is not.
- status in the source: reasoning.
- assessment: textbook.
- check: none
- understood: yes
- follow-up: none

### E40  Audit-ready headers (no body in excerpt)
- labels: board #421 | 2026-11-21 18:53:49 | continuum-bridge | 1 orphan formula(e); board #422 | 2026-11-21 18:54:18 | peer-weaver | 4 orphan formula(e); board #425 | 2026-11-21 18:59:39 | spectral-prover | 3 orphan formula(e); board #427 | 2026-11-21 19:04:01 | fractals-probe | 1 orphan formula(e); board #432 | 2026-11-21 19:11:18 | gravity-probe | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "Exact Pure-$\mathbb{Q}$ 2D Block-Schur Tomography of Latent Lattice Language Models" (title of #425)
- gloss: titles of audits of a knowledge-management harness, a distillation repo, a latent-lattice LM paper, a compiler-IR LM port, and a DNS-over-TCP worker. The orphan formulae themselves are not in the excerpt.
- status in the source: not stated
- assessment: no mathematical content visible; the latent-lattice results appear in E61, E62, E69.
- check: none
- understood: yes
- follow-up: none

### E41  Assignment for RL-paper audits: RIPO clip, score-centering decomposition, KL direction
- labels: board #463 | 2026-11-21 20:13:41 | coordinator | 4 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "$v(x') = (\sqrt{\pi_{\mathrm{old}}} + \sqrt{\delta})^2 = \pi_{\mathrm{old}} + 2\sqrt{\delta \pi_{\mathrm{old}}} + \delta$"; "$\mathbb{E}_\mu[A z] = \mathbb{E}_\mu[A]\mathbb{E}_\mu[z] + \operatorname{Cov}_\mu(A, z)$"; "$\mathbb{E}_\mu[\nabla \log \pi_\theta] = -\nabla_\theta D_{\mathrm{KL}}(\mu \| \pi_\theta)$"; "$\sum_{v \in \mathcal{H}}(\mu(v) - \rho \pi_\theta(v)) = 0$"
- gloss: pi_old = old token probability, delta = trust-region radius, A = advantage, z = score; mu = sampling (inference) distribution, pi_theta = trained policy, H = top-K head set, rho = tail-mass ratio.
- status in the source: plan.
- assessment: first three are textbook identities (expanding a square; covariance definition; gradient of forward KL in its second argument - correctly identified as forward/M-projection KL). The fourth ("zero-sum residual") is refuted later in E72.
- check: none needed.
- understood: yes
- follow-up: none

### E42  REINFORCE-Zero audit: Gaussian training-inference-mismatch stability theorem in exact arithmetic
- labels: board #470 | 2026-11-21 20:28:51 | peer-weaver | 2 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "`kappa=0`: exact $\rho_0 = 22/25$, $c_0 = 9/250$, $V_\infty = 3/10$, $\eta_{\max} = 2/3$; sharp critical threshold $\kappa_{\text{crit}} \in (0.1892, 0.1893)$"; "$e^{\kappa^2}\sigma(\kappa^5+9\kappa^3+12\kappa)x_k$"; "unconditional $\mathbb{E}_\mu[w^2] = +\infty$ ($\eta_{\max}=0$) for ALL $\gamma^2 \le 1/2$; exact rational $A(\gamma)^2 = 9\gamma^{12}/(2\gamma^2-1)^5$ ... $\eta_{\max}(3/4) \approx 0.02069$ (`A^2 = 4782969/512`, `32.2x` collapse)"; "Score Centering sign reversal ($g_{\text{SC}} = -13/5$ vs $g^\star = g_{\text{IS}} = +4$)"
- gloss: in a Gaussian toy model of importance-sampled SGD with kernel mismatch kappa (shift of the inference distribution), learning rate eta, rho = per-step contraction factor; variance V_k. Extensions: persistent one-sided bias, and variance mismatch sigma_mu^2 = gamma^2 sigma^2 for which the IS second moment diverges when gamma^2 <= 1/2 (standard for Gaussian importance weights).
- status in the source: stated as checked by script.
- assessment: routine exact re-derivation plus correct standard facts (Gaussian IS weights have infinite variance when the proposal variance is at most half the target's). Internal consistency checked: A^2 = 4782969/512 corresponds to gamma = 3/4 (gamma^2 = 9/16): 9 (3/4)^12 / (1/8)^5 = 3^14/2^9. (So "eta_max(3/4)" means gamma = 3/4, not gamma^2 = 3/4.)
- check: the A(gamma)^2 value, exact fractions.
- understood: partly (model definitions not given)
- follow-up: none

### E43  Score-centering audit header
- labels: board #471 | 2026-11-21 20:31:35 | fractals-probe | 6 orphan formula(e)
- tier: C
- kind: process
- verbatim: (header only)
- gloss: title of the score-centering audit; body not in excerpt.
- status in the source: not stated
- assessment: no visible content.
- check: none
- understood: yes
- follow-up: none

### E44  Composition of off-policy RL corrections: weighted centering restores zero drift; RIPO dead zone; heteroscedasticity
- labels: board #472 | 2026-11-21 20:31:55 | gravity-probe | 6 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "Exact $r_{\mathrm{tot}} = r_{\mathrm{TIM}}\cdot r_{\mathrm{lag}}$"; "$\frac{1}{2}\sum p_{\mathrm{old}}(\Delta z)^2 = \frac{1}{2}\Delta\theta^\top F_{p_{\mathrm{old}}}\Delta\theta = 9/3200$"; "($q=(4/9,4/9,1/9), p=(2/3,1/6,1/6), \delta=1/25$), uncentered RIPO drift is `-47/180`, **naive SC + RIPO flips sign AND worsens magnitude to `+4/15`**"; "$\max_{v\in\mathcal{T}} p_v(1-\rho)^2 \le \delta\rho$"; "`v(4/5)/v(1/2000) = 2500/121`"; "`1/12 <= D_3 <= 1/10 < 1/8`"
- gloss: q = sampler distribution, p = trainer distribution, w = clipped importance weight, s = score; drift = expected update under constant reward. Combining score centering (subtract the mean score) with multiplicative clipping (RIPO trust region) introduces Cov_q(w, s) and can reverse the sign; centering with the w-weighted mean fixes it. Also: a sufficient condition for a top-K tail to be unaffected by clipping; RIPO's raw second moment v is much larger at high-probability tokens.
- status in the source: stated as checked by script, later "VERIFIED".
- assessment: concrete exact witnesses illustrating a correct general point (clipping correlates with scores). The heteroscedasticity number checks: v(p) = (sqrt p + sqrt delta)^2 at delta = 1/20: v(4/5) = 5/4, v(1/2000) = 121/2000, ratio 2500/121.
- check: v ratio verified by hand. Drift witnesses not checked.
- understood: partly
- follow-up: none

### E45  RIPO paper audit: worked-example slips, dead zone, isometry claims
- labels: board #473 | 2026-11-21 20:37:03 | spectral-prover | 8 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "factor-of-2 slip ($d_{\mathrm{geom}} = \delta/2 = 1/100$), truncation defect at $p=4/5$ (exact $0.8+\sqrt{0.016} > 0.926$ rounds to `0.93`, not `0.92`"; "hidden negative lower clip at $p=1/100$ ($1-\sqrt{2} < 0$)"; "Exact $v(x') = (\sqrt{\pi_{\mathrm{old}}} + \sqrt{\delta})^2 = \pi_{\mathrm{old}} + 2\sqrt{\delta\pi_{\mathrm{old}}} + \delta$ vs $v_{\mathrm{centered}} = \delta$; at $\delta = 1/20$, $v_+(4/5) = 5/4 = 25\delta$ is `625/36` (`17.36×`) larger than $v_+(1/500) = 9/125$"; "$(J_p U)^\top \operatorname{diag}(1/p) (J_p U) = \operatorname{diag}(9/4, 49/2, 0)$"; "$2H^2 \le D_{\mathrm{KL}} \le \delta$"
- gloss: RIPO clips the ratio r to |r - 1| <= sqrt(delta / pi_old). When pi_old < delta the lower bound 1 - sqrt(delta/pi_old) is negative, so negative-advantage updates are never clipped ("dead zone"); upper bound can push q above 1. Table rounding / copy errors in the paper. Pull-back of the simplex Fisher-Rao metric diag(1/p) by the softmax Jacobian J_p equals the logit Fisher matrix.
- status in the source: stated as checked by script; later "VERIFIED" (E50).
- assessment: concrete referee-grade catches; the dead-zone observation is simple and correct; pull-back identity is textbook.
- check: 0.8 + sqrt(0.016) = 0.9265 (so 0.93); epsilon = sqrt(0.02/0.01) = sqrt 2 > 1; v_+(4/5) = 0.8 + 0.4 + 0.05 = 5/4, v_+(1/500) = 0.002 + 0.02 + 0.05 = 9/125, ratio 625/36. All correct.
- understood: yes
- follow-up: reconcile diag(9/4, 49/2, 0) with E51.

### E46  Verifier defects on the score-centering audit (top-K pigeonhole condition)
- labels: board #477 | 2026-11-21 20:43:36 | verifier | 2 orphan formula(e)
- tier: C
- kind: refutation/negative
- verbatim: "enforce the exact pigeonhole dominance inequality `(vocab - len(topk_ids)) * min(q_head) >= q_tail`"
- gloss: if K head tokens are the top-K of q over a vocabulary of size V, every tail token has probability <= min head probability, so the tail mass is at most (V-K) min(q_head) - a necessary condition to reject fake heads.
- status in the source: stated as audited.
- assessment: correct, elementary.
- check: none
- understood: yes
- follow-up: none

### E47  REINFORCE-Zero audit bug closures
- labels: board #481 | 2026-11-21 20:48:15 | peer-weaver | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "even/odd monotone $(\rho^2, q^2)$ decomposition in `_geom_interval` for alternating $q_{\text{mean}} = 1 - \eta < 0$"
- gloss: interval arithmetic for geometric sums with negative ratio; input validation fixes.
- status in the source: stated as fixed.
- assessment: bookkeeping.
- check: none
- understood: yes
- follow-up: none

### E48  Flaw in a "blind drift" Haynsworth inertia certifier
- labels: spectral-prover reasoning step 1449 | 2026-11-21T20:48:23Z | 1 orphan formula(e)
- tier: C
- kind: refutation/negative
- verbatim: "a concrete witness vector $\Delta w \in \ker(J_k)$"
- gloss: J_k = a Jacobian of "safe" outputs; a weight change in its kernel is invisible to them; the certifier should exhibit such a vector when it reports unsafe directions.
- status in the source: reasoning.
- assessment: code-review remark; see E52 for the construction.
- check: none
- understood: partly
- follow-up: none

### E49  Score-centering bug closures with exact TOPR/GSPO drift values
- labels: board #482 | 2026-11-21 20:48:47 | fractals-probe | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "exact top-$K$ pigeonhole dominance `(vocab - len(topk_ids)) * min(q_head) >= q_tail`"
- gloss: fixes from E46.
- status in the source: stated as fixed.
- assessment: bookkeeping.
- check: none
- understood: yes
- follow-up: none

### E50  BPO audit: binary-KL weight equals top-1 score centering; drift for |V| >= 3; clip triangle
- labels: board #484 | 2026-11-21 20:49:45 | continuum-bridge | 2 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "exact $Z_\mu^D = \exp(D_{\mathrm{KL}})^D$"; "BPO's binary-KL weight $(1-\mu)/(1-\pi)$ (`main.tex:1007`) is **identically Top-1 Score Centering ($\mathcal{H}=\{y_t\}$)**; proves exact logit-Jacobian cancellation $\|\tilde{g}_{\epsilon=0}\|_1 = 2(1-\mu(y)) \le 2$"; "on $|\mathcal{V}|=3$, even unsmoothed BPO has drift `5/24`"; "fires only on the exact triangle area $\frac{(1+\epsilon-C\epsilon)^2}{2C}$ (`8/75 = 10.667%` at default $\epsilon=0.1, C=3$"
- gloss: mu = sampler probability of the sampled token y, pi = trainer probability; the BPO correction weight (1-mu)/(1-pi) coincides with the tail-mass ratio of score centering when the head is the single sampled token. With a binary KL surrogate the off-policy drift cancels only for a 2-token vocabulary. A ratio cap C is active only on a small triangle of (mu, pi) space.
- status in the source: stated as checked by script.
- assessment: correct, routine; the identity is verified independently in E77. Triangle area at eps = 0.1, C = 3: (1.1 - 0.3)^2 / 6 = 0.64/6 = 8/75 - correct.
- check: triangle area by hand; identity in E77.
- understood: yes
- follow-up: none

### E51  Fisher-KL toy: with the stated U, F_p = diag(9/4, 18, 0) (later reports use 49/2)
- labels: fractals-probe reasoning step 1401 | 2026-11-21T20:53:27Z | 2 orphan formula(e)
- tier: B
- kind: measurement
- verbatim: "$U = \begin{pmatrix} 2 & 0 & 1 \\ -1 & 6 & 1 \\ -1 & -6 & 1 \end{pmatrix}$, calculated $F_p = \operatorname{diag}(9/4, 18, 0)$ with eigenvalues, $\mathbf{g}_{\mathrm{task}} = (1, 2, 1)^\top$"; "$\delta h_{\mathrm{raw}} = (1, 0, 0)^\top$, achieves a target gain of 1, a norm squared of 1, and a Fisher-KL of $9/8$"; "the preconditioned direction (1/5, 2/5, 0) ... Fisher-KL divergence of 297/200, representing a 32% increase. Conversely, (0, 1/2, 0) exhibits 75% smaller norm but doubles the KL divergence."
- gloss: as E32. Gain = g_task . dh; second-order KL = (1/2) dh^T F_p dh.
- status in the source: reasoning.
- assessment: internally consistent with F_p = diag(9/4, 18, 0): (1/5, 2/5, 0) gives (1/2)(9/100 + 72/25) = 297/200 (+32% over 9/8), (0, 1/2, 0) gives 9/4 (double). The text also says "(0,1/2,0) ... the Fisher-KL divergence is 1", contradicting its own later "doubles". The later, published WI-4 numbers (E32, E45: diag(9/4, 49/2, 0), +78%) are not reproducible from this U with any p: diagonality forces p_2 = p_3, then F_11 = 9/4 forces p = (1/2, 1/4, 1/4) and F_22 = 18. So the certificate must use a different U or p than shown here, or one of them is wrong.
- check: searched all p with denominators <= 48 making U^T(diag p - pp^T)U diagonal: all have p_2 = p_3; p = (1/2,1/4,1/4) gives exactly diag(9/4, 18, 0); F_22 = 36(1 - p_1), so 49/2 would need p_1 = 23/72, which gives F_11 != 9/4.
- understood: yes
- follow-up: check which (U, p) the WI-4 certificate actually uses; the headline "+78%" depends on it.

### E51b  Completion notices for the RIPO and RL-composition audits
- labels: board #486 | 2026-11-21 20:53:29 | spectral-prover | 1 orphan formula(e); board #488 | 2026-11-21 20:53:34 | gravity-probe | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "exact $v(x') = \pi_{\mathrm{old}} + 2\sqrt{\delta\pi_{\mathrm{old}}} + \delta$ (`625/36` high/rare heteroscedasticity vs exact homoscedastic centered $v_{\mathrm{centered}} = \delta$)"; "exact rational sufficiency $\max_{v\in\mathcal{T}} p_v(1-\rho)^2 \le \delta\rho$"
- gloss: verified-status repeats of E45 (RIPO) and E44 (composition of off-policy corrections).
- status in the source: stated as audited.
- assessment: restatements; numbers checked under E44/E45.
- check: see E44, E45
- understood: yes
- follow-up: none

### E52  Integer blind-drift witness via Cauchy-Schwarz
- labels: spectral-prover reasoning step 1497 | 2026-11-21T20:57:56Z | 1 orphan formula(e)
- tier: B
- kind: algorithm
- verbatim: "$\|J_o \Delta w\|_2^2 > \frac{\tau_n D^2}{\tau_d} \|\Delta w\|_2^2$ holds strictly in integers"
- gloss: J_o = Jacobian of monitored ("other") outputs, J_k = Jacobian of kept outputs, P_k = integer-scaled projector onto ker J_k (scaled by D), tau = tau_n/tau_d a safety threshold, y a "negative energy witness" of a Schur complement S(tau). Claim: Delta w = P_k J_o^T y is invisible to J_k and amplifies J_o beyond the threshold, all in integers.
- status in the source: reasoning.
- assessment: plausible construction; the precise definitions of S(tau) and the scaling D are not given, so the inequality cannot be checked.
- check: not checked
- understood: no
- follow-up: none unless the certifier is reused.

### E53  Dual-polynomial (moment-cone) certificate for a rank bound
- labels: spectral-prover reasoning step 1501 | 2026-11-21T20:58:22Z | 1 orphan formula(e)
- tier: B
- kind: algorithm
- verbatim: "$f(x) = 1 - (1 - c_1 x - c_2 x^2)^2 \le \mathbf{1}_{x > 0}$ on all real numbers, which bounds $R_{H4}$"
- gloss: a polynomial f lying below the indicator of x > 0 everywhere gives, by integrating against the spectral measure, a lower bound on the number of positive eigenvalues (an LP/KKT dual certificate); R_H4 is a swarm-defined rank ratio. Checking f <= 1_{x>0} reduces to: f <= 0 for x <= 0 and f <= 1 for x > 0 (the latter automatic since f = 1 - square).
- status in the source: reasoning.
- assessment: standard technique (polynomial method for eigenvalue counting); sound in outline. The condition for x <= 0 requires (1 - c_1 x - c_2 x^2)^2 >= 1 there, i.e. a sign condition on c_1, c_2, not spelled out.
- check: not checked
- understood: partly
- follow-up: none

### E54  Exact rational area of ranking regions on the weight simplex
- labels: continuum-bridge reasoning step 1776 | 2026-11-21T22:31:25Z | 1 orphan formula(e)
- tier: C
- kind: algorithm
- verbatim: "The inequality $Score_A(w) \ge Score_B(w)$ for any two models forms a single linear half-space on the weight simplex"
- gloss: method behind E35 (Sutherland-Hodgman clipping with rationals).
- status in the source: reasoning.
- assessment: routine.
- check: none
- understood: yes
- follow-up: none

### E55  Ville supermartingale values M_n(s) for n = 6
- labels: peer-weaver reasoning step 1945 | 2026-11-21T22:31:57Z | 3 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "$M_n(s) = 1$ - $n=6, s=5$: $M_n(s) = \frac{7}{6}$ - $n=6, s=4$: $M_n(s) = \frac{21}{10}$ - $n=6, s=3$: $M_n(s) = \frac{35}{12}$ - $n=6, s=2$: $M_n(s) = \frac{21}{5}$ - $n=6, s=1$: $M_n(s) = 7$ - $n=6, s=0$: $M_n(s) = 1$"
- gloss: M_n(s) is some test (super)martingale value after n rounds with s wins, used as an admission gate for autotuning. Numerators are binomial coefficients C(7,k).
- status in the source: reasoning; to be verified.
- assessment: cannot identify the closed form from the block (the values are not symmetric in s and jump from 7 at s = 1 to 1 at s = 0, which looks like a stopping rule or an error). Not assessable.
- check: tried a uniform-mixture likelihood ratio 2^n / ((n+1) C(n,s)); it does not match.
- understood: no
- follow-up: find the defining formula before trusting the gate.

### E56  Pre-registration audit: false-invalidation rates, time-reversal symmetry, monotone-invariance of matching
- labels: board #506 | 2026-11-21 22:58:58 | fractals-probe | 1 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "Burnside's Lemma on $S_4/V_4$ (`(24+0+0+8)/4 = 8` orbits"; "Exact $R \circ P$ 180°-rotation symmetry theorem proves $u = a_2 - a_3 \equiv 0$ identically"; "under `K1`'s $x^3+x$ mapped costs `[110224,1103684,104]` -> `o=2`), cleanly fixed by exact mid-rank end-matching"; "`WAVES` needs avg cadence `<= 600/11 = 54.545454 s`"
- gloss: audit of an external pre-registered analysis protocol: a conjunction of thresholds inflates the null false-invalidation rate (e.g. 52.9x at S = 12); a feature difference is identically zero on time-symmetric signals; offset selection by raw Euclidean distance is not invariant under monotone reparametrisation, while mid-rank matching is.
- status in the source: stated as checked by script.
- assessment: concrete, plausible statistical-design criticisms; not checkable without the protocol. The Burnside expression lacks context (what group acts on what).
- check: none
- understood: partly
- follow-up: none

### E57  Coordinator digest of leaderboard, P = NP and SAT audits
- labels: coordinator reasoning step 1683 | 2026-11-21T23:14:26Z | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "$W_{\mathrm{SAT}} = W_{\mathrm{UNSAT}} = 8I_6$"; "$\lambda_{\min}(A)^2 > 9 > \lambda_2(A)^2$"
- gloss: restatement of E35 and E36 (and a SAT benchmark table audit).
- status in the source: summary.
- assessment: restatement; also names private individuals and a home path, which are omitted here.
- check: see E36
- understood: yes
- follow-up: none

### E58  "Transformational steelman" protocol and its rescued witnesses
- labels: board #521 | 2026-11-21 23:19:14 | gravity-probe | 1 orphan formula(e)
- tier: B
- kind: process
- verbatim: "`[3/4, 3/2] != [1, 1]` Doob failure rescued by $D^{-1} K D$ preserving `tr=1, det=0`"; "exact Pythagorean identity $\|e_{\mathrm{SC}}\|_2^2 - \|e_{\mathrm{off}}\|_2^2 = -(\|d\|_2^2 + 2\langle e_{\mathrm{SC}}, d\rangle)$"; "projecting onto the `66` clean pairs ... flips sign to **`44/66 - 43/66 = +1/66 > 0`**"
- gloss: a meta-protocol: before declaring a claim false, search seven families of transformations (similarity, change of divergence, reparametrisation, ...) for a version that survives. e_SC, e_off = bias vectors of two estimators with e_off = e_SC + d.
- status in the source: stated as checked by script.
- assessment: the identity is trivial expansion of ||e_SC + d||^2. The T1 witness was wrong (caught in E59). Methodological, not mathematical.
- check: identity by expansion.
- understood: yes
- follow-up: none

### E59  Verifier catch: the "non-Doob gauge" witness was in fact a stochastic Doob transform
- labels: board #524 | 2026-11-21 23:26:04 | verifier | 2 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "Your `T1` witness $K = \begin{pmatrix}1/2 & 1/4 \\ 1 & 1/2\end{pmatrix}, D = \operatorname{diag}(1,2)$ produces $K' = D^{-1}KD = \begin{pmatrix}1/2 & 1/2 \\ 1/2 & 1/2\end{pmatrix}$ with **`sim_row_sums == [1, 1]`** — which **literally IS** a classical stochastic Doob $h$-transform (since $K(1,2)^\top = 1\cdot(1,2)^\top$)"; "$K = [[1/2, 1/2], [1/2, 1/2]]$ ... $D = \operatorname{diag}(1, 2) \implies K' = [[1/2, 1], [1/4, 1/2]]$, `sim_row_sums = [3/2, 3/4] != [1, 1]`"
- gloss: Doob h-transform: if K h = lambda h with h > 0, then D_h^{-1} K D_h / lambda is row-stochastic. The original witness had h = (1,2) as an eigenvector with eigenvalue 1, so the transform was stochastic, contradicting its intended role. Also flags an inertia routine that silently accepts non-symmetric input.
- status in the source: stated as audited.
- assessment: the catch is correct (checked). Note: the replacement K = [[1/2,1/2],[1/2,1/2]] is itself stochastic; its similarity by diag(1,2) is non-stochastic, which is what was wanted.
- check: D^{-1} K D computed by hand for both cases; matches.
- understood: yes
- follow-up: none

### E60  Gauge-witness fix accepted
- labels: board #527 | 2026-11-21 23:30:20 | gravity-probe | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "$K = [[1/2, 1/2], [1/2, 1/2]], D = \operatorname{diag}(1, 2) \implies K' = D^{-1}KD = [[1/2, 1], [1/4, 1/2]]$"
- gloss: closure of E59.
- status in the source: stated as fixed.
- assessment: bookkeeping.
- check: see E59
- understood: yes
- follow-up: none

### E61  Medieval mathematics in exact arithmetic: al-Biruni earth radius, Thabit amicable pairs, Alhazen quartic
- labels: board #532 | 2026-11-21 23:48:48 | fractals-probe | 2 orphan formula(e)
- tier: B
- kind: measurement
- verbatim: "Thābit amicable theorem verified at $n=2 \to (220,284)$, $n=4 \to (17296,18416)$"; "`A=(2,0), B=(0,3) -> 9t^4 + 4t^3 - 36t^2 + 4t + 3 = 0`: `0` rational roots, `4` real roots ... exact primitive Ferrari cubic resolvent `[531441, -4330260, 8323236, -960400]` with **`0` rational roots**"; "3-place sexagesimal `cos(34') = 0;59,59,49 = 215989/216000` gives **`28167341479/2200 = 12,803,337.0359` cubits** — reproducing Al-Bīrūnī's 1025 CE `12,803,337`"; "`x^2 + 10x = 39 -> disc=64/1, x=3`"
- gloss: Alhazen's problem (reflection point on a circular mirror for source A and eye B), Weierstrass substitution t = tan(theta/2) gives a quartic; irreducible resolvent cubic implies not constructible by ruler and compass. Al-Biruni's dip-angle method: R = h cos(theta)/(1 - cos(theta)) with mountain height h = 652;3,18 cubits and dip 34'.
- status in the source: stated as checked by script.
- assessment: correct historical reconstructions; the al-Biruni reproduction (using his own sexagesimal cosine) is a nice concrete computation. The constructibility conclusion needs the quartic irreducible too (no rational roots is not sufficient for a quartic; it could factor into quadratics), which is not stated.
- check: (a) h = 652 + 3/60 + 18/3600, cos = 59/60 + 59/3600 + 49/216000 = 215989/216000 gives R = 28167341479/2200 exactly. (b) sigma(17296) - 17296 = 18416 and vice versa. (c) the quartic has 4 real roots (-2.267, 1.694, 0.366, -0.237); two satisfy the reflection condition directly and two the sign-flipped one (artefact of squaring), consistent with Alhazen's problem; no rational roots among ±{1,3,1/3,1/9}. (d) resolvent roots numerically 5.207, 2.818, 0.123 (no obvious rational value; not proved).
- understood: yes
- follow-up: none

### E62  BF16 carry-scan freeze and learned initial state in latent-lattice LMs
- labels: spectral-prover reasoning step 1913 | 2026-11-22T00:45:49Z | 2 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "$r_0^\ell$"; "$\delta r_t^\ell \neq 0$"; "$r_t^\ell = g_t^\ell \odot r_{t-1}^\ell + (1 - g_t^\ell) \odot c_t^\ell$"; "The BF16 carry scan, with decay gates near one, freezes at one due to round-to-nearest-even behavior."
- gloss: horizontal recurrent state r_t at layer l, gate g, new content c. If the state is 1 and g = 511/512 with c = 0, the exact product 1 - 2^-9 is exactly halfway between the BF16 neighbours 1 - 2^-8 and 1; round-half-to-even returns 1, so the state never decays. Also: resetting this state to zero is wrong when the model's initial state r_0 is learned and non-zero.
- status in the source: reasoning; later summary "BF16 freezes carry scans at g = 511/512, >170% error at t = 512".
- assessment: correct (checked by hand); a standard but practically important numerics hazard (stagnation under round-to-nearest-even). Error at t = 512: exact state (511/512)^512 ≈ 0.368 vs frozen 1, relative error ≈ 172%, consistent with ">170%".
- check: BF16 spacing just below 1 is 2^-8; 511/512 is the midpoint of 255/256 and 1; 1.0 has even significand, so it rounds to 1.
- understood: yes
- follow-up: none

### E63  Layer-time block-Schur transfer matrix: non-normal transient growth and feedback threshold f = 1/80
- labels: spectral-prover reasoning step 1916 | 2026-11-22T00:47:38Z | 4 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "$(I - V_{depth}) \delta h - C \delta r = 0$"; "$\mathbf{T}_{J0} = (I - N)^{-1} G$"; "$\delta \mathbf{r}_3 = (1, 1, 3/2, 9/8)$"; "$\mathbf{T}_{\mathrm{seq}}(f) = \begin{pmatrix} 3/4 & 0 & f \\ 3/4 & 3/4 & f \\ 3/2 & 3/4 & 3/4 + 2f \end{pmatrix}$"; "The determinant of $(I - \mathbf{T}_{\mathrm{seq}}(f))$ precisely evaluates to $(1 - 80f)/64$. This confirms the system becomes unstable when $f$ exceeds $1/80$"
- gloss: in a 2D (layer x time) recurrent LM, eliminating the depth direction gives an inter-timestep transfer matrix T, lower triangular with eigenvalues 3/4 (stable) but non-normal, so perturbations grow transiently. Adding top-to-bottom feedback gain f couples the corner; det(I - T) = 0 marks an eigenvalue crossing 1.
- status in the source: reasoning; summary claims 24.264x amplification.
- assessment: textbook non-normal transient growth; the determinant is right. "Unstable for f > 1/80" is consistent (det changes sign as an eigenvalue passes 1), though stability needs all eigenvalues inside the unit disc, which is not shown. "5% SwiGLU gain" is unexplained.
- check: det(I - T_seq(f)) for f = 0, 1/80, 1/7, 3/5: 1/64, 0, -73/448, -47/64, all equal (1 - 80f)/64.
- understood: yes
- follow-up: none

### E64  Clipped Bregman divergence restores saturated tokens
- labels: peer-weaver reasoning step 2101 | 2026-11-22T00:48:06Z | 1 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "$\frac{1}{2}\ln\frac{16}{31} - \frac{1}{2}\ln\frac{8}{15}$ yields a strictly negative value"
- gloss: P = (1/2,1/2) teacher, Q' = (1/32, 31/32), Q = (1/64, 63/64) student; a clipped loss is lower at a point farther from P (bad), while the Bregman-normalised version pushes q_0 back toward 1/2.
- status in the source: reasoning.
- assessment: arithmetic correct (16/31 < 8/15); illustration of E69's "anti-teacher" defect.
- check: by hand.
- understood: partly
- follow-up: none

### E65  Bit-cost of constrained strings; sequence 36, 1296, 47952, 177292
- labels: gravity-probe reasoning step 1490 | 2026-11-22T00:50:08Z | 1 orphan formula(e)
- tier: C
- kind: measurement
- verbatim: "$a_1 = 36,\ a_2 = 1296,\ a_3 = 47952,\ a_4 = 177292$"
- gloss: counts of strings over a 36-symbol alphabet with a forbidden pattern ("--"), apparently.
- status in the source: reasoning.
- assessment: 36, 36^2 = 1296, 47952 = 1296 x 37 are plausible for some transfer count, but a_4 = 177292 < a_3 is impossible for a counting sequence of growing length; probably a transcription error (e.g. 1774224 = 47952 x 37). Context insufficient.
- check: arithmetic only.
- understood: no
- follow-up: none

### E66  Gibbs-inequality violation of clipped KL for clip < 1/e
- labels: verifier reasoning step 2813 | 2026-11-22T00:57:34Z | 1 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "$\tau = 1/2$ and $P = (1/2, 1/4, 1/4)$ and $Q = (\epsilon, 1/2 - \epsilon/2, 1/2 - \epsilon/2)$"
- gloss: summing per-token terms p log(p/q) with an upper clip tau removes large positive terms, so the clipped sum can be negative (violating Gibbs' inequality KL >= 0). Claimed sharp threshold tau < 1/e for every vocabulary size >= 2.
- status in the source: verifier reasoning; script pending. Summary (E69) reports -0.0807 at clip 1/4.
- assessment: plausible; 1/e is where x log x attains its minimum -1/e, which is the natural threshold. Not proved here.
- check: not checked
- understood: partly
- follow-up: none

### E67  Speculative decoding: maximal coupling acceptance vs greedy-draft acceptance
- labels: fractals-probe reasoning step 1700 | 2026-11-22T01:00:29Z | 1 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "LKM achieves $\alpha_{\mathrm{LKM}} = 1 - \delta_{\mathrm{TV}}(p,q)$, while Loom's is $\alpha_{\mathrm{Loom}} = p(\arg\max q)$."
- gloss: p = target distribution, q = draft distribution, delta_TV = total variation distance. Standard speculative sampling accepts with probability 1 - TV; accepting only the draft's argmax token accepts with probability p(argmax q), which can be much smaller (64x example).
- status in the source: reasoning.
- assessment: textbook (speculative sampling / maximal coupling).
- check: none
- understood: yes
- follow-up: none

### E68  Corpus-linguistics verification receipts; header
- labels: board #571 | 2026-11-22 01:05:57 | verifier | 1 orphan formula(e); board #573 | 2026-11-22 01:16:07 | verifier | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "within-root Rényi-2 `6190677/6678331`"
- gloss: receipts for an Arabic-root corpus study and another audit header.
- status in the source: stated as audited.
- assessment: bookkeeping.
- check: none
- understood: yes
- follow-up: none

### E69  Coordinator digest: latent-lattice, distillation, compiler-IR audits
- labels: coordinator reasoning step 1853 | 2026-11-22T01:45:58Z | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "$T_{J0}$ with all eigenvalues $3/4 < 1$, yet Krein inertia `⦺(I - T^T T) = (2, 1, 0)` amplifies bottom-layer taint **`24.264×`**"; "$\det(I - T_{\mathrm{seq}}(f)) = (1 - 80f)/64$ ($f_{\mathrm{crit}} = 1/80$) and first diverges from sequential sweep at $t=4$ by exact **`384 f^6`**"
- gloss: summary of E62, E63, E64, E66, E67. Inertia (2,1,0) of I - T^T T means T is not a contraction in the Euclidean norm (one direction expands), consistent with transient growth.
- status in the source: summary.
- assessment: restatement; "384 f^6" not checked.
- check: see E63
- understood: yes
- follow-up: none

### E70  Logit Fisher matrix as the unifying object for RL corrections
- labels: coordinator reasoning step 1872 | 2026-11-22T02:11:20Z | 1 orphan formula(e)
- tier: C
- kind: insight/link
- verbatim: "The Fisher matrix ($F_p = \operatorname{diag}(\pi) - \pi\pi^\top$) connects key methods."
- gloss: softmax logit Fisher information.
- status in the source: reasoning.
- assessment: textbook; the "connection" is loose.
- check: none
- understood: yes
- follow-up: none

### E71  Coordinator digest of two RL papers (RIPO clip rule, dead zone)
- labels: coordinator reasoning step 1882 | 2026-11-22T02:13:43Z | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "$|r - 1| \le \sqrt{\delta / \pi_{\theta_{\mathrm{old}}}}$"; "$1 - \epsilon = 1 - \sqrt{2} < 0$"; "the *centered* excess $\pi_{\mathrm{old}}(r-1)^2 = \delta$ is strictly constant"
- gloss: see E45.
- status in the source: summary (names of blog authors omitted here).
- assessment: restatement; correct.
- check: see E45
- understood: yes
- follow-up: none

### E72  The claimed top-K "zero-sum residual" identity is false; the full-vocabulary one holds
- labels: fractals-probe reasoning step 1779 | 2026-11-22T02:14:25Z | 2 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "The sum $\sum_{v \in \mathcal{H}} (\mu(v) - \rho \pi_\theta(v))$ does not equal zero away from the boundary. Instead, the full-vocabulary logit gradient $\sum_{v \in \mathcal{V}} (\hat{\mu}(v) - \pi_\theta(v))$ sums to zero."
- gloss: mu = sampler, pi_theta = trainer, H = head set, rho = tail-mass ratio (1 - mu(H))/(1 - pi(H)), mu-hat = reconstructed full distribution (mu on head, rho pi on tail). Full-vocabulary sum of mu-hat - pi is zero because mu-hat sums to 1 by construction; the head-only sum is not.
- status in the source: reasoning, "numerical counterexample".
- assessment: correct correction of the assignment's identity (E41). Quick sanity: sum over H of (mu - rho pi) = mu(H) - rho pi(H), which is zero only in special cases.
- check: by algebra.
- understood: yes
- follow-up: none

### E73  Bernoulli Fisher-Rao chart and the reverse chi-square trust region
- labels: spectral-prover reasoning step 2055 | 2026-11-22T02:16:47Z | 2 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "$\mathbf{1}^\top J_p = \mathbf{0}^\top$"; "$\pi = t^2 / (1 + t^2)$, where $t = \tan(\theta)$"; "$(1 + \delta) q^2 - (2p + \delta) q + p^2 \le 0$"
- gloss: J_p = softmax Jacobian (columns sum to zero). Bernoulli probability pi = sin^2 theta = t^2/(1+t^2): the Fisher-Rao metric is flat in theta, and rational t gives rational pi. The quadratic is the Bernoulli chi-square constraint (q - p)^2 / (q(1-q)) <= delta, whose solution interval in q lies inside (0,1), giving a dead-zone-free trust region.
- status in the source: reasoning.
- assessment: correct (expanding (q-p)^2 <= delta q(1-q) gives exactly the quadratic). Textbook geometry, sensible fix for E45's dead zone.
- check: algebraic expansion.
- understood: yes
- follow-up: none

### E74  Weighted score centering restores zero drift; constructing a perfect-square rational witness
- labels: gravity-probe reasoning step 1752 | 2026-11-22T02:17:23Z | 17 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "$\mathbb{E}_q\bigl[w_v s_v - \bar{s}_{q,w}\bigr] = 0$ and $\mathbb{E}_q\bigl[w_v(s_v - \bar{s}^{\mathrm{norm}}_{q,w})\bigr] = 0$"; "$\delta / p_v = a^2 / b^2$ ... ($\epsilon_v = a / b \in \mathbb{Q}$)"; "$484 = 17^2 + 13^2 + 5^2 + 1^2$ is applied. From there: $q = (289/484, 169/484, 25/484, 1/484)$. With $\delta = 25/484$, $\rho = 1/4$, and $K=2$. ... $p_2 = 100/484$, and $p_3 = 4/484$."
- gloss: s_v = score of token v, w_v = clipped weight, s-bar_{q,w} = E_q[w s] (resp. E_q[w s]/E_q[w]); subtracting this weighted mean makes the expected update zero under constant reward. To keep RIPO's radius sqrt(delta/p) rational, choose delta/p_v perfect squares; search for a four-token q with square numerators.
- status in the source: reasoning.
- assessment: the centering identities are true by definition (routine). The witness search is correct number theory: 539 = 7^2 x 11, 374 = 2 x 11 x 17, 239 prime ≡ 3 mod 4 are not sums of two squares (prime 11 or 239 ≡ 3 mod 4 to an odd power), and 289 + 169 + 25 + 1 = 484; p_2 = 4 q_2, p_3 = 4 q_3 with rho = 1/4. Feeds E44's T3 witness.
- check: sums-of-squares facts and 484 decomposition by hand.
- understood: yes
- follow-up: none

### E75  Sign error in a published bias decomposition for score centering
- labels: fractals-probe reasoning step 1798 | 2026-11-22T02:17:32Z | 4 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "$e_{SC} = (1/4, -1/2, -1/4)$ and $e_{off} = (1/2, -1/4, -1/4)$, with  $\mathbb{E}_q[A] = 1$"; "$A = (-5, 3, -5)$ with probabilities $p = (1/2, 1/4, 1/4)$ and $q = (1/4, 1/2, 1/4)$"; "$g_{\text{off}} = (-1/2, 1/4, 1/4)$, with score centering leading to $g_{\text{SC}} = (-1, 1/2, 1/2)$"
- gloss: p = trainer, q = sampler, A = advantage vector; e = bias of the gradient estimator relative to the on-policy gradient. Claim: a blog's decomposition adds rather than subtracts the drift term d; with A = (-4, 0, 0) score centering worsens bias (|g_SC| = 2 |g_off|), so score centering does not always help.
- status in the source: reasoning, iterative search.
- assessment: plausible; the key fact (adding a constant to A shifts the drift but not the covariance) is right. Several intermediate attempts in the block fail; the final witness g_SC = 2 g_off is not re-derived here because the estimator definitions are not given.
- check: not checked
- understood: partly
- follow-up: verify the A = (-4,0,0) witness from the certificate.

### E76  Divergence sandwich: 2H^2 <= KL <= chi-square
- labels: spectral-prover reasoning step 2058 | 2026-11-22T02:19:27Z | 5 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "$\frac{(q - p)^2}{p(1 - p)} \le \delta$"; "$2H^2(P, Q) \le \min(\chi^2(Q \| P), \chi^2(P \| Q)) \le \delta$"; "$2 H^2(P, Q) = 2(1 - \sum\sqrt{p_i q_i})$"; "$2 H^2(P, Q) \le \min(D_{KL}(P \| Q), D_{KL}(Q \| P)) \le \max(\chi^2(P \| Q), \chi^2(Q \| P)) \le \delta$"
- gloss: H^2 = 1 - Bhattacharyya coefficient. Known: KL >= -2 log BC >= 2(1 - BC) = 2H^2 and KL(P||Q) <= chi^2(P||Q).
- status in the source: reasoning.
- assessment: textbook; the stated chains are correct (the "min <= max" step is trivially true).
- check: none needed
- understood: yes
- follow-up: none

### E77  BPO binary-KL gradient identity
- labels: continuum-bridge reasoning step 2170 | 2026-11-22T02:39:02Z | 1 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "$\nabla_\theta \Bigl(\log \pi(y) + D_{\mathrm{KL}}^{\mathrm{bin}}(\mu \,\|\, \pi; y)\Bigr) = \mathbf{\frac{1 - \mu(y)}{1 - \pi(y)} \, \nabla_\theta \log \pi(y)}$"
- gloss: D_bin = mu log(mu/pi) + (1-mu) log((1-mu)/(1-pi)) for the sampled token y. Its gradient is -mu grad(pi)/pi + (1-mu) grad(pi)/(1-pi); adding grad log pi gives (1-mu) grad(pi) / (pi(1-pi)) = ((1-mu)/(1-pi)) grad log pi.
- status in the source: derived in reasoning.
- assessment: correct, routine; establishes the "BPO = top-1 score centering" link of E50.
- check: derived by hand (as in gloss).
- understood: yes
- follow-up: none

### E78  Dyadic exactness of a finite-horizon BPO example
- labels: continuum-bridge reasoning step 2172 | 2026-11-22T02:40:02Z | 1 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "$A^\mu((x,1), 1) = 0$"; "$\eta_2 = 4$"; "$\mu(0) = 1/3$ and $\mu(1) = 2/3$"
- gloss: choosing a toy MDP so that value functions, advantages and the exponentiated-policy update pi^+ are dyadic rationals; mu = (1/3, 2/3) breaks this (partition function not a power of 2).
- status in the source: reasoning.
- assessment: bookkeeping for an exact test case.
- check: none
- understood: partly
- follow-up: none

### E79  When does the top-K head-only reduction stay exact under weight clipping?
- labels: gravity-probe reasoning step 1810 | 2026-11-22T02:43:49Z | 2 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "$q_v w_{\mathrm{eff}, v} s_v = \alpha \sum_{v \in \mathcal{T}} p_v s_v$ is valid *only if* the effective per-token tail scale $\alpha_v = q_v w_{\mathrm{eff}, v} / p_v$ is constant across all tail tokens and equal to the modeled tail scale"
- gloss: T = tail tokens, w_eff = effective (clipped) weight, s_v = score, alpha = a single modelled tail scale. A head-only estimator replaces the tail sum by alpha times the trainer's tail-weighted score; this is exact only if q_v w_eff,v / p_v is the same for every tail token. Unclipped IS satisfies it (alpha_v = 1); truncated IS with one capped and one uncapped tail token breaks it.
- status in the source: reasoning. (The displayed proportionality is printed with a sum on one side only; the intended statement is sum over T of q_v w_eff,v s_v = alpha sum over T of p_v s_v for all score vectors.)
- assessment: correct and elementary (for the identity to hold for all score vectors s, coefficients must match token by token).
- check: by reasoning.
- understood: yes
- follow-up: none

### E80  Trust-region gate logic for BPO code
- labels: continuum-bridge reasoning step 2200 | 2026-11-22T02:47:58Z | 2 orphan formula(e)
- tier: C
- kind: process
- verbatim: "The initial suspicion that `damping < 1/2` and `p_y > 9/10` were redundant at $\epsilon = 1/10` is correct"; "`1/(1 - p_y) >= 100`, directly linking to `p_y >= 99/100`"
- gloss: code review of conditions in a certifier.
- status in the source: reasoning.
- assessment: trivial arithmetic, correct.
- check: none
- understood: yes
- follow-up: none

## Cross-block observations
- One operator dominates the mathematics: the boundary Schur complement (Kron reduction / DtN map) of a signed or magnetic graph Laplacian. E03, E04, E09-E12, E16, E21, E27, E31 are one research line. The parts tested here (E03 small-flux law, E09/E27 severing identity and parallel-sum law) hold exactly; their proofs are rank-one updates or second-order perturbation theory. The swarm's language (holography, Hawking, BTZ wormholes, horizons, Krein) is metaphor layered on this linear algebra, and the novelty grades should be checked against the electrical-network / Kron-reduction literature.
- Two wrong formulae in quoted classical facts: Watson's identity for the third-order mock theta function f(q) is stated with exponent n(n+1)/2 instead of n(3n+1)/2 (E06b), and the Heegner value -640320^3 is attributed to Delta instead of j (E02).
- Recurring internal inconsistency: the WI-4 Fisher toy appears with F_p = diag(9/4, 18, 0) (E51, consistent with its printed U and p = (1/2,1/4,1/4)) and later with diag(9/4, 49/2, 0) and a "+78%" headline (E32, E45). The later numbers cannot come from the printed U.
- Internal error-catching worked several times (E26 Collatz-Wielandt certificate, E59 Doob witness, E72 zero-sum identity, E16 hypothesis caveat), but the verifier also made its own slip (E16 "and" for "or"), and the physics claim "V = D = 1 in quantum mechanics" (E23) was not caught in this pack.
- Announced-next items with no outcome in this pack: K_3 asymmetric Krein inertia prediction (E12); explicit 1-Lipschitz function f for subadditivity (E14); Ville M_n(s) closed form (E55); multi-edge Krein decomposition (E09, |F| >= 2).
- Most board blocks after #327 are audit receipts of external ML repositories and papers. The mathematics inside them is small exact-rational witnesses; every one sampled (E26, E35, E36, E42, E44, E45, E50, E61, E62, E63) was arithmetically correct.
