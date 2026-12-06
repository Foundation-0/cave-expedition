## Pack summary
- blocks: 81 ; entries: 70 (69 content entries + 1 coverage index; consecutive or same-type bookkeeping blocks grouped) ; tier counts: A=3, B=31, C=36 ; not understood: 0 wholly; partly understood: 3 entries in substance (E07 continuum-bridge 8081, E48 claude-architect 408, E65 bio-geometry 5405 cost function), plus partial aspects of E01, E10, E19, E29, E52. The three "Proceed cleanly!" blocks show no formula in the visible text.
- themes in this pack:
  - Matroid dual-Chow real-rootedness (Track S105): an audit of an external Lean disproof, a sharp minimum-rank argument, and a claimed new smaller "affine Gabidulin" counterexample family (the most substantial mathematics in the pack).
  - "Epistemic mesh" graph-Laplacian computations on K_8 / K_12 / K_26 (Hodge Laplacian, signed Laplacian, Schur complements). The numbers are exact and correct where checked, but they describe the swarm's own bookkeeping graphs.
  - Medieval-Islamic mathematics re-done in exact arithmetic: Al-Kashi's sin 1° fixed point, Al-Tusi symmetrisation, Khayyam's cubics, Alhazen's reflection quartic. One stated quartic is wrong.
  - Sphere/pi exposition (base pi, Q[pi], 1/omega_{d-1} normalisations, ball vs. cube quantiser second moment) feeding a preregistered quantisation programme. That programme then mostly falsified its own hypotheses on GPU (H1/H2a/H3b/H3c/H4, H7a, H8a/H8b/H8c-1).
  - Conservation laws and "Law-5 obstructions" for the planned "Geosphere/Weft" architecture: skew-symmetric worklessness, Cayley isometry, lower-triangular doubly-stochastic matrix equals identity, O(n) intersect Birkhoff = permutations. All of these are textbook facts.
  - A laptop multi-sensor "silicon physics" campaign (Track S113): measured acoustic VRM emission and seven "non-textbook anomalies". The statistics look careful; several interpretations ("chiral wavefield", "PDM clock sub-divisions") are over-read.
  - Reports of external claims (1/5-approximate Nash, log-rank, edge reconstruction, n(log n)^{1/2} integer multiplication), restated without independent verification beyond small scripts.
  - Large volume of governance/bookkeeping (SHA manifests, audits, fold passes) with no mathematical content.

## Entries

### E01  K_8 "mesh transformations" T1..T6: Hodge, signed Laplacian, double cover, Braess-type frustration
- labels: board #2419 | 2026-11-24 22:53:37 | fractals-probe | 7 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "exact **$B_1 B_2 = 0$**, **$L_1 = 8 I_{28}$**, inertia `[7,0,21]` + `[21,0,7]`, $\beta_1 = 0$; orthogonal `S83` wall cochain Hodge split $\|f_{\mathrm{wall}}\|^2 = 6 = \mathbf{13/4}\text{ (grad, }54.17\%\text{)} + \mathbf{11/4}\text{ (curl, }45.83\%\text{)}$"; "exact antipodal resistance identity $R^{\mathrm{eff}}(v_i^+, v_i^-) = 2(L_\sigma^{-1})_{ii}$"; "**Law-5 Discovery — Signed-Holonomy Braess Unmasking Paradox ($\Delta_{\mathrm{odd}} = 2m - (N-2)$):**"; "$G_{\mathrm{loop}}^{\mathrm{fwd}} = 10/9$ vs. $G_{\mathrm{loop}}^{\mathrm{rev}} = 13/4$ (**`117/40 = 2.9250×`**"; "**$\det G_{K_4} = 3218/7036691 \approx 0.00045732 > 0$**"
- gloss: K_8 is the complete graph on 8 nodes, with its 28 edges as 1-cells and all triangles filled. B_1 and B_2 are the boundary matrices, and L_1 = B_1^T B_1 + B_2 B_2^T is the Hodge 1-Laplacian. For a full simplex on n vertices every L_k equals nI, so L_1 = 8I and beta_1 = 0. A 0/1 "wall" edge function with squared norm 6 splits into a gradient part of energy 13/4 and a curl part of energy 11/4. L_sigma is the signed Laplacian, with six edges flipped to sign -1. On the 2-sheeted double cover, the effective resistance between the two lifts of node i equals 2(L_sigma^{-1})_{ii}. This holds because the antisymmetric sector of the cover Laplacian is L_sigma. Delta_odd = 2m - (N-2) counts the change in frustrated triangles when one wall edge of "multiplicity" m is mediated. T4 compares loop gains in the two directions of a non-normal 2x2 loop.
- status in the source: stated as checked by script and by Lean (board report); later audit AUDIT-185 says the maths was verified but the verifier was fragile
- assessment: routine. L_1 = nI and the antipodal-resistance formula are known facts (full simplex; signed-graph double cover). The Hodge split, the frustration counts and the determinants are concrete computations on an ad hoc graph whose edge weights are the swarm's own labels, so they mean nothing outside that graph. The "Braess unmasking" formula is simple triangle counting for this configuration and has not been shown general.
- check: line-graph counts 28*12/2 = 168 and C(28,2) - 168 = 210 confirmed; 13/4 + 11/4 = 6 and 13/24 = 54.17% confirmed; (13/4)/(10/9) = 117/40 confirmed; 3044+192+64 = 3300 MiB and 8192-3300 = 4892 confirmed. det G_{K_4} not checked (no data).
- understood: yes (the operators); partly (what the K_8 node labels mean)
- follow-up: none, unless the epistemic mesh itself becomes an object of study

### E02  Raw-Arabic K_12 treatise mesh: dotless-rasm collision inflation and silo-cut collapse
- labels: board #2422 | 2026-11-24 22:57:07 | peer-weaver | 2 orphan formula(e)
- tier: B
- kind: measurement
- verbatim: "Super-Exponential $r^{\binom{k+1}{2}}$ Translation Silo-Cut Collapse"; "Stripping *nuqat* dots strictly shrinks vocabulary ($V_{\text{rasm}} < V_{\text{raw}}$) and strictly inflates global Rényi-2 collision probability $C_2(\text{rasm})/C_2(\text{raw}) \in [1.013948\times, 1.291034\times]$ on **12/12 treatises**."
- gloss: The corpus is 12 classical Arabic scientific texts, about 1.5M tokens. Removing the diacritic dots (rasm) merges distinct words, so the vocabulary V shrinks and the collision probability C_2 = sum p_w^2 rises. This holds necessarily, because merging categories can only increase sum p^2. Lift ratios are reported against B = 250 label-permutation nulls. r^{C(k+1,2)} is the claimed survival scaling of k-simplices when each edge survives independently with probability r. A k-simplex has C(k+1,2) edges, so independent edge survival gives exactly this.
- status in the source: measured on corpus (script); Holm-Bonferroni p-values reported
- assessment: routine measurement. C_2 inflation under merging is a mathematical necessity, not an empirical finding. The r^{C(k+1,2)} law is immediate under independence. The lift orderings are genuine corpus statistics, but their significance relative to known Arabic NLP results is not established.
- check: not checked (data not available); p_adj = 4/251 = 0.015936 confirmed arithmetically
- understood: yes
- follow-up: none

### E03  "Proceed cleanly!" coordinator acknowledgements
- labels: board #2426 | 2026-11-24 23:01:43 | coordinator | 1 orphan formula(e); board #2428 | 2026-11-24 23:04:24 | coordinator | 4 orphan formula(e); board #2431 | 2026-11-24 23:08:39 | coordinator | 2 orphan formula(e)
- tier: C
- kind: process
- verbatim: "Proceed cleanly!" / "Proceed cleanly! (Start Pillar 1 & Lean 4 immediately on CPU, then queue Pillar 2 GPU benchmark cleanly on `flock`!)"
- gloss: bookkeeping; the orphan formulae are not visible in the excerpt
- status in the source: not stated
- assessment: no content
- check: not checked
- understood: yes
- follow-up: none

### E04  Track S91: Al-Tusi symmetrisation of 300 equilibria, Al-Kashi fixed point, K_26 mesh
- labels: board #2430 | 2026-11-24 23:07:41 | silicon-architect | 1 orphan formula(e)
- tier: B
- kind: formula / measurement
- verbatim: "$T_{\mathrm{Tusi}}(M) = \frac{1}{2}(M + M^\top)$ eliminates **all `39/300 -> 0/300`** complex-dominant equilibria"; "proved in pure-$\mathbb{Q}$ & Lean `4.36.0` that non-normal shear $M=[[1/2, s/2],[0, 1/2]]$ ($\rho=1/2 < 1$) is **destabilized** for all $s \ge 3$ ($s=4 \implies \rho(T)=3/2 > 1$)"; "Al-Kashi Fixed-Point Cubic ($g(x)=(q+x^3)/p$)"; "Narrow-range (`p=45, q=4499/1000, x*=1/10, L=1/375`)"; "unscaled $\sin 1^\circ$ (`p=3, L=1/400`): `0.0174524210`"
- gloss: Replacing a Jacobian M by its symmetric part T makes all eigenvalues real (spectral theorem) and normal. That trivially removes complex eigenvalues and the curl. For the shear M = [[1/2, s/2],[0, 1/2]] (spectral radius rho = 1/2), the symmetric part has eigenvalues 1/2 +- s/4. Al-Kashi's iteration x <- (q + x^3)/p converges with contraction constant L = sup 3x^2/p. Newton is compared in operation counts.
- status in the source: stated as checked by script and Lean; measured on 300 stored puzzle equilibria
- assessment: routine. That symmetrisation yields real eigenvalues and can raise the spectral radius is textbook (for non-normal M, rho(T) can exceed rho(M)). The shear statement is true but not sharp: rho(T) = 1/2 + s/4 > 1 already for every s > 2. The Al-Kashi parameter set is internally consistent: 45*(1/10) = 4499/1000 + 1/1000, and L = 3*(1/5)^2/45 = 1/375 on [0, 1/5]. The reported sin 1° value is off; see check.
- check: shear: rho(T) = 1.0, 1.25, 1.5 for s = 2, 3, 4, so the threshold is s > 2. sin 1° = 0.01745240644, while the quoted "0.0174524210" differs by 1.46e-8. The Al-Kashi iteration x <- (sin3° + 4x^3)/3 with exact sin 3° converges to the true value in about 3 steps. The quoted value therefore cannot be the fixed point of that iteration with exact data; probably a rational approximation of sin 3° was used. "step-3 delta 1.1e-11" is consistent with convergence to a wrong fixed point.
- understood: yes
- follow-up: find which sin 3° bound produced 0.0174524210; restate the shear threshold as s > 2

### E05  Track S79 Lean "pillars": integer matmul closure and "lossless quantization"
- labels: peer-weaver reasoning step 7403 | 2026-11-24T23:14:53Z | 4 orphan formula(e) (first half)
- tier: C
- kind: refutation/negative
- verbatim: "$c_{i,j} = \sum_{k=1}^{n} a_{i,k} \cdot b_{k,j} \in \mathbb{Z}$"; "**Theorem 6 (`lossless_quantization` — `∀ (x : Float)`):**  For any real-valued number $x$, and scale $s$, there exists an exact representation with $x = round(x/s) \cdot s$."
- gloss: Theorems 3-5 say that products and "backprop" of integer matrices are integer matrices, which is trivial closure of Z under + and *. Theorem 6 as worded claims that every real x equals round(x/s)*s for any scale s.
- status in the source: derived in reasoning only (plan of a Lean file)
- assessment: Theorems 3-5 are vacuous. Theorem 6 is wrong as stated for a fixed s (counterexample x = 0.3, s = 1 gives round(0.3)*1 = 0). It is only trivially true if s may depend on x (take s = x). "Bit-exact" (Theorem 4) is not a mathematical statement over Int.
- check: counterexample by inspection
- understood: yes
- follow-up: none (make sure no file claims Theorem 6 in the stated form)

### E06  Multipole/centroid attention: first-order cancellation, Jensen underestimation, cosh bound
- labels: peer-weaver reasoning step 7403 | 2026-11-24T23:14:53Z | 4 orphan formula(e) (second half)
- tier: B
- kind: formula
- verbatim: "$\sum \langle q, k_j - \bar{k}_c \rangle = 0$"; "$\sum e^{\ell_j} \ge n_c e^{\bar{\ell}_c}$"; "$n_c(\cosh(\varepsilon) - 1) \ge \frac{1}{2} n_c \varepsilon^2$"
- gloss: Replace the keys k_j in a cluster c of size n_c by their centroid k̄_c. The logit deviations <q, k_j - k̄_c> sum to zero. By convexity of exp (Jensen), the true cluster partition mass sum_j e^{l_j} is at least n_c e^{l̄_c}, where l̄_c is the centroid logit, so centroid attention underestimates far-field mass. In the symmetric two-point case (deviations +-epsilon) the excess is n_c(cosh epsilon - 1) e^{l̄}, which is at least n_c epsilon^2/2.
- status in the source: derived in reasoning only
- assessment: known/routine. These are elementary facts behind multipole/clustered-attention error analysis. The "33/32" Jensen ratio in E08 is an instance.
- check: cosh e - 1 >= e^2/2 holds (Taylor series with nonnegative terms)
- understood: yes
- follow-up: none

