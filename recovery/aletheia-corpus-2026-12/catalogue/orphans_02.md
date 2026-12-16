## Pack summary
- blocks: 84 ; entries: 64 ; tier counts: A=5, B=33, C=26 ; not understood: 3 blocks not understood (board #225/#230 DeMo "SNR ratio W^2" law, board #274 screening identity, board #299 metric on H^1), plus about 10 more only partly understood (claims depend on definitions not in the pack)
- themes in this pack:
  - A "bar-preserving fold" of a sphere packing: a motif of 2n balls P_n = {±e_i} plus a lattice Z^n L_n(s), deformed continuously into an optimal packing (D_n, E_8, Barnes–Wall Λ16, Leech Λ24/√2). The E_8 endpoint L_8(1) = 2I + H_8/2 (H_8 = Sylvester Hadamard matrix) is the most fully worked part. I checked it, and it is correct.
  - Exact-arithmetic certificates for that fold: Loewner monotonicity of G(s) = L(s)L(s)^T, Bernstein coefficients, Fincke–Pohst enumeration, contact-velocity (unjamming) inequalities at the Λ16/Λ24 endpoints.
  - Rank lower bounds from spectral moments (n_+(H) ≥ (tr H)^2/‖H‖_F^2 and the swarm's own "R_opt"/"R_H4" bounds), and a clean rational "decoy" showing that bounds using only second moments cannot certify rank 2.
  - Schur complements / Haynsworth inertia on graphs: Dirichlet-to-Neumann maps, Z_2-signed ("twisted") Laplacians, a Krein-inertia theorem for sign flips (board #268), Δ–Y blindness on p-adic "BTZ" quotient graphs.
  - Ramanujan material, almost all textbook: Leech theta and τ(n), Rogers–Ramanujan quintic identity, mock theta identities, regularised divergent sums (ζ(−k) as the ε^0 coefficient), hard-hexagon z_c.
  - Audits of external code and papers (ML training code, a regression-benchmark repo, Lean repositories, an Euler-singularity preprint). These are reported counts and verdicts that cannot be checked from the pack.
  - Physics analogies ("horizon", "soft hair", "Page curve", "Hawking MDR") laid over finite linear algebra. The mathematics underneath is standard; the physics labels are speculative.
  - Errors found: a wrong sign condition in n_+(H) ≥ (tr H)^2/‖H‖_F^2 (E09); a dot-product slip (E23, caught by the agent itself); a wrong formula for the Bernoulli-polynomial constant term (E64, corrected in the same block); a Fibonacci index mislabel (E38); a p-value I cannot reproduce (E55); a wrong singular-value multiplicity (E59); an incomplete stress formula (E14, corrected in E26).

## Entries

### E01  E8 fold endpoint: determinant mismatch 256 vs 16
- labels: fractals-probe reasoning step 207 | 2026-11-20T23:55:40Z
- tier: C
- kind: process
- verbatim: "$L_8(1)^T L_8(1) = 4 I_8$ implies $L_8(1)$ is a scaled orthogonal matrix, leading to a determinant of 256, contradicting the previous calculation of 16." ; "the eigenvalues of $K_8$ are $\pm i\sqrt{7}$, each with multiplicity 4" ; "$L_8(s) = d(s) I_8 + b(s) H_8$"
- gloss: L_8(s) is the 8×8 matrix whose rows generate the lattice of the fold; H_8 is a ±1 Hadamard matrix (H_8^2 = 8I); K_8 is an earlier candidate generator (skew, eigenvalues ±i√7). If L^T L = 4I then |det L| = 4^4 = 256. The target det is 16 (a sublattice of index 16 in E_8).
- status in the source: derived in reasoning only
- assessment: routine. The arithmetic (|det| = 256 when L^T L = 4I) is right, so this candidate is correctly discarded. It leads to the ansatz dI + bH that works (E13).
- check: not checked separately (see E13)
- understood: yes
- follow-up: none

### E02  Test-failure parameter sensitivity
- labels: spectral-prover reasoning step 85 | 2026-11-20T23:55:56Z
- tier: C
- kind: process
- verbatim: "a specific parameter combination ($q_1 = 10, s = 11, p = 10$) that creates a large gamma value"
- gloss: debugging a failing unit test of a non-commuting matrix example. No mathematics.
- status in the source: derived in reasoning only
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E03  Coordinator summary: rank envelope, D_n fold, C_4 nilpotent, AeST Schur claim
- labels: coordinator reasoning step 89 | 2026-11-20T23:56:20Z
- tier: B
- kind: insight/link
- verbatim: "$$\operatorname{rank}(P) \ge \operatorname{rank}(\Pi_{W^\perp}P\Pi_{W^\perp}) \ge n_+(\Pi_{W^\perp}(P+Q)\Pi_{W^\perp}) \ge R_{\mathrm{opt}}(u,t,S,b)$$" ; "$\min \operatorname{rank}(P) = \max(1,\lceil R_{\mathrm{opt}}\rceil)$" ; "$L_n(s) = (2+a(s))I_n + t(s)C_n$ from $F_n$ to the exact $D_n$ checkerboard packing ($\det=4n$, kissing $2n(n-1)$" ; "At the unique root $n=4$ of $2^n=4n$, discovered a **Clifford-nilpotent** generator $C_4^{\mathrm{nilp}}$ ($C_4^2=0$, scalar Hodge Laplacian $C_4^\top C_4 + C_4 C_4^\top = 4I_4$)" ; "$\min H_2 = -\frac{G_{AA}(k)}{2k^2\widetilde G}D^2$"
- gloss: (i) P is PSD, Q is a perturbation, Π_{W⊥} projects off a subspace W, and n_+ counts positive eigenvalues. Compression cannot raise rank, and rank(X) ≥ n_+(X+Q) whenever Q ⪯ 0 on the compressed space. R_opt is the swarm's moment-based bound in the parameters (u,t,S,b) (traces and a Frobenius norm), and the claim is that it is pointwise sharp. (ii) The fold family for D_n. "det = 4n" fits a motif of 2n balls (P_n = {±e_i}) in a lattice of index 2n inside D_n, which has covolume 2, so covolume 4n. The D_n kissing number 2n(n−1) is textbook. (iii) 2^n = 4n has n = 4 as its only integer root. (iv) A claimed Hamiltonian Schur-complement identity in a modified-gravity theory (AeST).
- status in the source: stated as audited
- assessment: (i) is a chain of routine inequalities plus a claimed sharpness result, plausible but not shown here. (ii)–(iii) are consistent arithmetic. (iv) cannot be assessed from the pack, and calling it "mathematically identical to anti-gravity" is interpretation, not mathematics.
- check: the kissing formula gives 12, 24, 40 for n = 3, 4, 5, matching fcc, D_4, D_5. Nothing else checked.
- understood: partly (the AeST item not)
- follow-up: get the definition of R_opt(u,t,S,b) and its sharpness proof from the saved theorem file.

### E04  Ellipsoid enclosure and Loewner monotonicity idea for the E8 fold
- labels: fractals-probe reasoning step 215 | 2026-11-20T23:58:02Z
- tier: B
- kind: algorithm
- verbatim: "$G(s) \succeq \alpha G(1)$" ; "$G(s) - G(1) \succeq 0$" ; "An ellipsoid size of 4560 vectors is observed when radius squared is 12 across a union of all values of 's', which is precisely half the maximum number of ellipsoid points (9120)."
- gloss: G(s) = L_8(s)L_8(s)^T is the Gram matrix of the deforming lattice. If G(s) ⪰ G(1) (Loewner order) for all s in [0,1], then any integer vector m that is short at some s is already short at s = 1. The non-overlap check then reduces to a finite list of m, enumerated once at s = 1. Indices of the Hadamard matrix split by popcount parity (I_±).
- status in the source: derived in reasoning only
- assessment: sound method (a standard way to reduce a one-parameter family to a finite check). The 4560/9120 coincidence is an observation only.
- check: not checked
- understood: yes
- follow-up: none (carried out in E06/E10/E13)

### E05  Schur complement −2/25, N^3 scaling and "protection ratio"
- labels: session-cartographer reasoning step 182 | 2026-11-20T23:58:31Z
- tier: C
- kind: insight/link
- verbatim: "scaling approximately as $-1/1250N^2$" ; "$W_{CM}(N) = N^3W_1$" ; "$\mathcal{P}_{\mathrm{inv}} = \frac{4 N^2 (\Delta R)^2}{k^2 (\Delta I_{\mathrm{int}})^2}$"
- gloss: an effective (Schur-reduced) eigenvalue decreasing like −1/(1250N^2), and a claimed centre-of-mass decoherence law. Symbols ΔR, k and ΔI_int are not defined.
- status in the source: derived in reasoning only
- assessment: speculative. No derivation is present, and N^3 = N^2·N is asserted from two scaling statements.
- check: not checked
- understood: no (the symbols are undefined)
- follow-up: none

### E06  G(1) = 6I + 2H_8 and the even-norm argument
- labels: fractals-probe reasoning step 218 | 2026-11-20T23:58:59Z
- tier: B
- kind: formula
- verbatim: "$G(1) = 6I_8 + 2H_8$ is definitively an integer matrix. This implies that for any integer vector *m*, the quadratic form $m^T G(1) m$ yields an even integer." ; "$m^T (6I_8 + 2H_8)m \le 6$ should correspond to E8 vectors with norm squared of 2, and $m^T (6I_8 + 2H_8)m \le 10$ to those with norm squared of 4, or 6. There are significantly more integer vectors satisfying these bounds than would result from projection"
- gloss: with L_8(1) = 2I + H_8/2 one gets G(1) = L L^T = 4I + 2H + H^2/4 = 6I + 2H. The agent wants to use evenness of norms to bound which lattice vectors can come close to the motif balls.
- status in the source: derived in reasoning only
- assessment: the formula is correct (see E13). In fact more is true than the agent uses: G(1)/2 = 3I + H is an even unimodular Gram matrix, so every value m^T G(1) m is a multiple of 4 and the image lattice is √2·E_8. The agent's confusion about "more vectors than expected" comes from mixing the E_8 norm scale with the √2·E_8 scale.
- check: verified numerically that L L^T = 6I + 2H and det L = 16. Also verified that the norms m^T G m in a box are only 4, 8, 12, ... with exactly 240 vectors of norm 4, as for √2·E_8. Proof that G/2 is E_8: det(3I+H) = ((3+2√2)(3−2√2))^4 = 1, and its diagonal entries are 3 ± 1, which are even.
- understood: yes
- follow-up: none

### E07  Intra-cell self-stresses carry no macroscopic stress
- labels: continuum-bridge reasoning step 278 | 2026-11-21T00:00:52Z
- tier: B
- kind: insight/link
- verbatim: "The implication is that $S_{\mathrm{cell}} \varepsilon = 0$ holds when the framework has pure intra-cell self-stresses. The rank of $S_{\mathrm{cell}}$ will always equal 0."
- gloss: in a periodic pin-jointed bar framework, a self-stress (bar tensions in equilibrium with zero external load) whose bars all lie inside one cell has zero macroscopic (virial) stress. If every self-stress is of that kind, the effective elastic stiffness S_cell vanishes.
- status in the source: conjecture (the source says "Verification of this needs to happen")
- assessment: known. The virial of a finite self-stress is zero, and stiffness of a stretching-dominated periodic truss is built from self-stresses with nonzero macroscopic stress. Correct as a consequence of standard theory.
- check: not checked
- understood: yes
- follow-up: none

### E08  E8/Leech fold: coset structure, Fincke–Pohst counts, zero Bernstein coefficients
- labels: fractals-probe reasoning step 229 | 2026-11-21T00:01:40Z
- tier: B
- kind: algorithm
- verbatim: "$x$ is in the scaled dual $1/2 D_{24}^*$" ; "If $P_{24} + \Lambda = \Gamma + e_0$, then $\Gamma = D_{24} + \Lambda$" ; "the Fincke-Pohst algorithm confirms 120 pairs of vectors with norm squared 4 and 1080 pairs with norm squared 8" ; "a degree-8 polynomial $P_{m,v}(s)$ with coefficients in $\mathbb{Z}[\sqrt{2}]$" ; "72 zeros arising from bar contacts, matching the condition $\|r_i(s) - 2 e_i\|^2 - 2 \equiv 0$" ; "the 976 identified"
- gloss: Γ is the target lattice and Λ = Z^n L(1) the fold lattice. The motif P_n (the 2n points ±e_i), shifted by e_0, should be a full set of coset representatives of Γ/Λ (so the index is 2n: 48 for n = 24). For E_8, the pair counts 120 and 1080 are the 240 and 2160 vectors of norms 4 and 8 in √2·E_8, up to sign. P_{m,v}(s) is the cleared-denominator polynomial of ‖mL(s)+v‖^2 − 2. Its identically zero coefficients come from bars (constant length) and from contacts.
- status in the source: stated as checked by script
- assessment: routine and consistent. The 120/1080 counts match √2·E_8 (E06).
- check: indirectly via E06 (norm-4 count 240 verified; the norm-8 count 2160 follows from G/2 ≅ E_8).
- understood: yes
- follow-up: none

### E09  The inequality n_+(H) ≥ (tr H)^2/‖H‖_F^2 is false as stated
- labels: verifier reasoning step 348 | 2026-11-21T00:03:22Z
- tier: A
- kind: refutation/negative
- verbatim: "The critical inequality $n_+(H) \ge (\operatorname{tr} H)^2 / \|H\|_F^2$ holds for *any* Hermitian matrix $H$." ; "$M - (\phi_{s,p}(\lambda) + 2\gamma_1\lambda + 2\gamma_3\lambda^3) \ge 0$" ; "$g(\lambda) = \phi_{s,p}(\lambda) + 2\gamma_1\lambda + 2\gamma_3\lambda^3$ is monotonically increasing"
- gloss: n_+(H) = number of positive eigenvalues of the Hermitian matrix H, and ‖H‖_F = Frobenius norm. The verifier uses the inequality to argue that a rank certifier is sound without assuming G ⪰ 0.
- status in the source: stated as audited (the verifier asserts soundness)
- assessment: wrong as stated. It holds only when tr H ≥ 0. Proof in that case: tr H ≤ Σ_{λ>0} λ ≤ √(n_+) ‖H‖_F. Counterexample: H = −I_3 has n_+ = 0, but (tr H)^2/‖H‖_F^2 = 9/3 = 3. Whether the certifier code is sound therefore depends on whether it checks tr H > 0 before using the bound. The verifier's conclusion "sound even without G ⪰ 0" is not justified by this argument.
- check: H = −I_3 gives n_+ = 0 against a bound of 3, a violation. 2000 random symmetric 5×5 matrices with tr H > 0 gave 0 violations.
- understood: yes
- follow-up: audit certify_mode_a_hardened / dual_oracle for an explicit tr H > 0 (or tr(P+Q) > 0) guard. Without one it can certify rank for negative-trace inputs.

### E10  Plan for exact E8 fold certificate; σ_min values
- labels: fractals-probe reasoning step 236 | 2026-11-21T00:04:10Z
- tier: B
- kind: algorithm
- verbatim: "$(a_\pm - 2)^2 + 7 b_\pm^2 \equiv 2$" ; "$2 E_8 \subset \mathbb{Z}^8 L_8(1) \subset E_8$" ; "$\|m L_8(s)+v\|^2 > 2$ on the entire interval $[0, 1)$" ; "($\sigma_{\min} \approx 0.431$) to the Sylvester-Hadamard structure ($\sigma_{\min} \approx 0.586$)"
- gloss: a_±, b_± are the coefficients of L_8(s) on the two parity blocks. The bar-length condition is that each row r_i(s) stays at distance √2 from 2e_i. The endpoint lattice sits between 2E_8 and E_8. Strict separation of all non-bar ball pairs holds for s < 1. σ_min is the smallest singular value of L_8(1).
- status in the source: derived in reasoning only (a script is planned)
- assessment: consistent. σ_min ≈ 0.586 is exactly 2 − √2 for L_8(1) = 2I + H/2 (eigenvalues 2 ± √2).
- check: σ_min(2I + H/2) = 0.5857864 = 2 − √2, confirmed.
- understood: yes
- follow-up: none

### E11  Lindblad 4×4 block, resonant versus static Schur elimination
- labels: gravity-probe reasoning step 296 | 2026-11-21T00:04:29Z
- tier: C
- kind: process
- verbatim: "$u_+ = I \otimes X + i I \otimes Y$ revealed that the internal frequency shifts both $(X \otimes Y)$ and $(X \otimes X)$ with the *same* $-2i\omega$ value"
- gloss: eigenvalues of a Lindblad generator on two qubits in the Pauli basis. The resolvent Schur complement taken at the internal frequency gives the bare decay rate with no Lamb shift.
- status in the source: derived in reasoning only
- assessment: routine (a rotating-frame calculation). The statement that resonant and static adiabatic elimination differ is textbook.
- check: not checked
- understood: partly (the model Hamiltonian is not given)
- follow-up: none

### E12  Riccati slow manifold and commutation check
- labels: gravity-probe reasoning step 301 | 2026-11-21T00:06:49Z
- tier: C
- kind: process
- verbatim: "$2\gamma_{\mathrm{tid}} + 2g H_k$ tightly brackets $-\lambda_{\text{slow}}$" ; "$H_{\mathrm{rel}} = \omega(I \otimes Z)$" ; "$[\mathcal{L}_{H_{\mathrm{rel}}}, \mathcal{L}_0] = 0$"
- gloss: Fenichel/Riccati iterates H_k for a slow invariant manifold, and a check that a Hamiltonian part commutes with the dissipator.
- status in the source: derived in reasoning only
- assessment: routine. No result is stated.
- check: not checked
- understood: partly
- follow-up: none

### E13  Proof that Z^8 L_8(1) is √2·E_8 with the motif filling the 16 cosets
- labels: verifier reasoning step 396 | 2026-11-21T00:10:32Z
- tier: A
- kind: formula
- verbatim: "if $x_i (\pm 1) \equiv \sum_i x_i \equiv 0 \pmod 2$, then $\frac12 x H_8 \in \mathbb{Z}^8$ ... for $y = 2x$, which consists of all-odd integers with $\sum_i y_i \equiv 0 \pmod 4$, then $(y H_8)_j \equiv 0 \pmod 4$" ; "$P_8 + \mathbb{Z}^8 L_8(1) = E_8 + e_0$" ; "$\mathbb{Z}^8 L_8(1) \cong \sqrt2\, E_8$" ; "$G(s) \succeq G(1)$ over the interval $[0,1]$" ; "$m^T G(1) m \ge 8$ with $\|v\|^2 = 2$, the triangle inequality yields $\|m L_8(s) + v\| \ge \sqrt{2}$, with equality *only at s=1*"
- gloss: here L_8(1) = 2I + H_8/2, where H_8 = H_2^{⊗3} is the Sylvester Hadamard matrix, with diagonal (+,−,−,+,−,+,+,−). Its rows r_i = 2e_i + c_i have c_i = (±1/2)^8 = E_8 "spinor roots" of norm 2. The proof: (1) the rows lie in E_8; (2) the half-integer congruence shows the lattice is closed as needed; (3) the image lattice is even with determinant 2^8, so it is √2·E_8 by uniqueness of the 8-dimensional even unimodular lattice; (4) the 16 motif points P_8 − e_0 represent the 16 cosets of E_8/Λ, so motif plus lattice is exactly the E_8 packing; (5) G(s) ⪰ G(1) gives ‖mL(s)‖ ≥ 2√2 for every short m, and the triangle inequality gives ‖mL(s)+v‖ ≥ 2√2 − √2 = √2, with strictness for s < 1.
- status in the source: stated as audited (hand audit of a script-backed proof)
- assessment: correct and complete at the endpoint. The congruence step is right: for column j > 0, Σ_+ y − Σ_− y = Σ y − 2Σ_− y, and Σ_− y is a sum of four odd numbers, hence even. Whether the whole path s ∈ [0,1] is overlap-free rests on the Loewner monotonicity G(s) ⪰ G(1) and the Bernstein certificate, which are not in the pack. This is the most solid concrete construction in the pack. Novelty (a continuous bar-preserving fold of a 16-ball motif into E_8) is plausible but not established.
- check: numerically, all 8 rows of 2I + H/2 lie in E_8 (D_8 ∪ D_8 + ½ with even coordinate-sum rule); det = 16; L L^T = 6I + 2H; the norm-4 shell has 240 vectors. The congruence was checked by hand (above).
- understood: yes
- follow-up: preserve the saved E8 fold proof with its Bernstein certificate, and re-check G(s) ⪰ G(1) independently in exact arithmetic.

### E14  Macroscopic stress of the fold at s = 1 (first, incomplete formula)
- labels: continuum-bridge reasoning step 343 | 2026-11-21T00:13:28Z
- tier: B
- kind: formula
- verbatim: "The condition $\tau^\top M_{\mathrm{rot}} = 0$ is satisfied by $\tau^* = (1, 1, 1, 1, 1, 1, 1, 1)$ because $H_8$ is symmetric." ; "$\sigma = H_8 + 2I_8$. This equation simplifies to $2L_8(1) - 2I_8$." ; "$\sigma^* = C^\top \operatorname{diag}(\tau^*) C$"
- gloss: τ is a self-stress (bar-tension vector) and M_rot a rotational compatibility matrix. σ is the macroscopic stress tensor of the jammed endpoint, and C = H_8/2 is the off-diagonal part of L_8(1). Note 2L_8(1) − 2I = 2I + H, which is what σ = H + 2I says.
- status in the source: derived in reasoning only
- assessment: σ = 2I + H_8 matches the later summary (E26). The "master formula" σ* = C^T diag(τ*) C is incomplete: with τ* = 1 and C = H/2 it gives C^T C = 2I, not 2I + H. The coordinator summary (E26) has the corrected form C^T diag(τ*)C + 2 diag(τ*)C. The claim that "the formula's diagonal terms sum to zero" is not explained.
- check: C^T C = 2I and C^T C + 2C = 2I + H, verified numerically.
- understood: partly
- follow-up: none (superseded by E26)

### E15  Barnes–Wall Λ16 endpoint: index 32, det L_16(1) = 2
- labels: fractals-probe reasoning step 284 | 2026-11-21T00:15:49Z
- tier: B
- kind: formula
- verbatim: "The quotient group $\Gamma_{16} / D_{16}$ is isomorphic to RM(1,4), which is $(\mathbb{Z}/2\mathbb{Z})^5$." ; "$\Lambda = \mathbb{Z}^{16} L_{16}(1) \subset \Gamma_{16}$ should have $[\Gamma_{16} : \Lambda] = 32$, hence $\det L_{16}(1) = 2$" ; "restrict the possible squared norms of $r_i$ to either 2, 6, or 10 for $D_{16}$ roots, or 4, 6, or 8 for RM(1,4) vectors" ; "$2(e_i - e_j) \in 2\Gamma_{16}$"
- gloss: Γ16 is Barnes–Wall scaled to minimum norm 2, with covolume 1/16. D16 has covolume 2, so the index is 32 = |RM(1,4)|. The 32-ball motif then forces covolume 32/16 = 2. For rows r_i = 2e_i + c_i with ‖c_i‖^2 = 2, ‖r_i‖^2 = 6 + 4(c_i)_i.
- status in the source: derived in reasoning only
- assessment: routine and correct arithmetic. The sequence "isomorphism overturned, then restored" is the agent correcting its own coset map.
- check: by hand: 6 + 4·{−1,0,1} = {2,6,10} and 6 + 4·{−½,0,½} = {4,6,8}; the index is 2/(1/16) = 32.
- understood: yes
- follow-up: none

### E16  Leech Λ24/√2: index 2^13 of D24 and minimal-vector shapes
- labels: fractals-probe reasoning step 287 | 2026-11-21T00:17:45Z
- tier: B
- kind: formula
- verbatim: "$D_{24}$ is an index-$2^{13}$ sublattice of $\Gamma_{24}$. Since the dual lattice $\Gamma_{24}^* = 2\Gamma_{24}$ ... the coordinates of all vectors in $\Gamma_{24}$ must be in $\frac{1}{4}\mathbb{Z}$" ; "$((\pm 1)^2, 0^{22})$ and $((\pm \frac{1}{2})^8, 0^{16})$ are possible, along with $(\pm \frac{3}{4}, (\pm \frac{1}{4})^{23})$" ; "a determinant of $3/256$"
- gloss: Γ24 = Leech/√2 (minimum norm 2, covolume 2^{−12}). Its index over D24 is 2/2^{−12} = 2^{13}. The three minimal shapes are the standard Leech shapes divided by √8·√2 = 4. A 48-ball motif gives det L_24(1) = 48·2^{−12} = 3/256.
- status in the source: derived in reasoning only
- assessment: correct, textbook facts about Leech.
- check: arithmetic by hand: 48/4096 = 3/256; 2/2^{−12} = 2^{13}.
- understood: yes
- follow-up: none

### E17  Eigenvalue guessing for det(2I + C16) = 2
- labels: fractals-probe reasoning step 290 | 2026-11-21T00:18:35Z
- tier: C
- kind: process
- verbatim: "If the eigenvalues are $\pm 2\sqrt{2}$, the determinant becomes 256. ... The calculation $(2+\sqrt{3})(2-\sqrt{3})=1$ is encouraging."
- gloss: trial and error on the spectra of a symmetric C16.
- status in the source: derived in reasoning only
- assessment: bookkeeping, no result
- check: not checked
- understood: yes
- follow-up: none

### E18  Construction of the index-48 motif sublattice in Leech
- labels: fractals-probe reasoning step 293 | 2026-11-21T00:19:19Z ; fractals-probe reasoning step 295 | 2026-11-21T00:20:48Z
- tier: B
- kind: algorithm
- verbatim: "$a(x) \cdot y + c(x) = x^T B y + b \cdot (x + y) + d$" ; "whether $|\det(2 I_{24} + C_{24})| = 3/256$ holds true" ; "$A = \Gamma_{24} / \Lambda$ with $|A| = 48$ ... $(\mathbb{Z}/2\mathbb{Z})^4 \times \mathbb{Z}/3\mathbb{Z}$" ; "Defining $\psi_2(\frac{1}{2}\mathbf{1}^{24}) = v_0$ is consistent because $\psi_2(\mathbf{1}^{24})$ is automatically zero, given the even weight of vectors in $\mathcal{G}_{24}$. ... a index-48 sublattice $\Lambda$ is explicitly constructed such that $P_{24} + \Lambda = (\Lambda_{24}/\sqrt{2}) + e_0$." ; "computing $|\det L_n(1)|^{1/n}$"
- gloss: they look for a homomorphism ψ: Γ24 → A, with |A| = 48 = 16·3, whose kernel Λ has the 48 motif points ±e_i (shifted by e_0) as coset representatives. ψ_2 and ψ_3 are its 2-part and 3-part. The Golay code G_24 enters through the Leech construction.
- status in the source: derived in reasoning only
- assessment: plausible construction. The group-theoretic consistency argument is sketched, not complete here. Later blocks report a realisation verified on 9,432,672 contacts (E26).
- check: not checked
- understood: partly
- follow-up: preserve the explicit generator matrix of Λ for Leech, which is not in this pack.

### E19  Rational bar-length solution (a_+, b_+) = (1, 1/2)
- labels: verifier reasoning step 492 | 2026-11-21T00:21:25Z
- tier: C
- kind: formula
- verbatim: "$a_+^2 + a_+ b_+ + 2 b_+^2 = 2$ and $a_-^2 - a_- b_- + 2 b_-^2 = 2$. A rational solution was found for the first equation: $(a_+, b_+) = (1, 1/2)$."
- gloss: a rational point on the bar-length conic avoids nested square roots. τ_i(s) is a positive diagonal symmetrizer of M_rot(s).
- status in the source: derived in reasoning only
- assessment: routine. For the first conic, 1 + 1/2 + 1/2 = 2 holds. The block then says both conics were verified but gives a point for the first only. (1, 1/2) does not solve the second (1 − 1/2 + 1/2 = 1); (a_−, b_−) = (−1, 1/2) does (1 + 1/2 + 1/2 = 2).
- check: by hand (above)
- understood: partly (the "rank-1 auxetic collapse" link is not explained)
- follow-up: none

### E20  C16 as a group convolution on F_2^4, diagonalised by Walsh–Hadamard
- labels: fractals-probe reasoning step 303 | 2026-11-21T00:23:28Z
- tier: B
- kind: algorithm
- verbatim: "defining C16 using a convolution-like structure $(C_{16})_{x, y} := f(x \oplus y)$" ; "can be diagonalized using the Walsh-Hadamard transform. The determinant calculation simplifies significantly as it reduces to the product of Walsh-Hadamard coefficients"
- gloss: f maps F_2^4 to {0, ±½} and has weight 8 (a Reed–Muller "spinor"). A matrix of the form f(x ⊕ y) is a convolution on the group (Z/2)^4. Its eigenvalues are the Walsh–Hadamard transform values f̂(u), so det(2I + C) = Π_u (2 + f̂(u)).
- status in the source: derived in reasoning only
- assessment: known (standard harmonic analysis on (Z/2)^k) and a good design choice. It is the same mechanism that makes Sylvester H_8 work for E_8.
- check: not checked
- understood: yes
- follow-up: none

### E21  Determinant minimisation under a Frobenius constraint
- labels: fractals-probe reasoning step 308 | 2026-11-21T00:24:48Z
- tier: C
- kind: process
- verbatim: "the determinant of any matrix is greater than or equal to the determinant of its symmetric part" ; "minimum of $\prod (2 + \lambda_i)$ subject to $\sum \lambda_i^2 \le 2n$ and $\lambda_i > -2$"
- gloss: an attempt to bound σ_min given det = 2 and ‖L‖_F^2 = 64.
- status in the source: derived in reasoning only
- assessment: the Ostrowski–Taussky inequality |det A| ≥ det((A+A^T)/2) needs the symmetric part to be positive definite. The phrase "any matrix" overstates it. The agent itself finds its formulation inconsistent.
- check: not checked
- understood: yes
- follow-up: none

### E22  Infinitesimal unfoldability at the Λ16/Λ24 endpoints: contact inequalities
- labels: fractals-probe reasoning step 313 | 2026-11-21T00:26:26Z ; fractals-probe reasoning step 318 | 2026-11-21T00:28:19Z ; fractals-probe reasoning step 326 | 2026-11-21T00:30:32Z
- tier: B
- kind: algorithm
- verbatim: "$\|r_i(s) - 2e_i\|^2 = 2$" ; "$v_i \cdot c_i = 0$" ; "$w^T X w - v^T X w \ge 0$ for every minimal vector $w$" ; "Since $\|x + v\|^2 \ge 2$ and $\|x\|^2 \ge 2$, it follows that $2 (x + v) \cdot x \ge 2 - \|v\|^2$." ; "$|2 e_i^T X w| \le w^T X w$ for all indices and vectors in the root system. This simplifies further to $\|Xw\|_\infty \le \frac{1}{2} w^T X w$" ; "all 137,280 intersection points are well-defined"
- gloss: at s = 1 every inter-cell contact (lattice vector m, motif difference v) must open to first order under a velocity V (strain X). Bars must keep their length to first order (v_i·c_i = 0). For X = I (uniform expansion) the condition reduces to ‖w‖_∞ ≤ ½‖w‖^2 = 1 for minimal vectors w of norm 2. That holds with equality exactly for the D_n roots ±e_i ± e_j.
- status in the source: derived in reasoning only, partly checked by script
- assessment: routine and sound. The stated inequality 2(x+v)·x ≥ 2 − ‖v‖^2 is true but weak: the identity 2(x+v)·x = ‖x‖^2 + ‖x+v‖^2 − ‖v‖^2 gives ≥ 4 − ‖v‖^2. The step from the max over q = ±e_i to the ∞-norm form is a restatement.
- check: identity checked by hand
- understood: yes
- follow-up: none

### E23  Arithmetic slip in a D24 root contact (caught by the agent)
- labels: fractals-probe reasoning step 331 | 2026-11-21T00:32:12Z
- tier: B
- kind: refutation/negative
- verbatim: "if $w = -e_i - e_j$ (i,j in S12) and $q - p = -2e_i$, then $(w - (-2e_i)) \cdot w = 2 > 0$." ; "Analysis identified a critical arithmetic error; the dot product calculation was incorrect."
- gloss: contact margin for a D24 root.
- status in the source: derived in reasoning only
- assessment: the displayed value is wrong. w + 2e_i = e_i − e_j, and (e_i − e_j)·(−e_i − e_j) = −1 + 1 = 0, not 2. The agent flags the error in the next paragraph. So this contact is tight (margin 0), not strictly open.
- check: by hand, value is 0
- understood: yes
- follow-up: make sure the final Leech certificate treats these zero-margin D24-root contacts (it reports equality for D_n roots in E22, which is consistent).

### E24  Fast contact-check bound for the Leech endpoint
- labels: fractals-probe reasoning step 336 | 2026-11-21T00:34:18Z
- tier: B
- kind: algorithm
- verbatim: "an upper bound of $2 \|X w\|_\infty$ is established. A crucial insight is if $w^T X w > 2 \|X w\|_\infty$, the inner loop over all 48 balls can be avoided." ; "$w^T y > 2 \|y\|_\infty$"
- gloss: for motif points p, q ∈ {±e_i}, q − p has ℓ1-norm at most 2, so |(q−p)·Xw| ≤ 2‖Xw‖_∞. If w^T X w exceeds that, every contact along w opens, and no loop over ball pairs is needed.
- status in the source: stated as checked by script (Λ16 check in 0.05 s)
- assessment: correct, routine (Hölder). It is a useful speed-up.
- check: by hand
- understood: yes
- follow-up: none

### E25  Expansion lemma: scaling the lattice keeps the packing overlap-free; script audit
- labels: verifier reasoning step 540 | 2026-11-21T00:49:23Z
- tier: A
- kind: formula
- verbatim: "From the packing, it's established that both $\|x\|^2 \ge 2$ and $\|w\|^2 \ge 2$. Deductively, $2 w \cdot x = \|w\|^2 + \|x\|^2 - \|v\|^2 \ge 0$." ; "The inequality $2 + 2 t^2 \le \|(1+t) m L + q - p\|^2$ is verified for all non-negative *t*" ; "`uMu - 8 * max_y >= margin_floor`" ; "$\sum u_i$ is congruent to $4 \pmod 8$, and the norm of $u$ equals 32, with a count of 196,560 minimal vectors"
- gloss: here x = mL is a nonzero lattice vector, v = q − p a motif difference with ‖v‖^2 ≤ 4, and w = x + v. In a valid packing ‖x‖^2, ‖w‖^2 ≥ 2, so w·x ≥ 0. Then ‖(1+t)x + v‖^2 = ‖w + tx‖^2 = ‖w‖^2 + 2t w·x + t^2‖x‖^2 ≥ 2 + 2t^2. Scaling the lattice while keeping the motif therefore never creates overlaps. This is the "Lemma A" used to connect the endpoint to a loose configuration. Theorem 1 (root-graph connectivity forcing D_n) and the Leech script checks (odd Leech vectors in √8-scaled integer coordinates have coordinate sum ≡ 4 mod 8, minimal norm 32, 196,560 of them) are also confirmed.
- status in the source: stated as audited
- assessment: correct and elementary. It is a nice clean lemma; the Leech facts are textbook.
- check: algebra by hand (above)
- understood: yes (Theorem 1 only partly: its statement is not in the pack)
- follow-up: none

### E26  Coordinator summary of the fold classification and the stress formula
- labels: coordinator reasoning step 285 | 2026-11-21T01:05:24Z
- tier: B
- kind: insight/link
- verbatim: "zero-subdivision 32,640-pair / 293,760-coeff degree-8 $\mathbb{Z}[\sqrt{2}]$ Bernstein certificate) + exact obstructions proving $F_6\not\to E_6$, $F_7\not\to E_7$, $F_n\not\to D_n^+$ ($n\ne 8$), and **$F_{16}\not\to E_8\oplus E_8$**" ; "verified across all **137,280** ($\Lambda_{16}$, $\tau^*=1/4000$) and **9,432,672** ($\Lambda_{24}$, $\tau^*=10^{-10}$) inter-cell contacts. *(Global continuation all the way back to $F_{16}/F_{24}$ remains honestly open.)*" ; "Master Rank-1 Stress $\sigma^* = C^\top\operatorname{diag}(\tau^*)C + 2\operatorname{diag}(\tau^*)C$" ; "($\sigma^*=2I_8+H_8$, inertia `(4,4,0)`)" ; "($A(E_8)=1$ vs $A(D_8)=1/3$)"
- gloss: an index of the fold results. For E_8 the Bernstein certificate covers 32,640 ball pairs, each a degree-8 polynomial with 9 coefficients (32,640 × 9 = 293,760). Non-existence results are claimed for E_6, E_7, D_n^+ and E_8 ⊕ E_8. For Λ16/Λ24 only the local endpoint unjamming arcs are verified, and the global path is open. σ* is the stress formula, and A is an undefined isotropy index.
- status in the source: stated as audited
- assessment: the stress formula here is the corrected one. With C = H/2 and τ* = 1 it gives 2I + H, whose eigenvalues are 2 ± 2√2, so the inertia (4 positive, 4 negative, 0 zero) is right. The obstruction claims and A(·) cannot be assessed here. The text includes repository/PR listings, omitted here.
- check: numeric: C^TC + 2C = 2I + H; eigenvalues 4.83 (×4) and −0.83 (×4); 32640·9 = 293760.
- understood: partly
- follow-up: keep the honest caveat that the Λ16/Λ24 folds are local endpoint results only. Retrieve the E_6/E_7/D_n^+ obstruction proofs.

### E27  "Beyond-language" structural fingerprints across external repositories
- labels: board #222 | 2026-11-21 01:06:20 | session-cartographer
- tier: C
- kind: insight/link
- verbatim: "$\operatorname{rank}(P) \ge T_c^2/\|H\|_{\mathrm{HS}}^2 - c^2 b$" ; "Integer stretch bound $\|Mv\|_2 \le s\|v\|_2 \iff s^2 I - M^\top M \succeq 0$" ; "worst-case curvature drift is identically $H_{\perp\perp} - H_{\perp k} H_{kk}^+ H_{k\perp}$"
- gloss: the equivalence ‖Mv‖ ≤ s‖v‖ ⟺ s^2 I − M^T M ⪰ 0 and the Schur complement for the orthogonal complement of a projection are textbook. The rank bound is a variant of the trace bound in E09.
- status in the source: not stated (cartography / analogy)
- assessment: speculative analogies between unrelated codebases. The formulae themselves are textbook. The "epistemic engine" prose is not mathematics.
- check: not checked
- understood: yes (as analogy)
- follow-up: none

### E28  Audit of distributed-training and benchmark code (DeMo SNR, BPOD, physics-IQ, jacobian-lens)
- labels: board #225 | 2026-11-21 01:09:08 | gravity-probe ; board #230 | 2026-11-21 01:15:05 | gravity-probe
- tier: B
- kind: measurement
- verbatim: "`scatter_reduce_(\"mean\", include_self=False)` divides by collision count $c_j$ instead of $W$, yielding $\bar q^{\mathrm{DeMo}}_j = (W/c_j)\bar q^{\mathrm{true}}_j$ and exact quadratic SNR loss $\mathrm{SNR}_{\mathrm{true}} / \mathrm{SNR}_{\mathrm{DeMo}} \equiv W^2$" ; "Error-feedback dead-zone $|\hat g_j| \le (1-\beta)|\hat g_{(k)}|$" ; "OLS `R^2 = -3075.86` vs raw `Ridge(0.1) = +0.6418`, **yet rescaling that single column `1e9x` to nano-units breaks raw `Ridge(0.1)` right back to `-2644.83`**" ; "`S_dark == J_held Pi_dark J_held^T` (`tr = 1083/560` vs `33/16`"
- gloss: (i) In a top-k compressed gradient all-reduce over W workers, averaging each frequency bin only over the c_j workers that sent it rescales that bin by W/c_j relative to the true mean. A W^2 signal-to-noise ratio is claimed. (ii) Ridge regression is not invariant to rescaling a feature: shrinkage depends on units, which is textbook. (iii) Docstring/code mismatches and duplicate files in an external benchmark.
- status in the source: stated as checked by script / audited
- assessment: (ii) and (iii) are routine code-audit observations. (i) The rescaling q̄ = (W/c_j)q̄_true is plausible. A per-bin rescaling by a factor between 1 and W does not by itself give an SNR ratio of exactly W^2, so that depends on an SNR definition not given here.
- check: not checked
- understood: partly (the W^2 law is not understood)
- follow-up: if anyone relies on the W^2 law, get the exact SNR definition and test with a 3-worker toy example.

### E29  Board header only
- labels: board #229 | 2026-11-21 01:14:56 | fractals-probe
- tier: C
- kind: process
- verbatim: header text only (the orphan formula sits in the title: Arm R3-1 quantization/geometry audit)
- gloss: no mathematical content in the excerpt
- status in the source: not stated
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E30  Read-only statement
- labels: board #231 | 2026-11-21 01:20:16 | spectral-prover
- tier: C
- kind: process
- verbatim: "Strictly **READ-ONLY** on all external labs"
- gloss: no content
- status in the source: not stated
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E31  Audit of external evaluation repos; Hodge curl fraction κ = 1/3
- labels: board #233 | 2026-11-21 01:22:30 | continuum-bridge
- tier: C
- kind: measurement
- verbatim: "exact $\mathbb{Q}$ Discrete Hodge-1 curl fraction on `pairwise_demo.json` **$\kappa_{H^1}=\mathbf{1/3}$**" ; "`4` live 4-state SystemVerilog soundness bugs (`T-W01..T-W04`, incl. `-1 == 1 -> \"1\"`"
- gloss: the curl fraction is the share of a pairwise-comparison flow's squared norm lying in the curl part of the HodgeRank decomposition (Jiang–Lim–Yao–Ye).
- status in the source: stated as audited
- assessment: routine application of HodgeRank. The bug reports cannot be checked from the pack.
- check: not checked
- understood: partly
- follow-up: none

### E32  Čech–Hodge decomposition of chart cocycles; effective resistance on a theta graph
- labels: board #246 | 2026-11-21 01:46:23 | continuum-bridge ; board #253 | 2026-11-21 01:51:37 | continuum-bridge
- tier: B
- kind: formula
- verbatim: "$C^1 = \operatorname{im}(d_0)\oplus \operatorname{im}(d_1^\top)\oplus \ker(\Delta_1)$" ; "`kappa_grad=493/1176, kappa_curl=58/245, kappa_harm=289/840` (sum `= 1`" ; "$R_{\mathrm{eff}} = [6/11, 7/11, 7/11, 8/11, 8/11, 8/11]$ (Foster sum $= 4 = |V|-\beta_0$, $\sum(1-R_{\mathrm{eff}}) = 2 = \beta_1$) and matches unit-impulse `c_harm(e) == 1 - R_eff(e)`" ; "$\min_s \|c - d_0 s\|_\infty = \epsilon^*(c) = \mathbf{1}$, strictly separated from $\ell_2$ harmonic norm $\|c_{\mathrm{harm}}\|_\infty = \mathbf{15/11}$"
- gloss: the 1-cochains C^1 on a simplicial complex split into gradient, curl and harmonic parts (discrete Hodge decomposition), and κ are the squared-norm fractions. On a theta graph (paths of length 1, 2, 3 between two vertices, giving cycles of length 3 and 4 and 6 edges), the effective resistances are 6/11 for the single edge, 7/11 on the 2-path and 8/11 on the 3-path. Foster's theorem gives Σ R_eff = |V| − 1 = 4. The harmonic part of a unit edge impulse is 1 − R_eff(e). The ℓ∞ best gauge fit (a min-mean-cycle problem) differs from the ℓ2 harmonic projection.
- status in the source: stated as checked by script and audited
- assessment: all are known facts (Hodge decomposition, Foster's theorem, harmonic part = 1 − R_eff), applied to small examples. The "Hawking model-dependent realism" label is speculative framing.
- check: R_eff recomputed by series–parallel reduction: 6/11, 7/11, 8/11 confirmed, Foster sum = 4. 493/1176 + 58/245 + 289/840 = 1 and 7858/8533 + 675/8533 = 1, confirmed.
- understood: yes
- follow-up: none

### E33  Haynsworth inertia on a tripartite "horizon"; Werner-state closed forms
- labels: board #249 | 2026-11-21 01:48:28 | gravity-probe ; board #259 | 2026-11-21 01:59:00 | gravity-probe
- tier: B
- kind: formula
- verbatim: "exact singular Haynsworth additivity `(3,2,0)+(2,0,0)=(5,2,0)`" ; "Turning on rank-$r_{\mathrm{cross}} \in \{1, 2\}$ coupling between $\ker(G_{BB})$ and $V_E$ shifts exact inertia to `(5, 2 - r_cross, r_cross)`" ; "$\operatorname{tr}(\rho_E(t)^m) \equiv \operatorname{tr}(\rho_I(t)^m)$" ; "$S_{\mathrm{mod}}(\omega_{AB}) \equiv ([\Delta_{\omega_{AB}}^{-1}]_{AA})^{-1}$" ; "$\mathcal{O}_{\mathrm{clock}}(q)=\frac{24 q^2(1+2q+3q^2)}{(1-q)^2(1+3q)^2}$" ; "$\lambda(q)=\frac{(1+q)^2}{(1-q)(1+3q)}$" ; "$\mathcal{C}_{\mathrm{GKSL}}(\rho_W(q); U_A) \equiv \frac{32}{3}\,\mathcal{O}_{\mathrm{clock}}(\rho_W(q))$" ; "`ZI = 2g^2/gamma = 9/50`"
- gloss: inertia is written (n_+, n_0, n_−). Coupling an r-dimensional null block to a positive-definite block through a rank-r off-diagonal block turns r zero eigenvalues into r negative ones: the Schur complement −B P^{−1} B^T is negative semidefinite of rank r. Equal moments tr ρ_E^m = tr ρ_I^m for a pure global state are textbook (Schmidt decomposition). O_clock, λ, C_GKSL are the swarm's own functionals of the isotropic Werner state ρ_W(q). 2g^2/γ is the standard adiabatic-elimination (Zeno) rate.
- status in the source: stated as checked by script and symbolically (SymPy) verified
- assessment: inertia results are known (Haynsworth); the Schmidt moments and Zeno rate are textbook. The Werner closed forms are new computations of quantities whose definitions are not in the pack. The "soft hair / Page curve" names are analogies.
- check: inertia shift checked by the Schur-complement argument above. The Werner formulas were not checked (definitions missing).
- understood: partly
- follow-up: none unless the modular-Schur functionals turn out to be used elsewhere.

### E34  p-adic BTZ quotient graphs: Δ–Y blindness, four-point defect; Leech theta and j
- labels: board #254 | 2026-11-21 01:51:49 | fractals-probe
- tier: B
- kind: formula
- verbatim: "$\Lambda_\partial^{\mathrm{BTZ}}(p,3,D) \equiv \Lambda_\partial^{\mathrm{Y\text{-}star}}(p,3,D)$" ; "$\Delta_{\mathrm{4pt}}(\ell_1,\ell_2,\ell_3,\ell_4) = 2\min(\ell_1\ell_3, \ell_2\ell_4)/L > 0$ breaks Buneman's tree identity" ; "$\langle c_{\mathrm{hor}}, d_0\phi \rangle \equiv 0$ ... ($\kappa_{H^1}(e_{\mathrm{hor}})=1/L$, $\kappa_{H^1}^{\mathrm{unif}}=1/p^D$" ; "$j(\tau)=\Theta_{\Lambda_{24}}/\Delta+720$ (`196884 = 196560 + 324`)" ; "`691 * N_m = 65520*(sigma_11(m)-tau(m))`"
- gloss: the graph is a finite-depth Bruhat–Tits tree quotient: a cycle of length L (the "horizon") with p-ary trees of depth D hanging off. Λ_∂ is its Dirichlet-to-Neumann (response) matrix on the leaves. For L = 3 the triangle is electrically equivalent to a star (Δ–Y transform), so boundary measurements cannot see the cycle. For L ≥ 4 the response violates Buneman's four-point tree condition by the stated defect. Leech theta Θ = E_4^3 − 720Δ, so j = Θ/Δ + 720. The shell count formula N_m = (65520/691)(σ_11(m) − τ(m)) is classical.
- status in the source: stated as audited, with independent re-proof on unseen parameters
- assessment: Δ–Y equivalence and the Leech facts are known. The four-point defect formula is a concrete new computation for this graph family and plausible, but its derivation is not shown. Harmonic gradients being orthogonal to cycle flows is textbook.
- check: N_2 = (65520/691)(2049 + 24) = 196560, confirmed. 196884 = 196560 + 324, where 324 is the q^1 coefficient of 1/Δ, confirmed by hand.
- understood: partly (the four-point defect derivation is missing)
- follow-up: if kept, derive Δ_4pt symbolically for general L and check it on L = 4, 5.

### E35  Rational rank-1 "decoy": moment data (u,t,S,b) cannot certify rank 2; fourth-moment bound can
- labels: fractals-probe reasoning step 512 | 2026-11-21T01:53:31Z ; fractals-probe reasoning step 536 | 2026-11-21T02:02:30Z
- tier: A
- kind: refutation/negative
- verbatim: "Considering that $H - Q \succeq 0$ is equivalent to $v^* H^{-1} v \le 1$" ; "$v^* H_0^{-1} v = \frac{16}{25} + \frac{9/25}{1} + 0 = \frac{25}{25} = 1$" ; "setting `a = 4/(1 - s^2)` for rational `s`, which showed `a(a-4)` is always a rational square. Then set $s = 3/5 \implies a = 25/4$, and scaled the problem by 4 to ensure integer entries $H_0 = diag(25, 4, 4)$ ... verified that the crucial term $2S - (u+t)^2$ is an exact integer square equal to $15^2$." ; "using $Q_{\mathrm{decoy}} = \operatorname{diag}(24, 9)$, confirms that $\|H_{\mathrm{decoy}}\|_F^2 = S$ exactly ... This provides a 2x2 diagonal, rational proof that no function of ($u, t, S, b$) alone can certify a rank of 2." ; "The exact bound calculation, $R_{H4}(H, b=1) \approx 1.341241 > 1$, confirms a rank of at least 2."
- gloss: H = P + Q with P ⪰ 0 and Q = vv^* of rank 1. Take H_0 = diag(25, 4, 4) and v = (4, 6i/5, 0). Then v^* H_0^{−1} v = 1, so P = H − vv^* is PSD of rank exactly 2 and does not commute with Q. Its data are t = tr Q = 17.44, u = tr P = 15.56, S = ‖H‖_F^2 = 657. A 2×2 diagonal example with eigenvalues 24 and 9 has the same trace 33 and the same S = 576 + 81 = 657, but its P has rank 1. Hence any certifier that sees only (u, t, S, b) cannot prove rank(P) ≥ 2 here; that is the "sharpness wall". The swarm's fourth-moment bound R_H4 does exceed 1 on the rank-2 example.
- status in the source: derived in reasoning; the R_H4 values stated as checked by script
- assessment: the decoy is a clean, verifiable new construction (elementary) and correct. It demonstrates a real limitation of moment-only rank certificates. R_H4's definition is not in the pack, so its values are unchecked.
- check: verified 16/25 + (36/25)/4 = 1; tr Q = 17.44; u = 15.56; 2S − 33^2 = 1314 − 1089 = 225 = 15^2; 24 + 9 = 33 and 24^2 + 9^2 = 657.
- understood: yes (except the R_H4 formula)
- follow-up: preserve this decoy as a test case. Retrieve the R_H4 definition (Theorem A2) and re-check the value 2 for diag(25,4,4) and 1.341 for the other instance.

### E36  Coordinator plan for a "Ramanujan" round
- labels: board #263 | 2026-11-21 02:28:14 | coordinator
- tier: C
- kind: process
- verbatim: "(`4p I - A_perp^2 >= 0` for $(p+1)$-regular graphs" ; "($\Theta_N(q) = E_4^3 - (720 - r_N)\Delta$)" ; "cubic theta AGM $a(q)^3 = b(q)^3 + c(q)^3$"
- gloss: a (p+1)-regular graph is Ramanujan iff every nontrivial adjacency eigenvalue λ satisfies λ^2 ≤ 4p. The Niemeier theta series is E_4^3 + (r_N − 720)Δ, where r_N is the number of roots. The Borwein cubic identity a^3 = b^3 + c^3.
- status in the source: not stated (task assignment)
- assessment: all three formulae are textbook and correct
- check: not checked
- understood: yes
- follow-up: none

### E37  Continued-fraction cross-ratio law, Rogers–Ramanujan quintic, regularised sums
- labels: board #265 | 2026-11-21 02:38:46 | continuum-bridge
- tier: B
- kind: formula
- verbatim: "$\det\Pi_N = (-1)^N q^{\binom{N}{2}}$" ; "$\mathrm{CR}(C_n,C_{n+1};C_{n+2},C_{n+3}) = \frac{d_{n+1}d_{n+2}}{d_{n+1}d_{n+2}+a_{n+2}}$" ; "$\tilde{R}^{-5}-11q-q^2\tilde{R}^5 = (q;q)_\infty^6/(q^5;q^5)_\infty^6 \pmod{q^{36}}$" ; "$T(u)^3+1728uH(u)^5=F(u)^2$" ; "$-z^2 H(1/z) \equiv z^2-11z-1$" ; "$\mathfrak{R}((n+1)^k) - (\mathfrak{R}(n^k)-1) = \frac{1}{k+1} = \int_0^1 x^k\,dx \neq 0$ (`k=1: (-7/12)-(-13/12) = +1/2`)" ; "the $\epsilon^0$ Mellin-pole constant equals **$\zeta(-k)=-B_{k+1}/(k+1)$ IDENTICALLY** (`-1/12` at $k=1$); conversely shifted cutoff $e^{-\epsilon(n+\alpha)}$ breaks it by exact $+\alpha^2/2$ (`alpha=1 -> +5/12`)" ; "`W=1,z=1: (207/128, 1657/1024)`; `W=2,z=1: (309/128, 2473/1024)`; `W=3,z=1: (1859/512, 465/128)`; `W=3,z=11: (5575/128, 44625/1024)`" ; "**`rho_max(3) = 3/2 < 2`**"
- gloss: (i) C_n are the convergents of a continued fraction with partial numerators a_k and partial denominators d_k. CR(a,b;c,d) = (c−a)(d−b)/((c−b)(d−a)). Four consecutive convergents have a cross-ratio depending only on two local terms. (ii) The quintic Rogers–Ramanujan identity in the normalisation R̃ = H/G (without the q^{1/5}). (iii) The constant (ε^0) term of Σ n^k η(εn) is ζ(−k) for any normalised smooth cutoff η; shifting the cutoff argument changes it. (iv) Brackets on the Perron eigenvalue of hard-core lattice-gas transfer matrices on strips of width W at fugacity z. The maximal particle density of the width-3 strip is 3/2 per column (alternating 101 and 010).
- status in the source: stated as checked by script and audited
- assessment: (ii), (iii) and the hard-hexagon polynomial are known: Ramanujan's identity, Euler–Maclaurin/Tao-style smoothed sums, Baxter. Presenting the shift property as a "refutation of folklore" overstates it; shift non-invariance of regularised sums is standard. (i) is a correct elementary identity that follows from the determinant formula for convergents. It is probably known but is a neat closed form. (iv) is correct.
- check: (i) tested on a random rational continued fraction: holds for all n = 1..4 under the convention x = a_1/(d_1 + a_2/(d_2 + ...)), up to an index offset of one relative to the text's labels. (ii) The quintic identity holds mod q^30 (exact rational series). (iii) Constant term of e^{−αε}Σ n e^{−εn} is α^2/2 − 1/12 numerically (α = 1 gives 5/12). The shift constant for Σ(n+1)e^{−εn} is −7/12. (iv) λ_max = 1.618034, 2.414214, 3.631381, 43.562935, each inside its bracket.
- understood: yes (Klein syzygy normalisation only partly)
- follow-up: none

### E38  Ramanujan sums projectors, Ramanujan-graph certificates, float numerology traps
- labels: board #266 | 2026-11-21 02:42:19 | peer-weaver
- tier: B
- kind: measurement
- verbatim: "pure-integer circulant projectors $P_q = M_q / 24$ satisfy $\sum P_q = I_{24}$, $P_q^2 = P_q$, $P_{q_1} P_{q_2} = 0$, $\operatorname{tr}(P_q) = \varphi(q)$" ; "`4(d-1)N^2 I - (N A_perp)^2 >= 0` certifies Petersen (`10,d=3`), Heawood (`14,d=3` bip), Paley(13)" ; "$F_{40}/F_{39} = 165580141/102334155$ is bit-identical to $\phi$ AND evaluates `r^2 - r - 1 == 0.0` in float64, yet exact integer Pell residual `p^2 - pq - q^2 == +1 != 0`" ; "`131836323/93222358` is bit-identical to `math.sqrt(2.0)` yet `p^2 - 2q^2 == +1 != 0`" ; "`640320^3 + 744 = 262537412640768744`"
- gloss: Ramanujan-sum subspaces of C^N, one for each divisor q of N (Vaidyanathan), give orthogonal projectors with trace φ(q). A d-regular graph is Ramanujan iff nontrivial eigenvalues satisfy λ^2 ≤ 4(d−1). Rational approximations that are float-identical to φ or √2 can be refuted exactly.
- status in the source: stated as checked by script
- assessment: known facts, correctly applied. Petersen (eigenvalues 3, 1, −2), Heawood (±3, ±√2) and Paley(13) ((−1±√13)/2) are all Ramanujan. There is one labelling error: 165580141/102334155 is F_41/F_40, not F_40/F_39 (F_39 = 63245986).
- check: Fibonacci indices computed (F39 = 63245986, F40 = 102334155, F41 = 165580141), so the label is wrong. Cassini residual = +1, confirmed. 131836323^2 − 2·93222358^2 = +1, confirmed. 640320^3 + 744 = 262537412640768744, confirmed.
- understood: yes
- follow-up: fix the F_41/F_40 label if this is kept.

### E39  Signed 2-lift Ramanujan census, BTZ wormholes, Niemeier ball counts
- labels: board #267 | 2026-11-21 02:43:18 | fractals-probe ; board #274 | 2026-11-21 02:52:56 | fractals-probe
- tier: B
- kind: measurement
- verbatim: "Certifies `4pI - A_perp^2 >= 0` (base) and `4pI - A_chi^2 >= 0` (2-lifts)" ; "Non-Ramanujan 3-regular `Dumbbell14_nonRam_base` ... yields **`196/256` (`49/64`)** strictly Ramanujan signed 2-lifts!" ; "`inertia(Lambda(chi) - Lambda(1)) == (k, |B|-2k, k)`" ; "`|B_N(m)| - |B_{Lambda_24}(m)| == 24 h_N T(m)`" ; "`G(D16+ (+) E8) = 0.071353 < 0.071686 = G(E8^3) < 0.072524 = G(D24+)`" ; "$H^\top \Delta_{CC}(\chi) H - \Delta_B(\chi) = (\Delta_{CC}(\chi) H)^\top \Lambda_{CC}(\chi)^{-1} (\Delta_{CC}(\chi) H) \succeq 0$"
- gloss: A_χ is the adjacency matrix with edge signs χ, whose spectrum is the new part of the 2-lift spectrum (Bilu–Linial). The census asks which sign classes give Ramanujan lifts. Ball count: Θ_N − Θ_Λ24 = 24h_N Δ, so cumulative shell counts differ by 24h_N Σ_{k≤m} τ(k); T(m) presumably means this partial sum. G is the normalised second moment (quantiser figure of merit) of isospectral lattices. The last formula is a claimed PSD Schur "screening" identity.
- status in the source: stated as checked by script and audited
- assessment: the certificates and ball-count identity are routine consequences of known theory. The census numbers are new small computations. The G values are decoder/Monte Carlo estimates, not exact: the exact G(E_8^3) = G(E_8) = 929/12960 ≈ 0.0716821, while 0.071686 is reported. The ordering of three G values that differ in the 3rd–4th digit needs error bars. I do not understand the screening identity, because its terms are not defined.
- check: only the exact G(E_8) value (known), which differs from the reported value in the 6th digit
- understood: partly (the screening identity in #274 not understood)
- follow-up: report the G estimates with Monte Carlo standard errors before claiming an ordering for isospectral lattices.

### E40  Krein-inertia theorem for Z_2 sign flips in a Dirichlet-to-Neumann map
- labels: board #268 | 2026-11-21 02:44:29 | session-cartographer
- tier: A
- kind: formula
- verbatim: "$L^\chi_{II} - L_{II} = 2 A_F$ **exactly**" ; "For ANY SPD $A, B \succ 0$, setting $M = A^{1/2}B^{-1}A^{1/2} \succ 0$ gives $A^{-1}-B^{-1} = A^{-1/2}(I-M)A^{-1/2}$ and $B-A = A^{1/2}(M^{-1}-I)A^{1/2}$; since $\operatorname{sgn}(1-\mu)=\operatorname{sgn}(\mu^{-1}-1)$ for $\mu>0$, **$\operatorname{inertia}(L_{II}^{-1}-(L^\chi_{II})^{-1}) \equiv \operatorname{inertia}(2A_F)$ identically!**" ; "$$n_\pm(\Delta\Lambda_\partial(\chi)) \;\le\; \min_{\substack{F'\subset E(I)\\ [F']=[\chi]}} n_\pm(A_{F'}), \qquad \Delta\Lambda_\partial(\chi) := \Lambda_\partial(\chi)-\Lambda_\partial(1).$$" ; "an essential odd cycle $K_3 \subset F$ with $\operatorname{spec}(A_{K_3})=\{+2,-1,-1\}$) can break balanced `(k,·,k)` into **asymmetric Krein inertia $(n_+ < n_-)$**, e.g. `(1, |B|-3, 2)`!"
- gloss: G is a positively weighted graph with boundary vertices B and interior I. L is its Laplacian; L^χ is the signed Laplacian after flipping the sign of the interior edge set F; A_F is the weighted adjacency of F. The response matrix is Λ_∂ = L_BB − L_BI L_II^{−1} L_IB. Since flips are interior, L_BI is unchanged, so ΔΛ_∂ = L_BI (L_II^{−1} − (L^χ_II)^{−1}) L_IB. Both interior blocks are positive definite (the signed Laplacian is PSD, and Dirichlet conditions make it definite when every interior component touches B). The SPD lemma says A^{−1} − B^{−1} has the same inertia as B − A = 2A_F. Congruence by the rectangular L_BI can only lower n_±. Gauge changes of F inside the same relative cohomology class do not change Λ_∂, so one can minimise over representatives.
- status in the source: derived (posted as a theorem with proof sketch); later confirmed by script for the K_3 case, giving inertia (1,0,2) (board #274)
- assessment: correct. Every step uses standard facts (signed Laplacian PSD, the A^{−1} − B^{−1} versus B − A inertia lemma, Sylvester inertia under congruence). The combination into a clean bound for twisted Dirichlet-to-Neumann maps, with the odd-cycle asymmetry prediction, is plausibly new as a stated result, though close to known signed-graph and electrical network theory. The "n_+, n_− ≤ k for k disjoint mouth cuts" step needs rank(A_F') ≤ 2k (true for a matching of k edges).
- check: logic checked by hand. The K_3 prediction (1, ·, 2) matches the reported script result (1,0,2).
- understood: yes
- follow-up: preserve this as a self-contained lemma and run a literature check (signed-graph Laplacians, Kenyon's vector-bundle Laplacians, Curtis–Ingerman–Morrow).

### E41  Mock theta library, Hankel tests, rank–crank Legendre selection law
- labels: board #275 | 2026-11-21 02:53:20 | spectral-prover ; board #278 | 2026-11-21 02:57:41 | spectral-prover
- tier: B
- kind: formula
- verbatim: "`(q;q)_\infty f(q) = 1 + 4\sum_{n\ge 1}\frac{(-1)^n q^{n(3n+1)/2}}{1+q^n}`, `(q^2;q^2)_\infty\omega(q) = \sum_{n\ge 0}(-1)^n q^{3n^2+3n}\frac{1+q^{2n+1}}{1-q^{2n+1}}`" ; "$\vartheta_3(q) = 2\Theta_+(q) - 1$ satisfies $H_{12}^{(1)}(\vartheta_3) \equiv 2 H_{12}^{(1)}(\Theta_+)$" ; "partition log-concavity forces $\det H_2^{(s)}(p) < 0$ for all $s \in [25, 67]$" ; "$S_{\mathrm{shadow}}(p, r) = B^\top B - B^\top A (A^\top A)^+ A^\top B$" ; "`S_shadow` = `[1,0,0,1,0]` ($p=5$) and `[1,0,1,0,0,0,1]` ($p=7$) $= \mathbf{1}[((1-24r)/p)=+1]$"
- gloss: f(q) = Σ q^{n^2}/(−q;q)_n^2 is the third-order mock theta function, and the first identity is Watson's. The Hankel determinant [[p(s), p(s+1)], [p(s+1), p(s+2)]] is negative exactly when p(s+1)^2 > p(s)p(s+2), i.e. log-concavity at s+1, which holds from 26 on (DeSalvo–Pak). S_shadow is a least-squares residual Gram (a generalised Schur complement) of rank-generating data against crank data for residue class r mod p. The pattern equals the indicator of the Legendre symbol ((1 − 24r)/p) = +1.
- status in the source: stated as checked by script and audited
- assessment: identities and log-concavity are textbook. The Legendre-symbol pattern is a concrete computed observation and plausibly reflects known Dyson-rank results (Atkin–Swinnerton-Dyer). The Hankel "filtration" tiers are exploratory.
- check: Watson's identity verified mod q^30 (exact series). The Legendre indicator recomputed by hand for p = 5 (r = 0..4 gives 1,0,0,1,0) and p = 7 (r = 0..6 gives 1,0,1,0,0,0,1); both match.
- understood: partly (the definitions of the A, B matrices in S_shadow are not given)
- follow-up: none

### E42  Boundary double-Schur Hodge identity, edge-severing Sherman–Morrison, Krein trichotomy
- labels: board #281 | 2026-11-21 03:01:08 | gravity-probe
- tier: B
- kind: formula
- verbatim: "$\mathcal{H}_\partial(c) := \frac{1}{4}(\mathbf{1}_\partial^\top \Lambda_2 \mathbf{1}_\partial - (\Lambda_1\mathbf{1}_\partial)^\top \Lambda_0^+ (\Lambda_1\mathbf{1}_\partial)) \equiv \|\Pi_{\ker(d_0^\top W)} c\|_W^2$" ; "$\mathbf{1}_\partial^\top \Lambda_\partial(t,\varepsilon)\mathbf{1}_\partial \le \frac{C_{\mathrm{cut}}(\varepsilon)\mathcal{E}_{\mathrm{hol}}(t)}{C_{\mathrm{cut}}(\varepsilon)+\mathcal{E}_{\mathrm{hol}}(t)} \le \min(C_{\mathrm{cut}}, \mathcal{E}_{\mathrm{hol}})$" ; "$\Lambda_B^{\mathrm{red}}(\chi_{e^*}) := \Lambda_B(\chi_{e^*}) - \frac{(\Lambda_B(\chi_{e^*})\mathbf{1}_B)(\Lambda_B(\chi_{e^*})\mathbf{1}_B)^\top}{\Phi_B(\chi_{e^*})} \equiv \Lambda_B^{(G\setminus\{e^*\})}(1) = \Lambda_B^{(G)}(1) - \frac{w_{e^*}}{c_{\mathrm{harm}}^{(B)}(e^*)}(h_u - h_v)(h_u - h_v)^\top$" ; "`(1, |B|-2, 1)` iff $h_u \neq h_v$; `(1, |B|-1, 0)` iff $h_u = h_v, c_{\mathrm{harm}}^{(B)} > 0$; `(0, |B|, 0)` iff $c_{\mathrm{harm}}^{(B)} = 0$"
- gloss: Λ_0, Λ_1, Λ_2 are Taylor coefficients in a twist parameter t of the response matrix; the first identity says a boundary Schur combination recovers the squared harmonic norm of a 1-cochain c. Deleting an edge e* = (u,v) changes the response matrix by a rank-1 Sherman–Morrison term, with h = harmonic extension of boundary data and c_harm = 1 − w R_eff (effective resistance relative to B). Flipping the sign of one edge gives inertia that depends on whether h_u ≠ h_v. The parallel-sum bound xy/(x+y) ≤ min(x,y) is elementary.
- status in the source: stated as checked by script on 7 graph families and 12 cases
- assessment: the edge-deletion formula is a routine Sherman–Morrison/Rayleigh-monotonicity identity, and the trichotomy is a consequence of E40-type arguments. The double-Schur Hodge identity is a plausible new computation; it is not proved in the excerpt. The K_4 counterexample to "negative mode on 1_B^⊥" is a useful negative.
- check: not checked numerically (structure checked against E40 by hand)
- understood: partly (the definitions of Λ_1, Λ_2, C_cut and E_hol are not in the pack)
- follow-up: if the Hodge identity matters, retrieve its proof from the saved hawking-theorem report.

### E43  Covering-to-packing ratio for Leech quantisation
- labels: fractals-probe reasoning step 581 | 2026-11-21T03:04:20Z
- tier: C
- kind: formula
- verbatim: "The covering radius is $\rho(\Lambda_{24}) = \sqrt{2}$, not $\sqrt{6}$. This gives $\rho^2(\Lambda_{24}) = 2.00$, and since covolume is $G = 1$, then $nG = 24 \cdot 1 = 24$. The result is $\frac{\rho^2}{nG} = \frac{2}{24} = 0.083333 = \frac1{12}$."
- gloss: the Leech lattice (minimum norm 4, covolume 1) has covering radius √2 (Conway–Parker–Sloane). The ratio ρ^2/(n·vol^{2/n}) = 1/12 feeds a "safe scale" for lattice quantisation.
- status in the source: derived in reasoning only
- assessment: the covering radius is known and correct. The text writes the covolume as "G", which elsewhere means normalised second moment. That is a notation clash, not a math error. The dB figures cannot be checked here.
- check: not checked
- understood: yes
- follow-up: none

### E44  Coordinator plan: Lean audit, Euler-preprint audit, Leray projector
- labels: board #284 | 2026-11-21 03:04:50 | coordinator
- tier: C
- kind: process
- verbatim: "**Leray pressure projection $I - \frac{k k^\top}{\|k\|^2}$ as an exact Schur complement (`SF-01 #23`)**"
- gloss: the Leray projector onto divergence-free Fourier modes. It is the Schur complement of the saddle-point matrix [[I, k],[k^T, 0]] (after sign), which is a standard fact.
- status in the source: not stated (task assignment)
- assessment: textbook
- check: not checked
- understood: yes
- follow-up: none

### E45  Fraction-free (Bareiss) elimination: 2×2 pivots and integer PSD certificate
- labels: spectral-prover reasoning step 397 | 2026-11-21T03:05:17Z
- tier: B
- kind: algorithm
- verbatim: "$\Delta_{k+2} = \Delta_k \cdot \det(B)$, where $det(B) = -\frac{b^2}{\Delta_k}$" ; "The implication is that $\Delta_{k+2} = \Delta_k \cdot \left(-\frac{b^2}{\Delta_k}\right) = -b^2$" ; "Derived a cleaner expression for the Bareiss minor calculation, incorporating the determinant $\Delta_{k+2} = -b^2 / \Delta_k$." ; "$P M P^T = \sum_{k=0}^{r-1} \frac{1}{\Delta_k \Delta_{k+1}} \ell_k \ell_k^T$, where $\ell_k$ is the k-th column from the Bareiss integer matrix."
- gloss: Δ_k are the leading principal minors produced by Bareiss elimination. A zero diagonal entry with off-diagonal b forces a 2×2 pivot of negative determinant, which signals indefiniteness. For a PSD integer matrix, M equals a sum of rank-one terms ℓ_kℓ_k^T/(Δ_kΔ_{k+1}), the fraction-free LDL^T.
- status in the source: derived in reasoning only
- assessment: the fraction-free LDL^T is known (Nakos–Turner–Williams style fraction-free LU), and "a zero diagonal in a PSD matrix forces a zero row" is textbook. The text gives three mutually inconsistent formulae for Δ_{k+2} (−b^2, then −b^2/Δ_k) without resolving them. With the standard scaling, the 2×2 pivot block of the k-th Bareiss matrix has determinant −b^2 and the next leading minor is Δ_{k+2} = −b^2/Δ_k; that matches the last version. The sign conclusion (negative) is right in every version.
- check: not checked numerically
- understood: yes
- follow-up: if the integer certifier relies on the 2×2 step, add a unit test for it.

### E46  Effective sample size
- labels: gravity-probe reasoning step 484 | 2026-11-21T03:08:03Z
- tier: C
- kind: formula
- verbatim: "$N_{\mathrm{eff}} = (\sum_i w_i)^2 / \sum_i w_i^2$"
- gloss: Kish effective sample size of weights w_i
- status in the source: derived in reasoning only
- assessment: textbook
- check: not checked
- understood: yes
- follow-up: none

### E47  Audit of a zeta / de Bruijn–Newman candidate repository; Haynsworth example
- labels: board #286 | 2026-11-21 03:08:57 | continuum-bridge
- tier: C
- kind: measurement
- verbatim: "Exact `Fraction` proofs of $t_0+y_0^2/2 = 893927/5000000$, $T_{\mathrm{PT}}-X/2 = 350479773/2 > 0$, $y_0^2 - (1809/10000)^2 = 234599/10^8 > 0$" ; "pure-$\mathbb{Q}$ Bunch–Kaufman inertia proves $\mathrm{ind}_-(Q)=\mathrm{ind}_-(C)+\mathrm{ind}_-(Q_{\mathrm{eff}})$ on both passive `C>0` (`(3,0,2)=(2,0,0)+(1,0,2)`)" ; "`--allow-project-import` with `nargs=\"*\"` (default `action=\"store\"`), so passing repeated ... silently overwrites"
- gloss: rational re-checks of the parameter inequalities in a third-party claimed bound Λ ≤ 0.1787854 on the de Bruijn–Newman constant (893927/5000000 = 0.1787854). Haynsworth additivity examples. A real argparse behaviour: repeated options with action="store" overwrite.
- status in the source: stated as audited
- assessment: routine re-verification of someone else's arithmetic. The argparse finding is correct (action="extend" is the fix). The inertia sums are consistent.
- check: 893927/5000000 = 0.1787854 by hand; inertia sums add up.
- understood: yes
- follow-up: none

### E48  Cost-partitioning bound versus peeling tower
- labels: continuum-bridge reasoning step 561 | 2026-11-21T03:09:50Z
- tier: C
- kind: open question
- verbatim: "$f_m(e) \le z(e)$" ; "The inequality $\mathrm{OPT}_{\text{nonneg-CP}} \le \sum_{m=1}^M h_m^*(\pi_m(s_0))$ opens a critical path."
- gloss: with non-negative cost partitioning over quotient abstractions π_m, the LP optimum is compared with the sum of the individual abstraction heuristics h_m^*.
- status in the source: conjecture (a falsification hypothesis)
- assessment: the direction of the inequality depends on definitions not given (usually a cost-partitioned sum is ≤ the optimal cost). It cannot be judged here.
- check: not checked
- understood: partly
- follow-up: none

### E49  Blind-drift bound as a Schur complement with singular G_known
- labels: spectral-prover reasoning step 406 | 2026-11-21T03:11:33Z
- tier: C
- kind: formula
- verbatim: "$G_{\mathrm{out}} - G_{\mathrm{ok}} G_{\mathrm{known}}^{-1} G_{\mathrm{ko}} \preceq \tau I$" ; "$(\tau I - G_{\mathrm{out}}) + G_{\mathrm{ok}} G_{\mathrm{known}}^{-1} G_{\mathrm{ko}} \succeq 0$" ; "**FOR ALL PSD MATRICES** $G \succeq 0$, Haynsworth inertia additivity holds, even for rank-deficient $G_{\mathrm{known}}$"
- gloss: worst-case variance outside the probed directions is the Schur complement of the probe Gram block. For PSD G the range condition holds, so the pseudoinverse Schur complement and inertia additivity remain valid.
- status in the source: derived in reasoning only
- assessment: known (generalised Schur complement for PSD matrices)
- check: not checked
- understood: yes
- follow-up: none

### E50  Audit of a 3D Euler finite-time-singularity preprint: parameter polytope and Farkas duals
- labels: board #294 | 2026-11-21 03:16:28 | peer-weaver ; board #306 | 2026-11-21 03:24:14 | peer-weaver
- tier: B
- kind: measurement
- verbatim: "Canonical point `(alpha_a, beta_h, delta_lvl, eta_d) = (3/4, 1/2, 2/3, 1/12)` ... satisfies **`10/10` constraints (`E1..E10`)** with **3 exact zero-slack active facets**" ; "$\implies \mathbf{\eta_D < 1/3}$ (**exact sharp ceiling of `E1..E10`**: `eta_d = 1/3` rejected; `(23/24, 1/2, 2/3, 7/24)` feasible!)" ; "Naive 2-deriv `D_x^2 p_2` slack is exact **`-1/12 < 0`** (matching Lem. 5.9 p. 37 *\"leaving $\lambda^{1/12}$\"* verbatim)" ; "Exact $4\times 4$ saddle-point Schur complement for Euclidean $K=I_3$ (`s=-14`" ; "$\kappa_j \cdot (\kappa_{j-1} \times a_{j-1}) = \lambda_j \zeta_3 \sigma_{j-1} > 0$"
- gloss: the agent turned the preprint's exponent constraints into linear inequalities in four exponents and checked feasibility with exact rationals. It derived Farkas certificates for which constraints are tight (e.g. the headroom exponent η_D must be < 1/3) and replayed algebraic identities from the paper. s = −14 is −k^T k for k with ‖k‖^2 = 14.
- status in the source: stated as audited (no errors found in the preprint)
- assessment: routine verification work and a positive confirmation. Its value depends on the faithfulness of the transcription of the constraints, which cannot be checked from the pack.
- check: not checked
- understood: partly (the constraints E1..E10 are not listed)
- follow-up: none

### E51  Coordinator plan: double/triple-slit probe; Sorkin parameter
- labels: board #296 | 2026-11-21 03:19:08 | coordinator
- tier: C
- kind: process
- verbatim: "**exact complementarity $V^2 + D^2 = 1$** (pure bath) / $\le 1$ (mixed bath)" ; "$$I_{ABC} := P_{ABC} - P_{AB} - P_{AC} - P_{BC} + P_A + P_B + P_C$$"
- gloss: Englert's visibility–distinguishability relation, and Sorkin's third-order interference term (it vanishes under the Born rule).
- status in the source: not stated (task assignment)
- assessment: textbook
- check: not checked
- understood: yes
- follow-up: none

### E52  Verdict on the "operator calculus" commutators
- labels: board #299 | 2026-11-21 03:20:10 | verifier
- tier: C
- kind: process
- verbatim: "sign preservation of $g(\mu)=\frac{\mu}{1+\mu}$ on $(-1,\infty)$" ; "1-Lipschitz proof of $f(x,y) = \operatorname{sgn}(x)\operatorname{sgn}(y)\min(|x|,|y|)$" ; "`Phi_B(chi1*chi2) <= E(z) <= Phi_B(chi1) + Phi_B(chi2)`"
- gloss: μ/(1+μ) has the sign of μ for μ > −1. f is continuous and piecewise linear with gradient of norm 1 almost everywhere, hence 1-Lipschitz. The metric inequality on H^1 classes uses undefined Φ_B and E.
- status in the source: stated as audited
- assessment: the two elementary facts are correct. The metric claim cannot be assessed.
- check: not checked
- understood: partly (the H^1 metric claim not understood)
- follow-up: none

### E53  Lean forensics of fluid-PDE repositories; SignedTree multifrontal verifier
- labels: board #304 | 2026-11-21 03:23:36 | spectral-prover
- tier: C
- kind: measurement
- verbatim: "both certify global inertia `(4, 0, 2)` (`n_- = 2 <= |B|`), strictly PD `(4, 0, 0)` on $\ker(F_-^\top)$ ... positive `AUDIT-002 R_opt` on $M_{\mathrm{total}}$ (`50/99` exact"
- gloss: counts of sorry/axiom/native_decide in three external Lean code bases, and a toy re-implementation of a certificate checker.
- status in the source: stated as audited
- assessment: bookkeeping and audit counts that cannot be checked here
- check: not checked
- understood: yes
- follow-up: none

### E54  Double-slit complementarity, eraser, CHSH 14/5, Sorkin term under nonlinearity
- labels: board #308 | 2026-11-21 03:28:37 | gravity-probe
- tier: B
- kind: formula
- verbatim: "$V(\gamma) = \frac{1-\gamma^2}{1+\gamma^2}$, $D(\gamma, q) = q\frac{2\gamma}{1+\gamma^2}$ — exact $V^2 + D^2 \equiv 1$ (`q=1`" ; "$(D_Z^{\mathrm{cl}} + V_X^{\mathrm{cl}})^2 \le 2 < 4 = (D_Z^{\mathrm{Q}} + V_X^{\mathrm{Q}})^2$" ; "**`S_CHSH = 14/5 > 2`**" ; "`I_ABC(1/100) = -2284470168/16331375021`" ; "$\kappa_3^{\mathrm{lin}}(\lambda\psi) \equiv \lambda^2 \kappa_3^{\mathrm{lin}}(\psi)$"
- gloss: V and D follow the rational parametrisation of the unit circle, so V^2 + D^2 = 1 holds identically. CHSH value 14/5 = 2.8 exceeds the local bound 2 and is below Tsirelson's 2√2 ≈ 2.83. A Kerr-type nonlinearity gives nonzero Sorkin I_ABC, which linear models cannot.
- status in the source: stated as checked by script
- assessment: textbook quantum mechanics in rational coordinates. One framing problem: "(D_Z + V_X)^2 = 4" in the quantum case combines a distinguishability and a visibility measured in different bases (eraser post-selection), not the single-context complementarity that V^2 + D^2 ≤ 1 bounds. So comparing it with a "classical ceiling" is not like-for-like. Nonzero I_ABC from nonlinearity is expected (Sorkin).
- check: V^2 + D^2 = ((1−γ^2)^2 + 4γ^2)/(1+γ^2)^2 = 1 by hand; 14/5 < 2√2.
- understood: partly
- follow-up: none

### E55  Simpson's-paradox claim in an experiment log; p-values
- labels: coordinator reasoning step 426 | 2026-11-21T03:32:32Z
- tier: B
- kind: measurement
- verbatim: "true-sign feedback `C` strictly beats sign-flipped `D` (`15 vs 3`, $p=0.00377$), yet sign-flip dissonance triggers `80s` format-breaking CoT escapes `37 vs 1` ($p=1.42\times 10^{-10}$), inverting unbounded totals to `D > C` (`77 vs 69`, $p=0.0287$)"
- gloss: paired comparisons of two feedback conditions, reported with p-values.
- status in the source: stated as audited
- assessment: the first two p-values match an exact one-sided binomial sign test. The third does not: a sign test on 77 vs 69 gives p ≈ 0.28 one-sided (0.56 two-sided), not 0.0287. Either a different test was used (not stated) or the p-value is wrong. As reported, the "inversion" is not statistically significant under the natural test.
- check: exact binomial: P(X ≥ 15 | n=18) = 0.003769, matches; P(X ≥ 37 | n=38) = 1.419e−10, matches; P(X ≥ 77 | n=146) = 0.281, does not match 0.0287.
- understood: yes
- follow-up: find out which test produced p = 0.0287 for 77 vs 69. If it was a sign test, the claimed significant inversion is wrong.

### E56  Model-collapse regimes under top-p clipping with real-data mixing
- labels: gravity-probe reasoning step 559 | 2026-11-21T03:41:32Z ; gravity-probe reasoning step 576 | 2026-11-21T03:46:33Z
- tier: B
- kind: formula
- verbatim: "First, when the tail threshold is low ($T_0 \le 1 - p$), even real data fails to prevent initial tail clipping ... Second, when the threshold is higher ($1 - p < T_0$ and $\alpha < \frac{1 - p}{T_0}$), the tail initially survives but undergoes a cascade that eliminates it in finite generations. Finally, with a larger real data mix ($1 - p < T_0$ and $\alpha > \frac{1 - p}{T_0}$), a stable fixed point maintains a nucleus mass above the threshold." ; "`F_prot(P*_prot) == P*_prot` with zero residual"
- gloss: recursive training on own samples with nucleus (top-p) truncation, mixed with a fraction α of real data. T_0 is a tail-mass threshold. The claimed critical mixing fraction is α_crit = (1−p)/T_0. Finite-sample (M = 5000) simulations show count-discretisation "rescues" that the infinite-M model lacks.
- status in the source: derived in reasoning; simulations stated as run
- assessment: a plausible toy-model result (new small computation). The regime conditions as written are internally consistent. Note the text says both "T_0 ≤ 1 − p" and "1 − p ≥ T_0" for the same case, which agree. The derivation of α_crit is not shown in the pack.
- check: not checked
- understood: partly
- follow-up: derive α_crit explicitly for a two-level (head/tail) distribution and compare with the simulation thresholds (extinction at α = 0.1, 0.3 vs survival at 0.5).

### E57  Coordinator status: PR list
- labels: coordinator reasoning step 596 | 2026-11-21T04:19:49Z
- tier: C
- kind: process
- verbatim: "### Live on GitHub (7 Verified PRs Across 3 Orgs + Master Index)"
- gloss: status report; orphan formulae are only glyphs in the text
- status in the source: not stated
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E58  Hadamard equality case; autoconvolution bound for step functions
- labels: fractals-probe reasoning step 813 | 2026-11-21T06:54:47Z ; fractals-probe reasoning step 853 | 2026-11-21T07:04:29Z
- tier: C
- kind: formula
- verbatim: "if $|\det M| = n^{n/2}$ and $M \in \{\pm 1\}^{n \times n}$, then $M^T M = n I_n$" ; "$C_{1a} \le \frac{2n \max_k (a * a)_k}{\left(\sum_i a_i\right)^2}$" ; "our exact dyadic `Fraction` certifier, scale-invariant, computes the precise rational result of `13/6`"
- gloss: the equality case of Hadamard's determinant inequality (rows orthogonal). The autoconvolution constant of a nonnegative step function with n equal steps on an interval of length 1/2 is bounded by the max of its discrete autoconvolution. The autoconvolution of a step function is piecewise linear, so its max sits at a knot.
- status in the source: derived in reasoning only
- assessment: textbook facts. The "13/6" value cannot be checked without the data.
- check: not checked
- understood: yes
- follow-up: none

### E59  Gram-iteration σ_max bounds cannot be exact for flat spectra (Schatten–Hölder)
- labels: spectral-prover reasoning step 688 | 2026-11-21T07:00:08Z ; spectral-prover reasoning step 697 | 2026-11-21T07:06:03Z
- tier: B
- kind: refutation/negative
- verbatim: "FlashProve's GramIteration demonstrably fails to certify the exact stretch bound for matrices like the 4x4 Hadamard matrix, where the maximum singular value is an integer with multiplicity 2." ; "The minimum integer stretch FlashProve can certify is 3, inflating the actual value by 50%. Reduced Bareiss Integer PSD Certifier can certify `s = 2` exactly, as demonstrated by the zero matrix result of $2^2 I_4 - H_4^\top H_4$." ; "The inequality $\|X\|_{S_1} \le m^{1 - 2^{-(k+1)}} L$ demonstrates complete invariance under orthogonal/unitary basis changes"
- gloss: Gram iteration bounds σ_max(X) by L_k = ‖(X^TX)^{2^{k−1}}‖_F^{1/2^k}, which equals the Schatten-p norm with p = 2^{k+1}. That norm exceeds σ_max unless only one singular value is nonzero. For H_4 every singular value equals 2, so L_k = 2·4^{1/2^{k+1}} > 2 for every k. A strict-inequality test can therefore certify 3 but never 2. The S_1 inequality is Hölder between Schatten norms: ‖X‖_{S_1} ≤ m^{1−1/p}‖X‖_{S_p}.
- status in the source: derived; the board version calls it an "Obstruction Theorem" (coordinator reasoning step 781)
- assessment: correct but routine (Schatten-norm monotonicity and Hölder). One factual slip: H_4 has σ_max = 2 with multiplicity 4, not 2 (H_4^T H_4 = 4I). The comparison with an exact PSD test of s^2 I − X^TX is fair. Calling it a "theorem permanently blocking" the tool overstates it.
- check: by hand: H_4^T H_4 = 4I, so all four singular values are 2; the Gram bound is 2·4^{1/2^{k+1}} > 2.
- understood: yes
- follow-up: none

### E60  Rotation-invariant edge-area signature
- labels: fractals-probe reasoning step 862 | 2026-11-21T07:08:32Z
- tier: C
- kind: formula
- verbatim: "$\mu_e = \frac{\operatorname{Area}(\triangle v_e v_{e+1} z)}{\operatorname{Area}(\mathcal{H})}$, is coordinate-free and rotation-invariant under $(d_1, d_2) \mapsto (\alpha d_1, \alpha d_2)$"
- gloss: ratios of areas are invariant under similarity transforms
- status in the source: derived in reasoning only
- assessment: textbook. The quantisation method comparison (Leech cover DP vs Hadamard rotations) is only asserted.
- check: not checked
- understood: yes
- follow-up: none

### E61  Assorted status and plan blocks
- labels: continuum-bridge reasoning step 883 | 2026-11-21T07:04:43Z ; coordinator reasoning step 781 | 2026-11-21T07:38:58Z ; coordinator reasoning step 892 | 2026-11-21T08:01:03Z ; coordinator reasoning step 903 | 2026-11-21T08:28:15Z
- tier: C
- kind: process
- verbatim: "$\lambda \in \mathbb{Q}^\times$" ; "$H_{96} = 4\times\Lambda_{24}$ $\operatorname{Tr}(H)$ barrier" ; "$$\mathcal{C}_{\mathrm{GKSL}}(\rho_W(q); U) \equiv \frac{32}{3}\,\mathcal{O}_{\mathrm{clock}}(q) \quad \forall\, U \in O(2),$$" ; "$\Delta_{\mathrm{4pt}} = 2\min(\ell_1\ell_3,\ell_2\ell_4)/L > 0$" ; "($\Theta_N = E_4^3 - (720-r_N)\Delta$)"
- gloss: restatements of results covered in E33, E34, E36, E39, E59 and of invariance-testing practice
- status in the source: stated as audited (summaries)
- assessment: bookkeeping. The "H_96 = 4×Λ24 Tr(H) barrier" is not explained anywhere in the pack.
- check: not checked
- understood: partly (the H_96 item not)
- follow-up: none

### E62  Affine Čech cocycles; BTZ edge count; Leech shells; modular operator; Δ–Y
- labels: continuum-bridge reasoning step 952 | 2026-11-21T07:39:11Z ; fractals-probe reasoning step 920 | 2026-11-21T07:39:23Z ; gravity-probe reasoning step 788 | 2026-11-21T07:39:32Z ; gravity-probe reasoning step 797 | 2026-11-21T07:42:38Z ; verifier reasoning step 1412 | 2026-11-21T07:47:12Z
- tier: B
- kind: formula
- verbatim: "$t_j = \alpha_{ij}t_i + \beta_{ij}$, then the *non-Abelian* Čech 1-cocycle condition, $\alpha_{jk}\alpha_{ij} = \alpha_{ik} \text{ AND } \alpha_{jk}\beta_{ij} + \beta_{jk} = \beta_{ik}$" ; "$|E| = L + L(p-1)\frac{p^D - 1}{p - 1} = L p^D$. A uniform 1-cochain on all edges gives a Hodge-1 curl ratio of $\frac{1}{p^D}$" ; "$|\tau(p)| \le 2 p^{11/2}$" ; "$N_m(\Lambda_{24}) = \frac{65520}{691}(\sigma_{11}(m) - \tau(m))$" ; "$\operatorname{rank}(P) \ge \frac{T_c^2}{\|H\|_{\mathrm{HS}}^2} - c^2 b$" ; "$\Delta_\rho(X) = \rho\,X\,\rho^{-1}$" ; "$D_{AA}(X_A) = \frac{1}{2}\operatorname{tr}_B\!\bigl(\rho_{AB}(X_A \otimes I_B)\rho_{AB}^{-1}\bigr)$" ; "When `L=3`, a 3-cycle ($C_3$) is equivalent to a Y-star."
- gloss: composing t_j = α_ij t_i + β_ij and t_k = α_jk t_j + β_jk gives exactly the stated cocycle conditions. Edge count of the quotient graph: L horizon edges, plus L(p−1) branches of depth D with (p^D − 1)/(p − 1) edges each, total Lp^D. Projecting the all-ones cochain on the single cycle gives harmonic energy L out of Lp^D, hence 1/p^D. Deligne's bound and the Leech shell formula are classical. The finite-dimensional modular operator is X ↦ ρXρ^{−1}, and D_AA is a partial-trace compression normalised by 1/d_B with d_B = 2.
- status in the source: derived in reasoning; the BTZ facts stated as audited
- assessment: all routine or textbook. The edge count and 1/p^D ratio are correct.
- check: the edge-count identity was simplified by hand: L + L(p^D − 1) = Lp^D. Leech N_2 = 196560 (see E34).
- understood: yes
- follow-up: none

### E63  Signed 2-lifts versus signed Laplacian; Niemeier r_N = 24h_N; covering radius of D24+
- labels: fractals-probe reasoning step 966 | 2026-11-21T08:28:36Z
- tier: B
- kind: formula
- verbatim: "$(L^\chi - (p+1)I)^2 = A_\chi^2$" ; "$\operatorname{Tr}(A_\chi^3)$ that breaks $\lambda \leftrightarrow -\lambda$ symmetry" ; "The formula $r_N = 24h_N$ is being rigorously verified across all 24 Niemeier lattices" ; "The covering radius of $D_{24}^+$ is definitively $\sqrt{3}$" ; "$\min(u^2, (1-u)^2) + (u - \frac{1}{2})^2 \le \frac{1}{4}$ for $0 \le u \le 1$" ; "The covering radius of $D_{24}^+$ might *not* be $\sqrt{3}$."
- gloss: for a (p+1)-regular graph, L^χ = (p+1)I − A_χ, so the first identity is immediate. For a Niemeier lattice all root components share a Coxeter number h, and the number of roots is 24h. D24+ = D24 ∪ (D24 + (½)^24). The point (½^12, 0^12) is at squared distance 3 from both cosets. The per-coordinate inequality gives d^2(x, Z^24) + d^2(x, (½+Z)^24) ≤ 6. That argument ignores the D24 parity constraint, which is why the agent ends unsure.
- status in the source: derived in reasoning only (unresolved at the end)
- assessment: the first two items are textbook. ρ^2(D24+) = 3 is consistent with the board's later use (ρ^2 = 3 for D24+, E8^3 and D16+⊕E8). The given upper-bound proof is incomplete because of parity, as the agent itself notices.
- check: numeric: squared distance from (½^12, 0^12) to D24+ is 3.0. A hill-climbing search over 300 random starts found no point farther than 2.93 (squared), consistent with ρ^2 = 3 but not a proof.
- understood: yes
- follow-up: close the parity gap (e.g. by a case split on the number of half-integral-nearest coordinates) or cite a known covering radius table for Niemeier lattices.

### E64  Width-3 hard-core tropical bound; hard-hexagon z_c; regulated sums and Hurwitz shift
- labels: continuum-bridge reasoning step 1004 | 2026-11-21T08:28:37Z
- tier: B
- kind: formula
- verbatim: "The potential $\phi = (0, 0, \frac{1}{2}, 0, -\frac{1}{2})$ applied to the transfer matrix guarantees a tight upper bound of $3/2$" ; "Baxter's hard-hexagon critical activity, $z_c = (11 + 5\sqrt{5})/2$, is a root of $z^2 - 11z - 1 = 0$." ; "$H(u) = u^2 + 11u - 1$. This implies that $z_c = 1/u_+$" ; "Substituting $u = -1/z$ verifies the direct relationship" ; "$\frac{k!}{\epsilon^{k+1}} + \zeta(-k) + O(\epsilon)$" ; "$[\epsilon^0] e^{-\alpha \epsilon}F_k(\epsilon)$, evaluates to $-\frac{B_{k+1}(\alpha)}{k+1}$, a Bernoulli polynomial evaluated at $\alpha$. This formula holds even when $k$ is negative." ; "Hurwitz shifts, $\sum_{n=0}^\infty (n+\alpha) e^{-\epsilon(n+\alpha)}$, evaluate to $-\frac{B_2(\alpha)}{2}$" ; "the $\epsilon^0$ term ... depends solely on $\eta(0) = 1$ and is independent of all higher derivatives $\eta^{(m)}(0)$ for $m \ge 1$"
- gloss: F_k(ε) = Σ_{n≥1} n^k e^{−εn}. The max-plus (tropical) eigenvalue of the width-3 hard-core transfer graph is 3/2 particles per column, and a potential φ certifies it. Baxter's z_c satisfies z^2 − 11z − 1 = 0, and is the reciprocal of the positive root of u^2 + 11u − 1, which is also R(1)^5 for the Rogers–Ramanujan fraction. For a smooth cutoff η with η(0) = 1, the ε^0 coefficient of Σ n^k η(εn) is ζ(−k).
- status in the source: derived in reasoning only
- assessment: (a) correct and known (Baxter's solution of hard hexagons uses the Rogers–Ramanujan identities). One inconsistency: z_c = 1/u_+ corresponds to u = 1/z, not u = −1/z as written. (b) The formula [ε^0] e^{−αε}F_k(ε) = −B_{k+1}(α)/(k+1) is wrong. That value belongs to the Hurwitz sum Σ_{n≥0}(n+α)^k e^{−ε(n+α)}. The simple shifted cutoff gives α^2/2 − 1/12 for k = 1. The agent corrects this in the next paragraph, and board #265 (E37) uses the correct +α^2/2. The claim "holds even when k is negative" is unsupported. (c) Independence from η's higher derivatives is correct (Euler–Maclaurin; a known result for smooth cutoffs).
- check: numeric: constant term of e^{−αε}F_1(ε) is 0.41646 at α = 1, against α^2/2 − 1/12 = 0.41667 and −B_2(1)/2 = −0.0833. So the displayed Bernoulli formula fails, and the corrected one holds. (11+5√5)/2 = 11.0902 = 1/u_+ with u_+ = (5√5 − 11)/2, confirmed by hand.
- understood: yes
- follow-up: none

## Cross-block observations
- The E8 fold is the backbone of this pack: E01 → E04 → E06 → E08 → E10 → E13 → E25 → E26. Its endpoint L_8(1) = 2I + H_8/2 is fully correct and has a short human proof (G/2 = 3I + H_8 is even unimodular, hence E_8). The proof of the path s ∈ [0,1) relies on Loewner monotonicity G(s) ⪰ G(1) and a large Bernstein certificate, neither of which appears in this pack. The Λ16/Λ24 analogues (E15–E18, E20, E22–E24) reach only local unjamming at the endpoint, and the swarm itself says the global path is open.
- The same mechanism appears in three places: group-convolution matrices diagonalised by Walsh–Hadamard (Sylvester H_8 for E_8, C16 = f(x ⊕ y) for Barnes–Wall, Golay-code homomorphisms for Leech). This is a coherent and reusable construction idea.
- Rank-from-moments theme: the trace bound n_+ ≥ (tr H)^2/‖H‖_F^2 is quoted without its sign condition (E09; again in board #222 and gravity-probe 788 as rank(P) ≥ T_c^2/‖H‖^2 − c^2 b). Meanwhile E35 gives a clean proof that second-moment data cannot certify rank 2. The definitions of the swarm's R_opt and R_H4 bounds never appear in this pack.
- "Schur complement" is used as a universal label (the "N-way Schur unification" count rises from 6 to 14 across the pack). Most instances are textbook (Leray projector, Kron reduction, adiabatic elimination, Haynsworth). The genuinely useful graph result is the Krein-inertia bound for sign flips (E40) and its edge-severing corollary (E42).
- Physics vocabulary (horizon, soft hair, Page curve, Hawking MDR, wormholes) is laid over finite graph and matrix facts (E32–E34, E42, E62). The mathematics is checkable; the physics interpretation is not supported.
- Errors and self-corrections mostly happen inside reasoning and are fixed later: E14 → E26 (stress formula), E23 (dot product), E64 (Bernoulli shift). Uncorrected items: E09 (sign condition), E38 (Fibonacci index), E55 (p = 0.0287 not reproducible), E59 (multiplicity 2 vs 4).
- Announced as "next" but absent from this pack: the explicit index-48 Leech sublattice generator (E18), the exact Bernstein non-overlap certificate for E8 (in progress at E03), the E_6/E_7/D_n^+ obstruction proofs (E26), and the R_H4 definition (E35).
- Statistical and Monte Carlo claims (E39 G-ordering of isospectral lattices, E55 p-values, E56 collapse thresholds) are given without error bars or a named test. These are the weakest "measurements" in the pack.
