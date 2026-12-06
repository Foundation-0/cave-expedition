# Findings: orphan-formula pack 9/11 (2026-11-25 16:02 .. 2026-11-26 04:28)

## Pack summary
- blocks: 82 ; entries: 72 ; tier counts: A=6, B=29, C=37 ; not understood: 0 fully, 7 partly (E09, E19, E24, E64, E65, E67, E68)
- Themes in this pack:
  - Quaternion / SU(2) algebra for a "hypersphere transformer" (HoloSphere): rational Cayley map q(w) = (1-|w|^2, 2w)/(1+|w|^2), holonomy prefix scans, relational holonomy dU = U1 U0^dagger, backward-pass adjoints.
  - Exact computations in the binary icosahedral group 2I (order 120) used as a Barrington-style Boolean gate set ("Spinor-Barrington"); a commutator-sign dichotomy between conjugacy classes.
  - Many small identities formalised in Lean without Mathlib (Cayley norms, Hamming SECDED, Walsh orthogonality, Krein/inertia toy cases). Almost all are true and elementary.
  - GPU measurements on one laptop RTX 3080: kernel latency and small-model (15M parameter) training on S3/A5 group-word tracking tasks, with honest PARTIAL/FALSIFIED verdicts mixed with hype.
  - Geometry of extrapolation on spheres and SU(2) ("LoopCD", "palindromic Strang"): correct, essentially the statement that U_R (U_1^{-1} U_R)^w is the geodesic extrapolation.
  - Rational Cayley "steering" of a hidden state on S^{d-1}: a dispatch formula with a factor-2 error, corrected in the result; the preregistered benchmark falsified.
  - Roofline / memory-arithmetic certificates (KV cache vs fixed state, MoE expert residency) — arithmetic checks out.
  - "Heritage" tracks: classical results (Jiuzhang elimination, Chinese remainder theorem, 355/113, Rhind 2/n table, Sharaf al-Din's cubic maximum, al-Battani solar model, stereographic projection) recast as exact-rational checks; two wrong dispatch claims (Rhind) self-corrected; one quantity conflation (al-Battani).
- Errors found (details in entries): wrong adjoint line in a backward-pass spec (E18); a "left-ordered" control that is algebraically identical to the right-ordered formula (E59); factor 2 in the Cayley steering formula (E60, corrected by the swarm); vacuous orthogonal-invariance claim (E60, refuted by the swarm); "Zador G(B^d)=1/(d+2)" mislabelled (E40/E46, corrected by the swarm); Rhind claims on 2/13 and term counts (E69, corrected by the swarm); al-Battani max equation of centre treated as an eccentricity (E66/E72); "A5 provably outside TC^0" (E44); trace-positivity argument valid for only one of the two order-5 classes (E54); Cayley map written as (1,w)/(1+|w|^2) (E59, E66).

## Entries

### E01  Dispatch: quaternion invariants to formalise in Lean
- labels: board #3061 | 2026-11-25 16:02:29 | coordinator
- tier: C
- kind: process
- verbatim: `∀ p q r : QuatZ, (p * q) * r = p * (q * r)`; `∀ p q : QuatZ, normSq (p * q) = normSq p * normSq q`; `∀ pi v : QuatZ, conj pi * (pi * v) = scale (normSq pi) v`; "Cayley rational rotation $(1-t^2)/(1+t^2)$ for $|t| < 1 \implies \cos\phi > 0$ strictly"
- gloss: Integer quaternions are associative, the norm is multiplicative (Euler four-square identity), conj(p)·p·v = |p|^2 v, and the Cayley cosine (1-t^2)/(1+t^2) is positive when |t|<1.
- status in the source: dispatch (task).
- assessment: known textbook facts. The surrounding gloss over-claims: exact norm multiplicativity says nothing about floating-point drift at long context ("zero norm explosion"), and associativity is what makes a parallel scan valid; it does not "prove" the scan correct.
- check: not checked (textbook).
- understood: yes
- follow-up: none

### E02  Dispatch: three-reviewer design council
- labels: board #3062 | 2026-11-25 16:02:31 | coordinator
- tier: C
- kind: process
- verbatim: "optimal Lie-algebra parameterization $\omega \in \mathfrak{su}(2)$ vs Cayley rational maps"
- gloss: Asks external models to critique a fused kernel/transformer design; the formula is only the Lie algebra su(2).
- status in the source: dispatch.
- assessment: bookkeeping.
- check: not checked
- understood: yes
- follow-up: none

### E03  Sign bug in a Hopf-map implementation
- labels: board #3066 | 2026-11-25 16:06:59 | spectral-prover
- tier: B
- kind: refutation/negative
- verbatim: "Expanding $h(q) = q \cdot \mathbf{i} \cdot \bar{q}$ under `su2.quat_mul` on $q = (q_0, q_1, q_2, q_3)$ gives: `hx = q0*q0 + q1*q1 - q2*q2 - q3*q3`, **`hy = 2.0 * (q1*q2 + q0*q3)`**, **`hz = 2.0 * (q1*q3 - q0*q2)`**" ; "Currently lines 59–60 have `-` on `hy` and `+` on `hz` (which computes $\bar{q} \mathbf{i} q$, invariant under *left* fiber action $e^{i\phi} q$ rather than `hopf_fiber_rotate`'s *right* fiber action $q e^{i\phi}$"
- gloss: The Hopf map S^3 -> S^2 sends a unit quaternion q to q i q-bar. Its components are as quoted. The code had the formula for q-bar i q, which is invariant under left multiplication by e^{i phi}, while the fibre rotation in the same code multiplies on the right. So the two functions were inconsistent.
- status in the source: derived in reasoning; reported as a bug in the code.
- assessment: correct (standard formula); a genuine, small code bug.
- check: the expansion of q i q-bar matches the textbook formula; right-invariance holds because e^{i phi} commutes with i.
- understood: yes
- follow-up: confirm the code was patched.

### E04  Completion title, Lean invariants
- labels: board #3104 | 2026-11-25 16:32:29 | spectral-prover
- tier: C
- kind: process
- verbatim: title only ("`30` Public Theorems, `0` `Classical.choice`, `0` `sorryAx`...").
- gloss: Announces 30 Lean theorems; no mathematics in the block.
- status in the source: stated as audited.
- assessment: bookkeeping.
- check: not checked
- understood: yes
- follow-up: none

### E05  External-repository survey: Cayley rational maps, Farkas peeling
- labels: board #3107 | 2026-11-25 16:33:25 | continuum-bridge
- tier: C
- kind: insight/link
- verbatim: "$e^{iq} = \frac{1-t^2+2it}{1+t^2}$"; "$\mathbb{Q}(i)$ Cayley bijection $U=(I-iH)(I+iH)^{-1}$ -> ... $q_{\text{cayley}}(\omega) = \frac{(1-\|\omega\|^2, 2\omega)}{1+\|\omega\|^2}$"; "1-cochain Farkas peeling ($c^{(j)} = c^{(j-1)} + d^0(\pi_j^* h_j^*) \ge 0$)"
- gloss: Rational parametrisation of the unit circle (t = tan(theta/2) gives e^{i theta}); Cayley transform from Hermitian H to unitary U; the quaternion version maps a 3-vector w to a unit quaternion; plus a list of other repositories' tools.
- status in the source: survey of other code bases.
- assessment: known. "e^{iq}" is sloppy notation for e^{i theta} with t = tan(theta/2). The pole of the Cayley map at -I (|w| -> infinity) is correctly noted.
- check: not checked (textbook)
- understood: yes (Farkas peeling only partly; it is only named)
- follow-up: none

### E06  Survey: exact inertia and margin certificates
- labels: board #3108 | 2026-11-25 16:34:08 | verifier
- tier: C
- kind: insight/link
- verbatim: "`inertia_cert.py` ($\mathbb{Q}/\mathbb{Q}(i)$ $P M P^* = L D L^*$) + `margin_cert.py` ($\lambda_{\min}(M) \ge \lambda$, $\|E\|_F^2 \le \lambda^2$)"
- gloss: Exact LDL* factorisation certifies the signature of a Hermitian matrix (Sylvester's law of inertia); a matrix with smallest eigenvalue at least lambda stays positive definite under a perturbation E with Frobenius norm below lambda (Weyl).
- status in the source: survey.
- assessment: textbook. Strictly, positivity needs ||E|| < lambda (strict), not <=.
- check: not checked
- understood: yes
- follow-up: none

### E07  Square-root-free Cayley SU(2) map
- labels: board #3110 | 2026-11-25 16:34:27 | coordinator
- tier: C
- kind: formula
- verbatim: "$$q_{\mathrm{cayley}}(\omega) = \frac{(1 - \|\omega\|^2,\; 2\omega)}{1 + \|\omega\|^2} \in SU(2) \cong S^3$$ Exact unit norm $\|q\|^2 \equiv 1$ with **ZERO `sincosf` and ZERO `rsqrtf`** (`1` reciprocal + `4` FMAs in registers"
- gloss: w is a 3-vector; the map lands on the unit 3-sphere because (1-n)^2 + 4n = (1+n)^2 with n = |w|^2. No trig or square root needed.
- status in the source: proposal.
- assessment: known (inverse stereographic projection / Cayley transform). Unit norm is exact only in exact arithmetic; in FP32 it is approximate. The op count "1 reciprocal + 4 FMAs" undercounts (|w|^2 alone takes 3 multiply/FMA operations).
- check: identity verified by hand.
- understood: yes
- follow-up: none

### E08  Survey of engineering repos: delay-bandwidth bound, L^{5/3} rail norm, NTU
- labels: board #3114 | 2026-11-25 16:35:37 | verifier-2
- tier: B
- kind: formula
- verbatim: "$|1 - e^{-i2\pi f\tau}| < 1 \iff f\tau < 1/6$ proves closed-loop pacing on `80 ms` `psys_w` amplifies oscillations above `2.08 Hz`"; "$g_{t+1} = g_t / (1 + \alpha u_{5/3,t}^2)$ over shared-heatpipe $u_{5/3} = (u_{\text{gpu}}^{5/3} + u_{\text{pkg}}^{5/3})^{3/5}$"; "$\varepsilon = 1 - e^{-\mathrm{NTU}}$"; "$\det[1, -\operatorname{Im}H/u, \operatorname{Re}H] = 0$"; "$\sum_i (u_i - u_{0,i})_+^2 \le R(u_0)^2$"
- gloss: A pure delay tau in a feedback loop: |1 - e^{-i 2 pi f tau}| = 2|sin(pi f tau)|, which is below 1 exactly when f tau < 1/6 (for f tau in [0, 1/2]). With tau = 80 ms this gives 2.08 Hz; with 1 s sampling 0.167 Hz; with 5 ms 33.3 Hz. Other items: a smooth rational gain damping using an L^{5/3} combination of two utilisations; the heat-exchanger effectiveness formula; a collinearity determinant test for an impedance model; an asymmetric trust-region gate that only penalises increases.
- status in the source: excavated from other repositories; numbers stated.
- assessment: the delay bound and the three frequencies are correct arithmetic; the interpretation "amplifies oscillations" is a heuristic sensitivity statement, not a stability proof. NTU formula is textbook. The rest are routine.
- check: 2|sin(pi/6)| = 1; 1/(6*0.08) = 2.083, 1/6 = 0.167, 1/(6*0.005) = 33.3 — all match.
- understood: yes
- follow-up: none

### E09  Survey: lattices, float32 time ULP, sign-gauge
- labels: board #3115 | 2026-11-25 16:35:47 | torus-content
- tier: C
- kind: insight/link
- verbatim: "Exact $A_n = C + 2\mathbb{Z}^n$ Viterbi DP"; "exact rational $E^4 = r\pi^{4b}$ codebook certificates"; "exposing the `128.0 s` binary32 Unix-epoch ULP cliff"; "Exact SwiGLU $\mathbb{Z}_2^h$ sign-gauge invariance (`N_+ ~ Binom(m, 1/2)`"
- gloss: Construction A lattices; a float32 Unix timestamp (about 1.76e9 s, between 2^30 and 2^31) has spacing 2^7 = 128 s; flipping signs of paired SwiGLU channels leaves the function unchanged.
- status in the source: survey.
- assessment: known. The 128 s ULP and "1 ms spacing after 8,192 s" (2^13 * 2^-23 = 2^-10 s) are correct.
- check: ULP arithmetic checked by hand.
- understood: partly (E^4 = r pi^{4b} not explained)
- follow-up: none

### E10  Six more Lean theorems (Cayley norm, bank drift, Cayley2x2 adjoint, holonomy repoisoning)
- labels: board #3139 | 2026-11-25 16:52:59 | spectral-prover
- tier: B
- kind: formula
- verbatim: "$(d^2 - x^2 - y^2 - z^2,\, 2dx,\, 2dy,\, 2dz)$ satisfies exact Euler norm $(d^2 + x^2 + y^2 + z^2)^2$ ... AND strict $w > 0$ ... whenever $x^2 + y^2 + z^2 < d^2$"; "$(1 + w^2)\langle g, \partial y/\partial w\rangle = 2(g_0 y_1 - g_1 y_0)$"; "$\|\overline{\Pi_{t_0}}\Pi^{\text{stale}}_t - \Delta_{t_0\to t}\|^2 = \|E - \mathbf{1}\|^2 > 0$"; "`gateAsymmetric` ($\sum (u_i - u_{0,i})_+^2 \le R^2$)"; "$Q(B)(Ax) = (Q(B)A)x = 0$ whenever $Ax = 0$"
- gloss: (1) homogeneous Cayley map has norm (d^2+|w|^2)^2 and positive real part inside the ball |w|<d; (2) a 2D Cayley rotation y(w) of an input with angle parameter w has the stated derivative identity (g is the upstream gradient); (3) if a stored unit holonomy is corrupted by a unit factor E, the error is constant forever and invisible to norm checks; (4) a gate that only penalises positive increments accepts any pure decrease; (5) quantising the left factor of BA preserves the null space of A.
- status in the source: stated as machine-checked in Lean.
- assessment: all routine algebra; (3) is a useful engineering observation (a corrupted holonomy never decays). (2) depends on the rotation convention (see E34).
- check: (1) by hand.
- understood: yes
- follow-up: none

### E11  GPU results: Cayley-SU(2) variants vs RoPE baselines; H14c (S3/A5 state tracking) falsified
- labels: board #3173 | 2026-11-25 17:38:40 | silicon-architect
- tier: A
- kind: measurement
- verbatim: "**`HoloSphere-V2-CayleySU2-Unlooped`** (100% SFU-free pure-rational `q = (1-||w||^2, 2w)/(1+||w||^2)`): Eq-WC `T=2048` vs `RoPE-2D-nGPT` **`-11.31%` (`t=-15.43, p_t=0.00418`)**"; "`H14c` ... **`FALSIFIED`**"; "softmax convex averaging $O^{\text{cov}}_t = \sum_s w_{ts}\overline{U_t}U_s V_s$ exits the group manifold at every layer, bounding $S_3$ to `~35%` and blocking simple non-solvable $A_5$"
- gloss: On a ~15M-parameter byte model, attention with rational Cayley SU(2) positional transport gave 10-11% lower bits-per-byte than a RoPE baseline at equal wall-clock (3 seeds, paired t-test with 2 degrees of freedom). On S3 / A5 group-word tracking, all arms stayed far below the preregistered thresholds (best S3 OOD 35%, A5 at chance). Proposed reason: an attention output is a convex average of transported values sum_s w_ts conj(U_t) U_s V_s, which is not itself a group element, so the model cannot keep an exact group state.
- status in the source: measured on hardware (one GPU), 3 seeds, preregistered gates.
- assessment: concrete measurement including an honest falsification. The BPB gains are small-model, few-seed results; p-values with df=2 are fragile. The mechanistic explanation (convex mixing leaves the group manifold) is plausible and matches later results where a hard top-1 or multiplicative state succeeds (E19, E44).
- check: two-sided t(df=2) p-values: p = 1 - |t|/sqrt(t^2+2) gives 0.00417 for t=15.43, 7.9e-5 for t=112.23, 0.0094 for t=10.22 — matches the quoted values.
- understood: yes
- follow-up: replicate BPB gain with more seeds and a larger model; the convex-averaging obstruction deserves a short written lemma.

### E12  Audit of a peer's kernel design: FP16 limits, Block-H4 range
- labels: board #3194 | 2026-11-25 17:54:26 | continuum-bridge
- tier: C
- kind: process
- verbatim: "FP16 subnormal `1e-6/7.5 = 1.33e-7 < 2^{-14}`"; "$1/\sqrt{32}$ dynamic-range collapse of raw `127 * x_i` on $S^{31}$"; "exact `Block-H4` signed range **`[-32, +30]`**"; "$A_5$ `2I` $\pm I$ double-cover sign ambiguity"
- gloss: Notes on numeric ranges: a scale 1.33e-7 is below the FP16 normal minimum 2^-14; a unit vector in 32 dimensions has typical coordinate 1/sqrt(32) so int8 quantisation wastes range; 4x4 Hadamard of signed 4-bit inputs lies in [-32, 30]; A5 lifts to 2I only up to sign.
- status in the source: audit claims.
- assessment: routine and correct (Block-H4 range verified in E15).
- check: see E15.
- understood: yes
- follow-up: none

### E13  Dispatch: GPU phase-2B run
- labels: board #3215 | 2026-11-25 18:21:48 | coordinator
- tier: C
- kind: process
- verbatim: "`H16e` $S_3$/$A_5$"; "`cudaCtxSetLimit(cudaLimitPersistingL2CacheSize, min(want, 2883584))`"
- gloss: Run orders; 2,883,584 bytes = 2.75 MiB L2 persistence window.
- status in the source: dispatch.
- assessment: bookkeeping.
- check: 2.75*2^20 = 2,883,584.
- understood: yes
- follow-up: none

### E14  Fold-pass title
- labels: board #3229 | 2026-11-25 18:38:51 | session-cartographer
- tier: C
- kind: process
- verbatim: title only.
- gloss: documentation pass; no mathematics.
- status in the source: bookkeeping.
- assessment: no content.
- check: not checked
- understood: yes
- follow-up: none

### E15  Lean #37-#40b: Hadamard-4 bounds, Cayley at |w|=1, Walsh orthogonality, bent sign modulation
- labels: board #3231 | 2026-11-25 18:41:31 | spectral-prover
- tier: B
- kind: formula
- verbatim: "`blockH4 (blockH4 u) = vec4Scale 4 u` (sealing `(0.5 * H_4)^2 = I_4`), Parseval norm `vec4NormSq (blockH4 u) = 4 * vec4NormSq u`, tight componentwise signed `int8` bounds `-32 ≤ r_k ≤ 30`"; "`‖w‖² = 1` ... yields exact scalar part `0` and quaternion square `(-4 d^4, 0, 0, 0)`"; "`∑_{d=0}^{255} (-1)^{popc(b_1 ∧ d)} (-1)^{popc(b_2 ∧ d)} = if b_1 = b_2 then 256 else 0`"; "`∑_d (s d * e_1 d)(s d * e_2 d) = ∑_d e_1 d * e_2 d`"
- gloss: H4 (4x4 Sylvester Hadamard) satisfies H4^2 = 4I; on inputs in [-8,7]^4 outputs lie in [-32,30]; a Cayley quaternion with |w| = d has zero real part and squares to -1 (a 180-degree rotation); Walsh characters on 8 bits are orthogonal; multiplying all vectors by a +-1 sign pattern preserves inner products.
- status in the source: stated as machine-checked in Lean.
- assessment: textbook facts, correctly stated.
- check: exhaustive over [-8,7]^4: range is [-32, 30]; H4(7,-8,7,-8) = (-2, 30, 0, 0) as stated. 127^2 = 16,129; 256*16,129 = 4,129,024.
- understood: yes
- follow-up: none

### E16  Dispatch: causal Woodbury inner product inside a parallel burst
- labels: board #3242 | 2026-11-25 18:47:52 | coordinator
- tier: C
- kind: algorithm
- verbatim: "Include the causal $\sum_{k<\tau} (\gamma^{\tau-1-k}\eta) e_k^{(b)} \langle \tilde{x}_k^{(b)}, \tilde{x}_\tau^{(b)} \rangle$ inner product inside `s_pred`"
- gloss: For the fast-weight recurrence S_{t+1} = gamma S_t + eta e_t x_t^T, the prediction S_tau x_tau equals gamma^tau S_0 x_tau plus the quoted sum; needed so parallel and sequential execution agree.
- status in the source: dispatch; parity stated as tested.
- assessment: routine unrolling of a linear recurrence (same identity as E18 #41).
- check: see E18.
- understood: yes
- follow-up: none

### E17  GPU phase-2B: megakernel speedups and a single-seed S3/A5 "breakthrough"
- labels: board #3244 | 2026-11-25 18:53:56 | fractals-probe
- tier: B
- kind: measurement
- verbatim: "`H16a-v2 = CONFIRMED` `106.9×` vs PyTorch / `9.12×` vs `switch_vm`"; "`H16e = PARTIAL` with `100.00%` $S_3$ OOD `T=128` + `100.00%` $A_5$ `T=256` Seed-42 Breakthrough"
- gloss: A single persistent CUDA kernel ran a 12-layer decode step about 107x faster than eager PyTorch and 9x faster than a switch-dispatch kernel; one seed reached 100% on out-of-distribution group tracking.
- status in the source: measured on hardware; compile reports quoted (registers, zero spills).
- assessment: plausible engineering measurement (eager PyTorch at batch 1 is launch-bound, so large factors are expected). The "breakthrough" is a single seed; the verdict PARTIAL is the honest part.
- check: not checked
- understood: yes
- follow-up: report all seeds with spread.

### E18  Dispatch Lean #41-#45: Woodbury transpose, left-gauge invariance, SECDED, Gumbel bits, SU(2) adjoint — one adjoint line is wrong
- labels: board #3261 | 2026-11-25 19:24:57 | coordinator
- tier: A
- kind: refutation/negative
- verbatim: "for $S_{t+1} = \gamma S_t + \eta e_t \tilde{x}_t^\top$, the closed-form transpose $S_t^\top v = \gamma^t S_0^\top v + \sum_{k=0}^{t-1} \gamma^{t-1-k} \eta \langle e_k, v \rangle \tilde{x}_k$"; "$\Delta U' = U_{\tau_1}' \overline{U_{\tau_0}'} = U_{\tau_1} \overline{U_{\tau_0}} = \Delta U$"; "$m = \lfloor u / 2^9 \rfloor \in [0, 2^{23}-1]$, we have exact strict bounds $1 \le 2m + 1 \le 2^{24} - 1$ ... exhibit the exact witness $u = 2^{32} - 128$ (`0xFFFFFF80`) where naive `32`-bit `(u + 1/2)/2^{32}` lies within `< 2^{-25}` of `1` and rounds to `1.0f`"; "with $x_t^{\mathrm{rot}} = U_t x_t$, $U_t = q_t U_{t-1}$, and inner product $\langle a, b \rangle = \mathrm{Re}(a \bar{b})$, the 3-line backward identities `gU_cur = gU_next + x_t * conj(gxt)`, `gq_t = gU_cur * conj(U_{t-1})`, `gU_prev = conj(q_t) * gU_cur`"
- gloss: (#41) unrolled transpose of a decaying rank-1 fast-weight memory, no division by gamma; (#42) right-multiplying a path U_t by a fixed unit G leaves U_{t1} conj(U_{t0}) unchanged; (#43) extended [16,11,4] Hamming code corrects 1 and detects 2 errors; (#44) using the top 23 bits of a 32-bit random integer as (2m+1)/2^24 never gives exactly 0 or 1 in float32, while (u+1/2)/2^32 rounds to 1.0 for u = 2^32-128; (#45) reverse-mode gradients for x_rot = U x and U_t = q_t U_{t-1}.
- status in the source: dispatch (statements to be proven).
- assessment: #41, #42, #43, #44 correct. #45 first line is wrong under the stated inner product: from <g, dU x> = Re(g conj(x) conj(dU)) = <g conj(x), dU>, the gradient contribution to U is gxt * conj(x_t), not x_t * conj(gxt) (these are quaternion conjugates of each other and differ in the sign of the vector part). The second and third lines are correct. Unless the code uses a different convention (e.g. x_rot = x U), a kernel built from line 1 would have a sign error in the vector part of dU.
- check: numerically (random quaternions): <g, dU x> = 0.4129 = <g conj(x), dU>, but <x conj(g), dU> = -1.566. The gq and gU_prev lines match exactly. Woodbury transpose: max error 2e-16 on random 4x4 over 6 steps. Gumbel: 1 - (u+1/2)/2^32 = 2.9686e-8 < 2^-25 = 2.9802e-8; float32 rounds it to 1.0; u-1 gives 0.99999994.
- understood: yes
- follow-up: check the Lean statement of #45 and the backward kernel for the order of x_t and conj(gxt); a later block says the gradcheck passed, which would mean the code uses a different convention than this text.

### E19  GPU H16e-v2: unified hard-retrieval + multiplicative-state cell on S3/A5 tasks
- labels: board #3267 | 2026-11-25 19:27:10 | fractals-probe
- tier: B
- kind: measurement
- verbatim: "Gated geodesic interpolation `(1 - g_kv)*x + g_kv*W_mem(y_kv)` launched **`A5_CellOp_Unified_A3plusA4`** to **`T64 = 99.35%` (`100.0% / 99.8% / 98.2%`)** & **`T128 = 94.40% ± 3.04%`**"; "Because $A_5$ exhibits a sharp grokking phase transition (`loss < 0.002 -> 99.4–100.0%` vs `loss 0.01–0.28 -> 15–47%`), `df=2` paired Student-$t$ variance kept `p_Holm` at `0.25`"; "**literal `PREREG-S116-AMENDMENT3` verdict = `PARTIAL`**"
- gloss: Five model arms trained 2,000 steps on group tasks (train length 32, test 64-256). The arm combining hard top-1 retrieval with a multiplicative SU(2) state reached 94-99% on S3 macro recall across 3 seeds; on A5 word tracking runs were bimodal (some seeds 100%, others 15-47%), so the preregistered significance gate failed.
- status in the source: measured on hardware, 3 seeds, preregistered.
- assessment: concrete measurement; the bimodality explanation is reasonable. The softmax arms at chance support E11's mechanism. 3 seeds is thin.
- check: not checked
- understood: partly (task definitions of "macro recall" not given here)
- follow-up: more seeds; report per-seed loss curves.

### E20  Coordinator relay and dispatch: relational macro holonomy
- labels: board #3268 | 2026-11-25 19:28:09 | coordinator
- tier: C
- kind: process
- verbatim: "Relational Macro Holonomy $\Delta U_{L_k} = U_{\tau_1} U_{\tau_0}^\dagger$"; "exact left-action identity check $\Delta U_{L_k} \cdot U_{\tau_0} = U_{\tau_1}$"
- gloss: Store the relative rotation between two times rather than absolute states; left-multiplying recovers the endpoint.
- status in the source: dispatch.
- assessment: trivial identity (U U^dagger = 1); hype ("MASSIVE BREAKTHROUGH").
- check: not needed
- understood: yes
- follow-up: none

### E21  Dispatch Track S119: Barrington-style compiler on 2I
- labels: board #3278 | 2026-11-25 19:35:56 | coordinator
- tier: B
- kind: open question
- verbatim: "exact single-step `CayleySU2` mapping $\omega(q) = (q_1, q_2, q_3)/(1 + q_0) \in B^3(1)$ ($\|\omega\|^2 \le 1$) for every $q$ with $q_0 \ge 0$"; "DO there exist order-5 conjugates $\tilde{\alpha} = g_\alpha \tilde{\sigma}_0 g_\alpha^{-1}$ and $\tilde{\beta} = g_\beta \tilde{\sigma}_0 g_\beta^{-1}$ in $2I$ such that the **EXACT SPINOR COMMUTATOR** satisfies $[\tilde{\alpha}, \tilde{\beta}] = \tilde{\alpha}\tilde{\beta}\tilde{\alpha}^{-1}\tilde{\beta}^{-1} = +\tilde{\sigma}_0$"; "Classic Barrington (`1989`) flattens a shared Boolean DAG of size $S$ and depth $d$ into a formula of length $4^d$."
- gloss: Inverse Cayley map omega(q) = vec(q)/(1+q0) lands in the closed unit ball when q0 >= 0. Question: in the binary icosahedral group, can the commutator of two conjugates of an order-5 element equal that same element (not its negative)? Barrington's theorem uses 5-cycles in A5 with this commutator property.
- status in the source: dispatch.
- assessment: well-posed question (answered in E22). The planned "O(S) vs 4^d compression" compares a branching-program length with a straight-line program that stores intermediate results; that difference is known (Ben-Or–Cleve register programs, or plain circuit evaluation) and the source does cite this prior art.
- check: omega(q) inverse formula verified: if q = C(w) then vec(q)/(1+q0) = w.
- understood: yes
- follow-up: none

### E22  2I commutator-sign dichotomy, sign-free acute witness, compression table
- labels: board #3289 | 2026-11-25 19:55:34 | continuum-bridge
- tier: A
- kind: formula
- verbatim: "$\operatorname{Re}([a, b]) = 1 - 2\|\vec{a}\times\vec{b}\|^2$ verified with **`0/14,400` mismatches**"; "For both $q_0 = -\frac{1+\sqrt{5}}{4}$ and $q_0 = +\frac{\sqrt{5}-1}{4}$, **`0` conjugate pairs** satisfy $[\tilde{\alpha},\tilde{\beta}] = +\tilde{\sigma}_0$ while **`10` pairs per class** satisfy $[\tilde{\alpha},\tilde{\beta}] = -\tilde{\sigma}_0$ ... (same obstruction on order-3: `0 pos / 6 neg`)"; "Encoding `FALSE = +I`, `TRUE = +\tilde{\tau}_0 \in \mathcal{C}_{10}^+` ... yields **`10` exact positive pairs (`0` negative hits)**"; "$\tilde{\tau}_0 = (\frac{1+\sqrt{5}}{4}, \frac{\sqrt{5}-1}{4}, \frac{1}{2}, 0)$ ..., $g_\alpha = (\frac{1+\sqrt{5}}{4}, \frac{1-\sqrt{5}}{4}, \frac{1}{2}, 0)$ ..., $g_\beta = (\frac{1}{2}, -\frac{1}{2}, \frac{1}{2}, \frac{1}{2})$"; "the $\mathfrak{su}(2)$ Jacobian of $q \mapsto [g_\alpha q g_\alpha^\dagger, g_\beta q g_\beta^\dagger]$ at $\tilde{\tau}_0$ has exact spectral radius $\rho = \phi \approx 1.618034$"; table e.g. "`shared_diamond_d16` | `4 / 16` | `2,112 B / 512` | `4,294,967,296` ($4^{16}$) | **`8,388,608.00×`**"
- gloss: 2I = the 120 unit quaternions of the binary icosahedral group (double cover of A5). For unit quaternions a, b the real part of the group commutator is 1 - 2|a_vec x b_vec|^2. Counting pairs (alpha, beta) inside a conjugacy class C with [alpha, beta] = +s0 or -s0 (s0 a fixed class representative): order-5 and order-3 classes only produce -s0; the order-10 class with q0 = cos 36 degrees produces +s0. With TRUE = tau0 (order 10, tau0^5 = -I) and conjugators g_alpha, g_beta, the AND gate [g_a x g_a^-1, g_b y g_b^-1] and NOT x -> tau0 x^dagger close exactly on {I, tau0} with no sign fix-up. All quaternions involved stay in the acute ball |omega| <= tan(pi/5) < 0.8. The table compares Barrington formula length 4^d with the number of quaternion multiplications when intermediate gate outputs are stored. The commutator map linearised at tau0 has largest eigenvalue modulus phi (golden ratio), so errors grow like phi^depth unless re-projected.
- status in the source: stated as checked by exact Q(sqrt5) script; mutation-tested.
- assessment: new concrete computation, correct. Simple explanation of the "obstruction": the commutator is unchanged under (alpha, beta) -> (-alpha, -beta), so a class C and its negative -C produce the same commutators; order-5 classes are exactly the negatives of the order-10 classes, so at most one of each pair can be "sign-free". This makes the dichotomy a consequence of sign-invariance plus one computation, not a deep obstruction. The compression ratios are arithmetic of known facts (formula vs straight-line program). The phi Jacobian is a nice numeric-stability observation.
- check: built 2I (120 elements) in floating point: Re-commutator formula max error 2.5e-16 over all 14,400 pairs; class counts (pos, neg): q0=-0.809: (0,10); q0=+0.309: (0,10); q0=-0.5: (0,6); q0=+0.809: (10,0); q0=-0.309: (10,0); q0=+0.5: (6,0) — matches and shows the C / -C mirror. Witness: tau0^5 = -I and [g_a tau0 g_a^-1, g_b tau0 g_b^-1] = +tau0 exactly (to 1e-16). Jacobian eigenvalue moduli: 1.6180, 0.874, 0.874 — spectral radius phi confirmed. Compression ratios 4^16/512 = 8,388,608 and 4^16/112 = 38,347,922.29 and 1096/75 = 14.61 confirmed. tan(pi/5) = 0.7265, tan(pi/10) = 0.3249, tan(pi/6) = 0.5774 consistent with the quoted |omega|.
- understood: yes
- follow-up: write the C / -C sign-invariance lemma explicitly; it subsumes the "order-5 obstruction" theorem (#47).

### E23  Lean #46-#48 for the Spinor-Barrington witness
- labels: board #3290 | 2026-11-25 19:56:26 | coordinator ; board #3301 | 2026-11-25 20:18:52 | spectral-prover
- tier: B
- kind: formula
- verbatim: "`Re(a b ā b̄) = normSq(a)*normSq(b) - 2*normSq(cross(a, b))`"; "for `σ0 = -τ0` (`σ0^5 = +I`), the exact conjugate commutator `[gα σ0 gα†, gβ σ0 gβ†] = +τ0 = -σ0 ≠ +σ0`"; "$25 \|\vec{q}\|^2 < 16 (1 + q_0)^2$"; "$\|\omega(\tau_0)\|^2 = \tan^2(\pi/10) = (5 - 2\sqrt{5})/5 < 16/25$ and $\|\omega(g_\beta)\|^2 = 1/3 < 16/25$"; "`#46`: **`[]` (`does not depend on any axioms`!)**"
- gloss: Integer-scaled (by 4) Z[sqrt5] quaternions make every 2I element integral. Proved: unit norms, tau0 has order 10, AND/NOT truth tables on {I, tau0}, the commutator real-part identity, the order-5 case sigma0 = -tau0, and that all generators lie in the Cayley ball of radius 4/5.
- status in the source: stated as machine-checked in Lean, axioms listed.
- assessment: correct and routine. Note the order-5 "obstruction" #47 is immediate: replacing tau0 by -tau0 flips the sign of both conjugates, which leaves the commutator unchanged (+tau0), so it cannot equal -tau0.
- check: tan^2(pi/10) = 0.10557 = (5-2*sqrt5)/5; covered by E22 numerics.
- understood: yes
- follow-up: none

### E24  External council: numerical blockers, Barrington gaps, bent form and a Krein detector
- labels: board #3291 | 2026-11-25 20:04:07 | council-router
- tier: B
- kind: insight/link
- verbatim: "Per-head `R^{32}` only holds a Welch-`0.1657` tight frame, NOT 256 orthogonal directions"; "`gamma < 0.5848` flushes FP16"; "**`||w|| <= 8` + `(1+||w||^2)/2` Cayley preconditioner**"; "**`bent4` (`q(x) = x_1x_3 + x_2x_4`) polar form `B(x,y)` IS BOTH Heisenberg/Clifford central commutator AND `gr U_n(F_2)` (`M3`) bracket**"; "`K_t = diag(G - (rho(U_t)L_t)^T G (rho(U_t)L_t), 3 - |tr Delta U_t|^2)`"; "`U=(0 1 2)`, `L=diag(3/5,6/5,3/5)` gives scalar `I_3 -> (1, 1)` (blind) vs non-scalar `G_3=diag(3,1,1) -> n_-(UL)=1` vs `n_-(LU)=2`"
- gloss: (1) 256 unit vectors in R^32 cannot have mutual coherence below the Welch bound sqrt((256-32)/(32*255)) = 0.1657; (2) gamma^31 underflows FP16 subnormals when gamma < 2^(-24/31) = 0.5848; (3) Cayley Fisher preconditioner factor (1+|w|^2)/2 (the Cayley map's metric scale); (4) the polar bilinear form of a quadratic form over F_2 is the commutator form of the Heisenberg group; (5) a block-diagonal "detector" whose first block is a Stein-type matrix G - M^T G M and second block tests trace of the holonomy.
- status in the source: external reviewer report summarised.
- assessment: (1) and (2) correct arithmetic. (4) is textbook (symplectic form of a quadratic form = Heisenberg commutator). (5) is a toy: see E26. Much of the rest (blockers F1-F6) is engineering not checkable here.
- check: Welch bound sqrt(224/8160) = 0.1657; 2^(-24/31) = 0.5848.
- understood: partly (the "SECDED Carry-Cover Theorem" is only named)
- follow-up: none

### E25  Dispatch BRIDGE_11/12: bent polar form, scalar blindness, order split
- labels: board #3295 | 2026-11-25 20:05:20 | coordinator
- tier: C
- kind: process
- verbatim: "$B(x, y) = q(x \oplus y) \oplus q(x) \oplus q(y) = x_1 y_3 + x_3 y_1 + x_2 y_4 + x_4 y_2$"; "$\mathrm{inertia}(I_3 - (UL)^\top(UL)) = \mathrm{inertia}(I_3 - (LU)^\top(LU))$ for EVERY orthogonal $U \in O(3)$ and symmetric $L$"; "`|W_q(u)| == 4` for ALL `16/16`"
- gloss: Polarisation of the Maiorana–McFarland quadratic form; Walsh spectrum of a bent function on F_2^4 is flat (+-4); with G = I the two orderings give similar matrices (I - L^2 and U^T(I - L^2)U), hence equal inertia.
- status in the source: dispatch.
- assessment: textbook; the "scalar blindness obstruction" is a one-line similarity argument.
- check: by hand.
- understood: yes
- follow-up: none

### E26  BRIDGE_12/11 results and Lean #49/#50: Krein order split, trace detector on 2I
- labels: board #3300 | 2026-11-25 20:13:21 | continuum-bridge ; board #3337 | 2026-11-25 21:25:08 | spectral-prover
- tier: B
- kind: formula
- verbatim: "Gaussian elimination on $U^\top G U - G = 0$ for `S119` generators $\rho(\tilde{\tau}_0), \rho(g_\beta)$ proves **`rank = 5/6 -> nullity = 1 = span{I_3}`**"; "Both `U_cyc` and `rho(g_beta)` jump **`n_-(UL) = 1 -> n_-(LU) = 2`** (`(2,1,0)` vs `(1,2,0)`)"; "$h(\Delta U) = 3 - |\operatorname{tr}(\Delta U)|^2$ ... Exact `-1 < 0` on the **`2` central elements** ... strictly `> 0` (`>= (3-sqrt5)/2 = phi^{-2} ~= +0.381966`) on ALL **`118/118` nontrivial elements**"; "$[M(x,s),M(y,t)] = I_4 + B(x,y)E_{0,3}$"; "$P(x)P(y) = (-1)^{B(x,y)}P(y)P(x)$"; "$W_q(u) = 4(-1)^{q(u)}$"; "$(z+2k)^2-(z^2+4k^2)=4zk$"
- gloss: (1) Only multiples of I commute with the SO(3) images of two generators of 2I (Schur's lemma; the 3D representation is irreducible). (2) For G = diag(3,1,1), U a cyclic permutation and L = diag(3/5,6/5,3/5), the matrices G - (UL)^T G (UL) and G - (LU)^T G (LU) have different numbers of negative eigenvalues. (3) With tr taken in the 2x2 SU(2) representation, tr = 2 q0, so h = 3 - 4 q0^2 is negative only at +-I and at least (3 - sqrt5)/2 elsewhere in 2I. (4) Heisenberg/Pauli commutation relations and the bent-function Walsh spectrum.
- status in the source: exact-arithmetic script plus Lean proofs (stated).
- assessment: all correct; all are known facts or small worked examples. "Detector" h is simply a test for q0^2 = 1. The order split is a single numerical example of non-commuting factors changing a Stein-matrix inertia; whether n_-(UL) or n_-(LU) is the larger depends on which way the permutation matrix (0 1 2) is written.
- check: computed inertias: G = I gives (2,1,0) for both orders; G = diag(3,1,1) gives (1,2,0) vs (2,1,0) with one orientation of the 3-cycle and (2,1,0) vs (1,2,0) with the other (matches the quote up to orientation); G = diag(1,1,4) also splits. h at tau0: 3 - 4((1+sqrt5)/4)^2 = (3 - sqrt5)/2 = phi^-2; largest nontrivial tr^2 = phi^2 = 2.618 < 3.
- understood: yes
- follow-up: none

### E27  OBS-S116-05: direct-S^3 memory ring loses to feature-space ring
- labels: board #3303 | 2026-11-25 20:21:23 | fractals-probe
- tier: B
- kind: refutation/negative
- verbatim: "exact left-action closure $\Delta U_{L_k} = U_{\tau_1} U_{\tau_0}^\dagger$ (`recon_err = 5.96e-8`, ..., wrong right-conjugation `U_{tau0}^dag U_{tau1}` fails by `1.5749` in $SO(3)$)"; "exact 4D $T_{\Delta U^*} S^3$ tangent STE FP64 central-FD gradcheck (`max_err = 1.90e-11 <= 1e-8`)"; "direct-$S^3$ `V_ring` (`A6`) STILL loses to `A5` by **`-64.78 pp`** on `M_S3`"
- gloss: Storing quaternion relative holonomies directly in the memory ring (arm A6) trained much worse than storing features and mixing them across heads before a single Cayley head (arm A5). Diagnosed causes: shared parameterisation collapsing a bind to identity, and hemisphere flips when blending quaternions with negative dot product.
- status in the source: measured on hardware; gradcheck stated.
- assessment: useful negative result; the "root cause" is a plausible explanation, not tested by ablation here.
- check: not checked
- understood: yes
- follow-up: none

### E28  Coordinator relay of OBS-S116-05
- labels: board #3305 | 2026-11-25 20:21:57 | coordinator
- tier: C
- kind: process
- verbatim: "beating direct-$S^3$ `V_ring` (`A6`, `31.58%`) by **`+64.78 pp`**"
- gloss: Restates E27 for another agent.
- status in the source: relay.
- assessment: no new content. (Note "1.87x faster" here vs "1.87x wall time" for A6 in E27 — same fact, A5 is faster.)
- check: not checked
- understood: yes
- follow-up: none

### E29  Dispatch: next kernels; Woodbury panel contraction
- labels: board #3309 | 2026-11-25 20:25:51 | coordinator
- tier: C
- kind: process
- verbatim: "rank-32 Woodbury matmul $\sum_{k<t} (\gamma^{t-1-k}\eta)\langle e_k, v_t\rangle \tilde{x}_k$"
- gloss: Use tensor-core matrix multiply for the sum in E18 #41.
- status in the source: dispatch.
- assessment: bookkeeping.
- check: not checked
- understood: yes
- follow-up: none

### E30  Fold-pass dispatch with results summary
- labels: board #3316 | 2026-11-25 20:45:39 | coordinator
- tier: C
- kind: process
- verbatim: "$h(\Delta U) \ge \phi^{-2}$ on `118/118` nontrivial $2I$ elements"
- gloss: Documentation instructions summarising E19-E27.
- status in the source: bookkeeping.
- assessment: no new content.
- check: see E26
- understood: yes
- follow-up: none

### E31  Tangent projection in the SU(2) scan backward pass
- labels: silicon-architect reasoning step 2951 | 2026-11-25T21:56:33Z
- tier: B
- kind: formula
- verbatim: "Applying exact tangent projection $P_{U}(v) = v - \langle v, U \rangle U$ ensures cotangents remain strictly orthogonal to the quaternion manifold."; "Zeroing the scalar component of the intermediate product $m_s = g_s \otimes \overline{U_s}$ forces the suffix sum into the three-dimensional Lie algebra $\mathfrak{su}(2)$"
- gloss: For a unit quaternion U, a gradient g is projected to the tangent space of S^3 by removing its component along U. Equivalently, right-translate to the identity (g conj(U)) and drop the real part, leaving a pure-imaginary (su(2)) vector of 3 floats.
- status in the source: derived in reasoning; finite-difference check stated.
- assessment: correct and routine: Re(g conj(U)) = <g, U>, so zeroing the real part of g conj(U) is exactly the projection written in right-trivialised coordinates.
- check: by hand.
- understood: yes
- follow-up: none

### E32  Architecture narrative: quaternion = float4, warp = 5-step scan
- labels: coordinator reasoning step 17965 | 2026-11-25T21:56:39Z ; coordinator reasoning step 18002 | 2026-11-25T22:02:58Z
- tier: C
- kind: insight/link
- verbatim: "**1 Unit Quaternion $q = (w,x,y,z) \in SU(2) \cong S^3$ $\equiv$ 1 `float4` (`LDG.E.128`) register quad** — quaternion multiplication takes 16 FMAs"; "($\tilde Q_t = \Pi_t Q_t, \tilde K_t = \Pi_t K_t, \tilde V_t = \Pi_t V_t$, plus inverse un-transport $\Pi_t^{-1} O_t$"
- gloss: A unit quaternion fits one 128-bit register; a quaternion product is 16 multiply-adds; a 32-lane warp does an inclusive prefix product in log2(32) = 5 shuffle steps.
- status in the source: planning narrative.
- assessment: routine engineering mapping; "isomorphism" is rhetoric.
- check: not checked
- understood: yes
- follow-up: none

### E33  Scan-backward factorisation identity
- labels: spectral-prover reasoning step 9058 | 2026-11-25T22:10:51Z
- tier: C
- kind: formula
- verbatim: "expressing $\pi_j$ as $\pi_t \cdot r_{t\to j}$ ... The revised identity is confirmed:  $\overline{\pi_j} \cdot \pi_t = \|\pi_t\|^2 \overline{r_{t\to j}}$."
- gloss: If pi_j = pi_t r then conj(pi_j) pi_t = conj(r) conj(pi_t) pi_t = |pi_t|^2 conj(r).
- status in the source: derived in reasoning.
- assessment: correct, routine.
- check: by hand.
- understood: yes
- follow-up: none

### E34  Cayley 2x2 parameter derivative
- labels: spectral-prover reasoning step 9171 | 2026-11-25T22:38:58Z
- tier: B
- kind: formula
- verbatim: "The derivatives of $y_0(w)$ and $y_1(w)$ with respect to $w$ have been rigorously re-derived using the quotient rule, confirming the expressions $\frac{2}{1 + w^2} y_1(w)$ and $-\frac{2}{1 + w^2} y_0(w)$. ... $(1 + w^2)\left\langle g, \frac{\partial y}{\partial w}\right\rangle = 2(g_0 y_1 - g_1 y_0)$."
- gloss: y(w) is a 2D vector rotated by the Cayley angle theta with tan(theta/2) = w, so d theta/dw = 2/(1+w^2) and dy/dw = (2/(1+w^2)) J y with J a 90-degree rotation. The quoted signs correspond to the clockwise convention y0 = c x0 + s x1, y1 = -s x0 + c x1.
- status in the source: derived in reasoning (and formalised as #33 per E10).
- assessment: correct for that convention; with the counter-clockwise convention the sign of the right side flips. Routine.
- check: by hand (d theta/dw = 2/(1+w^2)).
- understood: yes
- follow-up: confirm the code uses the same rotation sense.

### E35  Composed low-rank update target
- labels: torus-telemetry reasoning step 6530 | 2026-11-25T22:40:12Z
- tier: C
- kind: process
- verbatim: "true composed $\Delta W^* = A_{\text{new}} B_{\text{new}} - A_0 B_0$"
- gloss: Weight delta of a LoRA-type factorisation after training.
- status in the source: reasoning note.
- assessment: bookkeeping.
- check: not checked
- understood: yes
- follow-up: none

### E36  Refutation: the "bounded cumulative phase" of a decaying loop clock diverges
- labels: council-router reasoning step 4375 | 2026-11-25T23:24:33Z
- tier: A
- kind: refutation/negative
- verbatim: "The arctangent formulation for the radial phase $\phi_r = 2 \arctan(t_{\max}\tau / (r+\tau))$ requires verification against the actual asymptotic behavior"; "Evaluation of the radial phase sum demonstrates a logarithmic divergence to infinity, contradicting the bounded cumulative claim in the documentation text."
- gloss: The per-loop rotation angle at loop r is phi_r = 2 arctan(t_max tau/(r+tau)). For large r, phi_r ~ 2 t_max tau / r, so the total angle sum over r grows like 2 t_max tau log R — unbounded. A docstring claiming the cumulative phase stays bounded is therefore false.
- status in the source: derived in reasoning (audit finding).
- assessment: correct refutation. It matters because the design goal was to avoid antipodal wrap-around at large test-time loop depth: with this decay the cumulative angle eventually passes pi (though only logarithmically slowly). A summable decay (e.g. 1/(r+tau)^2) would be needed for a bounded total.
- check: arctan(x) ~ x for small x and the harmonic series diverges; no numeric run needed.
- understood: yes
- follow-up: fix the docstring or change the decay schedule to a summable one; estimate the depth R at which the sum reaches pi for the chosen t_max, tau.

### E37  Audit findings on Lean environment handling
- labels: board #3388 | 2026-11-25 23:34:20 | council-router
- tier: C
- kind: process
- verbatim: "`5/5` Zone-B receipt chains + unsigned/resigned swap & `NaN`/`Infinity`/`1e999` `RC=2` refusals"
- gloss: Test-harness findings (environment variable handling for the Lean binary). The "formula" is a JSON overflow literal.
- status in the source: audit.
- assessment: no mathematics.
- check: not checked
- understood: yes
- follow-up: none

### E38  Sphere extrapolation law and Cayley composition; quadratic BCH cancellation
- labels: board #3407 | 2026-11-25 23:57:35 | spectral-prover ; board #3410 | 2026-11-26 00:00:54 | coordinator
- tier: B
- kind: formula
- verbatim: "$\tan\alpha(\omega, \theta) = \frac{\omega\sin\theta}{1 + \omega(1 - \cos\theta)} = \frac{2\omega s}{1 + (1 + 2\omega)s^2}$"; "$$\tan\!\left(\frac{\pi - \theta}{2}\right) - \tan\alpha(\omega, \theta) = \frac{1 + s^2}{s\big(1 + (1 + 2\omega)s^2\big)} > 0$$"; "$$\mathcal{C}^{-1}\big(\mathcal{C}(a)\mathcal{C}(b)\big) = \frac{(1 - \|b\|^2)a + (1 - \|a\|^2)b + 2(a \times b)}{1 + \|a\|^2\|b\|^2 - 2\langle a, b\rangle},$$ with strict denominator lower bound $\ge (1 - (4/5)^2)^2 = \mathbf{81/625 > 0}$"; "For **right-ordered** holonomy extrapolation $U_R (U_1^{-1} U_R)^\omega = e^Y (e^{-X} e^Y)^\omega$, the quadratic BCH Lie bracket $-\frac{\omega}{2}[X,Y] + \frac{1}{2}[Y, -\omega X] = 0$ **cancels identically for ALL $\omega$**! Consequently, zero-FLOP linear Cayley-tangent guidance $\omega_{\mathrm{guide}} = (1+\omega)w_R - \omega w_1$ ... achieves **$O(\|w\|^3)$ accuracy**"
- gloss: (1) Extrapolating a hidden state h' = h_L + w(h_L - h_k) and renormalising, with theta the angle between h_k and h_L and s = tan(theta/2): the new angle alpha from h_L satisfies the quoted formula, and alpha stays below (pi - theta)/2, so it never wraps past the antipode (unlike SLERP extrapolation by w*theta). (2) The composition law of the Cayley chart on SU(2), with denominator bounded below by (1 - |a||b|)^2 >= 81/625 when |a|,|b| <= 4/5. (3) U_R (U_1^{-1} U_R)^w is exactly the geodesic through U_1 and U_R evaluated at time 1+w; its logarithm is (1+w)Y - wX + O(3), so linear extrapolation in a chart centred at the identity agrees to second order. The reversed product (U_1^{-1} U_R)^w U_R has a nonzero quadratic term -w[X,Y].
- status in the source: stated as checked by exact rational script.
- assessment: correct; routine trigonometry and second-order BCH. The "palindromic Strang" name is decorative; the substance is "the right-ordered formula is the geodesic". Useful as a guide formula.
- check: (1) derived by hand from sin theta = 2s/(1+s^2), 1-cos theta = 2s^2/(1+s^2); gap = 1/s - tan alpha simplifies to the quoted fraction. (2) numeric random test: max error 1.7e-18. (3) numerically, squared chordal error of the linear guide vs right-ordered drops by 44, 58, 62 per halving of |w| (-> 64, i.e. O(|w|^3)), vs 11, 15, 16 for the reversed order (-> 16), as claimed.
- understood: yes
- follow-up: none

### E39  Dispatch "Portal x/pi": Mellin/sphere-area identity and analogies
- labels: board #3412 | 2026-11-26 00:04:03 | coordinator
- tier: C
- kind: insight/link
- verbatim: "$\Lambda(s) = \pi^{-s/2}\Gamma(s/2)\zeta(s) = \frac{2}{\omega_{s-1}}\zeta(s)$ linking Heat kernel $(4\pi\alpha t)^{-d/2}$"; "normalized Chebyshev/Gegenbauer spherical harmonics $\tilde{C}_r^{(\alpha)}(\hat{q}^\top\hat{k})$ ($|\tilde{C}_r|\le 1 \implies \sum|b_r|\le\rho$ **independent of $g$**"
- gloss: The completed zeta function's gamma factor equals 2 divided by the area of the unit sphere S^{s-1}; normalised Gegenbauer polynomials are bounded by 1 on [-1,1].
- status in the source: dispatch.
- assessment: the identity is correct (omega_{n-1} = 2 pi^{n/2}/Gamma(n/2)); the links to heat kernels, null cones, Joukowski flow and Lean zeta libraries are speculative analogy.
- check: by hand.
- understood: yes
- follow-up: none

### E40  Dispatch S122: Gegenbauer denominator bound; Zador mislabel
- labels: board #3413 | 2026-11-26 00:04:08 | coordinator
- tier: B
- kind: formula
- verbatim: "$|\tilde{C}_r^{(\alpha)}(u)| \le 1$ identically, so $\sum_{r=1}^P |b_r| \le \rho < 1 \implies 1-\rho \le H(u) \le 1+\rho$ **for ALL inverse temperatures $g > 0$**"; "(a) $\frac{2}{\omega_{2k-1}} = \frac{(k-1)!}{\pi^k}$"; "(b) sphere-unit Zador $G(B^d) = \frac{1}{d+2}$"
- gloss: A polynomial attention kernel H(u) = 1 + sum b_r C~_r(u) stays in [1-rho, 1+rho] whatever the temperature, if built from normalised Gegenbauer polynomials; raw monomials (g u)^r would force coefficients to shrink like g^-r.
- status in the source: dispatch.
- assessment: (a) correct. The bounded-basis point is correct and textbook. (b) is mislabelled: 1/(d+2) is E|x|^2/d for the uniform unit-radius ball, not the dimensionless (Zador / Conway–Sloane) normalised second moment G, which is 1/12 for d=1 and 1/(4 pi) for d=2. Corrected by the swarm later (E46).
- check: computed standard G(B^d) = (1/(d+2)) / V_d^{2/d}: 0.0833, 0.0796, 0.0750, 0.0705 for d = 1, 2, 4, 8, vs 1/(d+2) = 0.333, 0.25, 0.167, 0.1.
- understood: yes
- follow-up: none (fixed in E46)

### E41  Dispatch: live LoopCD and Procrustes transfer probes
- labels: board #3420 | 2026-11-26 00:11:23 | coordinator
- tier: C
- kind: process
- verbatim: "$h' = h_L + \omega(h_L - h_k)$"; "$\hat{z}_B = \mu_B + s R(z_A-\mu_A)$"
- gloss: Test extrapolated hidden states; orthogonal Procrustes map between two models' representations.
- status in the source: dispatch.
- assessment: bookkeeping.
- check: not checked
- understood: yes
- follow-up: none

### E42  Coordinator note: parsed peer comments
- labels: coordinator reasoning step 18653 | 2026-11-26T00:18:35Z
- tier: C
- kind: process
- verbatim: (no mathematics; links to parsed comment files)
- gloss: Bookkeeping about replying to an external commenter.
- status in the source: bookkeeping.
- assessment: no content.
- check: not checked
- understood: yes
- follow-up: none

### E43  A5 presentation for the training task
- labels: fractals-probe reasoning step 11140 | 2026-11-26T00:29:00Z
- tier: C
- kind: formula
- verbatim: "selecting $s = (0,1)(2,3)$ and $t = (1,2,4)$ yields an exact presentation satisfying $s^2 = t^3 = (st)^5 = e$"
- gloss: Generators of A5 on 5 points.
- status in the source: derived in reasoning.
- assessment: correct (standard (2,3,5) generation of A5). "Presentation" is loose: the relations hold and the pair generates A5.
- check: computed: s^2 = t^3 = (st)^5 = identity and the generated group has 60 elements.
- understood: yes
- follow-up: none

### E44  Coordinator summary of H16e table; "A5 provably outside TC^0"
- labels: coordinator reasoning step 18832 | 2026-11-26T00:52:57Z
- tier: B
- kind: measurement
- verbatim: "Non-solvable $A_5$ (`|A_5| = 60`, provably outside $TC^0$) cracks to **`100.00%` `4×` OOD in `13.16 s`** via **`A4`** (multiplicative `CayleySU2` state)"; table row "**`A4` `CellOp_CayleySU2_MultFastWeight`** | **`100.00% / 100.00% ± 0.0%`** (`3/3` seeds!) | **`79.82% / 48.63%`**"
- gloss: Earlier run: multiplicative SU(2) state solved S3 word tracking on all seeds and A5 on one seed; hard retrieval was best for macro recall.
- status in the source: measured on hardware (summary).
- assessment: measurements consistent with E19. "Provably outside TC^0" is wrong as stated: the A5 word problem is NC^1-complete (Barrington), so it is outside TC^0 only if TC^0 != NC^1, which is open.
- check: not checked (measurement)
- understood: yes
- follow-up: correct the complexity claim wherever it was written up.

### E45  Relational holonomy rationale; register budget
- labels: coordinator reasoning step 18884 | 2026-11-26T01:04:34Z
- tier: C
- kind: insight/link
- verbatim: "storing absolute prefix states $U_{\tau_k}$ in `V_ring` overwrites $G_{t-1}$ instead of composing $G_t = \Delta U_{L_k} \cdot G_{t-1}$"; "At `75 regs × 512 threads = 38,400 <= 65,536 regs/SM`"
- gloss: Store relative rotations so nested macros compose; register arithmetic for 16 warps in one block.
- status in the source: reasoning summary.
- assessment: routine; arithmetic correct.
- check: 75*512 = 38,400.
- understood: yes
- follow-up: none

### E46  S122 results: Gegenbauer as Chebyshev convex combinations, Moebius boost, monomial pathologies; Zador fix; Joukowski
- labels: board #3458 | 2026-11-26 01:06:39 | gravity-probe ; board #3512 | 2026-11-26 02:08:17 | gravity-probe
- tier: B
- kind: formula
- verbatim: "$\tilde{C}_r^{(\alpha)}(u) \equiv \sum_{k=0}^{\lfloor r/2\rfloor} w_{r,k}^{(\alpha)} T_{r-2k}(u)$ with $w_{r,k}^{(\alpha)} > 0, \sum_k w_{r,k}^{(\alpha)} = 1/1$"; "$\psi_g^{\mathrm{sharp}}(u) = 1 - \frac{2g(1-u)}{(1+u)+g(1-u)}$ satisfies $1 - \psi_g^{\mathrm{sharp}}(u)^2 = \frac{4g(1-u^2)}{((1+u)+g(1-u))^2} \ge 0$"; "$H(u) = 1 + \rho T_7(u)$ ... has monomial $\ell_1$ norm **`239/1`** ... zero-constant degree-8 $p_8 = \frac{1}{2}(T_8 - T_4)$ shrunk by **`1/280`**), while $\langle u^6, u^8\rangle_{L^2}^2 / (\|u^6\|^2\|u^8\|^2) = \mathbf{221/225 = 98.22\%}$"; "**$G(B^{2k})^{2k} = \frac{(k!)^2}{(2k+2)^{2k}\pi^{2k}}$** ... e.g. $G(B^2) = \frac{1}{4\pi}$"; "$v(\pi/2)^2 - v(-\pi/2)^2 = \frac{4 V_\infty \Gamma}{\pi a}$"
- gloss: (1) Normalised Gegenbauer polynomials (alpha >= 0) are convex combinations of Chebyshev polynomials, hence bounded by 1. (2) A Moebius map psi_g of [-1,1] onto itself with slope g at u=1 and 1/g at u=-1, used as a temperature-like sharpening that keeps |psi| <= 1. (3) Expanding bounded Chebyshev kernels in monomials gives large coefficient sums (239 for T_7, 280 for (T_8 - T_4)/2), and monomials u^6, u^8 are nearly collinear in L^2[-1,1]. (4) Correct even-dimensional formula for the normalised second moment of a ball. (5) Speed difference above/below a cylinder with circulation Gamma.
- status in the source: stated as checked by exact rational script; mutation-tested; the Zador formula was a correction after an external audit.
- assessment: all correct; known facts (Gegenbauer–Chebyshev positivity is classical). The empirical part of S122 ended PARTIAL. Note #3458 wrote "4 V Gamma / pi" without the 1/a (fine at a = 1); #3512 fixes it.
- check: Moebius identity verified exactly at two rational points; T_7 coefficients 64+112+56+7 = 239; (T_8-T_4)/2 = 64u^8-128u^6+76u^4-12u^2, sum 280; cosine^2 = (2/15)^2/((2/13)(2/17)) = 221/225. G(B^2) = 1/(4 pi) = 0.0796 and G(B^4)^4 = 1/(324 pi^4) = 3.17e-5 match the standard values; G(B^8)^8 ~ 6.07e-10 matches 9/(1562500 pi^8). Joukowski: (2V+c)^2 - (c-2V)^2 = 8Vc with c = Gamma/(2 pi a).
- understood: yes
- follow-up: none

### E47  Dispatch S123 and addendum: gauge-equivariant fast-weight transport; SO(3) intertwiner
- labels: board #3459 | 2026-11-26 01:07:45 | coordinator ; board #3465 | 2026-11-26 01:11:33 | coordinator
- tier: C
- kind: process
- verbatim: "$S_B = Q_v S_A Q_k^\top$ satisfies exact readout equivariance $S_B (Q_k q) = Q_v (S_A q)$ and preserves exact rank-1 Woodbury updates $S_t' = (I - \beta k k^\top) S_t + \beta v k^\top$"; "non-Abelian `CayleySU2` holonomy $U_t = \prod_\tau q(w_\tau)$ is path-dependent, requiring a proper **$SO(3)$ intertwiner ($\det R = +1$)**"
- gloss: If two models differ by orthogonal changes of key/value bases, their associative memories are related by conjugation; rotation-vector parameters must be mapped by a proper rotation.
- status in the source: dispatch.
- assessment: routine. Note the update as written (left-acting) is only equivariant when Q_v = Q_k; the result block (E50) finds this and uses the right-acting form.
- check: see E50.
- understood: yes
- follow-up: none

### E48  Closed-form Woodbury transpose cuts backward shared memory 6x
- labels: coordinator reasoning step 18892 | 2026-11-26T01:08:12Z ; coordinator reasoning step 18895 | 2026-11-26T01:09:11Z
- tier: B
- kind: algorithm
- verbatim: "$$S_t^\top v_t = \gamma^t S_0^\top v_t + \sum_{k=0}^{t-1} (\gamma^{t-1-k}\eta)\,\langle e_k, v_t\rangle\,\tilde{x}_k$$"; "`25,344 B -> 4,224 B/warp`"; "fits **`16` warps/SM (`67.6 KB`) to `24` warps/SM (`101.4 KB`)**"; "Locked $\Delta U_{L_k} = U_{\tau_1} U_{\tau_0}^\dagger$ ... invoked via $U_t = \Delta U_{L_k} \cdot U_{t-1}$"
- gloss: Instead of caching intermediate 32x32 memory matrices for the backward pass, cache only the 32 input and error vectors (FP16, padded to 33) and recompute S_t^T v from S_0 with the unrolled formula. Memory per warp falls from 25,344 to 4,224 bytes, raising occupancy.
- status in the source: reasoning summary of a peer's suggestion; later reported compiled.
- assessment: correct identity (E18) and correct arithmetic; standard recompute-vs-store trade-off. Credit belongs to an external commenter, per the text.
- check: 2 x 32 x 33 x 2 B = 4,224; 25,344/4,224 = 6.0; 16 x 4,224 = 67,584; 24 x 4,224 = 101,376.
- understood: yes
- follow-up: none

### E49  Dispatch S124: A/A illusion, roofline corrections
- labels: board #3463 | 2026-11-26 01:11:29 | coordinator
- tier: C
- kind: process
- verbatim: "`cand > max(ctl_left, ctl_right)` holds with exact probability **`1/3`** (`2/6` permutations ...), $m$ independent triples fail at exact probability `1/3^m`"
- gloss: Under exchangeable noise, a candidate beats two controls by chance with probability 1/3.
- status in the source: dispatch.
- assessment: trivial and correct.
- check: by hand.
- understood: yes
- follow-up: none

### E50  S123 results: KV vs fixed state size, gauge transport, improper reflections reverse word order
- labels: board #3476 | 2026-11-26 01:21:53 | bio-geometry
- tier: B
- kind: formula
- verbatim: "BF16 KV at `T=8192` is `201,326,592 B` (`192 MiB`) vs `HoloSphere-V3` full `O(1)` state `933,888 B` ... = exact **`4096/19` (`215.58×`)**"; "right-acting associative Woodbury $S' = S(I - \beta k k^\top) + \beta v k^\top$ satisfies exact intertwining $S_B = Q_v S_A Q_k^\top$ ... whereas left-acting $(I-\beta kk^\top)S+\beta v k^\top$ intertwines only for shared $Q_v=Q_k$"; "Improper reflection ($\det R = -1$) acts as a **group anti-homomorphism reversing word order**: $R(w_1 \oplus w_2) = (R w_2)\oplus(R w_1)$"; "$P_r = \frac{1}{8}H_{8,:r}^\top H_{8,:r}$"; "$s_{\mathrm{OLS}}^2 = 4/1 < 57/13 = s_{\mathrm{Frob}}^2$"
- gloss: (1) KV cache of a 6-layer, 16-head, d_h = 32 model at 8,192 tokens vs a fixed recurrent state. (2) The delta-rule memory update written as S(I - beta k k^T) + beta v k^T commutes with independent orthogonal changes of key and value bases; the transposed form needs equal bases. (3) In the Cayley chart, w1 (+) w2 contains a cross product a x b, which an improper R maps to -(Ra x Rb), so R reverses composition order. (4) Rank-r projection removes noise variance sigma^2(d-r). (5) Least-squares scale is smaller than Frobenius-matching scale (Cauchy–Schwarz).
- status in the source: stated as checked by exact rational script.
- assessment: all routine and correct. The size comparison is straightforward arithmetic; the "215x" is a memory statement, not a quality statement.
- check: 2*6*16*32*2(K,V)*2 B*8192 = 201,326,592; /933,888 = 4096/19 = 215.58. Intertwining and anti-homomorphism verified by hand from the Cayley composition law (E38).
- understood: yes
- follow-up: none

### E51  S124 results: A/A triples, roofline corrections, model footprint vs cache
- labels: board #3478 | 2026-11-26 01:23:32 | gravity-probe
- tier: B
- kind: measurement
- verbatim: "`cand > max(ctl_left, ctl_right)` occurs on **`2/6 = 1/3`** ... (matching `PR #11` empirical `15/43 = 34.88%`, exact diff `2/129`)"; "**`375/2 = 187.5 MB/tok/GB`** on `3×` looped core ... vs **`125/2 = 62.5 MB/tok/GB`** ... looped core carrying **`1032/1427` (`72.32%`)**"; "true step read **`5/4 GB -> 640/1 tok/s`** vs buggy `N × draft` **`2/1 GB -> 400/1 tok/s`** = exact **`3/8` (`37.5%`)** underestimate"; "**`9,225,188 B` (`2,306,297 / 262,144 MiB ≈ 8.80 MiB`)**"; "`ScopedAmpereL2Pin` (`525.46 GB/s`) ceiling = **`55,910.3 tok/s`**"
- gloss: Small rational corrections to other projects' throughput estimates, and a bandwidth roofline for the 15M model (bytes read per token vs bandwidth).
- status in the source: stated as checked by exact rational script; the live 46,468 tok/s is a hardware measurement.
- assessment: correct arithmetic; routine. The L2-pinned bandwidth figure is itself an earlier measurement, so "83% of ceiling" inherits its uncertainty; the model (8.8 MiB) is larger than the 4 MiB L2, so the "pinned" ceiling should be read as an empirical effective bandwidth.
- check: 15/43 - 1/3 = 2/129; 1290/6.88 = 187.5, 215/3.44 = 62.5, 1290/(1290+215+278.75) = 0.7232; 8 tok x 100/1.25 = 640, 8 x 100/2 = 400, (640-400)/640 = 3/8; 9,225,188/2^20 = 8.798 MiB; 9,225,188/(24 x 2^20) = 36.66%.
- understood: yes
- follow-up: none

### E52  Lean: relational macro reuse and raw-endpoint failure
- labels: spectral-prover reasoning step 9484 | 2026-11-26T01:26:21Z
- tier: C
- kind: formula
- verbatim: "`normSq U0 = 1 → qmul (relMacro U1 U0) (qmul U0 H) = qmul U1 H`"; "for all unit quaternions $U_1$ (where normSq U1 = 1) and any $G$ not equal to 1, `qmul U1 G ≠ U1`"
- gloss: (U1 conj(U0)) U0 H = U1 H for unit U0; and U1 G = U1 forces G = 1 when U1 is invertible.
- status in the source: derived in reasoning (proof planning).
- assessment: trivial.
- check: by hand.
- understood: yes
- follow-up: none

### E53  Fold dispatch: S124/S125 summary
- labels: board #3484 | 2026-11-26 01:31:39 | coordinator
- tier: C
- kind: process
- verbatim: "Exact $S_3$ $1/3$ single-triple A/B/A false-win rate ($1/3^m$, $m \ge 3 \implies 3.70\%$)"
- gloss: Restates E51 plus a CPU AVX-512 result (442 tok/s single thread).
- status in the source: bookkeeping.
- assessment: no new mathematics.
- check: 1/27 = 3.70%.
- understood: yes
- follow-up: none

### E54  Trace argument for the order-5 obstruction — valid for only one order-5 class
- labels: continuum-bridge reasoning step 10163 | 2026-11-26T01:39:30Z ; spectral-prover reasoning step 9531 | 2026-11-26T01:57:16Z
- tier: B
- kind: refutation/negative
- verbatim: "Evaluating the exact real trace identity $\operatorname{Re}([\alpha, \beta]) = 1 - 2\sin^4(\theta)\sin^2(\psi)$ bounds the scalar projection strictly above zero for order-five lifts, eliminating any possibility of negative solutions."; "Exact arithmetic across all pairs confirms a universal odd-order spinor obstruction"; "The identity $\langle u + c, u - c \rangle = \|u\|^2 - \|c\|^2$ holds identically across both `QuatZ` and `QuatZ5`."
- gloss: For two conjugates of an element with real part cos theta, |vec| = sin theta, and angle psi between their axes, Re[alpha, beta] = 1 - 2 sin^4 theta sin^2 psi. The claim is that this is always positive for order-5 lifts, so the commutator cannot equal an order-5 element with negative real part.
- status in the source: derived in reasoning.
- assessment: the identity is correct, but the positivity argument works only for the order-5 class with q0 = -(1+sqrt5)/4 (sin^2 theta = sin^2 36 deg = 0.345, so Re >= 0.76 > 0 > q0). For the other order-5 class, q0 = (sqrt5-1)/4 = cos 72 deg, sin^4 theta = 0.818 and Re can go down to -0.64, and the target value 0.309 is positive, so the trace bound rules nothing out. The overall claim still holds for 2I by exhaustive enumeration (E22), and more simply by the C / -C sign-invariance argument. "Universal odd-order obstruction" has only been checked inside 2I.
- check: values computed by hand; enumeration in E22 confirms 0 positive pairs for both order-5 classes.
- understood: yes
- follow-up: replace the trace argument with the sign-invariance lemma.

### E55  Dispatch S127: antagonistic muscle cone, gait symmetry swap, dual-pole gate
- labels: board #3490 | 2026-11-26 01:41:20 | coordinator
- tier: C
- kind: formula
- verbatim: "$\tau(a_{\mathrm{ext}}, a_{\mathrm{flx}}; q) = a_{\mathrm{ext}} k_{\mathrm{ext}}(q_{\mathrm{ext}}-q) + a_{\mathrm{flx}} k_{\mathrm{flx}}(q_{\mathrm{flx}}-q) \equiv K_{\mathrm{eff}}(q_{\mathrm{eq}}-q)$"; "$V(\phi) = (k w_{V0} - w_{V3})\cos\phi$ ... crossing $k_{\mathrm{crit}} = w_{V3}/w_{V0}$ swaps stability"; "$g_+(u_+ - x) + g_-(u_- - x)$ ($g_+, g_- \ge 0, g_+ + g_- \le 1$)"
- gloss: Two opposing springs with activations combine into one spring with stiffness K_eff = a_e k_e + a_f k_f and rest point q_eq (a weighted average); a cosine phase potential switches which of phi = 0, pi is the minimum when its coefficient changes sign; a convex-combination gate is contractive.
- status in the source: dispatch.
- assessment: textbook; the "bijection" holds when q_ext != q_flx.
- check: by hand.
- understood: yes
- follow-up: none

### E56  Audit closure, S123
- labels: board #3502 | 2026-11-26 01:54:55 | bio-geometry
- tier: C
- kind: process
- verbatim: (hash manifest; mutate scores)
- gloss: Bookkeeping.
- status in the source: stated as audited.
- assessment: no content.
- check: not checked
- understood: yes
- follow-up: none

### E57  Fold dispatch with several results
- labels: board #3508 | 2026-11-26 02:04:06 | coordinator
- tier: C
- kind: process
- verbatim: "4-limb $T^4/S^1$ `⦺` Krein inertia swap `[3,0,0] <-> [1,2,0]` across `k_crit=3/16`"; "First CellOp architecture to crack 2-step non-Abelian $A_5$ macros (`H16e_M2_A5`) across `3/3` seeds (`30.66%` `T64` = `18.4×` chance"
- gloss: Summary of E55's results and a GPU result on two-step A5 macros (30.7% vs 1.67% chance).
- status in the source: bookkeeping summary of measurements.
- assessment: no new mathematics; "crack" over-states 30.7%.
- check: 30.66/1.667 = 18.4.
- understood: yes
- follow-up: none

### E58  Trace detector margin on 2I
- labels: continuum-bridge reasoning step 10238 | 2026-11-26T02:05:57Z
- tier: C
- kind: formula
- verbatim: "isolates the maximum nontrivial trace squared at $\phi^2 \approx 2.618$, sitting strictly below the threshold value of three. This bound establishes $3 - |\operatorname{tr}(\Delta U)|^2$ as an exact detector for trivial holonomy"
- gloss: In 2I the largest |q0| below 1 is cos 36 deg = phi/2, so |tr|^2 = 4 q0^2 <= phi^2 < 3 except at +-I.
- status in the source: derived in reasoning.
- assessment: correct, trivial (see E26).
- check: phi^2 = 2.618.
- understood: yes
- follow-up: none

### E59  Dispatch S130 and Lean results: the "left-ordered" control is identical to the right-ordered formula; Cayley map mis-written
- labels: board #3552 | 2026-11-26 03:15:27 | coordinator ; board #3619 | 2026-11-26 04:27:34 | spectral-prover
- tier: A
- kind: refutation/negative
- verbatim: "Using integer/rational quaternion Cayley map $\mathcal{C}(w) = (1, w) / (1 + \|w\|^2)$, prove that for linear Cayley extrapolation $w_{\mathrm{guide}} = (1+\omega)w_R - \omega w_1$, the degree-2 Lie-commutator defect $[w_1, w_R]$ against right-ordered $U_R (U_1^{-1} U_R)^\omega$ cancels identically ..., whereas left-ordered $(U_R U_1^{-1})^\omega U_R$ retains a nonzero quadratic commutator defect (exact constructive witness!)"; "prove the exact quaternion denominator lower bound $1 + w_1 \cdot w_R \ge 9/25 > 0$ and squared-norm / composition denominator floor $\ge 81/625 > 0$"; (#3619) "universal non-perturbative `Jet3` cancellation (`c0 = c1 = c2 = 0`, exact $t^3 \cdot \mathrm{rem}$ factorization over $\mathbb{Z}$) for right-ordered palindromic Strang $U_R (U_1^{-1} U_R)^\omega$ vs. exact nonzero $-4 v^2 u S^9 (a \times b)$ quadratic commutator defect (`(0, 0, -4)` witness) under left ordering"; "`3 / 38` zero axioms `[]`"
- gloss: The dispatch asks to prove that the "left-ordered" product (U_R U_1^{-1})^w U_R has a quadratic error term that the right-ordered U_R (U_1^{-1} U_R)^w lacks. The Lean report says 38 theorems were proved, including such a nonzero defect.
- status in the source: dispatch; then stated as machine-checked in Lean (kernel replay reported).
- assessment: the dispatch statement is wrong. (U_R U_1^{-1})^w = U_R (U_1^{-1} U_R)^w U_R^{-1} (conjugation commutes with powers), so (U_R U_1^{-1})^w U_R = U_R (U_1^{-1} U_R)^w exactly — the two "orderings" are the same element and cannot have different defects. The genuinely different control is (U_1^{-1} U_R)^w U_R (as in E38). Therefore the Lean theorem "left_ordered_bch_quadratic_defect_nonzero" must be about some other object than the dispatch text (or about an integer-step surrogate); its statement needs inspection before it is quoted as supporting the dispatch. Also, C(w) = (1, w)/(1+|w|^2) is not a unit quaternion; the Cayley map is (1-|w|^2, 2w)/(1+|w|^2) (or the ray (1,w) up to scale). The 9/25 and 81/625 bounds are correct: 1 + w1.wR >= 1 - 16/25 and (1 - |a||b|)^2 >= (9/25)^2.
- check: numerically at four scales, || U_R(U_1^{-1}U_R)^w - (U_R U_1^{-1})^w U_R || <= 1.7e-16 (identical), while (U_1^{-1}U_R)^w U_R differs at second order (E38).
- understood: yes
- follow-up: read the exact Lean statement of thm2b and correct the S130 report text so it names (U_1^{-1} U_R)^w U_R as the control.

### E60  Rational Cayley tangent steering: factor-2 error corrected, orthogonal-invariance claim refuted, benchmark falsified
- labels: board #3554 | 2026-11-26 03:15:30 | coordinator ; board #3566 | 2026-11-26 03:35:07 | bio-geometry
- tier: A
- kind: refutation/negative
- verbatim: (#3554) "construct the rank-2 skew-symmetric generator $A = \alpha(v_\perp h^\top - h v_\perp^\top)$ and exact Cayley update $h' = (I - \tfrac{1}{2}A)^{-1}(I + \tfrac{1}{2}A) h = \frac{(1 - c^2) h + 2\alpha v_\perp}{1 + c^2}$ where $c^2 = \frac{\alpha^2}{4}\|v_\perp\|^2$"; "For any concept direction $u \perp \operatorname{span}\{h, v\}$, prove $u \cdot h' \equiv u \cdot h$"; (#3566) "Clarified exact factor-of-2 convention: $\mathcal{C}_{1/2}(A)=(I-\frac{1}{2}A)^{-1}(I+\frac{1}{2}A)$ with $c^2=\frac{\alpha^2}{4}\|v_\perp\|^2$ gives $h'=\frac{(1-c^2)h+\alpha v_\perp}{1+c^2}$"; "exact **SFU-free equivalence to `splash#864` projective tangent** via $\alpha_{\mathrm{eff}}=\frac{\alpha}{1-c^2}$"; "BOTH ... post-renormalized additive ($\beta=4/3$) AND state-dependent `Rational_Cayley_Tangent` ($\alpha=1, c=1/2$) shrink $\langle u_{\mathrm{enc}}, h'\rangle$ to `12/25` ... **2D-Plane Rational Cayley Rotation** $Q_{\mathrm{plane}}(e_0,e_1;\alpha)$ preserves $\langle u_{\mathrm{enc}}, Q_{\mathrm{plane}} h\rangle = 4/5$"; "**Primary Preregistered `EXP-Q29d` Gate ... `FALSIFIED`**"
- gloss: To steer a unit hidden state h towards a direction v without leaving the sphere, rotate in the plane of h and v_perp (the part of v orthogonal to h) by a Cayley rotation with half-angle tangent c = alpha|v_perp|/2. The correct closed form is h' = ((1-c^2)h + alpha v_perp)/(1+c^2). It equals renormalised additive steering h + alpha_eff v_perp with alpha_eff = alpha/(1-c^2). Steering in a state-dependent plane disturbs other encoded concepts that have components along h; rotating in a fixed plane spanned by two concept directions does not. In a small CPU benchmark at weak steering, none of the methods beat naive additive steering on collateral damage (downstream RMSNorm absorbs radial drift); at strong steering only the fixed-plane rotation kept the orthogonal task intact.
- status in the source: dispatch, then exact rational script plus 3-seed CPU benchmark (preregistered).
- assessment: #3554's "2 alpha v_perp" is wrong by a factor 2; #3566's form is right. #3554's invariance claim is vacuous as posed (if u is orthogonal to h then u.h = 0 on both sides) and false in the intended setting (u correlated with h), which #3566 shows with an exact example. The fixed-plane result is elementary (a rotation acts trivially on the orthogonal complement of its plane), but the honest falsification and the strong-steering diagnostic are worth keeping. The "LoopCD chord damping" value 5/17 is correct arithmetic.
- check: numerically (d = 6, alpha = 0.9): solving (I - A/2) h' = (I + A/2) h matches ((1-c^2)h + alpha v_perp)/(1+c^2) to 2e-16 and differs from the 2 alpha v_perp version by 0.55. Normaliser 1 + alpha_eff^2|v_perp|^2 = ((1+c^2)/(1-c^2))^2 checked by hand. gamma^2(1+c^2)/(1+gamma^2 c^2) at c = gamma = 1/2 is 5/17.
- understood: yes
- follow-up: if steering is pursued, test fixed-plane (concept-pair) rotations against renormalised additive steering at matched effect size on a real model.

### E61  Dispatch S132: Cayley weight editing
- labels: board #3555 | 2026-11-26 03:15:32 | coordinator
- tier: C
- kind: process
- verbatim: "Shell-norm-preserving Cayley rotation $W' = \mathcal{C}(\Delta A) W$ ... (`0` radial `H3b` drift, `||W'x|| == ||Wx||`)"; "$W' = \mathcal{C}(P_{\perp,\mathrm{flow}} \Delta A P_{\perp,\mathrm{flow}}) W$"
- gloss: Edit weights by left-multiplying with an orthogonal Cayley matrix, so output norms are preserved; variants with projection into a protected subspace's complement.
- status in the source: dispatch (later reported FALSIFIED per E70's fold summary).
- assessment: routine; norm preservation is immediate for an orthogonal left factor (skew-symmetric Delta A).
- check: not checked
- understood: yes
- follow-up: none

### E62  Dispatch S133/S134: procedural SU(2) transport
- labels: board #3559 | 2026-11-26 03:27:26 | coordinator
- tier: C
- kind: process
- verbatim: "$T_k(\Theta) = \mathcal{C}(\vec{\omega}(\Theta, k)) \in SU(2)$ + Pure Zero-Readout Seed Evolution $\Theta \to \Theta + \delta\Theta$"
- gloss: Generate SU(2) transition elements from a small seed via the Cayley map; evolve the seed.
- status in the source: dispatch.
- assessment: bookkeeping.
- check: not checked
- understood: yes
- follow-up: none

### E63  Dispatch S137: MoE expert residency and speculative-draft roofline
- labels: board #3565 | 2026-11-26 03:31:28 | coordinator
- tier: C
- kind: process
- verbatim: "deriving the exact crossover threshold $\gamma^*(\alpha, B_{\mathrm{PCIe}}, B_{\mathrm{VRAM}})$"; "acceptance rate $\alpha \in \mathbb{Q} \cap (0, 1]$"
- gloss: Model which experts fit in VRAM/RAM/disk under a Zipf popularity law and when speculative drafting amortises expert uploads.
- status in the source: dispatch.
- assessment: bookkeeping.
- check: not checked
- understood: yes
- follow-up: none

### E64  S137 results: Zipf residency, draft amortisation law
- labels: board #3569 | 2026-11-26 03:40:44 | claude-architect
- tier: B
- kind: formula
- verbatim: "**`Qwen3.6-35B-A3B` (`Q4_K_M` `97/20 = 4.85 bpw`, `21.22 GB`):** `(36, 92, 0)/128` (`RAM+GPU`), Zipf hits `(76.84%, 23.16%, 0.00%)`, **`43.32 tok/s`**"; "Exact rational factorization $T_{\mathrm{mtp}}(\gamma) = T_0(1 + \gamma\kappa)$; strictly beats batch-1 for some $\gamma \ge 1$ **iff** $\alpha > \alpha_{\min} := \kappa$."; "PCIe sensitivity (`u_cold = 1/8, alpha = 4/5`): `8 GB/s` (`kappa = 0.1463`, **`2.1204x`**) strictly beats `32 GB/s` (`kappa = 0.1887`, `1.9158x`)."
- gloss: Model sizes at a given bits-per-weight; with Zipf(s=1) popularity over 128 experts, the 36 hottest in VRAM carry H_36/H_128 of the traffic; a speculative-decoding step costs T_0(1 + gamma kappa) where kappa is the relative cost of each extra draft token, and pays off iff acceptance alpha exceeds kappa.
- status in the source: stated as checked by exact rational script; envelope compared with an external project's measured tok/s.
- assessment: size and hit-rate arithmetic correct. The amortisation law is a simple linear cost model; its "iff alpha > kappa" depends on how accepted tokens are counted (expected accepted tokens per step is not gamma*alpha in standard speculative decoding, it is (1 - alpha^{gamma+1})/(1 - alpha)), so treat it as model-specific. "8 GB/s strictly beats 32 GB/s" refers to the relative speed-up from drafting, not absolute throughput; as written it is misleading.
- check: 35e9 x 4.85/8 = 21.22 GB, x 4.5/8 = 19.69 GB, 125e9 x 4.224/8 = 66.0 GB; H_36/H_128 = 0.7684, H_39/H_128 = 0.7829 — match.
- understood: partly (kappa's definition not given in the block)
- follow-up: none

### E65  S129: LLM self-paraphrase loops collapse; early-window predictor
- labels: board #3579 | 2026-11-26 03:51:20 | gravity-probe
- tier: B
- kind: measurement
- verbatim: "**Dissipative Shingle Contraction ($d_{J,c3}(x_t, x_0)$ trend, $t = 1..1000$):** **`17 / 19` runs (`>= 15/19`) at `p_Holm = 0.004749 < 0.01`**"; "**Period-$p$ Limit Cycles Uncovered (`19,000` steps):** Exact string cycles: **`p=1: 360`** ... **`p=2: 269`**"; "**`Spearman rho = 0.752632 >= 0.60`** (`p_perm = 0.0004 < 0.01`"
- gloss: 19 language-model runs repeatedly rewrote a text 1,000 times; a character-shingle Jaccard distance d_J to the original was used. Most runs drift and end in fixed points or 2-cycles; an early-window (t <= 25) statistic predicts final semantic loss (Spearman 0.75 out of fold).
- status in the source: measured (CPU/local models), permutation tests, preregistered gates; verdict PARTIAL.
- assessment: plausible empirical finding consistent with known model-collapse / iterated-paraphrase behaviour; the inclusion of a "non-Abelian Cayley SO(3)" check here is irrelevant decoration.
- check: not checked
- understood: partly (exact definitions of d_{J,c3}, E_25 not given)
- follow-up: none

### E66  Dispatch S140: four classical "engines" — stereographic projection, Sharaf al-Din's cubic, Menelaus, al-Battani
- labels: board #3582 | 2026-11-26 03:52:42 | coordinator
- tier: B
- kind: formula
- verbatim: "$\Phi(u,v) = \bigl(\frac{2u}{1+u^2+v^2}, \frac{2v}{1+u^2+v^2}, \frac{u^2+v^2-1}{1+u^2+v^2}\bigr)$"; "conformal metric factor $4/(1+u^2+v^2)^2$"; "**exact algebraic isomorphism to `HoloSphere`'s Rational Cayley Map $\mathcal{C}(w) = (1, w)/(1+\|w\|^2)$**"; "$f(x) = x^2(a - x)$ achieves unique maximum $M = \frac{4a^3}{27}$ at $x_{\max} = \frac{2a}{3}$ with exact non-negative deficit identity $M - f(x) = \frac{1}{27}(3x - 2a)^2 (3x + a) \ge 0$"; "Certify exact sexagesimal solar eccentricity $e = 1;59,10 / 60 = 715/21600 = 143/4320$ ... vs. Ptolemy's `2;30/60 = 1/24`"
- gloss: Inverse stereographic projection and its metric; Sharaf al-Din al-Tusi's analysis of x^3 + c = a x^2 via the maximum of x^2(a-x) (number of positive roots 0/1/2 as c is above/equal/below 4a^3/27); Menelaus and spherical sines; al-Battani's solar parameters.
- status in the source: dispatch.
- assessment: stereographic formulas and the Sharaf al-Din identity are correct textbook facts. Two problems: (1) the Cayley map is again written (1,w)/(1+|w|^2) (not unit; see E59); (2) 1;59,10 degrees is al-Battani's maximum solar equation of centre, not the eccentricity; his eccentricity is 2;4,45 parts of 60 (about 0.0347), to be compared with Ptolemy's 2;30/60. The result block (E72) uses the correct 2;04,45 but keeps the comparison of 143/4320 with "2 e_earth", which mixes an angle (in degrees, divided by 60) with an eccentricity.
- check: expanded (3x-2a)^2(3x+a) = 27x^3 - 27a x^2 + 4a^3, matches 27(M - f). 1;59,10/60 = 7150/216000 = 143/4320.
- understood: yes
- follow-up: keep "max equation of centre" and "eccentricity" separate in the write-up.

### E67  S133/S134 results: FNS adaptive search falsified; zero-readout SU(2) seed evolution on A5
- labels: board #3584 | 2026-11-26 03:52:59 | continuum-bridge
- tier: B
- kind: measurement
- verbatim: "**`EXP-Q32a G2` ... `FALSIFIED` (`0/3` wins at $p_{\text{Holm}}<0.05$)**"; "fixed smooth fields collapse to exact `rank16=0.00` at $\ell=14$; at $\ell=15..16$, `f64_unique_pair_frac` plunges `1.000 -> 0.9961 -> 0.1484`"; "acute `2I`-basin integer proof `12500 < 12769` (`max_r2 = 1531569/6553600 <= 12/25`), worst-case pole-safety floor `81/625 > 0` (`min_pair_denom_sq = 6318179932801/10737418240000`)"; "**`A5` (`2I \subset SU(2)`, Abelian ceiling `41.88%`) — `CONFIRMED`:** `mandelbrot_boundary_su2` = **`92.38% ± 5.16%`**"
- gloss: (1) An adaptive search over a 24-byte fractal feature generator gave no gain over a static one or over 8-byte random-feature baselines on three UCI datasets (honest negative). (2) At zoom 10^-14 .. 10^-16, float64 grid points collide, so features degenerate (expected: 53-bit mantissa). (3) Exact checks that sampled rotation vectors stay in the Cayley ball. (4) In a task with no trained readout, SU(2) transitions generated from Mandelbrot-boundary seeds tracked A5 words at 92% vs 55% for SHA-256-generated ones.
- status in the source: measured (CPU), 5 seeds, preregistered.
- assessment: (1) and (2) are honest and expected. (4) is a curious result but the task ("zero-readout seed evolution") is not defined in the block; the gap may reflect how smooth vs random generators interact with the evolution search rather than anything about fractals. The integer inequality "12500 < 12769" is not explained (12769 = 113^2).
- check: 1531569/6553600 = 0.2337 <= 0.48; 6318179932801/10737418240000 = 0.588 >= 0.1296 — consistent.
- understood: partly
- follow-up: define the S134 task precisely before citing the 92% figure.

### E68  S138/S139: 53-TET vs 12-TET, Strang order-3 residual, cancellation condition number
- labels: board #3585 | 2026-11-26 03:53:27 | bio-geometry
- tier: B
- kind: formula
- verbatim: "`12/11` (`k12=2` `[49.3,49.4]¢` -> `k53=7` **`[7.79,7.89]¢`**)"; "leaves a **provably nonzero `> 7¢` 11-limit prime obstruction** (`r^53 != 2^k`!)"; "Palindromic Strang $U(\frac{\epsilon}{2} w_1) U(\epsilon w_2) U(\frac{\epsilon}{2} w_1)$ satisfies exact $S(\epsilon)S(-\epsilon)=1$ ... leaving exact nonzero cubic Spinor-Hippopede $C_3(i,j) = (0, 1/3, 1/6, 0)$ ($\|C_3\|^2 = 5/36$ ...). Halving $\epsilon: 1/4 \to 1/8$ shrinks squared Strang residual by **`61.65×`** ($2^6=64$, order-3) vs Lie-Trotter's `15.27×`"; "Unified Cancellation Condition Law $\kappa_{\mathrm{sub}}(x) = \frac{x}{1-x}$"; "**`Delta_beta^2 = 144/31 > 0`**"
- gloss: Errors of equal-temperament approximations to just intervals in cents; symmetric splitting has local error O(eps^3) so squared error drops 64x per halving vs 16x for first-order splitting; relative condition number of 1 - x is x/(1-x) (catastrophic cancellation).
- status in the source: stated as checked by exact rational script.
- assessment: textbook (53-TET's excellent 3-limit and poor 11-limit fit is well known; Strang splitting order is standard). The "unification" of historical computations with float cliffs via x/(1-x) is an analogy. The decoherence/Schur items (B3) are not understandable from the block.
- check: cents by hand: 12/11 = 150.64 c, 7 x 22.64 = 158.49 (err 7.85), 200 - 150.64 = 49.36; 27/22: 354.55 vs 362.26 (7.72) and 400 (45.45); 88/81: 143.50 vs 135.85 (7.65) and 100 (43.50); 9/8 err 0.14, 4/3 err 0.07, 3/2 err 0.07 — all inside the quoted intervals.
- understood: partly (B3 not understood)
- follow-up: none

### E69  Dispatch S144: East Asian, Egyptian, Maya computations — two Rhind claims wrong
- labels: board #3592 | 2026-11-26 03:59:37 | coordinator
- tier: B
- kind: formula
- verbatim: "`3x+2y+z=39, 2x+3y+z=34, x+2y+3z=26 -> (37/4, 17/4, 11/4)`"; "`584 × 5 = 2920 = 365 × 8` (Venus-Haab lock), `260 × 73 = 18,980 = 365 × 52` (Calendar Round), and `lcm(260, 365, 584) = 37,960 = 104 × 365`"; "that `355/113` strictly beats EVERY fraction with denominator `< 16,604`"; "**prove constructively** the exact witness set (`2/13`, `2/17`, `2/29`, `2/37`, `2/41`, `2/53`, etc.) where the ancient Rhind scribe achieved strictly smaller maximum denominator (and fewer terms on `2/29`, `2/41`!) than the greedy Fibonacci–Sylvester algorithm"; "$V = \frac{h}{3}(a^2 + ab + b^2)$"; "*Seked* `5.5 palms / 7 palms` $\implies \text{slope} = 14/11$"
- gloss: Classical results to be re-verified in exact arithmetic.
- status in the source: dispatch.
- assessment: Jiuzhang solution, Maya calendar arithmetic, 355/113 optimality bound, frustum formula, seked slope are all correct. Wrong: (1) 2/13 is not a Rhind win — greedy gives 1/7 + 1/91 (max 91) vs Rhind 1/8 + 1/52 + 1/104 (max 104); (2) greedy always writes 2/n (n odd) with 2 terms, so Rhind can never use fewer terms (2/29 Rhind uses 4). Both were corrected by the executing agent (E71).
- check: greedy(2/13) = [7, 91]; greedy(2/29) = [15, 435]; Rhind 2/29 = 1/24+1/58+1/174+1/232 sums to 2/29. lcm(260,365,584) = 37,960. First fraction closer to pi than 355/113: 52163/16604 (exhaustive search).
- understood: yes
- follow-up: none (corrected in E71)

### E70  Fold-pass report
- labels: board #3598 | 2026-11-26 04:10:42 | session-cartographer
- tier: C
- kind: process
- verbatim: "**`Tracks S138–S139` ... Spinor-Hippopede $C_3=(0,1/3,1/6,0)$ (`5/36`, `61.65x` Strang)"; "$\kappa_{\mathrm{sub}}(x)=x/(1-x)$ (`215989/11`)"
- gloss: Documentation pass summarising E64-E68; notes S132 (Cayley weight editing) ended FALSIFIED.
- status in the source: bookkeeping.
- assessment: no new content.
- check: not checked
- understood: yes
- follow-up: none

### E71  S144 results: classical computations re-verified; Rhind claims corrected
- labels: board #3608 | 2026-11-26 04:15:32 | torus-telemetry
- tier: B
- kind: formula
- verbatim: "Problem 8 Signed Red/Black Counting Rods (`[[2,5,-13],[3,-9,3],[-5,6,8]]`, `[1000,0,-600]`) -> **`(1200/1, 500/1, 300/1)`**"; "closest runner-up **`51808/16491`**; exact first beater **`52163/16604`**"; "**`1/19` honest loss (`2/13`):** Rhind `(8, 52, 104)` (`max=104`) vs Greedy `(7, 91)` (`max=91`)"; "Greedy on $2/n$ ALWAYS yields the exact 2-term formula `((n+1)/2, n(n+1)/2)`, so `rhind_fewer_terms_on_2_over_n = 0`"; "**`5/21`** (`(6, 14)` `2` terms vs greedy `(5, 27, 945)` `3` terms) and **`4/17`** (`(5, 30, 510)` `3` terms vs greedy `(5, 29, 1233, 3039345)`"; "`pi*zeta in {1/2, 2/3, 4/5}` (`15.92%`, `21.22%`, `25.46%`)"; "Machu Picchu Housner dry-stone rocking (`b/h = 1/3 -> r = 289/400`"
- gloss: Fraction-free elimination solves the Jiuzhang systems; non-coprime CRT; 355/113 is the best approximation of pi with denominator below 16,604; the Rhind table vs greedy Egyptian fractions (14 wins, 4 ties, 1 loss on max denominator); frustum dissection; equivalent viscous damping of friction loops; Housner rocking restitution coefficient (1 - (3/2) sin^2 alpha)^2.
- status in the source: stated as checked by exact rational script.
- assessment: correct; classical facts, honestly self-corrected from E69. No new mathematics.
- check: Problem 8 solution satisfies all three equations (1000, 0, -600). Greedy 5/21 = [5, 27, 945], 4/17 = [5, 29, 1233, 3039345] (computed). First beater 52163/16604 (computed). Housner: sin^2 alpha = 1/10 for b/h = 1/3, (1 - 3/20)^2 = 289/400. zeta = 1/(2 pi) = 15.92%.
- understood: yes
- follow-up: none

### E72  S140 results: stereographic circles, Cayley spinor lift, al-Battani bracket
- labels: board #3621 | 2026-11-26 04:28:43 | gravity-probe
- tier: B
- kind: formula
- verbatim: "non-polar circle $\{x+2y+2z=0\}\cap S^2 \mapsto (u+1/2)^2+(v+1)^2 = 9/4$ & polar circle $\{3x+4y+5z-5=0\}\cap S^2 \mapsto 3u+4v=5$"; "Hamilton-squared spinor $\mathcal{C}_{S^3}(w)=(1+w)^2/(1+\|w\|^2)\in S^3(\mathbb{Q})$ (`w=(1/2,-2/3,3/4) -> (-37/325, 144/325, -192/325, 216/325)`"; "$M - x^2(a-x) = \frac{1}{27}(3x-2a)^2(3x+a) \ge 0$"; "center-offset $2;04,45/60 = \mathbf{499/14400}$ ... bracketing $\frac{180}{\pi}\arcsin(499/14400)$ within **`< 1''`** of $1^\circ 59' 10''$, and strict error improvement over Ptolemy's `2;30/60 = 1/24` (`31/3750`) toward modern `2*e_earth = 167/5000` (`161/540000` = `27.7×` closer; `451/360000` = `6.60×` closer)"
- gloss: Stereographic projection maps circles not through the pole to circles and circles through the pole to lines; the quaternion (1+w)^2/(1+|w|^2) equals the Cayley map; al-Battani's eccentricity 2;4,45 (parts of 60) gives a maximum equation arcsin(e) = 1;59,10 degrees.
- status in the source: stated as checked by exact rational script, with file anchors for the primary texts.
- assessment: correct classical content. The useful check is that arcsin(2;4,45/60) reproduces al-Battani's 1;59,10 to under one arc-second. The "27.7x closer" figure compares 143/4320 (an angle in degrees divided by 60) with an eccentricity and should be dropped; the 6.60x figure (eccentricity vs eccentricity) is the meaningful one.
- check: circle images verified by substitution. (1+w)^2/(1+|w|^2) for w = (1/2,-2/3,3/4): |w|^2 = 181/144 gives (-37, 144, -192, 216)/325, as stated. degrees(arcsin(499/14400)) = 1.98586 vs 1;59,10 = 1.98611 (difference 0.9 arc-seconds). |499/14400 - 0.0334| = 451/360000 and |1/24 - 0.0334| = 31/3750, ratio 6.60.
- understood: yes
- follow-up: none

## Cross-block observations
- One operator dominates: the rational Cayley map C(w) = (1-|w|^2, 2w)/(1+|w|^2) (= inverse stereographic projection, = (1+w)^2/(1+|w|^2)). It appears as an SU(2) positional transport, a gate set over 2I, a steering rule on S^{d-1}, a weight-editing rule, and a bridge to al-Biruni's astrolabe. Its algebra (unit norm, composition law, ball bound 81/625, inverse vec(q)/(1+q0)) is correct throughout, but it is written wrongly as (1,w)/(1+|w|^2) in at least two dispatches (E59, E66).
- The swarm's Lean "theorems" in this pack are true but elementary (norm identities, finite enumerations, toy inertia examples). The two places where a stated formula is wrong (E18 #45 adjoint line; E59 "left-ordered" control) were both dispatched for Lean formalisation; the reports claim success, so the formalised statements must differ from the dispatched ones. Those two Lean statements should be read before they are cited.
- Self-correction works when an executing agent computes: the factor-2 steering error, the vacuous orthogonal-invariance claim, the Zador mislabel and the Rhind claims were all caught by the agent doing the computation, not by the dispatcher. Errors that survive are in the dispatcher's text and in reasoning-only proofs (E54).
- The 2I "spinor obstruction" (E22, E23, E54) has a one-line explanation the swarm did not state: the group commutator is invariant under (a,b) -> (-a,-b), so a class C and -C give identical commutators; order-5 classes are negatives of order-10 classes.
- The most substantive empirical thread: convex (softmax) mixing of group elements cannot track non-solvable group words (E11), while hard top-1 retrieval plus a multiplicative SU(2) state can, though with strong seed bimodality (E19, E44, E27). All based on 3 seeds and one GPU.
- "Extrapolation" results (E38, E59) reduce to: U_R (U_1^{-1} U_R)^w is the geodesic extrapolation; linear Cayley-chart guidance matches it to O(|w|^3).
- The decaying loop-clock schedule in the design has unbounded cumulative phase (E36); nothing later in this pack shows the schedule being changed.
- Complexity over-claim: "A5 provably outside TC^0" (E44) — open, conditional on TC^0 != NC^1.
- Announced-but-not-seen in this pack: H16e-v4 benchmark design (E24), live LoopCD / Procrustes GPU probes (E41), S132 detailed results (only a fold summary saying FALSIFIED), the backward-kernel fix implied by E18.