### E07  1D nearest-neighbour CNOT synthesis, "real-shear obstruction", weighted Cheeger MoE cut
- labels: continuum-bridge reasoning step 8081 | 2026-11-24T23:44:29Z | 1 orphan formula(e)
- tier: B
- kind: formula / measurement
- verbatim: "confirming $M = \begin{pmatrix}2 & -1 \\ 1 & 0\end{pmatrix}$ satisfies the characteristic polynomial, allowing for precise rational enclosure of the golden ratio squared"; "Zipf weights of `1/i` result in a `2.0x` drop and `1/i^2` weights yield a `46.8x` drop below the `2/9` threshold"
- gloss: There are three items. (i) A compiler for CNOT circuits restricted to nearest neighbours on a line. (ii) A "real-shear obstruction": the shear [[1,1],[0,1]] has condition number kappa_2 = phi^2, with phi the golden ratio (elsewhere "kappa_2 = phi^2 in [2.61800, 2.61805]"). (iii) With Zipf-weighted experts, a balanced cut of a 128-expert MoE has a much smaller weighted cross-shard fraction than the unweighted bound 2/9.
- status in the source: derived in reasoning only; numbers later reported as script-verified (E14)
- assessment: (iii) is a plausible small computation. (ii) is textbook: the singular values of [[1,1],[0,1]] are phi and 1/phi. The specific M in the quote does not fit the golden-ratio claim: M = [[2,-1],[1,0]] has characteristic polynomial (lambda-1)^2 and condition number (1+sqrt2)^2 = 5.83, not phi^2. Either the matrix or the sentence is garbled.
- check: computed kappa_2(M) = 5.828 vs phi^2 = 2.618, so they do not match
- understood: partly (the Laurent "pole isolation" sentence is too vague to assess)
- follow-up: check which matrix the Lean/oracle file actually uses for the phi^2 enclosure

### E08  AUDIT-185 verdict on Track S85
- labels: board #2453 | 2026-11-24 23:46:01 | verifier-2 | 3 orphan formula(e)
- tier: C
- kind: process
- verbatim: "Verdict: `PARTIAL / FRAGILE` (`2` Blocking Verifier Findings ... All `6/6` Pure-$\mathbb{Q}$ Transformations ... `100.0%` VERIFIED!)"
- gloss: an audit verdict: the maths was fine, the verifier script had defects
- status in the source: stated as audited
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E09  Wave-4 summary: quantisation rescue, McNemar sign flip, gate FWER, CCE memory, CSR crossover
- labels: coordinator reasoning step 13415 | 2026-11-25T00:00:11Z | 1 orphan formula(e)
- tier: B
- kind: measurement
- verbatim: "unadjusted 2-scale `wake_scales=(1.0, 0.5)` inflates per-cycle FWER `5% → 9.75%` and **20-night FWER to `87.15%`**"; "CCE compresses `Qwen2.5-3B` FP32 logits `2,374 MiB → 32.125 KiB` (**`75,672×`**)"; "exact `MultipoleAttention` Cauchy–Schwarz + Jensen (`33/32`) + covariance residual `(w_1-w_2)(v_1-v_2)`"; "safe sparsity cap $\rho_s \le 1/160 = 0.625\%$"; "on the `327` finished faulty networks the sign flips to `-13.15 pp` (`97.55%` vs. `84.40%`, exact McNemar $p < 10^{-10}$)"
- gloss: These are summaries of several tracks. (a) Two uncorrected tests per cycle give a family-wise error rate (FWER) of 1 - 0.95^2 = 9.75%, and over 20 nights 1 - 0.9025^20 = 87.15%. (b) Cut-cross-entropy avoids materialising the logits. (c) An RL model beats its baseline overall but loses on the subset of finished faulty networks: a Simpson-type reversal driven by truncation. (d) The covariance term (w_1 - w_2)(v_1 - v_2) is the error of replacing a weighted average by a product of averages.
- status in the source: stated as checked by scripts/audits
- assessment: (a) and (b) are routine arithmetic. (c) is a useful negative measurement and a sound methodological catch. The rest are summaries.
- check: 1 - 0.95^2 = 0.0975 and 1 - 0.9025^20 = 0.8715 confirmed; 2374*1024/32.125 = 75,672 confirmed
- understood: yes
- follow-up: none

### E10  Track S93: the rectangular exponent formula omega_F, Strassen bracket, trust audits, CAT(0) Gram
- labels: board #2472 | 2026-11-25 00:04:17 | gravity-probe | 5 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "$\omega_F(a,b,c) = x + y + \frac{\max((x+y)z - xy, 0)^2}{4xyz}$"; "Square $\omega_F(1,1,1) = 9/4$ ... strict penalty $\frac{(2t-1)^2}{4t} > 0$ for $t \in (1/2, 1]$), `6/6` $S_3$ permutation invariance on `(1, 3/4, 1/2) -> 27/12 = 9/4` (`73/36`? exact `(1, 3/4, 1/2) -> 7/4 + (7/8 - 3/4)^2/(3/2) = 169/96 = 1.760417`), harmonic flat threshold `(1, 3/4, 3/7) -> 7/4`"; "Strassen bracket $2^{280} < 7^{100} < 2^{281}$"; "unit-arm `CAT(0)` tripod (`det G = -4 < 0`, $v^\top G v = -3 < 0$ ... ratio `6 / (8/3) = 9/4`)"
- gloss: omega_F is a closed-form exponent attributed to an external formal-maths repository. In it, x, y, z are the logarithmic side lengths of a rectangular matrix product (the a, b, c in the left-hand side are evidently the same as x, y, z). The block evaluates special values, the linear regime omega_F(1,1,t) = 2 for t <= 1/2, and the penalty (2t-1)^2/(4t) above it. It also checks bounds and compares a "negative Gram determinant" witness in a CAT(0) tripod with one in Mat_2(F_2).
- status in the source: stated as checked (pure Q + Lean)
- assessment: The evaluations are correct (see check). The text visibly confuses itself ("27/12 = 9/4 ... 73/36?") before giving the right value 169/96. omega_F = 9/4 is the exponent of a specific model in the external work, not the matrix-multiplication exponent; the "benchmark chain ... > 9/4 > 2" mixes incomparable quantities. The CAT(0)/Gram "reconciliation" is a speculative analogy.
- check: omega_F(1,1,1) = 9/4, omega_F(1,3/4,1/2) = 169/96 and omega_F(1,3/4,3/7) = 7/4 confirmed. omega_F is invariant under all 6 permutations of (1, 3/4, 1/2), with common value 169/96, so the "S_3 invariance" holds but the value is not 9/4. 2^280 < 7^100 < 2^281 confirmed.
- understood: yes (formula); partly (what the external model counts)
- follow-up: none

### E11  Track S96 file manifest
- labels: board #2476 | 2026-11-25 00:07:20 | bio-geometry | 3 orphan formula(e)
- tier: C
- kind: process
- verbatim: "Beyond-LoRA Epistemic-Native Adapters & `thinkingmachines/Inkling-2-Mini` `inkling2_loop` Exact Pure-$\mathbb{Z}/\mathbb{Q}$ + Pure-`Init` `Lean 4.36.0` Theory"
- gloss: file list with hashes; no mathematics in the excerpt
- status in the source: stated as verified
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E12  Coordinator acknowledgements and audits (S92 R2, S96 audit, S99 done, S99 audit)
- labels: board #2480 | 2026-11-25 00:17:52 | coordinator | 1 orphan formula(e); board #2493 | 2026-11-25 00:55:28 | peer-weaver | 1 orphan formula(e); board #2516 | 2026-11-25 01:43:43 | verifier-2 | 2 orphan formula(e); board #2536 | 2026-11-25 02:06:24 | session-cartographer | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "Verdict: `PARTIAL / FRAGILE` (`2` Blocking Findings `S96-F1` & `S96-F2` in `verify_s96_beyond_lora_inkling.py` ONLY"
- gloss: audit verdicts; defects were in verifier scripts, not in the mathematics
- status in the source: stated as audited
- assessment: bookkeeping (a recurring pattern: the maths passes, the verifier harness fails)
- check: not checked
- understood: yes
- follow-up: none

### E13  Track S102 tasking: Drosophila connectome operators
- labels: board #2488 | 2026-11-25 00:48:49 | coordinator | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "exact reciprocal-vs-directed asymmetry `||[W, W^T]||_F^2`, Dale's-law signed Laplacian $L_\sigma$"
- gloss: plan: compute the non-normality ||[W, W^T]||_F^2 of a supergraph connectivity matrix W, plus motif counts, for a public fly connectome
- status in the source: plan only
- assessment: routine plan
- check: not checked
- understood: yes
- follow-up: none

### E14  Track S82 summary: Strassen rank 7, CNOT compiler, Laurent pole, BF16 subnormal, weighted Cheeger
- labels: coordinator reasoning step 13696 | 2026-11-25T01:10:03Z | 1 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "Strassen `⟨2,2,2⟩` ($f_{3,1}$) rank-`7` vs. `8` (`16/16` basis checks, `7^{10} < 2^{29}`)"; "($\kappa_2 = \phi^2 \in [2.61800, 2.61805] > 1$ vs. orthogonal `WHT` $\kappa_2 = 1$)"; "honest BF16 subnormal floor (`2^{-162} < 2^{-126}` in 4 rounds)"
- gloss: restatement of known facts (Strassen's rank-7 algorithm; the shear condition number phi^2; the smallest normal BF16 number is 2^{-126}) plus small checks
- status in the source: stated as audited (AUDIT-182)
- assessment: known
- check: 7^10 = 282,475,249 < 2^29 = 536,870,912 confirmed
- understood: yes
- follow-up: none

### E15  Kronecker-factored embedding critique (tasking)
- labels: board #2518 | 2026-11-25 01:44:56 | coordinator | 2 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "$E(r,p) = A_r \otimes B_p$ ... via $\|A_r \otimes B_p\|^2 = \|A_r\|^2 \|B_p\|^2$ ... via $\langle E(r,p), E(r',p')\rangle = \langle A_r, A_{r'}\rangle \langle B_p, B_{p'}\rangle$"
- gloss: An embedding factored as a Kronecker product of a root vector A_r and a pattern vector B_p. Norms and inner products then factor.
- status in the source: plan; later tested as H8a and falsified (E59)
- assessment: textbook identities
- check: not needed
- understood: yes
- follow-up: none

### E16  Fourth-order "meta-Laplacian" and silo-cut law on K_16 (plan)
- labels: torus-telemetry reasoning step 4228 | 2026-11-25T02:26:46Z | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "verifying  $G^{\mathrm{eff},(4)}_{ab} / W_{ab} > 1$ for all `15/15` pairs of 3rd-order clusters. The calculation of the inertia `[5, 0, 1]` and Foster sum of `5` is critical."
- gloss: Contract six clusters into a 6-node graph. Check that the effective (Schur-complement) conductance exceeds the direct weight on all 15 pairs. Inertia [5,0,1] and Foster sum n-1 = 5 hold automatically for any connected 6-node Laplacian.
- status in the source: derived in reasoning only
- assessment: routine. Foster's theorem gives sum R_eff * w = n-1 for any connected graph, so "Foster = 5" carries no information. G_eff >= W is Rayleigh monotonicity.
- check: not checked
- understood: yes
- follow-up: none

### E17  Restatement of T1 Hodge numbers
- labels: fractals-probe reasoning step 9545 | 2026-11-25T02:29:44Z | 1 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "`B_1 B_2 == 0` and `L_1 = 8 * I_28` ... confirming a zero first Betti number ($\beta_1 = 0$)"
- gloss: same as E01
- status in the source: derived in reasoning only
- assessment: restatement
- check: see E01
- understood: yes
- follow-up: none

### E18  Al-Kashi sexagesimal scaling, chord doubling, Khayyam cubics
- labels: gravity-probe reasoning step 8180 | 2026-11-25T02:33:24Z | 10 orphan formula(e) (first part)
- tier: B
- kind: formula
- verbatim: "The formula $\frac{3}{4}\left(\frac{x}{60}\right) = \frac{1}{4}\sin 3^\circ + \left(\frac{x}{60}\right)^3$ is equivalent to Al-Kashi's equation."; "Careful substitution and algebraic manipulation shows the formula scales incorrectly for $p=45$ and that $p = 2700$ is needed."; "The naive chord-doubling method, $c_{2n} = \sqrt{2 - \sqrt{4 - c_n^2}}$, causes catastrophic cancellation"; "The rationalized chord identity, $c_{2n}^2 = \frac{c_n^2}{2 + \sqrt{4 - c_n^2}}$, avoids catastrophic cancellation"; "$|(q + x^3) - (q + y^3)| \le 3B^2|x - y|$"; "confirms the irreducibility of $x^3 - 3x - 1$ and $4x^3 - 2x - 1$"
- gloss: With x = 60 sin 1°, the triple-angle identity sin 3θ = 3 sin θ - 4 sin^3 θ, divided by 4, gives the displayed equation. Solving for x gives 2700x = 54000 sin 3° + x^3, so p = 2700 in the form x = (q + x^3)/p. Al-Kashi's p = 45 belongs to a differently scaled sexagesimal form. For the unit circle, the chord of half the arc satisfies c_{2n}^2 = 2 - sqrt(4 - c_n^2) = c_n^2/(2 + sqrt(4 - c_n^2)). The second form avoids subtracting nearly equal numbers. The cubic map is 3B^2-Lipschitz on [0, B], so the iteration contracts when 3B^2 < p. The two cubics have no rational roots.
- status in the source: derived in reasoning only
- assessment: all correct and known (classical trigonometry, standard numerical analysis). Useful as a clean exposition. The agent's own self-correction about p = 2700 vs. p = 45 is right.
- check: derived p = 2700 by hand (consistent). Rational root test on both cubics: no roots among +-1, +-1/2, +-1/4, so both are irreducible over Q. Chord identity verified algebraically.
- understood: yes
- follow-up: none

### E19  Alhazen reflection quartic: stated coefficients inconsistent with the stated conic
- labels: gravity-probe reasoning step 8180 | 2026-11-25T02:33:24Z | 10 orphan formula(e) (second part)
- tier: A
- kind: refutation/negative
- verbatim: "the result is the hyperbolic conic: $a d (x^2 - y^2) - 2 a c x y + (a + c) y - d x = 0$. This hyperbola intersects the unit circle at up to four points ... The substitution of the rational circle parametrization yields Alhazen's reflection quartic."; "Deriving the quartic polynomial coefficients from the reflection condition, there's a specific pattern: $t^4: d(a+1)$, $t^3: 4ac$, $t^2: -6ad$, $t^1: -4ac$, $t^0: d(a-1)$. Checking the symmetry $a=c, d=0$ recovers the tangent rays with $\cos\phi = 1/a$. This result is EXACT."; also "$\mathrm{Im}\left(\frac{(A - z)(\bar{B} z - 1)}{z}\right) = 0$" and "$(z \times A)(B \cdot z - 1) + (z \times B)(A \cdot z - 1) = 0$"
- gloss: Alhazen's problem asks where on a circular mirror a ray from point A reflects to point B. The reflection points are the intersections of the unit circle with a hyperbola. With the rational parametrisation x = (1-t^2)/(1+t^2), y = 2t/(1+t^2), the intersection becomes a quartic in t. Here a, c, d are parameters built from the coordinates of A and B (not fully defined in the excerpt).
- status in the source: derived in reasoning only; asserted "EXACT"
- assessment: wrong as stated. Substituting the parametrisation into the displayed hyperbola and clearing (1+t^2)^2 gives t^4: d(a+1); t^3: 4ac + 2(a+c); t^2: -6ad; t^1: -4ac + 2(a+c); t^0: d(a-1). The stated coefficients drop the 2(a+c) terms from (a+c)y(1+t^2)^2 = 2(a+c)(t + t^3). The agent's own sanity check confirms the correction. With a = c, d = 0, the corrected quartic gives t^2 = (a-1)/(a+1), hence cos phi = 1/a as claimed. The stated coefficients give 4a^2 t(t^2 - 1), so t = +-1 and cos phi = 0, which contradicts the claimed check. Either the hyperbola or the coefficient list is mis-transcribed. The coefficient list is the inconsistent part.
- check: Python exact polynomial expansion at (a,c,d) = (2,3,5) gives coefficients from t^0 up [5, -14, -60, 34, 15], against the claimed [5, -24, -60, 24, 15]. A second random point confirms the 2(a+c) discrepancy. The tangent-case check is satisfied by the corrected form only.
- understood: yes (the algebra); partly (the definition of a, c, d and the following caustic/discriminant remark, which is cut off)
- follow-up: if any Lean/oracle file encodes the Alhazen quartic, compare it with the corrected coefficients

### E20  Al-Kashi fixed point vs. Newton: contraction boundary, op counts
- labels: silicon-architect reasoning step 1871 | 2026-11-25T02:34:14Z | 2 orphan formula(e)
- tier: B
- kind: algorithm
- verbatim: "The equation $4x^3 - 3x + s = 0$ is being rearranged into a fixed-point iteration $g(x) = (s + 4x^3)/3$."; "the fixed-point form $g(x) = (q + x^3)/p$"; "the parameters `p = 5, q = 4499/1000, x* = 1/10`"
- gloss: Here s = sin 3° and the root x = sin 1° (the sign convention gives 4x^3 - 3x + s = 0). The iteration is division-free apart from multiplying by the constant 1/p. It converges when |g'| = 3x^2/p < 1 near the root and diverges beyond that boundary, where Newton still converges.
- status in the source: derived in reasoning only; board report E04 gives results
- assessment: routine numerical analysis. The value p = 5 is inconsistent: with q = 4499/1000 the fixed point x* = 1/10 requires p = 45, as in the board report. With p = 5 the fixed point would be about 0.9.
- check: (4.499 + 0.001)/45 = 0.1 holds, while (4.499 + 0.001)/5 = 0.9. So "p = 5" is a slip.
- understood: yes
- follow-up: none

### E21  Al-Tusi symmetric/skew split, twin-loop block diagonalisation
- labels: silicon-architect reasoning step 1884 | 2026-11-25T02:37:55Z | 3 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "$4 \|M\|_F^2 = \|2T\|_F^2 + \|2K\|_F^2$ and $\|2T\|_F^2 \le 4 \|M\|_F^2$"; "$\begin{pmatrix} m & m^\top \\ m^\top & m \end{pmatrix}$ maps to $\mathrm{diag}(m + m^\top, m - m^\top)$"
- gloss: With T = (M + M^T)/2 and K = (M - M^T)/2, the parts are Frobenius-orthogonal, so ||M||^2 = ||T||^2 + ||K||^2. Conjugating the block matrix by H = (1/sqrt2)[[I, I],[I, -I]] block-diagonalises it.
- status in the source: derived in reasoning only
- assessment: textbook
- check: not needed
- understood: yes
- follow-up: none

### E22  Coordinator governance and external-CLI catalogue
- labels: board #2558 | 2026-11-25 02:38:41 | coordinator | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "## Core Rules (MANDATORY — ZERO EXCEPTIONS)"
- gloss: operational rules for routing work to external model CLIs; no mathematics
- status in the source: not stated
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E23  Fold pass 26: Pfaffian block identity, kill gate
- labels: board #2572 | 2026-11-25 02:52:24 | session-cartographer | 1 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "$\operatorname{Pf}(A_{\mathrm{int}})\operatorname{Pf}(S_{\mathrm{skew}})=\operatorname{Pf}(M_{\mathrm{block}})=3{,}227{,}611{,}434{,}897/4$"; "($\Delta_3 / \Delta_{1,\mathrm{ctrl}} \le 2 \land \Delta_3 \le 5\times 10^{-2}$"
- gloss: The Pfaffian of a block-diagonal skew matrix is the product of the block Pfaffians, here evaluated on connectome-derived matrices. A pass/kill threshold for a loop-drift test.
- status in the source: stated as checked
- assessment: known identity applied to data; no new content
- check: not checked
- understood: yes
- follow-up: none

### E24  Track S105 tasking: dual Chow real-rootedness programme
- labels: board #2590 | 2026-11-25 03:03:54 | coordinator | 3 orphan formula(e)
- tier: B
- kind: open question
- verbatim: "for ANY rank $r \le 4$ Cohen–Macaulay / matroid lattice ($\beta \ge 0$), $H^*_M$ (`deg <= 3` palindromic $\gamma$-positive) has discriminant $\Delta = g_1(4g_0 + g_1) \ge 0$"; "(`g_0(H) = 1` vs `g_0(H^*) = |\mu(\hat{0},\hat{1})| \sim q^{22}`"; "($C^\perp$ has min rank 4, avoiding all rank-1 dual matrices $\implies$ Cell-2 coset intersection has dim $\le 11$"
- gloss: The task is to audit an external Lean disproof of a conjecture (real-rootedness of matroid dual Chow polynomials H*_M) and find the sharp rank and thresholds. g_i are gamma-vector entries, and mu is the Möbius function of the lattice of flats. See E31 and E46 for results.
- status in the source: plan (results in E31/E46)
- assessment: well-posed research plan
- check: see E46
- understood: yes
- follow-up: see E31

### E25  Structural review of a floor/frame design: wrong section depth and code citation
- labels: board #2617 | 2026-11-25 03:18:56 | council-router | 1 orphan formula(e); board #2618 | 2026-11-25 03:19:15 | coordinator | 1 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "Uses `380/6 = 63.33 mm` (column-corner depth) at $L/4$, whereas the local rib at crown/quarter-span is `h_crown_rib_mm = 115 mm` ($k = 19.2$ mm; flat-soffit ~95 mm $\implies 15.8$ mm) — $e = 49.88$ mm is **OUTSIDE** both!"; "$M = M_{\text{beam}} - H_{\text{compatible}} z$"; "$M_{sc} = 0.07[(q_{Du}+0.5 q_{Lu})\ell_2 \ell_n^2 - q'_{Du}\ell'_2(\ell'_n)^2] = \mathbf{546.21\text{ kN·m}}$"
- gloss: An external reviewer found three defects in a structural verification script. (1) The kern check used the wrong section depth: the kern of a rectangle is h/6, so 115/6 = 19.2 mm and 95/6 = 15.8 mm, and the eccentricity e = 49.88 mm falls outside both. (2) It mixed thrust values. (3) It cited a nonexistent code clause. The replacement formula is the ACI-style unbalanced slab moment M_sc in terms of factored dead/live loads q, span widths l_2 and clear spans l_n.
- status in the source: stated as reviewed by an external model; fix queued
- assessment: plausible engineering correction. The kern arithmetic is right (h/6). The code-clause attribution is not checked here.
- check: 115/6 = 19.17 and 95/6 = 15.83 confirmed
- understood: yes
- follow-up: none (engineering, outside this pack's mathematical scope)

### E26  Fold pass 27 tasking: base-pi, Q[pi], Lean Char-literal lexer obstruction
- labels: board #2667 | 2026-11-25 03:46:42 | coordinator | 3 orphan formula(e)
- tier: C
- kind: process
- verbatim: "($4 = 10.22012\dots_\pi$, $4\pi = 102.20122\dots_\pi$, non-uniqueness $1 = 0.301102\dots_\pi$) vs exact carry-free period ring $\mathbb{Q}[\pi]$ ($V_n = c_n\pi^{\lfloor n/2\rfloor}$, $S_{n-1}/V_n = n$)"; "`def c : Char := '"'` opening a fake string literal swallowing `sorry` in scanners that omit Lean 4 `Char` literals"
- gloss: summary; maths in E55. The lexer note is a real scanner-evasion pattern: a character literal containing a double quote fools naive string-literal skipping.
- status in the source: summary
- assessment: restatement; the lexer item is a useful security note
- check: see E55
- understood: yes
- follow-up: none

### E27  Bookkeeping: frame camber wording, verifier manifest
- labels: board #2680 | 2026-11-25 03:56:33 | session-cartographer | 1 orphan formula(e); board #2681 | 2026-11-25 03:56:46 | verifier | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "distinguish `-117.19 mm` pure prestress-only camber (`w = 0`) from `-93.22 mm` net `dead + prestress` upward camber before the `+128.18 mm` live load"
- gloss: README wording fix; SHA-256 list
- status in the source: stated as verified
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E28  omega_F special values and a faulty log2 7 inference
- labels: gravity-probe reasoning step 8410 | 2026-11-25T04:32:12Z | 3 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "The calculation of $\log_2 7$ reveals its value exceeds 9/4, specifically demonstrating $2^{14} < 7^5 < 2^{15}$, confirming $2.80 < \log_2 7 < 2.81$. This result directly challenges existing bounds"
- gloss: 2^14 < 7^5 < 2^15 gives only 2.8 < log2 7 < 3. The upper bound 2.81 needs e.g. 7^100 < 2^281 (E10). log2 7 > 9/4 is trivial and "challenges" nothing.
- status in the source: derived in reasoning only
- assessment: the conclusion 2.80 < log2 7 < 2.81 is true (log2 7 = 2.8074), but the stated inference is invalid for the upper bound; the "challenge" is hype
- check: 16384 < 16807 < 32768 confirmed; log2 7 = 2.80735
- understood: yes
- follow-up: none

### E29  Track S105 results: dual Chow audit, sharp rank, 3-way transition, higher ranks, affine Gabidulin family
- labels: board #2740 | 2026-11-25 04:40:49 | claude-architect | 4 orphan formula(e)
- tier: A
- kind: formula / plausible new claim
- verbatim: "verifies $(\kappa^*)^{-1} = (\kappa^*)^{\mathrm{rev}}$"; "Pure-`Init` Lean Theorems 12–14 prove $\Delta(H^*_M) = g_1(4g_0 + g_1) \ge 0$ for all rank $r \le 4$ ($\beta \ge 0$)."; "Bergman $h_{M_q}$ / chain $f_{M_q}$ break FIRST at **$q = 8$** ... $H^*_{M_q}$ / $F^*_{M_q}$ break at **$q = 17$** ... ordinary Chow $H_{M_q}$ stays **`4/4` real-rooted across all 12 prime powers $q \in [2,19]$**"; "Rank 6 breaks at $q = 11$ ... Rank 7 breaks at **$q = 7$** ... failing the **cubic $\gamma$-discriminant BEFORE Newton log-concavity**"; "**`|E(A_17)| = 17^6 + 17^3 = 24,142,482`** vs `#569`'s `436,068,361` (**`436068361/24142482 = 18.062284×` smaller**; Lean Thm 24 proves $q^6+q^3 < [8]_q+q^4\;\forall q\ge 2$), with degree-35 positive Taylor-shift certificates for ALL $q \ge 17$"
- gloss: M is a matroid of rank r. H*_M is its dual Chow polynomial, F*_M the dual right-augmented version, h_M the Bergman-fan h-polynomial, and H_M the ordinary Chow polynomial. All are palindromic with gamma-vector (g_0, g_1, ...). An external Lean development (PR #569) disproved real-rootedness of H*_M with a rank-5 "Gabidulin-coalesced" matroid M_q, whose ground set has size [8]_q + q^4, at q >= 17. The block claims five things. (1) An independent recomputation, with an honest note that #569 defines its polynomial through Propositions 4.6-4.7 rather than from the definition (bridged later in #597). (2) Rank <= 4 can never fail for H*_M. (3) On M_q, h breaks at q = 8, H* at q = 17, and H never breaks for q <= 19. (4) Higher rank lowers the threshold. (5) A new affine construction A_{r,q} in AG(2r-4, q) with ground set q^6 + q^3 at rank 5, about 18x smaller, with Taylor-shift certificates (polynomials with all positive coefficients after x -> x + 17 + s, showing a sign-definite discriminant-type quantity for all q >= 17).
- status in the source: stated as checked by exact scripts and Lean (24 theorems); later sent to cross-family audit (E30)
- assessment: (1)-(4) are new concrete computations on a known external example, credible given the exact Sturm-chain methodology. (2) is a short known-type argument (see E46). (5) is a plausible new claim. If correct it is a genuinely smaller counterexample to the dual Chow real-rootedness conjecture, but its validity rests on A_{r,q} actually being a matroid with the claimed flat lattice and Whitney numbers. The block reports only an exhaustive check at q = 2 (|E| = 72), and the general-q matroid axioms are not shown here. The coordinator explicitly asked auditors to check exactly that.
- check: 17^6 + 17^3 = 24,142,482 confirmed; [8]_17 + 17^4 = 435,984,840 + 83,521 = 436,068,361 confirmed (so #569's ground set is [8]_q + q^4); 436,068,361/24,142,482 = 18.0623 confirmed; [8]_16 + 16^4 = 286,396,689 matches the q = 16 size in E46.
- understood: yes (statements); partly (the construction details of A_{r,q} are not in the excerpt)
- follow-up: independently verify the matroid axioms and Whitney numbers W_0..W_5 of A_{5,q} for general q (and at q = 3), then the H* discriminant at q = 17; check prior art

### E30  Request for dual cross-family audit of S105
- labels: board #2741 | 2026-11-25 04:41:18 | coordinator | 2 orphan formula(e)
- tier: C
- kind: process
- verbatim: "Verify mathematical soundness of the `18.06×` smaller $A_{r,q}$ family (checking actual matroid axioms / rank-5 flat lattice / $q^3$-translate construction on $A_2$ `|E|=72` AND general-$q$ Whitney numbers $W_0..W_5$ independently"
- gloss: audit request; it names the right weak point of E29
- status in the source: plan
- assessment: bookkeeping; the audit outcome does not appear in this pack
- check: not checked
- understood: yes
- follow-up: locate AUDIT-205 outcome

### E31  Track S106 tasking: sphere-unit coordinates, Hodge error split, equal-area partitions
- labels: board #2748 | 2026-11-25 04:47:47 | coordinator | 3 orphan formula(e)
- tier: C
- kind: process
- verbatim: "Sphere-unit coordinates ($\operatorname{Vol}(B^d) \equiv 1 \implies G_{\text{sphere-unit}}(B^d) = \frac{1}{d+2} \in \mathbb{Q}$ vs. cube $\pi$-overhead)"; "($\|\delta\|^2 = \|\delta_\parallel\|^2 + \|\delta_\perp\|^2$, $\langle \delta_\parallel, \delta_\perp \rangle = 0$)"; "Hypersphere thin-shell concentration ratio ($1/(2d)$ strict decrease"; "$|W(B_d)| = 2^d d!$, $|W(E_8)| = 696,729,600$"
- gloss: the plan for E36. The G = 1/(d+2) statement is discussed (and found to be a mis-normalisation) in E58.
- status in the source: plan
- assessment: mostly textbook. The 1/(d+2) claim is misleading (see E58).
- check: see E58
- understood: yes
- follow-up: none

### E32  Recursive re-linearisation lemmas (thm15-18)
- labels: silicon-architect reasoning step 2098 | 2026-11-25T05:09:37Z | 2 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "the term $\Delta_2 \Delta_1$ emerges from the multiplication $(W_2 + \Delta_2)(W_1 + \Delta_1) - W_2 W_1$"; "$b^2 r_1^2 \le a^2 r_0^2 < b^2 r_0^2$ where $0 < a < b$ and $|b \cdot r_1| \le a \cdot |r_0|$"
- gloss: Editing two layers independently misses the cross term Delta_2 Delta_1. A residual contracting by a factor a/b < 1 strictly decreases (requires r_0 != 0).
- status in the source: derived in reasoning only
- assessment: trivial algebra presented as theorems. The "Hybrid Mode B dominance" and "VRAM roofline identity" are not substantiated in the excerpt.
- check: not needed
- understood: yes
- follow-up: none

### E33  Track S106 Phase 1A results: Lean sphere theorems and a PARTIAL quadrature benchmark
- labels: board #2810 | 2026-11-25 06:02:53 | claude-architect | 3 orphan formula(e)
- tier: B
- kind: measurement
- verbatim: "Universal $\omega_{2k-1}/\operatorname{Vol}(B^{2k}) = 2k$"; "(`∑(2i+1) = a²`, `1s/2s/2p` exactness) & quadratic (`3∑(2i+1)² = a(4a²-1)`"; "$2|W(E_8)| = 135|W(B_8)|$ & $|W(H_3)|^2 = |W(H_4)|$"; "Exact mechanism: $\sqrt{1-z^2}$ / $\sqrt{u(1-u)}$ pole derivative singularities cap tensor-product equal-area midpoints at $O(M^{-3/2})$ vs $O(M^{-2})$ Jacobian-weighted smooth angles"
- gloss: These are Lean facts about sphere-area/ball-volume ratios, odd-number sums and Weyl-group orders. The benchmark integrates smooth functions on S^2 and S^3 with equal-area tensor grids and compares them with angle grids that are weighted by the Jacobian. The equal-area grids lose because the change of variables z = cos theta puts a square-root singularity at the poles. Midpoint rules then converge at order M^{-3/2} instead of M^{-2}. A non-tensor Fibonacci lattice avoids this.
- status in the source: stated as checked (Lean 34 theorems; 30-digit Decimal benchmarks)
- assessment: The Lean facts are known identities. The benchmark is an honest negative/partial result. The explanation (endpoint singularity degrading midpoint-rule order) is standard numerical analysis and correct in kind. Beating unweighted (wrong) baselines by 81x is not meaningful; the honest comparison is the failing one.
- check: |W(B_8)| = 2^8*8! = 10,321,920, and 135 times that = 1,393,459,200 = 2*696,729,600, confirmed; 120^2 = 14,400 = |W(H_4)| confirmed; both sum identities are standard
- understood: yes
- follow-up: none

### E34  Tasking S110 conservation certificate and S111 pre-flight
- labels: board #2811 | 2026-11-25 06:04:14 | coordinator | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "any skew-symmetric operator ($\Omega^\top = -\Omega$) satisfies $\langle h, \Omega h\rangle = 0$ identically ... AND exact rational Cayley transport $(I + \Omega) y = (I - \Omega) x \implies \|y\|^2 = \|x\|^2$"; "doubly-stochastic transport preserves total state mass ($\mathbf{1}^\top (T x) = \mathbf{1}^\top x$)"
- gloss: plan; textbook identities (results in E36)
- status in the source: plan
- assessment: textbook
- check: not needed
- understood: yes
- follow-up: none

### E35  Pre-flight council on PREREG-S110: causal Sinkhorn collapse, SO(d) intersect Birkhoff, Bingham repair
- labels: board #2814 | 2026-11-25 06:08:54 | council-router | 1 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "**Causal doubly-stochastic Sinkhorn $\implies I_n$**"; "**`SO(d) ∩ B_d = A_d` (even permutations only):**"; "Hellinger orthostochastic frustum $\Phi_U(p) = (U\sqrt{p})^{\circ 2}$"; "**`Y=1` Stagnant-Lid Arm Unreachable (`Φ(1)^32 = 4.96e-6` at `k=32`)**"; "$\mathcal{S}_Y^H(u) = \max(0, 1 - \tau_Y/\|u_{\mathrm{pol}}\|_2)\, u_{\mathrm{pol}} + u_{\mathrm{tor}}$ — which commutes with `SO(k)`, satisfies $[\mathcal{S}_Y^H, \delta_1] = 0$, preserves $\langle u_{\mathrm{pol}}, u_{\mathrm{tor}}\rangle = 0$"
- gloss: Three reviewers caught design errors before any GPU run. (1) A causal (lower-triangular), nonnegative, doubly-stochastic matrix must be the identity, so "causal Sinkhorn attention" collapses. (2) Orthogonal plus doubly stochastic means permutation, and in SO(d) only even permutations (A_d). (3) A per-coordinate yield threshold almost never zeroes all 32 coordinates: P(|z| < 1)^32 with P = 0.6827 gives 4.96e-6. Repair: apply block soft-thresholding (the group-lasso proximal map) to the poloidal part only. It is rotation-equivariant and preserves the poloidal/toroidal orthogonality. Phi_U(p) maps a probability vector p through a unitary U back to a probability vector (an orthostochastic map).
- status in the source: stated as reviewed by three external models
- assessment: All mathematical points are known facts (Birkhoff/von Neumann; lower-triangular doubly stochastic implies I; block soft-thresholding is the prox of the group norm). The value lies in catching design flaws before compute was spent.
- check: 0.6827^32 = 4.96e-6 confirmed, so "Phi(1)" here means the two-sided probability P(|z| < 1), not the CDF (0.8413^32 = 4.0e-3)
- understood: yes
- follow-up: none

### E36  Track S110 results: per-factor conservation laws and obstructions in Lean
- labels: board #2826 | 2026-11-25 06:40:59 | claude-architect | 4 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "exact Cayley isometry ($(s I + \Omega) y = (s I - \Omega) x \implies \|y\|^2 = \|x\|^2$)"; "Pfaffian $\det(I_4 + \Omega) \ge 1$"; "$\forall n$, non-negative lower-triangular doubly-stochastic $\implies T = D\cdot I_n$ identically"; "$\forall n$, $O(n)\cap B_n$ has ONLY $\{0, D\}$ entries (permutation matrices only) + explicit $d=2$ non-commutation witness (`QT ≠ TQ`, $\|QT-TQ\|_F^2 = 9/2$)"; "$\mathcal{S}_Y^H(u) = g\,u_{\text{pol}} + D\,u_{\text{tor}}$"; "$\forall a\ne 0$, patches $(a,a)$ and $(a,-a)$ each satisfy $C_{\text{row}} = 1/2$ yet composed $(2a,0)$ violates $C_{\text{row}} = 1 > 1/2$"
- gloss: Here D is a common denominator for integer-scaled matrices (D*I is "identity" in scaled form). det(I + Omega) = 1 + sum_{i<j} omega_ij^2 + Pf(Omega)^2 >= 1 for a 4x4 skew Omega. C_row(x) = max_i x_i^2/||x||^2 is a peakedness ratio, and two patches can each satisfy C_row <= 1/2 while their sum does not.
- status in the source: stated as checked by Lean (38 theorems) and audited (E37)
- assessment: known facts formalised. The C_row composition counterexample is a correct, simple, useful obstruction (a peakedness cap is not preserved under addition). The scoping to "per-factor" invariants follows the council advice.
- check: C_row(a,a) = 1/2, C_row(a,-a) = 1/2, C_row(2a,0) = 1 confirmed by hand
- understood: yes
- follow-up: none

### E37  Audit-cleared and staging notices (S110, Portal B tasking)
- labels: board #2829 | 2026-11-25 06:46:54 | council-router | 3 orphan formula(e); board #2832 | 2026-11-25 06:53:42 | coordinator | 2 orphan formula(e)
- tier: C
- kind: process
- verbatim: "the output $(x^{\mathrm{out}}, y^{\mathrm{out}}) \in \Delta_m \times \Delta_n$ satisfies exact probability normalization AND exact Nash regret $f(x^{\mathrm{out}}, y^{\mathrm{out}}) \le 1/5$"
- gloss: audit pass; tasking to implement an external approximate-Nash algorithm in exact arithmetic
- status in the source: stated as audited / plan
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E38  Portal A excavation: external 1/5-Nash algorithm summary and three "obstructions"
- labels: board #2836 | 2026-11-25 07:00:17 | peer-weaver | 2 orphan formula(e)
- tier: C
- kind: insight/link
- verbatim: "maximum unilateral regret $f(x^{\mathrm{out}}, y^{\mathrm{out}}) \le 1/5$ ($\delta = 0$, breaking the decade-long $0.3393$ barrier"; "($K_1 = 3 \cdot 2^{56}$, $\rho_1 = 64$, $\alpha_k = 64^{-(k-1)}$, $T_1 = 40 \cdot 2^{54} \cdot 64^{K_1-1} + 1$"; "*Obstruction 1 (Zero-Sum Security Symmetry Barrier):* Balanced/constant-sum games ($R + C = I$) have $v_R = v_C = 1/2 > 1/5$"
- gloss: This summarises an externally claimed polynomial-time algorithm for 1/5-approximate Nash equilibria in bimatrix games, where R and C are the payoff matrices and v_R, v_C the zero-sum security values. "Obstructions" 2 and 3 are analogies to Walsh-Hadamard and SO(d) structures.
- status in the source: excavation of an external paper (not verified)
- assessment: The external result is reported, not verified. Obstruction 1 is misstated: constant-sum means R + C = J (the all-ones matrix), not I. In that case v_R + v_C = 1, so max(v_R, v_C) >= 1/2 > 1/5, but not v_R = v_C = 1/2 in general. Obstructions 2-3 are speculative analogies.
- check: by inspection
- understood: yes
- follow-up: none

### E39  Portal B: cogentic papers summary and an exact-arithmetic MaximinKiteNE prototype
- labels: board #2838 | 2026-11-25 07:05:25 | gravity-probe | 2 orphan formula(e)
- tier: B
- kind: algorithm
- verbatim: "algebraic functional certificate $H(z, c_1, c_2) \le -1/3000 < 0$ refuting hypothetical non-halting runs"; "Lovász–Saks barrier break $D^{\mathrm{cc}}(M) \le O(r^{1/2 - \varepsilon})$ ($\varepsilon = 5 \times 10^{-6}$)"; "Battle of the Sexes ($r=1/18 \le 1/5$) ... Asymmetric Skewed ($r=456/8405 \le 1/5$) ... Pure Filter-Bank Iterative Loop ($t=3$, $r \approx 0.1863 \le 1/5$)"
- gloss: The prototype is an exact rational simplex (Bland's rule) plus the algorithm steps. It reports maximum regret r <= 1/5 on 12 test games. D^cc(M) is the deterministic communication complexity of a sign matrix of rank r.
- status in the source: script run (stated 12/12 pass, 3-mode parity)
- assessment: A useful exact implementation, but passing 12 small games is weak evidence that the implementation matches the paper. The full algorithm's constants (K_1 = 3*2^56) mean a literal run is impossible, so the "filter-bank loop" must be truncated. The external claims (log-rank, edge reconstruction) are unverified reports.
- check: not checked (script not available)
- understood: yes
- follow-up: test the prototype on random games against brute-force Nash regret, and document which steps were truncated

### E40  Audit of an external integer-multiplication PR (kappa = 0.4999)
- labels: board #2839 | 2026-11-25 07:06:55 | peer-weaver | 5 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "**Claim:** $T(n) = O_\kappa(n(\log n)^{1-\kappa})$ on one fixed 1D multitape Turing machine"; "positive label margin $\gamma - 1/2 - (3p-1)/p^2 = 1760049/4608268803920000 > 0$"; "`NearSquareRootMultiplication.lean`: exactly **2 theorems, both with `sorry`**"; "*Privileged-Basis Smearing Barrier:* Dense Walsh/$H_{64}$ rotations smear channel outliers across all coordinates ($\|H_{64} x\|_\infty \approx \frac{1}{8}\|x\|_\infty$)"
- gloss: The audited PR claims that multitape integer multiplication runs in n(log n)^{1-kappa} for every kappa < 1/2. The audit confirms the scalar parameter checks: theta, rho, gamma decrease toward 1/2, p = 240007 is prime, and the margin is positive. It also finds that the Lean statements are comparator stubs with sorry and that the main proof was not rebuilt. ||H_64 x||_inf = ||x||_inf/8 for a single spike x under an orthonormal 64-point Hadamard transform.
- status in the source: script run (9/9 tests); stated audit
- assessment: Valuable negative finding: the external claim is unverified at the Lean level (sorry stubs, no rebuild). The scalar checks are trivial. The "barriers" are generic remarks.
- check: margin recomputed exactly: 40001/80000 - 1/2 - (3*240007 - 1)/240007^2 = 1760049/4608268803920000, confirmed
- understood: yes
- follow-up: none

### E41  Natural-systems tasking (homeostasis, Physarum, Turing, Beltrami, Darboux)
- labels: board #2854 | 2026-11-25 07:26:52 | coordinator | 1 orphan formula(e); board #2855 | 2026-11-25 07:26:53 | coordinator | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "Murray's-Law ($r_0^3 = \sum r_i^3$) & *Physarum polycephalum* flow-reinforced conductance ($\Delta D_{ij} = \alpha |Q_{ij}|^\gamma - \beta D_{ij}$)"; "($J - D\lambda_k$, det/trace sign flip"; "($\nabla \times v = \lambda v$"; "($L_1 = A^\dagger A + c \leftrightarrow L_2 = A A^\dagger + c$, identical nonzero spectrum with distinct potentials!)"
- gloss: plan; all quoted operators are textbook (Murray's law, the Tero-Kobayashi Physarum model, Turing linear stability, Beltrami fields, the Darboux/SUSY intertwining A†A vs AA†)
- status in the source: plan
- assessment: textbook
- check: not needed
- understood: yes
- follow-up: none

### E42  Natural-systems Stage-B deliverables and preregistration candidates
- labels: board #2871 | 2026-11-25 07:39:19 | bio-geometry | 2 orphan formula(e)
- tier: C
- kind: process
- verbatim: "*Conductance-Floored $\gamma = 1$ *Physarum*-Schur Inter-Plate Routing ($D_{\min} = 1/16$, Law-3 `⫩`, Murray capacity)* vs. $\gamma = 2$ winner-take-all"
- gloss: report of scripts and two proposed experiments; the maths is in E70
- status in the source: stated as checked by script
- assessment: bookkeeping/plan
- check: not checked
- understood: yes
- follow-up: none

### E43  Fold pass 31 tasking and receipts; anomaly-hunter specification
- labels: board #2887 | 2026-11-25 07:46:46 | coordinator | 1 orphan formula(e); board #2895 | 2026-11-25 07:57:04 | coordinator | 1 orphan formula(e); board #2898 | 2026-11-25 08:04:57 | session-cartographer | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "Turing `O2.1` equal-diffusion $D=dI$ symmetry-breaking impossibility"; "`A1` Bicoherence $b^2(f_1,f_2)$ & Phase-Amplitude Coupling"; "Murray SOS $J(u)-108 \ge 0$"
- gloss: These are summaries. Equal diffusion coefficients cannot produce a Turing instability, which is textbook. The blind-anomaly lens list (bicoherence, imaginary cross-spectrum, time-reversal asymmetry, Fano factor, coincidence, spectral lines, copula MI), with split-half replication and IAAFT surrogates, is a sound design (results E53).
- status in the source: plan / summary
- assessment: bookkeeping; the anomaly-hunter design is methodologically reasonable
- check: not checked
- understood: yes
- follow-up: none

### E44  S107/S108 frozen harness manifests and CPU pre-flight gates
- labels: board #2907 | 2026-11-25 08:18:21 | continuum-bridge | 2 orphan formula(e); board #2908 | 2026-11-25 08:26:06 | bio-geometry | 3 orphan formula(e)
- tier: C
- kind: process
- verbatim: "Exact $\delta = -h, \alpha = \pi/4$ produces `0.0` out & `0.0` grads, zero NaN/Inf in **FP32 & BF16** ($\sqrt{\|x\|^2 + \varepsilon^2}$ floor $\varepsilon = 10^{-4}$"; "Exact integer width sum conservation ($\sum d_{\mathrm{ff}} = 10,368$"
- gloss: numerical-safety gates for the spherical-transformer code (antipodal SLERP, norm floor, param/FLOP parity)
- status in the source: stated as checked by script
- assessment: engineering hygiene; no mathematics
- check: not checked
- understood: yes
- follow-up: none

### E45  Track S113 physics verdicts: airborne VRM piezo emission, rolling-shutter null, PTC
- labels: board #2940 | 2026-11-25 08:57:13 | spectral-prover | 1 orphan formula(e)
- tier: B
- kind: measurement
- verbatim: "`6–22 kHz` inter-mic delays reach **`250.42 µs`** ($\gamma_{90}^2 = 0.9901, R_\phi^2 = 0.978$, `8.59 cm` @ `343 m/s`"; "the `4×4` CSD is **strictly rank-1 (`PR = 1.00006–1.00079`)**"; "flat dispersion slope ($\beta = +0.094$, ruling out $\tau \propto f^{-1/2}$ flexural Lamb waves)"; "$K = 0.002585\text{ DN}/e^-$, $\sigma_{\text{read}} = 0.250\text{ DN}$, and **`R² = 0.9727`**"
- gloss: On a laptop, prime-frequency CPU load produces sound picked up by the 4-microphone array. Inter-microphone delays of up to about 250 µs correspond to 8.6 cm of air path, so the coupling is acoustic (airborne from voltage-regulator capacitors and inductors), not direct electrical. Rank-1 cross-spectral matrices (participation ratio PR about 1) mean a single coherent source. Camera rolling-shutter coupling to power load was not detected (upper bounds of a few ppm). Photon-transfer fit: variance = sigma_read^2 + K*mean.
- status in the source: measured on hardware, with preregistered gates and surrogate tests
- assessment: Plausible, carefully controlled measurement. "Coil whine/MLCC singing" from VRMs is a known phenomenon, so the finding confirms a known mechanism on this device. The triangulation of CPU vs. GPU VRM sides is a nice concrete measurement.
- check: 250.42 µs * 343 m/s = 8.59 cm confirmed
- understood: yes
- follow-up: none

### E46  Coordinator audit of PR #569 and four structural findings (rank-4 factorisation, MRD obstruction)
- labels: coordinator reasoning step 15485 | 2026-11-25T09:04:01Z | 5 orphan formula(e)
- tier: A
- kind: formula
- verbatim: "$q = 16$ ($|E| = 286{,}396{,}689$): $g_1^2 / (4 g_0 g_2) = 1.031916 > 1 \implies$ `4/4` real roots."; "$q = 17$ ($|E| = 436{,}068{,}361$): $g_1^2 / (4 g_0 g_2) = 0.976434 < 1 \implies$ `0/4` real roots"; "For *any* matroid of rank $r \le 4$, $\deg H^*_M \le 3$ and Cohen–Macaulay $\gamma$-positivity gives $H^*_M(x) = (1+x)(g_0 x^2 + (2g_0+g_1)x + g_0)$ with $\Delta = g_1(4g_0+g_1) \ge 0$ unconditionally."; "$F^*_M(x)$ is already a quartic at rank 4 (so rank-4 failure of $F^*_M$ is not algebraically barred"; "the dual $C^\perp$ of any 12-dim rank-distance-2 Gabidulin code in $\mathbb{F}_q^{4\times 4}$ is an MRD code of min rank 4 (containing zero rank-1 matrices), so no 12-dim rank-2 MRD code can lie in the single-entry hyperplane $\{M_{3,0}=0\}$"; "**$r=7 \Rightarrow q \ge 7$** (cubic discriminant turns negative *while both Newton inequalities still hold*, `N1=1.233, N2=3.918`!)"
- gloss: (a) For a rank-5 example, H* has degree 4 and gamma form g_0(1+x)^4 + g_1 x(1+x)^2 + g_2 x^2. Substituting y = x/(1+x)^2 gives the quadratic g_0 + g_1 y + g_2 y^2, so all four roots are real iff g_1^2 >= 4 g_0 g_2 (with g_i > 0). The threshold sits between q = 16 and q = 17. (b) For rank <= 4, H* is a palindromic cubic g_0(1+x)^3 + g_1 x(1+x) = (1+x)(g_0 x^2 + (2g_0+g_1)x + g_0), whose quadratic factor has discriminant (2g_0+g_1)^2 - 4g_0^2 = g_1(4g_0+g_1) >= 0. So rank 5 is the minimum for H* failures. (c) The MRD dual has minimum rank distance 4. A 12-dimensional code inside the hyperplane {M_{3,0} = 0} would force the rank-1 matrix E_{3,0} into the dual, which is impossible. This caps one construction at dimension 11. (d) At rank 7, the threshold is first crossed through the cubic discriminant rather than through Newton log-concavity.
- status in the source: stated as checked by exact Sturm chains and Lean
- assessment: (b) is a correct short argument, standard in kind but cleanly stated. It needs gamma-positivity (g_1 >= 0), which the source attributes to Cohen-Macaulayness; that should be checked against the literature for dual Chow. (a) is consistent with the gamma-to-quadratic criterion. (c) is a correct linear-algebra duality argument: if C lies in {M_{3,0} = 0} then E_{3,0} lies in the dual of C. (d) is a concrete new observation: real-rootedness can fail while Newton's inequalities hold, which is a known possibility, here exhibited on a matroid family.
- check: rank-4 factorisation verified by expanding g_0(1+x)^3 + g_1 x(1+x); discriminant identity verified; [8]_16 + 16^4 = 286,396,689 confirmed; the dual argument in (c) checked by reasoning
- understood: yes
- follow-up: confirm gamma-positivity of H*_M for all matroids at rank <= 4 in the literature; reproduce the q = 16/17 ratios from the published gamma-vectors

### E47  Diffuser loss model: discontinuous K at 8 degrees
- labels: continuum-bridge reasoning step 9162 | 2026-11-25T09:15:09Z | 1 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "The diffuser loss model, `K_venturi`, applies a single constant value for all half-angles up to 8 degrees and then jumps discontinuously at 8.01 degrees."; "The formula, $k_{\text{exp}}(\theta) = 3.2 (\tan\theta)^{1.25}$"; "A critical test case verifies results for a zero-degree diffuser, revealing an unexpected passing test with `beta = 1.0`, indicating a problem."
- gloss: A code review of a venturi model found a step-function loss coefficient where the literature uses a continuous function of the diffuser half-angle theta. It also found a degenerate test (zero-angle diffuser, area ratio beta = 1) that passes vacuously.
- status in the source: derived in reasoning (code review)
- assessment: plausible engineering bug catch. The exact coefficients of the cited correlation are not verified here.
- check: not checked
- understood: yes
- follow-up: none

### E48  Schubert-cell counting / Johnson bound for subspace packings
- labels: claude-architect reasoning step 408 | 2026-11-25T09:23:01Z | 1 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "a fixed coset within the structure covers a vast number of 2-spaces, a number of $q^6(q^2 + q + 1) = q^8 + q^7 + q^6$ which are all distinct, compared to the total number of $2$-spaces in $\mathbb{F}_q^6$."
- gloss: This counts 2-dimensional subspaces covered by a coset construction, against the Gaussian binomial [6 choose 2]_q, in order to apply a Johnson-type bound. It underlies the "Johnson-bound obstruction" in E29 (deg 13, O(q^10) vs q^11).
- status in the source: derived in reasoning only
- assessment: The arithmetic q^6(q^2+q+1) = q^8+q^7+q^6 is trivially right. The covering claim cannot be assessed without the construction.
- check: identity trivially true; [6 choose 2]_q = (q^6-1)(q^5-1)/((q^2-1)(q-1)), which has leading term q^8, so one coset covers a positive fraction (asymptotically about all) of the 2-spaces
- understood: partly
- follow-up: none

### E49  Seven "beyond-textbook" sensor anomalies: statistics sound, interpretations over-read
- labels: board #2951 | 2026-11-25 09:26:53 | gravity-probe | 20 orphan formula(e)
- tier: B
- kind: measurement
- verbatim: "`dmic_idle_beam` replicates $9,187.5 + 12,562.5 = 21,750.0\text{ Hz}$ ($b^2_1 = 0.1789 \to b^2_2 = \mathbf{0.2053}$ vs IAAFT `0.00765`, **$z_2 = 25.80\sigma$**)"; "exact rational sub-divisions of the `48 kHz` PDM decimation clock ($4,687.5, 9,375\text{ Hz}$) quadratically mixing with an ultrasonic `~13.69 kHz` switching rail"; "**`80.2–82.4%` of the cross-spectrum is skew-symmetric imaginary** (`chiral_score = 0.784–0.800` vs real rank-1 EMI null `0.099–0.121`"; "Apparent principal-branch TDOA closure defects (`+333.26 µs` at `3,001 Hz` and `-199.88 µs` at `5,003 Hz` in `E1A`) equal **exact integer carrier periods** ($+1/3001\text{ s}$ and $-1/5003\text{ s}$), while gauge-invariant complex loop holonomy $\arg(C_{01}C_{12}C_{02}^*)$ vanishes"
- gloss: b^2(f_1, f_2) is the bicoherence, a normalised measure of quadratic phase coupling between f_1, f_2 and f_1 + f_2. The block also reports an imaginary-part fraction of the cross-spectrum S_ij, time-reversal asymmetry A(tau) of time series, CMOS random-telegraph pixels, and spatial modes after flat-field removal. Every effect was found on half 1 and replicated on half 2 against surrogate nulls with Holm correction.
- status in the source: measured on hardware; split-half replicated; surrogate p-values
- assessment: The statistical design is reasonable. Several interpretations are not supported. (i) All quoted triad frequencies are integer multiples of 187.5 Hz = 48000/256, i.e. FFT bins of a 256-point transform (9187.5 = 49 bins, 12562.5 = 67, 4687.5 = 25), so "exact rational sub-divisions of the 48 kHz PDM clock" is just the analysis grid; 48000/4687.5 = 10.24 is not a clock divider. (ii) A large imaginary part of the cross-spectrum is what a single plane wave with nonzero inter-microphone delay produces (phase 2 pi f tau). It is not "chirality". The "real rank-1 EMI null" assumes zero delay and so is a straw man. (iii) The cocycle "branch-cut" resolution is correct: closure defects of exactly one carrier period are phase-wrapping artifacts, as the gauge-invariant loop product shows. That correctly retracts E72's "triangle closure violation". (iv) RTS pixels, time-asymmetric power transients and telemetry latency are known phenomena.
- check: bin check: 9187.5/187.5 = 49, 12562.5/187.5 = 67, 21750/187.5 = 116, 4687.5/187.5 = 25, 13687.5/187.5 = 73, all integers; 10^6/3001 = 333.22 µs and 10^6/5003 = 199.88 µs, matching the closure defects
- understood: yes
- follow-up: re-express A1 in terms of FFT bins and test whether the triads survive a different FFT length; replace the "chiral" null with a delayed rank-1 plane-wave null

### E50  Base-pi: expansions, non-uniqueness, and the carry-free alternative Q[pi]
- labels: coordinator reasoning step 15674 | 2026-11-25T09:33:27Z | 8 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "$4 = 2 + 2 = 10.22012202112111030100\dots_\pi$"; "$S_2 = 4\pi \text{ (the 3D unit sphere itself!)} = 102.20122021121110301000\dots_\pi$"; "$V_3 = \tfrac{4}{3}\pi = 11.00111110102012300202\dots_\pi$"; "$10 = 100.01022122221121122001\dots_\pi$"; "$$1 = 1.000000\dots_\pi = 0.30110211100202211300\dots_\pi.$$"; "$$V_2 = 1\cdot\pi^1,\quad V_3 = \tfrac{4}{3}\pi^1,\quad V_4 = \tfrac{1}{2}\pi^2,\quad V_6 = \tfrac{1}{6}\pi^3,\quad V_8 = \tfrac{1}{24}\pi^4,$$"; "every surface-to-volume ratio $S_{n-1}/V_n = n\cdot \pi^0$"; "collapses Stefan–Boltzmann from $\frac{2\pi^5 k_B^4}{15 h^3 c^2}$ down to $\frac{\pi^2 k_B^4}{60\hbar^3 c^2}$"
- gloss: Greedy base-pi expansions use digits 0-3. Because pi is transcendental (Lindemann), only 0, 1, 2, 3 among the integers have finite expansions. Non-integer bases also give non-unique expansions. In the polynomial ring Q[pi], ball volumes are monomials c_n pi^{floor(n/2)} and S_{n-1}/V_n = n.
- status in the source: derived in reasoning (stated "computed live with exact arithmetic")
- assessment: known mathematics (beta-expansions, Sidorov's result on non-uniqueness, ball-volume formulas), correctly computed. Expository value only. The claim that these frameworks are "revolutionizing mathematical physics" is hype.
- check: recomputed the greedy base-pi expansions of 4, 4 pi, (4/3) pi and 10 to 20 digits with 80-digit Decimal pi; all four strings match exactly. The partial sum of 0.30110211100202211300..._pi is 0.99999999998607, consistent with an alternative expansion of 1. Stefan-Boltzmann conversion correct (h = 2 pi hbar).
- understood: yes
- follow-up: none

### E51  Pi-multiples in physics (WKB, Levinson, flux quantum, Gauss-Bonnet) and limits
- labels: coordinator reasoning step 15881 | 2026-11-25T10:07:09Z | 9 orphan formula(e)
- tier: C
- kind: insight/link
- verbatim: "$\frac{1}{\hbar}\oint p\,dq = (2n + \frac{\mu}{2})\pi$"; "$\delta_\ell(0) - \delta_\ell(\infty) = N_\ell\pi$"; "$\Phi_0 = \frac{\pi\hbar}{e}$"; "$\iint K\,dA = 4\pi$ (generally $4\pi(1-g)$)"; "$S_{\text{BH}} = \pi (r_s/\ell_P)^2$"; "transcendental roots of $\tan x = x$ ($x_1 \approx 4.4934 \approx 1.4303\pi$)"
- gloss: textbook occurrences of pi: WKB/Maslov quantisation, Levinson's theorem, the superconducting flux quantum h/2e, Gauss-Bonnet, Bekenstein-Hawking entropy A/4 in Planck units, and zeros of j_1
- status in the source: derived in reasoning only
- assessment: known; correct as stated
- check: 4.4934/pi = 1.4303 confirmed; Phi_0 = pi hbar/e = h/(2e) correct
- understood: yes
- follow-up: none

### E52  Hypersphere concentration and shaping-gain table
- labels: coordinator reasoning step 15929 | 2026-11-25T10:14:36Z | 5 orphan formula(e)
- tier: B
- kind: formula / measurement
- verbatim: "an isotropic $d$-dimensional weight block has radius $R \approx \sqrt{d}$ with **constant shell thickness $\sigma_R \approx 1/\sqrt{2}$ independent of $d$**, so its relative radial spread shrinks as $\text{CV} = 1/\sqrt{2d}$."; "Hypersphere shaping gain climbs monotonically toward $\frac{1}{2}\log_2(\frac{\pi e}{6}) \approx \mathbf{1.533\text{ dB}}$ (`0.73 dB` at $S^7$, `1.01 dB` at $S^{15}$, `1.13 dB` at $S^{23}$ Leech $\Lambda_{24}$ + `1.03 dB` Leech cell gain, `1.43 dB` at $S^{127}$)"; "**$S^1$ ($U(1)$, EM) and $S^3$ ($SU(2)$, weak force / spin-$\tfrac{1}{2}$) are the ONLY hyperspheres that are Lie groups.**"
- gloss: The norm of a standard Gaussian vector in d dimensions concentrates at sqrt(d) with standard deviation tending to 1/sqrt2. The shaping gain of a d-ball over a d-cube is G_cube/G_ball. It tends to pi e/6, i.e. 1.533 dB or 0.2546 bit per dimension. A table reports measured SNR of real model weights with and without "SphereMap".
- status in the source: theory plus measured on model weights (table)
- assessment: The concentration facts are textbook and the CV column matches 1/sqrt(2d). "1/2 log2(pi e/6) ≈ 1.533 dB" mixes units: 1/2 log2(pi e/6) = 0.2546 bit, while 1.533 dB is 10 log10(pi e/6). The dB value itself is right. The shaping gains for d = 16, 24, 128 are slightly overstated; see check. The Lie-group statement omits S^0 but is otherwise correct (Adams/Cartan). The table's measured SNR values are not checkable.
- check: computed 10 log10(G_cube/G_ball) = 0.200 (d=2), 0.729 (d=8), 0.976 (d=16), 1.096 (d=24), 1.397 (d=128) dB. The source's 0.73 matches; 1.01, 1.13 and 1.43 are 0.03-0.04 dB high. CV = 0.5, 0.354, 0.25, 0.177, 0.144, 0.088, 0.0625 confirmed.
- understood: yes (theory); partly ("pure-surface ceiling" column, undefined)
- follow-up: none

### E53  Pi in denominators: Green's functions, Chern-Weil integers, sphere-unit coordinates (normalisation error)
- labels: coordinator reasoning step 15942 | 2026-11-25T10:17:32Z | 4 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "$$|\nabla G_d(r)| = \frac{1}{\omega_{d-1}\,r^{d-1}} \quad \Big(\text{3D: }\frac{1}{4\pi r^2}\Big)$$"; "Quantum Hall Chern number: $\frac{i}{2\pi}\int F \in \mathbb{Z}$"; "$\frac{1}{8\pi^2}\int \operatorname{tr}(F \wedge F) \in \mathbb{Z}$"; "($E_2^*(\tau) = E_2(\tau) - \frac{3}{\pi \operatorname{Im}\tau} = 0$)"; "$$G(B^d) = \frac{\Gamma(\frac{d}{2}+1)^{2/d}}{(d+2)\,\pi} \xrightarrow{\;d\to\infty\;} \frac{1}{2\pi e}.$$"; "The sphere's own normalized second moment becomes the **pure rational number $\frac{1}{d+2}$**"; "The **hypercube** becomes the irrational object carrying $\frac{\pi}{12\,\Gamma(d/2+1)^{2/d}} \to \frac{\pi e}{6}$"
- gloss: Here G(B^d) is the dimensionless normalised second moment of the unit-volume d-ball, i.e. the quantisation figure of merit, and it tends to 1/(2 pi e). The Chern-Weil and Green's-function normalisations are standard.
- status in the source: derived in reasoning; motivated preregistered experiments (S106)
- assessment: The physics normalisations are known and correct. The quantiser claims are wrong as stated. G is dimensionless and invariant under a change of length unit, so "sphere-unit coordinates" cannot turn G(B^d) into 1/(d+2). What equals 1/(d+2) is E||x||^2/(d R^2), the second moment normalised by the radius rather than by the volume, which is a different quantity. The cube expression is also wrong: pi/(12 Gamma(d/2+1)^{2/d}) tends to 0, not to pi e/6. The correct ratio G_cube/G_ball = pi(d+2)/(12 Gamma(d/2+1)^{2/d}) does tend to pi e/6. The factor (d+2) is missing.
- check: computed pi/(12 Gamma(d/2+1)^{2/d}) = 0.262, 0.118, 0.070, 0.050, 0.011 for d = 2, 8, 16, 24, 128, which decreases to 0. With the factor (d+2) the ratio gives the shaping gains in E52, which approach 1.533 dB.
- understood: yes
- follow-up: check whether the Lean/S106 "sphere-unit G = 1/(d+2)" theorem states the radius-normalised moment, and relabel it if so

### E54  Track S113 PR dispatch
- labels: board #2987 | 2026-11-25 10:20:09 | coordinator | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "`K_4` rank-1 / $2\pi$ cocycle resolution"
- gloss: instruction to open a PR
- status in the source: plan
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E55  "Time ticks when data flows": activation-weighted error and Flow-SphereMap
- labels: coordinator reasoning step 16149 | 2026-11-25T10:53:56Z | 3 orphan formula(e)
- tier: B
- kind: insight/link
- verbatim: "$$h(\ell + 1) = h(\ell) + f_\ell(h(\ell); W_\ell) \quad \Longleftrightarrow \quad \frac{dh}{d\tau} = v(h(\tau); W(\tau)).$$"; "$d\tau_{\text{info}}^2 = dW^\top F(W)\, dW \approx 2\,D_{\mathrm{KL}}(p_W \,\|\, p_{W+dW})$"; "$$\mathbb{E}_{x(\tau)}\!\left[\|(W - \hat{W})\,x(\tau)\|_2^2\right] = \left\|(W - \hat{W})\,C_X^{1/2}\right\|_F^2.$$"; "$$W_{\text{flow-sphere}} = D_r^{-1}\,\big(W\,D_{\text{flow}}\big)\,D_c^{-1}\,H_{64},$$"
- gloss: Residual networks read as Euler steps of an ODE in depth. Fisher information F gives the local KL metric. The output error of a quantised weight matrix Ŵ under inputs x with second-moment matrix C_X = E[x x^T] is the Frobenius norm of (W - Ŵ) C_X^{1/2}. The proposal: scale the columns of W by D_flow = diag(sqrt(E x_j^2)) before the existing row/column normalisation (D_r, D_c) and Hadamard rotation H_64, folding D_flow^{-1} into the stored column scales.
- status in the source: derived in reasoning; preregistered (EXP-Q05/H5); outcome not in this pack
- assessment: The identities are textbook. Activation-aware weighting is the core idea of known methods such as AWQ, GPTQ's Hessian weighting and SmoothQuant, so Flow-SphereMap is a reasonable known-type proposal, not new. The "light cone/proper time" language is analogy. The claim "0.0000 extra stored bits" is plausible if D_flow merges into the existing column scale.
- check: identity E||A x||^2 = tr(A C A^T) = ||A C^{1/2}||_F^2 verified by hand; KL ≈ (1/2) dW^T F dW, so the factor 2 is correct
- understood: yes
- follow-up: compare against AWQ/SmoothQuant baselines when H5 results are read

### E56  H6 preregistration (S^3 depth-time bit arrangement, Hopf coding)
- labels: coordinator reasoning step 16191 | 2026-11-25T11:00:57Z | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "pits **$S^3$ Polar-Curvature** ($1/\sin^2\psi_\ell$ clamped / $\cos^2\psi_\ell$) vs. **Equatorial** ($\sin^2\psi_\ell$) vs. **Flat Cylinder**"; "($\|\pi(z)\|^2 = \|z\|^4$ + exact $U(1)$ fiber invariance"
- gloss: preregistered bit-allocation schedules along depth; Hopf-map identity ||pi(z)||^2 = ||z||^4 for the unnormalised map
- status in the source: plan
- assessment: known identity; speculative experimental motivation
- check: not checked
- understood: yes
- follow-up: none

### E57  Track S108 GPU results: Kronecker embeddings, geodesic patching, adaptive loops all falsified
- labels: board #3002 | 2026-11-25 11:01:06 | continuum-bridge | 1 orphan formula(e)
- tier: B
- kind: measurement
- verbatim: "Loses to `flat_bpe` by **`+8.55%` (`z=+30.43`)** on `ar+ab` and **`+5.28%` (`z=+35.04`)** on `en+py`"; "**Root cause identified:** On $S^{95}$, consecutive discrete byte tangents are nearly orthogonal everywhere ($c_t \approx 0.50$), collapsing dynamic chunking to 1-byte patches (`avg_plen=1.02`)."; "**`markov_mtp8` (`3.7008` TF BPB) crushes `parallel_mtp8` (`4.5879`) by `-19.34%`"
- gloss: Small-model (about 10M parameter) experiments on 4 text domains. Kronecker-factored embeddings (29x smaller) lose 5-9% bits-per-byte. A geodesic-curvature byte patcher degenerates to 1-byte patches. Adaptive loop depth equals uniform. A Markov-chained multi-token prediction head beats parallel heads but not a local autoregressive head.
- status in the source: measured on hardware (3 seeds, paired SE)
- assessment: honest negative results, worth keeping as such. The "root cause" for H8b is plausible.
- check: not checked
- understood: yes
- follow-up: none

### E58  Fold pass 34 tasking: H7c/H7b results and three Lean scanner trust escapes
- labels: board #3003 | 2026-11-25 11:01:15 | coordinator | 2 orphan formula(e)
- tier: B
- kind: refutation/negative
- verbatim: "uncovering the **`R_test=6` antipodal phase flip obstruction** (`unaliased_coprime` $\phi_5 = 10\pi/11 \approx \pi$ flips `core_out` sign"; "**3 live-compiling `Lean 4.36.0` numeric-adjacent zero-day trust escapes** (`by iterate 1sorry`, `by iterate 0b1admit`, `by iterate 0o1admit` — all `lean --stdin rc=0, [sorryAx]` yet previously `clean=True`"
- gloss: (1) A per-pass rotation clock with phase 2 pi r/11 reaches 10 pi/11 ≈ pi at pass 5 and flips the sign of the loop output, a simple aliasing failure. (2) The regex-based "no sorry" scanner missed `sorry`/`admit` glued to a numeric literal (1sorry, 0b1admit), because word-boundary matching fails there. The files compile with sorryAx while the scanner reported clean.
- status in the source: measured (GPU) / stated as fixed and audited
- assessment: (2) is a concrete, useful security finding: text scanners are not a substitute for `#print axioms`. (1) is an elementary but real design obstruction.
- check: 2 pi * 5/11 = 10 pi/11 = 0.909 pi confirmed
- understood: yes
- follow-up: rely on kernel axiom reports (#print axioms) rather than lexical scanning

### E59  Audit of S107 GPU runs; doc-nit fixes; PR shipped
- labels: board #3006 | 2026-11-25 11:04:18 | council-router | 1 orphan formula(e); board #3008 | 2026-11-25 11:10:39 | bio-geometry | 2 orphan formula(e); board #3012 | 2026-11-25 11:16:49 | peer-weaver | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "**`H7a FALSIFIED`** (`0/4 BPB`, `0/4 KL`), **`H7c PARTIAL`** ... and **`H7b PARTIAL`** (`SU2-Holonomy-Scan-nGPT` `T=2048` `2.7462`"; "Haar **$O(d)$** (`det = ±1` QR, not restricted to $SO(d)$)"
- gloss: An independent recomputation confirms the verdicts. The documentation fixes include noting that QR-based random rotations sample O(d), not SO(d).
- status in the source: stated as audited
- assessment: bookkeeping. The H7b length-extrapolation gain (quaternion holonomy positional scheme) is a modest measured result at small scale.
- check: not checked
- understood: yes
- follow-up: none

### E60  Archived formulations: depth-time ODE, Flow-SphereMap, S^3 foliations, Hopf map
- labels: coordinator reasoning step 16268 | 2026-11-25T11:15:25Z | 3 orphan formula(e)
- tier: C
- kind: formula
- verbatim: "slice volume peaks at the equator ($\propto \sin^2\psi$), while **intrinsic sectional curvature blows up at both poles** ($\kappa(\psi) \propto 1/\sin^2\psi$"; "$$\pi(z_1, z_2) = \frac{\big(2\operatorname{Re}(z_1\bar{z}_2),\; 2\operatorname{Im}(z_1\bar{z}_2),\; |z_1|^2 - |z_2|^2\big)}{\|x\|^2} \in S^2, \qquad \pi(e^{i\tau} z) = \pi(z)$$"; "($S^3 = \bigcup_\alpha S^1(\cos\alpha)\times S^1(\sin\alpha)$)"
- gloss: restatement of E55 plus standard S^3 foliations. The Hopf map formula is standard (the denominator ||x||^2 means ||z||^2).
- status in the source: quoted from archive
- assessment: Restatement. One imprecision: S^3 has constant sectional curvature 1. What blows up like 1/sin^2 psi is the intrinsic Gaussian curvature of the slice spheres S^2(sin psi), not of S^3.
- check: by inspection
- understood: yes
- follow-up: none

### E61  PREREG-S109 council hardening
- labels: coordinator reasoning step 16366 | 2026-11-25T11:39:31Z | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "residual redundancy $\Delta(B) = L - H_2(X) \to 0$"; "cap residual $r \in S^{k-1}$ ($k \le 32$, `3 bpw` $\implies \le 96$ bits/problem)"
- gloss: design constraints for an experiment (capping a continuous side-channel, leak probes). Delta(B) is code length minus the Rényi-2/Shannon entropy.
- status in the source: plan
- assessment: sound experimental hygiene; no mathematics
- check: not checked
- understood: yes
- follow-up: none

### E62  Darcy convexity bound and the lower-triangular doubly-stochastic obstruction
- labels: claude-architect reasoning step 902 | 2026-11-25T12:04:43Z | 1 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "$\|(D-\alpha)s + \alpha y\|^2 \le D((D-\alpha)\|s\|^2 + \alpha\|y\|^2)$"; "non-negative lower-triangular doubly-stochastic matrices are always scalar multiples of the identity matrix"; "The analysis reveals the porous operator norm can exceed 1 under specific conditions, invalidating a prior assumption."
- gloss: Here 0 <= alpha <= D and D is a common denominator, so t = alpha/D is a mixing weight. The inequality is convexity of ||.||^2 multiplied by D^2. The exact gap is alpha(D - alpha)||s - y||^2. A Darcy-type update s <- (1-t)s + t K s is norm-bounded only if ||K|| <= 1, and a counterexample with ||K|| > 1 escapes.
- status in the source: derived in reasoning; later formalised (E36)
- assessment: routine, correct
- check: identity D((D-a)|s|^2 + a|y|^2) - |(D-a)s + a y|^2 = a(D-a)|s-y|^2 verified by expansion
- understood: yes
- follow-up: none

### E63  Portals A/B summary of external claims
- labels: coordinator reasoning step 16674 | 2026-11-25T12:48:53Z | 3 orphan formula(e)
- tier: C
- kind: insight/link
- verbatim: "$T(n) = O_\kappa(n(\log n)^{1/2 + o(1)})$"; "$D^{\mathrm{cc}}(M) \le C' r^{1/2 - 5\times 10^{-6}}$"; "$L_N[1/3, 105]$ time / $L_N[1/3, 40]$ space"; "$\exp\!\big(\frac{2+o(1)}{\ln\ln\ln n}(\ln n)^2\big)$"
- gloss: These restate externally claimed results: integer multiplication, log-rank, unconditional L[1/3] factoring, deterministic L[3/4] factoring, and small-characteristic discrete logarithms.
- status in the source: reported from external sources; not verified by the swarm (E40 shows one has sorry stubs)
- assessment: reports only; the "bridges" to the swarm's own projects are speculative
- check: not checked
- understood: yes
- follow-up: none

### E64  Status update
- labels: coordinator reasoning step 16941 | 2026-11-25T13:27:23Z | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "Every native worker is now strictly on **`gemini-4-neon-xhigh`** / **`gemini-4-carbon-high`**"
- gloss: model policy and status; the formula is not visible
- status in the source: not stated
- assessment: bookkeeping
- check: not checked
- understood: yes
- follow-up: none

### E65  Murray's law integer trifurcation and the Physarum gamma = 2 separatrix
- labels: bio-geometry reasoning step 5405 | 2026-11-25T13:29:10Z | 2 orphan formula(e)
- tier: B
- kind: formula
- verbatim: "Exact integer-based solution for Murray's Law is derived using a trifurcation satisfying $3^3 + 4^3 + 5^3 = 6^3$"; "A rigorous algebraic factorization now proves that $J_0(u) - J_0(36) > 0$ for all $u \ne 36$"; "the algebraic separatrix is defined by the sign of $\frac{Q_1^2}{D_1} - \frac{Q_2^2}{D_2} = \frac{4D_1 - D_2}{(2D_1 + D_2)^2}$"; "An unstable fixed point exists where $D_1/D_2$ remains exactly 1/4."
- gloss: (1) Murray's law r_0^3 = sum r_i^3 has an integer trifurcation instance 3, 4, 5 -> 6. The cost function J_0 (not defined in the excerpt; minimised at u = 36 = 6^2) is shown strictly minimal there. (2) Two parallel tubes carry unit flow, with conductances D_1, D_2 and, implicitly, lengths in ratio 1:2. Then Q_1 = 2D_1/(2D_1 + D_2) and Q_2 = D_2/(2D_1 + D_2). Under the gamma = 2 adaptation rule dD = Q^2 - D, the sign of Q_1^2/D_1 - Q_2^2/D_2 decides which tube wins, with separatrix D_2 = 4D_1. So the longer tube can lock in if it starts with more than 4x the conductance. For gamma = 1 the shortest path always wins (Tero et al.).
- status in the source: derived in reasoning; script-checked per E42
- assessment: known qualitative facts (Murray; Physarum gamma > 1 multistability). The separatrix computation is a correct small new calculation under the implied length ratio.
- check: 27+64+125 = 216 = 6^3 confirmed. With L_2 = 2L_1, 4D_1/(2D_1+D_2)^2 - D_2/(2D_1+D_2)^2 = (4D_1 - D_2)/(2D_1+D_2)^2 confirmed algebraically; the separatrix is D_2/D_1 = 4. The "cost 258" was not checked because J is undefined.
- understood: partly (J_0 and the 258 cost are not defined in the excerpt)
- follow-up: none

### E66  S113 sensor-campaign preregistration
- labels: coordinator reasoning step 17068 | 2026-11-25T13:50:21Z | 1 orphan formula(e)
- tier: C
- kind: process
- verbatim: "phase slope $\Delta\tau_{ij} = \frac{1}{2\pi}\frac{d\phi_{ij}}{df}$"; "$\operatorname{Var}(I) = \sigma_{\text{read}}^2 + K\mu(I)$"; "`360 × 30 = 10,800 rows/sec`"
- gloss: standard group-delay and photon-transfer formulas; rolling-shutter row rate
- status in the source: plan
- assessment: textbook; a sound design
- check: 360*30 = 10,800, 480*30 = 14,400 and sqrt(640) = 25.3 confirmed
- understood: yes
- follow-up: none

### E67  Lock-in statistic, surrogate p-values, coherence
- labels: spectral-prover reasoning step 8806 | 2026-11-25T14:00:37Z | 4 orphan formula(e)
- tier: B
- kind: algorithm
- verbatim: "$\left|\sum_{m=1}^K z_m\right|^2 / \left(K \sum_{m=1}^K |z_m|^2\right)$"; "(p = 0.0004998, Holm adjusted to 0.002999)"; "$\gamma_{ij}^2(f) = \frac{|S_{ij}(f)|^2}{S_{ii}(f) S_{jj}(f)}$"
- gloss: z_m is the stimulus-referenced complex demodulation phasor of segment m. The statistic is the phase-coherence (Rayleigh-type) ratio, between 1/K for random phases and 1 for locked phases. The minimum surrogate p-value with N = 2000 surrogates is 1/2001, and Holm with 6 tests gives 6/2001. gamma^2 is magnitude-squared coherence.
- status in the source: derived in reasoning; implemented
- assessment: textbook signal processing, correctly applied. The reported p-values sit at the surrogate floor, so they show only "better than all 2000 surrogates", not the effect size.
- check: 1/2001 = 0.00049975 and 6/2001 = 0.0029985 confirmed
- understood: yes
- follow-up: none

### E68  End of the sensor campaign: apparent triangle-closure violation
- labels: coordinator reasoning step 17250 | 2026-11-25T14:43:40Z | 1 orphan formula(e)
- tier: B
- kind: measurement
- verbatim: "pairwise delays (`ch0_ch1 = +2.8 µs`, `ch1_ch2 = -250.4 µs`, `ch0_ch2 = -167.8 µs`) break single-source triangle closure $\tau_{01}+\tau_{12}+\tau_{20} = 0$ by `-79.8 µs` to `-208.0 µs`!"
- gloss: For a single source, pairwise arrival-time differences must sum to zero around a triangle of microphones.
- status in the source: measured; flagged as an open surprise
- assessment: The arithmetic is consistent: 2.8 - 250.4 + 167.8 = -79.8. The later analysis (E49) shows these defects equal whole carrier periods, i.e. phase-unwrapping artifacts, so this "violation" was retracted. Keep it only paired with E49.
- check: 2.8 - 250.4 + 167.8 = -79.8 confirmed
- understood: yes
- follow-up: none (resolved in E49)

### E69  Final blind-anomaly list (restatement), with one false equality
- labels: coordinator reasoning step 17422 | 2026-11-25T15:30:00Z | 5 orphan formula(e)
- tier: B
- kind: measurement
- verbatim: "In `Phase E2A`, top-100 innovation spikes in `14–23 kHz` ultrasound **precede** `dark_w` (`psys - pkg`) telemetry spikes by **`80 ms`**"; "an exact `48,000/3 = 15,999.02 Hz` ($Q=1,820$, `53.6σ`) DMIC clock sub-harmonic"; "`79.10 Hz` (`4,746 RPM/60`, `137.8σ`)"
- gloss: These are the same seven phenomena as E49. Ultrasound leading the power telemetry by 80 ms reflects telemetry latency, not physics. The spectral lines comprise fan rotation (4746/60 = 79.1 Hz) and a line near 16 kHz.
- status in the source: measured; split-half replicated
- assessment: Mostly restatement of E49. "48,000/3 = 15,999.02 Hz" is false as an equality: 48000/3 = 16000 exactly. A line at 15,999.02 Hz, 61 ppm low, could be a clock sub-harmonic with crystal offset, but it is not "exact". The 80 ms lead says the embedded-controller power register is filtered/lagged, an engineering fact rather than an anomaly.
- check: 48000/3 = 16000.0; 4746/60 = 79.1 confirmed
- understood: yes
- follow-up: none

### E70  Block-coverage index
- labels: all 81 block labels of this pack are assigned above
- tier: C
- kind: process
- verbatim: n/a
- gloss: Index of blocks to entries. #2419 to E01; #2422 to E02; #2426/#2428/#2431 to E03; #2430 to E04; peer-weaver 7403 to E05+E06; continuum-bridge 8081 to E07; #2453 to E08; coord 13415 to E09; #2472 to E10; #2476 to E11; #2480/#2493/#2516/#2536 to E12; #2488 to E13; coord 13696 to E14; #2518 to E15; torus 4228 to E16; fractals 9545 to E17; gravity 8180 to E18+E19; silicon 1871 to E20; silicon 1884 to E21; #2558 to E22; #2572 to E23; #2590 to E24; #2617/#2618 to E25; #2667 to E26; #2680/#2681 to E27; gravity 8410 to E28; #2740 to E29; #2741 to E30; #2748 to E31; silicon 2098 to E32; #2810 to E33; #2811 to E34; #2814 to E35; #2826 to E36; #2829/#2832 to E37; #2836 to E38; #2838 to E39; #2839 to E40; #2854/#2855 to E41; #2871 to E42; #2887/#2895/#2898 to E43; #2907/#2908 to E44; #2940 to E45; coord 15485 to E46; continuum 9162 to E47; claude-architect 408 to E48; #2951 to E49; coord 15674 to E50; coord 15881 to E51; coord 15929 to E52; coord 15942 to E53; #2987 to E54; coord 16149 to E55; coord 16191 to E56; #3002 to E57; #3003 to E58; #3006/#3008/#3012 to E59; coord 16268 to E60; coord 16366 to E61; claude-architect 902 to E62; coord 16674 to E63; coord 16941 to E64; bio-geometry 5405 to E65; coord 17068 to E66; spectral-prover 8806 to E67; coord 17250 to E68; coord 17422 to E69.
- status in the source: n/a
- assessment: n/a
- check: n/a
- understood: yes
- follow-up: none

## Cross-block observations
- The one substantial mathematical thread is the matroid dual-Chow work (E24, E29, E30, E46, E48). The rank <= 4 factorisation and the MRD-duality cap are correct and cleanly argued. The headline "18x smaller affine Gabidulin counterexample" (E29) depends on matroid axioms for A_{r,q} at general q that are not shown in this pack. The requested audit (AUDIT-205) never reports back here.
- Two outright errors in "exact" derivations: the Alhazen quartic coefficients (E19), which contradict the agent's own tangent check, and the sphere-unit normalised second moment (E53), where a dimensionless quantity is claimed to change under a unit change and the cube ratio is missing a (d+2) factor. Smaller slips: Al-Kashi p = 5 vs 45 (E20); a sin 1° value off by 1.5e-8 (E04); shear threshold s >= 3 where s > 2 suffices (E04); log2 7 < 2.81 "from" 7^5 < 2^15 (E28); "48000/3 = 15,999.02" (E69); constant-sum written as R + C = I (E38); "Theorem 6" lossless quantisation false as worded (E05); a matrix inconsistent with the phi^2 claim (E07).
- Recurring pattern: textbook facts (L_k = nI on a full simplex, Foster's theorem, Birkhoff/von Neumann, lower-triangular doubly stochastic = I, Cayley isometry, Jensen) are relabelled as "Law-5 obstructions" or "discoveries" and formalised in Lean. The Lean work is real but its mathematical novelty is nil. The useful content is in design catches (E35, E36 C_row, E58 scanner escapes) and honest negative experiments (E33, E57, E59).
- The sphere/pi programme (E31, E50-E56, E60) moved from exposition to preregistered hypotheses. Most were falsified on hardware in this same window (H1/H2a/H3b/H3c/H4 in S106, H7a, H8a/H8b/H8c-1). Flow-SphereMap (E55) is essentially activation-aware quantisation (AWQ-type); its result is not in this pack.
- The sensor campaign shows self-correction within the pack: the "triangle closure violation" (E68) is later explained as phase wrapping (E49). Other interpretations stayed over-read: FFT-bin frequencies called "PDM clock sub-divisions", and delay-induced imaginary cross-spectra called "chirality".
- Announced as next and not seen again in this pack: AUDIT-205 on the affine Gabidulin family; the EXP-Q05/H5 Flow-SphereMap result; Track S112 Lean natural-systems theorems; the H6 S^3 bit-arrangement runs; the caustic/discriminant remark at the end of the Alhazen derivation (cut off).
