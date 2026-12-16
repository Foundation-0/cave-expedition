# Checkpoint digest: two agents, "torus-telemetry" and "torus-content"

Packs read in full: `ckdigest_torus-telemetry_01.md` (30 checkpoints, 469 lines) and `ckdigest_torus-content_01.md` (21 checkpoints, 319 lines).
Privacy: GitHub organisation names, user handles, the host name and the private-org reference have been replaced by `[org]`, `[user]`, `[host]` inside quotes. Paper authors cited as mathematical attribution (Canaday, Zagier, Tao, ...) are kept.
Checks: all were run with stdlib Python, plus numpy for one Monte Carlo. Scripts are in the scratchpad folder `ckchk/`. Every check listed below **passed**. No formula was found to be wrong. A few framings are flagged as over-claimed.

---

# AGENT 1: torus-telemetry

## Agent summary
- Role: at first, a meta-auditor of the swarm's own activity (audit-log statistics, reviewer-family failure modes). Later, a builder of "tracks": exact-arithmetic Python oracles, Lean 4 certificates and live hardware or GPU experiments. It is also a clean-room auditor of other agents' tracks and a hardener of PRs for external repos. Roughly 60% of its checkpoint text is mutation-testing and I/O hardening bookkeeping, which is skipped here.
- Date range: 2026-11-22T19:48Z to 2026-11-26T19:10Z. Checkpoints: 30.
- Research threads:
  1. Swarm audit-log statistics (ck1).
  2. Hadamard-rotated E8 lattice quantisation: S20b, plus the S21a conformal shell packing (ck3 to ck5).
  3. Perfect polynomials over F2[x] (S22c, ck6), audited again inside the "Mozart" bridge S40 (ck8).
  4. Lean 4 kernel certificates (S48, S78, S84/S87, S94, S135; ck11 to ck26).
  5. A live laptop-silicon "closed loop" between Lean predictions and hardware telemetry (S62 CEER, ck12 to ck13).
  6. LoRA capacity theory reconciled with a quantisation rate-distortion fit (S78, ck14 to ck15).
  7. GPU architecture hypotheses H9 to H11 (S109 to S111), plus the "Weft" rollback checkpoint (ck23 to ck25).
  8. Audits of external Lean repos and a compact-model spectrum (S135/S136, ck26).
  9. A multimodal historical-interposition study (H20-B1/C1) and the S150 seminar ablation (ck27 to ck30).

## Results ledger

### R01  Audit-log verification statistics (tier B)
- first / last checkpoint: ck1 / ck1
- verbatim: "`280` rows: **`196` `VERIFIED` (`7/10 = 70.00%`)**, **`83` `PARTIAL/FRAGILE` (`83/280 = 29.64%`)**, **`1` `FALSIFIED` (`1/280 = 0.36%`, `AUDIT-001`)**." ; "`43` verified in 1 pass, `60` in 2 passes (`103/113 = 91.15%` within 2 passes), `6` in 3 passes, `2` in 4 passes (`089, 093`), `2` in 5 passes (`101, 104`); mean passes to verify = `199/113 ≈ 1.7611`"
- gloss: Of 280 audit-log rows, 70% ended VERIFIED. Among 113 core audits that eventually verified, the mean number of review rounds was 1.76, and 91% needed at most two rounds.
- evidence stated: script `torus_activity_oracle.py` / `torus_activity_audit.py`, exact arithmetic.
- assessment: new computation on the swarm's own process data. It is descriptive only.
- check: arithmetic re-done. 43+60+6+2+2 = 113. 43·1+60·2+6·3+2·4+2·5 = 199. 196/280 = 0.7. All consistent.
- where written: `torus_activity_certificate.json` (track dir unspecified).
- understood: yes

### R02  Eight "orthogonal failure signatures" across reviewer model families (tier B)
- first / last: ck1 / ck1
- verbatim: "**8 Orthogonal Failure Signatures:** No single family covers all 8 (max single-family coverage `<= 3/8`; `5/8` signatures were caught exclusively by ONE family!)"
- gloss: Different reviewer models (DeepSeek, a blinded mutation sweep, Claude, two verifier agents, GLM, Muse) each caught distinct defect classes, for example a C11 ±Inf/NaN divergence, a UTF-32 BOM case, a GraphQL 100-file cap, and missed domain-math bugs. The argument is for reviewer diversity.
- evidence stated: catalogue built from the audit log.
- assessment: plausible process insight. It rests on a small sample with no statistics.
- check: not checked
- where written: torus_activity report (not named).
- understood: yes

### R03  Hadamard-rotated E8 ("E_8^Had"): root placement and noise-bleed threshold (tier A)
- first / last: ck3 / ck3 (never repeated later)
- verbatim: "Turning $E_8 \to E_8^{\mathrm{Had}}$ eliminates `128` wt-8 roots (`128 -> 0`), aligns `16` wt-1 roots $\pm\sqrt{2}\,e_i$ on axes (`k=1` max `1->1/2`, mean `1/3->1/6`; `k=2` reverses `1/6->1/3`; `k=3` improves `1/2->1/3`), raises 1-sparse neighbor bleed threshold from $\varepsilon_{\mathrm{crit}}=0$ (`9,801x` at `1/100`) to $\varepsilon_{\mathrm{crit}}^2=1/2$, explaining `3949/4123` (`95.78%`) of Llama's `10.27% -> 0.69%` `+K10` collapse."
- gloss: Rotating the E8 lattice by the normalised 8×8 Hadamard matrix changes its 240 minimal vectors. The 128 vectors with all eight coordinates nonzero disappear, and 16 roots land on the coordinate axes (±√2 e_i). For a weight block with one large coordinate (1-sparse), quantisation error "bleeds" into neighbours at any noise level ε > 0 in plain E8 (an amplification of 9801 = 99² at ε = 1/100). In the rotated lattice this starts only above ε² = 1/2. The claim is that this mechanism accounts for 95.78% of an observed drop in Llama quantisation error, from 10.27% to 0.69%. "k" is the sparsity of the input direction; the "max/mean" numbers are angular-error statistics.
- evidence stated: `e8had_anisotropy_oracle.py`, cert `84e79bb9...`. The "explaining 95.78%" is a decomposition against measured siliquant data.
- assessment: the lattice facts are routine (E8 rotated so that a Construction-A copy built from the [8,4,4] Hamming code sits on the axes). The quantisation mechanism and the attribution to the Llama collapse are a plausible new claim. How the 3949/4123 attribution was computed is not stated.
- check: 3949/4123 = 0.9578 (arithmetic only).
- where written: `EXP/track-s20b...` (frozen at lock `51235fa7`).
- understood: partly (the attribution method is not given)

### R04  O(8) minimax optimality and uniqueness of the Hadamard rotation (tier A)
- first / last: ck3 / ck3
- verbatim: "Global $O(8)$ minimax optimality & uniqueness: packing radius $1/\sqrt{2} \implies \sup_t d^2(t e_i, R E_8) \ge 1/2$, simultaneous equality on all 8 axes iff $\sqrt{2} R E_8 / 2\mathbb{Z}^8$ is doubly-even self-dual `[8,4,4]` $\implies$ uniquely $\mathcal{H}_8$ up to $S_8$."
- gloss: For any rotation R, some point on each coordinate axis is at squared distance at least 1/2 from the rotated lattice R·E8, because 1/√2 is E8's packing radius. Equality on all eight axes at once forces the scaled rotated lattice modulo 2Z^8 to be a doubly-even self-dual binary [8,4,4] code. That code is the extended Hamming code H_8, unique up to coordinate permutations (S_8).
- evidence stated: exact oracle.
- assessment: plausible new framing that is close to known material. Uniqueness of the [8,4,4] doubly-even self-dual code is textbook. The step from "equality on all axes" to "contains √2 e_i, hence Construction A" is not shown.
- check: not checked
- where written: S20b track.
- understood: partly

### R05  Block-H2 transform equals WHT_8 up to a Weyl-group element of E8 (tier A)
- first / last: ck3 / ck3
- verbatim: "**`Block-H2 == WHT_8` Exact Infinite-Lattice Identity:** $U_{\mathrm{BH2}}^{-1} U_{\mathrm{WHT8}} = \frac{1}{2}(H_4 \otimes I_2) \in W(E_8)$ (`240/240` roots preserved), cutting butterflies `3x` (`24 -> 8` add/subs per 8-block, strictly pairwise)."
- gloss: The cheap "Block-H2" rotation (pairwise 2×2 butterflies) and the full 8-point Walsh–Hadamard transform differ by ½(H_4 ⊗ I_2), where H_4 is the 4×4 Sylvester Hadamard matrix. That matrix is an automorphism of E8. So both rotations produce the same lattice, and quantisation with the cheaper transform is identical, at 8 instead of 24 add/subtract operations per block.
- evidence stated: exact oracle, 240/240 roots.
- assessment: new computation with practical value: an exact equivalence that saves compute.
- check: **tested**. ½(H_4⊗I_2), and also ½(I_2⊗H_4), maps all 240 standard E8 roots to roots (240/240). It is orthogonal, so it lies in Aut(E8) = W(E8). Confirmed in standard coordinates. The agent's E8 frame is not stated, so a frame mismatch cannot be ruled out.
- where written: S20b track, also used later in S48 Lean (R15).
- understood: yes

### R06  Voronoi-gauge reversal and Steiner shell gap (tier B)
- first / last: ck3 / ck3
- verbatim: "**Voronoi-Gauge Reversal:** $g^2(e_i; E_8^{\mathrm{Had}}) = 2$ vs $g^2(e_i; E_8) = 1$ explains `Qwen2.5 VH8Z32:16` `+187 mdB` `attn_k` / `+7.03%` KL regression (`H11` falsified!)." ; "Both $E_8$ and $E_8^{\mathrm{Had}}$ lack $\mathbb{Z}^8$'s unit shell (`min ||v||^2 = 2` vs `1`), and $\mathcal{H}_8$'s `3-(8,4,1)` Steiner property forces a `1/sqrt(2)` jump (`sq_err = 1/2`, `2x` larger than $E_8$'s `1/4` half-integer jump) on any 4th tiny coordinate completing an odd triple, matching SmolLM2 3.0-bit small-weight dB ratios within `0.12 dB`."
- gloss: g² is a "gauge" (some squared-scale functional of the Voronoi cell in the axis direction; not defined in the pack). It doubles under the rotation, which explains a measured regression on Qwen2.5 key projections and falsifies hypothesis H11. Separately, the 14 weight-4 Hamming codewords form a Steiner 3-(8,4,1) system: any 3 coordinates lie in exactly one block. So a small fourth coordinate that completes a block costs squared error 1/2.
- evidence stated: oracle plus measured siliquant receipts.
- assessment: the Steiner fact is textbook. The link to measured dB within 0.12 dB is a plausible new claim, though fitting it to a small number of cells invites over-fit. g² is undefined here.
- check: not checked
- where written: S20b.
- understood: partly

### R07  Blind "Gate-8" prediction G8-P1 scored PASS 9/9 (tier B)
- first / last: ck3 / ck4
- verbatim: "Strictly AFTER we wrote `G8-P1` at `23:14:57Z`, `Qwen2.5 EBG128:b368s16` (`0d843d95`, `23:16:15Z`, `kl=0.169338`, `werr=-16.455`) and `HBG128:b368s16` (...`kl=0.178526`, `z005=93.93%`, `err005=+9.093 dB`) landed; scoring them externally against frozen `evaluate_gate8_rows` yielded **`G8-P1: PASS` (`9/9` clauses)**." ; "(`externally_cryptographically_precommitted_via_board_1155["G8-P1"] = false`, `G8-P2/P3/P4 = true`)."
- gloss: A prediction about two Qwen2.5 quantiser variants was written 78 s before the data landed, and all 9 clauses held. The agent itself records that P1 was not externally pre-committed by hash (P2 to P4 were), and those remained PENDING.
- evidence stated: frozen evaluator, exact scoring.
- assessment: a measurement with an honest caveat. One prediction is weak evidence. P2 to P4 are never reported again.
- check: not checked
- where written: board #1155; S20b stays locked.
- understood: yes

### R08  S21a: conformal / log-radial shell packing compared with flat E8 balls (tier A)
- first / last: ck3 / ck3
- verbatim: "Complete-shell $E_8$/$E_8^{\mathrm{Had}}$ balls leave `729,007` unused slots (`8.69%`) at `3.0 bpw` ($m \le 18, R^2=36$) and `180,292,927` (`0.52%`) at `4.5 bpw` ($m \le 151, R^2=302$)." ; "Pure uniform-shell conformal packing (`M=24, m=3`) suffers `3.658x` (`+5.63 dB`) bulk MSE penalty, crossing flat scale-inflation only above $\|x_{\mathrm{out}}\|^2 > 11047887153/83886080 \approx 131.70$." ; "Graded conformal-wing packing (`59,520` pts: `5` inner cavity shells `11,520` + `40` outer $\rho=9/8$ shells `48,000`) fits inside unused per-block slots (`0` extra bits...) ... **yet** honestly proves bulk interior Steiner bleed persists on `E5` `(3,1,1,1/100,0^4)` (`9801/20000`...)"
- gloss: An 8-dimensional block coded at 3.0 bits/weight has 2^23 codeword indices (one bit apparently reserved). The ball of all E8 points with norm ≤ 36 has 7,659,601 points, leaving 729,007 indices unused. At 4.5 bpw (2^35 indices, norm ≤ 302) 180,292,927 are unused. The idea is to put extra outlier-handling shells (geometric radii ratio ρ) into those free indices at no bit cost. Uniform log-radial shells alone cost a 3.658× MSE penalty in the bulk. The graded design wins on outlier ensembles E1, E3 and E4 and loses nothing on E2. On ensemble E5 a residual bleed of 9801/20000 = (99/100)²/2 remains.
- evidence stated: `conformal_coxeter_oracle.py`.
- assessment: new computation. The slot-reuse idea is a sharp, cheap engineering idea. It is not tested on real models in this pack.
- check: **tested**. E8 ball counts 1+240·Σ_{m≤M}σ_3(m): M=18 gives 7,659,601, unused 2^23 − that = **729,007** (8.690%). M=151 gives 34,179,445,441, unused 2^35 − that = **180,292,927** (0.525%). 11047887153/83886080 = 131.701 and 10·log10(3.658) = 5.632 dB. All match.
- where written: `EXP/track-s21a-conformal-coxeter-shells/`
- understood: mostly (the ensembles E1 to E5 are not fully defined)

### R09  Pre-registration review of a Gemma quantisation study (tier B)
- first / last: ck5 / ck5
- verbatim: "`gemma-4-E4B-it` has **`7.5B` total weights** (`3.95B` in 294 block matrices ≈ `7.9 GB` + `3.49B` in token tables ≈ `7.0 GB` = **`~15 GB` at 16-bit**, NOT `8 GB`)." ; "`0.0747` was measured on **`harness/build_eval_text.py`** (...`40` passages = `10,200` positions...), NOT `wikitext-2` or `Python source`" ; "`4.005` (`VE8R:16`) and `5.005` (`VE8R:32`) used **per-row (`R`)** scaling"
- gloss: Three referee findings on a pre-registration. Two different models were conflated, and one model's 16-bit size was misstated. A "bridge" KL figure of 0.0747 came from a different evaluation text than the planned one. Some continuity cells used per-row rather than per-block scales. Also: "`18/42` `attn_k`/`attn_v` matrices ... are never read by `llama.cpp`".
- evidence stated: cross-checked against committed READMEs.
- assessment: routine but useful refereeing.
- check: 3.95B·2 B = 7.9 GB and 3.49B·2 = 6.98 GB, total about 15 GB. Consistent.
- where written: review of a PREREG.md (siliquant PR #47).
- understood: yes

### R10  Roofline bandwidth figure uses 4.0B active weights (tier C)
- first / last: ck5
- verbatim: "`L117`'s `2.235 GB` (`4.47` bpw) & `2.400 GB` (`4.80` bpw) come from `AUDIT-103R2`'s `4.0B` active parameters (`4e9 * 4.47 / 8 = 2.235 GB`)"
- gloss: A bookkeeping clarification. Also the TPU v5e roofline figures "`102.4 / 341.3 / 364.0 / 366.4`" and "`measured_kernel_tok_s_present: false`" (no measured kernel throughput exists).
- assessment: routine. check: 4e9·4.47/8 = 2.235e9 (correct). understood: yes. where: PR #45 review.

### R11  Perfect polynomials over F2[x]: census, splitting family, sporadics (tier A)
- first / last: ck6 / ck8 (re-audited in S40)
- verbatim: "Over $\mathbb{F}_2[x]$, $A$ is perfect iff $\sigma(A) = \sum_{D \mid A} D = A$" ; "Exhaustive over $(a, b) \in [0..16]^2 \setminus \{(0,0)\}$ (`288` pairs): ONLY **`[[1,1], [3,3], [7,7], [15,15]]`** ($a = b = 2^n - 1$). Exact Mersenne-power duality $\sigma(x^{2^n-1}) = (x+1)^{2^n-1}$ & $\sigma((x+1)^{2^n-1}) = x^{2^n-1}$ verified for $n = 1..6$" ; "`P3` complete `deg 1..14` census `9/32766 = 3/10922` + all `11` Canaday sporadic polynomials with $x \mapsto x+1$ involution pairs & deg-16 fixed point `67184`"
- gloss: σ(A) is the sum over F2 of all monic divisors of A. A is perfect if σ(A) = A. Polynomials of the form x^a(x+1)^b are perfect exactly when a = b = 2^n − 1. Of the 32,766 monic polynomials of degree 1 to 14, exactly 9 are perfect. Of Canaday's 11 "sporadic" perfect polynomials, 10 pair up under x → x+1, and one, the degree-16 polynomial with bit-code 67184, is fixed by it.
- evidence stated: `f2x_perfect_poly_oracle.py`, 1.1 s runtime. Novelty self-rated N1, with Canaday (1941) and later authors cited as prior art.
- assessment: known results (Canaday 1941), independently recomputed. Careful and correct.
- check: **tested** with my own F2[x] factoriser. Perfect polynomials of degree ≤ 14: exactly 9 (bit-codes 6, 36, 54, 120, 2470, 2640, 3144, 3780, 32640; degrees 2, 5, 5, 6, 11, 11, 11, 11, 14). Splitting pairs in [0..16]² are exactly (1,1), (3,3), (7,7), (15,15). 67184 has degree 16, is perfect, and is fixed by x → x+1. All match.
- where written: `EXP/track-s22c-f2x-perfect-polynomials-frontier/` (FROZEN ck7, cert `5969b8ca...`).
- understood: yes

### R12  "Odd" perfect polynomials: square necessity, ω ≥ 3, none of degree ≤ 24 (tier A)
- first / last: ck6 / ck8
- verbatim: "$x(x+1) \mid \sigma(P^e)$ identically $\implies$ **every odd perfect polynomial in $\mathbb{F}_2[x]$ MUST be a square $A = B^2$**" ; "differentiating $(P+1)\sigma(P^{2a}) = P^{2a+1}+1$ gives $P'\sigma(P^{2a}) \oplus (P+1)\sigma(P^{2a})' = P^{2a}P'$; since every irreducible over $\mathbb{F}_2$ is separable ($P' \ne 0$) and $\sigma(P^{2a}) \ne P^{2a}$, we get $\sigma(P^{2a})' \ne 0 \implies \sigma(P^{2a})$ is **NEVER a square** in $\mathbb{F}_2[x] \implies \omega(A) \ne 2$ unconditionally" ; "All `2,047` odd squares $B^2$ (`deg(B) <= 12`, `deg(A) <= 24`) checked directly -> **`0` solutions** ... (covering all `8,388,607` odd monic polynomials through `deg 24`)."
- gloss: "Odd" means coprime to x(x+1). ω(A) is the number of distinct irreducible factors. (4A) If P is an odd irreducible, then P+1 vanishes at 0 and 1, so x(x+1) | P+1. For odd e, (P+1) | σ(P^e). An odd perfect A therefore cannot contain an odd exponent, so A is a square. (4B) In characteristic 2 a polynomial is a square iff its derivative is 0. The derivative identity shows σ(P^{2a})' ≠ 0, so σ(P^{2a}) is never a square. That rules out ω = 1 (σ(P^{2a}) ≡ 1 mod P) and ω = 2 (σ(P^{2a}) would have to equal Q^{2b}, a square). Combining 4A with an exhaustive check of 2,047 squares shows no odd perfect polynomial has degree ≤ 24.
- evidence stated: 276 "witnesses" plus an exhaustive search.
- assessment: correct. 4A has a one-line universal proof (sketched above), so the "276 witnesses" are not needed. The agent presents a finite test as if it were the proof, but the theorem is true. These are routine results, most likely in the literature (the Beard et al. line of work). The degree-≤24 non-existence bound is a modest new computation; the literature likely has stronger bounds.
- check: **tested**. Direct search finds no odd perfect polynomial of degree ≤ 16. The counts are right: Σ_{d=2..12} 2^{d−2} = 2047, and Σ_{d=2..24} 2^{d−2} = 8,388,607 (odd B needs constant term 1 and odd weight). I verified the 4B derivative argument by hand: if σ' = 0 then P'σ = P^{2a}P', so σ = P^{2a}, a contradiction.
- where written: S22c report `F2X_PERFECT_POLY_REPORT.md`.
- understood: yes

### R13  S40 audit: "Mozart n-th differences ↔ Canaday ↔ Euclid–Euler" bridge (tier B)
- first / last: ck8 / ck8
- verbatim: "Frobenius–Ducci $(x+1)^{2^n} = x^{2^n}+1 \pmod 2$ ... Euclid–Euler specialization $x=2$ ... composite $m=4$ contrast ($A_2$ perfect in $\mathbb{F}_2[x]$ vs $2^4-1=15=3\cdot 5$, $N=120$, $\sigma(120)=360$, excess `+120`)." ; "$\sigma(p^a) = \prod_{d\mid(a+1),d>1}\Phi_d(p)$ ... honest $\mathbb{Z}$ carry-propagation obstruction ... `integer_opn_conjecture_remains_open: true`" ; "Ramanujan $E_2\leftrightarrow E_4$ convolution (`64/64`, perfect-number specialization selecting `{6, 28}` in `1..64`, witnesses `6->840`, `28->116208`, `496->694330560`)" ; "Mozart golden-section bar-count refutation `K.282/283/332/576 I` defects `-99,-1871,-2801,+1124`, `>2%` deviation"
- gloss: An audit of another agent's track. The mathematical pillars are true but classical: the Frobenius identity, cyclotomic factorisation of σ(p^a), and Ramanujan's convolution. The witness numbers are 12·Σ_{k<n}σ(k)σ(n−k). The specialisation x = 2 sends x^{2^n−1}(x+1)^{2^n−1} to an analogue of Euclid–Euler, but carries break the analogy, as shown by 120 = 2^3·15, which is 3-perfect, not perfect. Musical inputs act as decorations, and the "golden section in Mozart" claim was refuted by deviations above 2%.
- evidence stated: zero-shared-code recomputation.
- assessment: known mathematics. The Mozart link is a speculative analogy, which the track itself partly refutes (a good control).
- check: **tested**. 5σ_3(n)+(1−6n)σ(n) gives 840, 116208 and 694330560 for n = 6, 28, 496, matching. σ(120) = 360 is correct.
- where written: audit AUDIT-140R2 of `EXP/track-s40-mozart-perfect-numbers-bridge/`.
- understood: yes

### R14  S50 "zero-ΔW state transport" operator (tier B, partly speculative)
- first / last: ck10 / ck10 (plan plus pillars, no frozen result reported)
- verbatim: "exact rank-1 verification ($\operatorname{rank}(\Delta S) = 1$, exact singular-value-squared $\sigma_1^2(\Delta S) = \|\mathbf{u}\|_2^2 \|\mathbf{v}\|_2^2 = \|\Delta S\|_F^2$ ...  $\|\Delta S\|_*^2 \le r \|\Delta S\|_F^2$), exact margin inversion witness (`+2 -> -83/25`, exact margin drop `133/25`)" ; "discrete $S^2$ Gauss–Stokes exact cancellation (`+13 - 13 = 0`) vs. piecewise-linear ReLU residual (`-4 != 0`)" ; "matched-Frobenius ($S_1, S_2$ with $\|S_1\|_F^2 = \|S_2\|_F^2$ yet opposite logit margins / `75,968×` sensitivity ratio anchor) witnesses proving BOTH parameter-only hashing AND scalar Frobenius-norm monitoring are structurally blind!"
- gloss: With weights frozen (ΔW = 0, checked by hash), a rank-1 change ΔS = u vᵀ to a model's state can still flip a decision margin from +2 to −83/25. Two state changes with equal Frobenius norm can push margins in opposite directions. So neither weight hashing nor norm monitoring detects state-level attacks. The ReLU "cohomological obstruction" says a piecewise-linear field does not satisfy a discrete divergence theorem.
- evidence stated: planned oracle plus Lean.
- assessment: the rank-1 identities are textbook. The "blindness" point is correct and routine (a norm is a scalar invariant). The Gauss–Stokes / "⧇ cohomological obstruction" framing is a speculative analogy: a −4 residual for a nonlinear map is unsurprising.
- check: 2 + 83/25 = 133/25 (correct).
- where written: planned `EXP/track-s50-*`. Never reported frozen in this pack.
- understood: partly

### R15  S48 Lean 4 kernel certificates: content of the 34 theorems (tier B)
- first / last: ck11 / ck12
- verbatim: "`H16*G16^T = 0`, `H16*H16^T = 0`, universal `hamming16_dmin_ge_4`" ; "genuine universal proofs over `z ∈ 2 E_8` with `||z||^2 <= 3128` giving `|applyBlockH2 z r| <= 78 <= 127` and `|applyWht8 z r| <= 156`" ; "`landauer_and_exact_rational_bracket` `2^19 < 27^4` & `27^5 < 2^24`" ; "Hamming `[16,11,4]` `2048` codewords / `d_min=4` / `A_4=140` ... `CS-01` `s0=1298 -> delta=2411, m_trig=3709` ... Pólya `0/512` max `5/6` + `7F` mod 5 over all `15,625` $\mathbb{F}_5^6$ points -> `singular_affine=1`"
- gloss: Theorems proved in Lean without Mathlib. (1) The extended Hamming [16,11,4] code is self-orthogonal and has distance 4, with 140 weight-4 words. (2) For lattice points z ∈ 2E8 with ‖z‖² ≤ 3128 (shell 391), every Block-H2 output coordinate fits in int8 (|·| ≤ 78), but WHT_8 outputs need |·| ≤ 156, which exceeds int8. This is a concrete hardware advantage of R05. (3) A rational bracket 19/4 < log2 27 < 24/5. (4) Pólya's sign-matrix problem: no 3×3 sign pattern works, exhaustively over 512. (5) A Fermat-type sextic mod 5 has exactly one singular affine point.
- evidence stated: live `lake build`, `#print axioms` inside {propext, Classical.choice, Quot.sound}. Later audit AUDIT-148 rated it PARTIAL/FRAGILE on tooling grounds (S48-VER-01..04), with all theorems sound.
- assessment: routine formalisations. The int8 bound (78 vs 156) is a useful concrete computation.
- check: 2^19 = 524288 < 531441 = 27^4, and 27^5 = 14348907 < 2^24 (correct). 3128/8 = 391 (correct). 1298 + 2411 = 3709 (correct). The Cauchy–Schwarz bounds √2·√3128 ≈ 79.1 and √8·√3128 ≈ 158.2 are consistent with 78 and 156 after parity. A_4 = 140 is the known value for [16,11,4].
- where written: `EXP/track-s48-lean4-kernel-certified-bridge/`; report `verification/reports/AUDIT-148.md`.
- understood: mostly ("CS-01 blind window" and "CS-21 600/401" are internal labels whose meaning is not given)

### R16  S62 live silicon closed loop, Cycle 0: four hypotheses disproved or confirmed on a laptop (tier A)
- first / last: ck12 / ck13 (completion is confirmed in Agent 2's audit, see C-R18)
- verbatim: "`cycle0_disproof_H0b` (`¬ H0b_FlatMemoryEnergy obs0`, exact **`81.23×`** memory cliff `16 KiB -> 64 MiB`!)" ; "`cycle0_disproof_H0c` (`¬ H0c_SpatialInvariance obs0`, `|adj_inact - dist_inact| = 1,328 mC > 500 mC`)" ; "EC fan quantized on `3300 RPM` plateau so `H0d` held, yet die temperature lagged warmer on descent by `+1,101 mC > 1,000 mC` with nonzero signed Green's-theorem `(T_pkg, load_p)` area `-8,000 ≠ 0`" ; "**Die-Interior Static Thermal Anisotropy (`Core 5 = 86.5°C` vs `Core 6 = 76.0°C` -> `10.5°C` spatial gradient across 8 cores!)**" ; "per-step `dn - up = [+660, +3667, +1500, -1291] mC`"
- gloss: A C actuator (compute, a pointer-chasing memory walk, load ramps) was run while sampling RAPL energy counters, core temperatures and fan speed at 20 Hz. Pre-registered falsifiable hypotheses were stated as Lean propositions over the integer telemetry. Energy per operation is not flat in working-set size: it rises 81.23× from 16 KiB to 64 MiB. Idle cores heat unevenly (a 1.328 °C difference beyond tolerance; 10.5 °C spread across cores). The fan is quantised at 3300 RPM, so it shows no hysteresis. The die temperature does show load hysteresis (+1.1 °C warmer going down), quantified by the signed area of the (temperature, load) loop. "mC" means milli-degrees Celsius.
- evidence stated: measured on hardware; Lean verdict modules compiled.
- assessment: genuine but modest measurements on one machine. The Lean layer only certifies integer comparisons on recorded numbers. Calling it a "Green's-theorem area" is an accurate description of a shoelace formula. The value lies in the pre-registration discipline, not in the physics.
- check: not checked (raw data not in pack)
- where written: `EXP/track-s62-ceer-lean4-silicon-recursion/` (CEER_Cycle0_Verdict.lean, cycle_0_prereg.json)
- understood: yes

### R17  Granular silicon capture: six pillars (tier B)
- first / last: ck13
- verbatim: "`14.70×` `UX582HS` `psys` offset, `R²(psys,pkg)=0.6388`, `P_pkg_dark=4.239 W`, `100 Hz` RC timescale obstruction `eta=97.75%`, `76.75×` L1->L3 cliff, `28.8×` avalanche expansion, Green twice-areas `+2.2M` / `+155.98M`, ... PL1 flat-cap `0.258%` falsifying Kleiber while `3.702×` work & `3.699×` `pJ/op`, SI-2019 Landauer `1.136e12×` / `4.167e12×` / `2.95×` LLM density gain"
- gloss: An audit (AUDIT-164) recomputing headline numbers from a capture file. Platform power exceeds package power by 14.7×. The two power readings correlate only at R² = 0.64. Dark (unexplained) package power is 4.2 W. The memory-hierarchy energy cliff is 76.75×. Under a flat power cap, 3.7× more work costs 3.7× more pJ/op. Measured energy per operation is about 10^12 times the Landauer limit.
- evidence stated: zero-shared-code recomputation.
- assessment: measurements. "Falsifying Kleiber" (an allometric biology law) is a speculative analogy. The Landauer ratios are standard order-of-magnitude comparisons.
- check: not checked
- where written: `granular_silicon_capture.json` (`c70602ca...`), AUDIT-164.
- understood: partly

### R18  LoRA capacity: gauge-quotient degrees of freedom vs the Marchenko–Pastur spectral law (tier A)
- first / last: ck14 / ck15
- verbatim: "Raw params $P_{\mathrm{raw}}(r) = r(m+n)$; $GL_r(\mathbb{R})$ gauge $(B, A) \sim (BG, G^{-1}A)$ removes $r^2$ DOF $\implies D_{\mathrm{eff}}(r) = r(m+n-r)$ and $\eta_{\mathrm{alg}}(r) = D_{\mathrm{eff}}(r)/P_{\mathrm{raw}}(r) = 1 - \frac{r}{m+n}$" ; "$$r(\varphi) = m \cdot \frac{(1+\gamma)\varphi - 2\sqrt{\gamma}\sin\varphi - 2(1-\gamma)\arctan\!\left(\frac{1-\sqrt{\gamma}}{1+\sqrt{\gamma}}\tan\frac{\varphi}{2}\right)}{2\pi\gamma}, \quad C(r(\varphi)) = \frac{mn}{2\ln 2}\cdot\frac{\varphi - \sin\varphi\cos\varphi}{\pi}$$" ; "$$C(r) = \frac{1}{2\ln 2} \cdot P_{\mathrm{raw}}(r) \cdot \eta_{\mathrm{alg}}(r) \cdot \kappa(r)$$" ; "At $r \ll m$: $\kappa(r) \to \frac{(\sqrt{m}+\sqrt{n})^2}{m+n} = 1 + \frac{2\sqrt{mn}}{m+n} \in (1, 2]$ ... (e.g. `1.9428×` on `512 × 1024`...)" ; "At $r = 128$ (`512 × 1024`): $\kappa(128) \approx 1.47\times$ (`0.97` bpp vs algebraic Wilks `0.661` bpp)."
- gloss: An external blog defines the information capacity C(r) of a rank-r LoRA adapter W' = W + (α/r)BA (B is m×r, A is r×n) as the expected Eckart–Young gain (1/(2 ln 2))·E[Σ_{i≤r} σ_i(Z)²], with Z an m×n Gaussian matrix. The agent factors C(r) as raw parameter count × η_alg × κ. η_alg = 1 − r/(m+n) is the fraction of non-redundant parameters: rank-r matrices form a manifold of dimension r(m+n−r) because of the GL_r gauge. κ is an "order-statistic" excess: picking the top-r singular directions of noise captures more than D_eff/(2 ln 2). κ tends to 1 + 2√(mn)/(m+n) at small rank and equals exactly 1 at full rank (since E‖Z‖_F² = mn). The parametric (φ) formula gives r and C along the Marchenko–Pastur law with aspect ratio γ = m/n. Also stated: a Lean theorem that the prefix average of any non-increasing sequence is non-increasing, so bits per parameter fall with rank for any ordered spectrum, plus "(√m+√n)² > m+n" and κ ≤ 2 by AM–GM.
- evidence stated: pure-rational oracle `s78_engram_lora_siliquant_mdl.py`, 17/17 zero-axiom Lean theorems `LoraCapacityJointMdl.lean`, audit AUDIT-178 "100.0% of math ... confirmed sound".
- assessment: the blog's formulas are known (Eckart–Young, Marchenko–Pastur, Wilks). The D_eff × κ factorisation is a clean, correct reframing (routine to new). The Lean theorems are elementary.
- check: **tested**. (a) Low-rank bits per parameter (1/ln 2)(½ + √(mn)/(m+n)): 1.4014 for 512×1024 and 1.3211 for 1024×3584, matching. κ_low = 1.9428 (match). Full rank n/(2(m+n) ln 2) = 0.4809 (match). (b) Solving the MP parametric formula for r = 128 gives 0.9740 bits/param, Wilks 0.6612, κ = 1.473, matching. r(φ → π) = 512 = m (consistent). (c) Monte Carlo with 3 Gaussian 512×1024 SVDs: bits/param at r = 1, 8, 128, 512 equal 1.389, 1.330, 0.974, 0.481. This confirms the r = 128 figure and full rank, and shows the low-rank asymptote 1.40 is approached from below (blog Fig 3 slope "1.39" is consistent). Note: the agent quotes the 0.4809 "full-rank" value for γ = 1/2 only; for 1024×3584 it would be 0.561.
- where written: `EXP/track-s78-engram-lora-capacity-siliquant-mdl/`
- understood: yes

### R19  Joint (base bits-per-weight, LoRA rank) memory-allocation law and the Gemma rate-distortion fit (tier B)
- first / last: ck14 / ck15
- verbatim: "$\mathrm{KL}_{\mathrm{nats}}(b) = C \cdot 2^{-\alpha b}$ with $\alpha = 18821/10000 = 1.8821$, $C = 199517/5000 = 39.9034$ (`ZBG128` at `4.0 / 4.5 / 5.0 bpw`: `0.215755 / 0.112601 / 0.058527` nats, `< 0.2%` residual" ; "$\Delta r = \lfloor \frac{N_{\mathrm{base}} \Delta b}{b_{\mathrm{LoRA}} \sum_\ell (m_\ell + n_\ell)} \rfloor$ ... on `Qwen2.5-3B`, `BF16 (16 bpw) -> 4.5 bpw siliquant QuadSnake` frees `11.5 * 2.7745B = 31.91 Gbits = 3.99 GB` — enough for `r > 1,000` full-rank BF16 LoRA on an 8 GiB RTX 3080, while paying only `0.023154 / ln 2 = 0.033404` bits/token base quantization KL!" ; "exact dominance condition $\Delta C_{\mathrm{LoRA}}(\Delta r) > T \cdot \Delta K_{\mathrm{base}}(b_2, b_1)$"
- gloss: With a fixed memory budget, bits saved by quantising the base model can buy LoRA rank. It pays when the extra adapter capacity exceeds T (tokens) × the added KL per token. The KL-vs-bits curve for Gemma 3 4B is fitted as exponential decay in bits per weight b, with KL halving roughly every 0.53 bits.
- evidence stated: measured KL receipts plus an exact rational fit.
- assessment: the budget identity is routine. The dominance condition compares adapter "capacity in bits" with KL in bits per token times T. That is a heuristic MDL comparison, not a theorem about downstream quality. The fit uses 3 points and 2 parameters, so extrapolating to the "floor" b_floor is weak. "Full-rank" is wrong wording: r ≈ 1000 is below the layer dimension of 2048, so the adapter is not full rank. The floor b_floor is never stated numerically.
- check: **tested**. Fit residuals at 4.0, 4.5 and 5.0 bpw are +0.18%, −0.02% and +0.19%, so "< 0.2%" is confirmed. 11.5 × 2.7745e9 = 31.9 Gbit = 3.99 GB, and 0.023154/ln 2 = 0.03340, both correct. My own estimate of Σ(m+n) for Qwen2.5-3B (36 layers, d = 2048, ff = 11008, kv = 256) is about 1.87M, giving r ≈ 1066. "r > 1000" is consistent.
- where written: S78 track.
- understood: yes

### R20  Qwen2.5 / Gemma receipt numbers used in R19 (tier B, measurement)
- first / last: ck14
- verbatim: "`Qwen2.5-0.5B`: `24`L, `168` mats, `357,826,560` block wts; `4.5 bpw` `hA16_BlockH4_quad_lpt_real` Wiki KL `0.025955` (`Py 0.023575`)." ; "`Qwen2.5-1.5B` ... Wiki KL `0.022953` (`Py 0.014898`)." ; "`Qwen2.5-3B` ... Wiki KL **`0.023154`** (`Py 0.020494`)." ; "`EBG128:b560s16` at `4.499902 bpw` has `0.094284` Wiki / `0.039951` Py; `hZBG128:b560s16` `4.504050 bpw`: `0.071645` Wiki / `0.031101` Py"
- gloss: KL divergence (nats/token) against the full-precision model for 4.5-bpw quantisers. "Wiki" and "Py" are WikiText and Python evaluation texts.
- assessment: measurements, quoted from receipts. check: not checked. where: siliquant track-s72 / track-s30 receipts. understood: yes

### R21  Engram blog data quoted (tier C)
- first / last: ck14
- verbatim: "Fig 4 ... 24 layers (...72 adapted matrices, `rank 4`, `1.33M` params): **`3.29` bpp** at infinite steps (`2.85` bpp at 16k steps) — `2.53×` over `1.30` single-matrix theory!" ; "$\mathrm{bits}(T) = \mathrm{bits}_\infty \cdot \frac{T^c}{T^c + \tau^c}$" ; "Fig 8 ...`Engram (XS)`, `mlp[23]`, `22k` tokens, `6.8 KB` (`2.47` bits/tok)... predicted rank `3.45`, measured rank `4.26`."
- gloss: External data. Multi-layer adapters store about 2.5× more than single-matrix theory predicts ("super-additivity"), which is an unexplained anomaly worth noting.
- assessment: external measurement. check: not checked. understood: yes

### R22  Higher-order "epistemic mesh" tracks S84 / S87 / S89-style (tier C)
- first / last: ck16 / ck16
- verbatim: "`16/16` pinned certs, `120` edges, `560` triangles, `B_1 B_2 = 0`, `1,820` tetrahedra Bianchi `=0`, `40` $K_4$ locks, `4,368` 5-cells, `11` $K_5$ locks, `M_4 = P^T L_0 P`, `8|8` `53.33%/80.00%/92.31%/97.44%`" ; "Meta-Convergences A (Sylvester inertia 3-regime split ...), B (ambient lift orthogonality + `184/51` PPV + collinear oracle obstruction), C (3-wall mutual independence: carry + $\phi^2$ bracket + `CS-21` `600/401`), D (5-gate Directed CEER-Aletheia fixed point + `5/5` Borromean single-gate ablations)"
- gloss: The 16 tracks are treated as vertices of the complete graph K16, with simplicial counts C(16,k). The boundary identity B1·B2 = 0 holds automatically.
- assessment: bookkeeping dressed as topology. The counts are binomial coefficients and B1B2 = 0 is automatic. No scientific content beyond the labels.
- check: C(16,2..5) = 120, 560, 1820, 4368 (correct, trivially).
- where written: `EXP/track-s84-higher-order-k16-mesh/`, S87 atlas.
- understood: partly (the meta-convergence semantics are not given)

### R23  "Wave-6" roofline: ternary 27B model and a GPU-residency cliff (tier B)
- first / last: ck17
- verbatim: "Ternary `Bonsai 2.5 27B` (`1.76 bpw`, `5.93 GB` vs `53.8 GB` FP16, `9.0725x`...) ... (`C_gpu=6.5 GB, C_ram=31 GB, B_gpu=356.6 GB/s, B_ram=50 GB/s, B_ssd=6 GB/s`, exact residency cliff `b_crit = 325/171 = 1.9006 bpw`...)"
- gloss: A 27.36B-parameter model fits entirely in 6.5 GB of GPU memory only below 1.9006 bits per weight.
- assessment: routine arithmetic. check: 6.5e9·8/27.36e9 = 1.90058 = 325/171 (correct), and 53.8/5.93 = 9.0725 (correct). (Small inconsistency: 27.36B × 1.76/8 = 6.02 GB, not 5.93 GB, so the README's 1.76 bpw is approximate.) where: S94 track. understood: yes

### R24  S100 token-vocabulary-surgery and hand-off bounds (tier C)
- first / last: ck18
- verbatim: "Reserved protocol-token break-even turn threshold (`N * delta_tok > C_setup`) ... Householder isometry on appended embedding rows (`||H e||^2 = ||e||^2`) ... `Bonsai 2.5` (`5.93 GB`) vs `FP16` (`53.8 GB`) simultaneous dual-load feasibility on `64 GiB` (`5.93 + 53.8 < 64`!)"
- gloss: A plan for trivial inequalities. assessment: routine; a plan only, no result in pack. understood: yes

### R25  S109 GPU hypotheses: H9a confirmed, H9b, H9c, H9d falsified (tier A, measurement/negative)
- first / last: ck23 / ck24
- verbatim: "Ran `114` live RTX 3080 neural models (`+ 18` `PlateSeamRouter`s) ... **`H9a CONFIRMED`** (`z=+51.13/+160.40`, `0.00%` R2 decompressor, `13.95×` Probe-LM), **`H9b`/`H9c`/`H9d` `FALSIFIED`**." ; contract: "Continuous hypersphere residual $r \in S^{k-1}$ capped at $k \le 32$, `3 bpw` $\implies B_{\text{res}} \le 96$ bits/problem ... adversarial `<=50k`-param MLP residual-leak probe fail-closes with `CS21_RESIDUAL_LEAK` if $\ge 25\%$ above chance." ; H9d: "Dimensionless Bingham Yield-Number phase sweep $Y \in \{0, 1/4, 1/2, 3/4, 1\}$ ... `CONFIRMED` iff some $Y^* \in \{1/4, 1/2, 3/4\}$ strictly Pareto-dominates both $Y=0$ ... and $Y=1$"
- gloss: A pre-registered GPU study of "frozen core + converter" architectures. H9a (its exact content is not in the pack) is confirmed with huge z-scores. The hypersphere-residual channel (H9c) and the "TerraCore" Bingham yield-number sweep (H9d, a geophysics metaphor for a gating parameter) are falsified.
- evidence stated: measured on GPU, Zone-B receipts.
- assessment: honest negative results. H9a's z = +160 suggests a near-deterministic effect. Its definition is not in the pack.
- check: not checked. where: `track-s109-minimal-medium-terracore/REPORT_S109_GPU_EVAL.md`. understood: partly

### R26  S110: "Cayley2x2" variant ranks first, "Geosphere_Full" falsified (tier A, measurement)
- first / last: ck24
- verbatim: "**`H10a_Shell1_Cayley2x2` (`2.3033 ± 0.0266 BPB`) is `#1` overall (`-3.94%, z=+3.82, p_Holm=0.000262`)**, beating all `4/4` `N0` baselines while preserving Beltrami `[C,K]=0`, whereas **`H10b_Geosphere_Full` (`2.6976 BPB`) was `FALSIFIED`** (`0/4` LOSO shells clear primary BPB)." ; "`R=6` `6.62` cured by variable-depth ACT `r ∈ {1..4}` -> `2.94 BPB`, eager `+15.55%` step overhead" ; "`+37,632` params = `0.25%`"
- gloss: On 42 RTX 3080 runs, a small 2×2 Cayley-parametrised (orthogonal) block added to the transformer cut bits-per-byte by 3.9% (Holm-corrected p = 0.00026) at +0.25% parameters. The kitchen-sink "Geosphere" model lost. Six-fold recursion diverged (6.62 BPB) unless adaptive depth was used.
- assessment: a measurement worth following up. It is a small-scale experiment (BPB 2.3 implies a tiny model or short training). check: not checked. where: `track-s110-geosphere-net-gpu/REPORT_S110_GPU_EVAL.md`. understood: partly (the architecture is not described)

### R27  S111 H11b falsified (3/5 criteria) (tier A, negative)
- first / last: ck25
- verbatim: "**Stage 2 `H11b` (HONEST `FALSIFIED` `3/5` pass, `2/5` fail):** Passed `8.96–9.11×` speedup vs `5`-step `6`-layer `Online-SGD-LoRA`, `0` vs `24` anchor regressions vs `No-Gate`, matched accuracy vs LoRA ...; failed `>= +5 pp` vs `TTT-Linear` on unseen `T5..T10` (`11.68%` vs `11.80%`) and co-resident single-process VRAM cut (`-24.9%..-25.7%`)"
- gloss: A live-adaptation shell is about 9× faster than online LoRA and causes no regressions. It does not beat a TTT-Linear baseline by 5 points (it is slightly worse, 11.68% vs 11.80%), and the VRAM target is missed.
- assessment: honest negative. check: not checked. where: `mlos_zone_b_s111_h11b.json`. understood: yes

### R28  Weft 16-byte holonomy checkpoint and rollback (tier B)
- first / last: ck25
- verbatim: "(`0.0` bit-exact drift, `12,582,912×` spinor / `16,384×` full-12L state rollback compression at `T=8192` vs `12L, d=512` FP16 KV cache)" ; "Exact `16 B` $\Pi_{t_0}$ pack/rollback `0.0` drift + `12L` KV savings (`T=512/2048/8192`: `12/48/192 MiB`)" ; "`pre_rollback_u_drift = 0.411955 -> 0.0`"
- gloss: A recurrent "spinor" state of 16 bytes can be checkpointed and restored exactly. Its size is compared with a 12-layer, d = 512, FP16 KV cache: 2·12·T·512·2 bytes.
- assessment: the arithmetic is right, but the comparison is apples to oranges: a 16-byte recurrent state is not a substitute for a KV cache unless the model is recurrent. "Compression" is a misleading word.
- check: 2·12·8192·512·2 B = 201,326,592 B = 192 MiB, and /16 = 12,582,912 (correct). T = 512 gives 12 MiB and 2048 gives 48 MiB (correct).
- where written: `track-s111-weft-geosphere-fusion/spec8_lean_bridge/`; planned `weft/runtime/holonomy_rollback/`.
- understood: partly ("Spec8 Woodbury" is not explained)

### R29  Lean 4.36 tactic axiom leakage (tier B, tooling fact)
- first / last: ck14 / ck25
- verbatim: "remember `omega` can introduce `propext`/`Quot.sound` in some goals" ; "**Lean 4.36.0 `by grind` & `∧` inside `omega` pull in `Classical.choice`:** Confirmed live (`#print axioms`)."
- gloss: In this Lean version, closing conjunctions with omega, or using grind, makes the proof depend on the axiom of choice. The workaround is anonymous-constructor ⟨by omega, by omega⟩ or decide.
- assessment: useful practical observation, plausibly correct (the decision procedures use classical lemmas). check: not checked. understood: yes

### R30  External Lean repositories audited: unproven axioms and "sorry" (tier B, refutation of external claims)
- first / last: ck26
- verbatim: "**`8` unproven custom `axiom` declarations** (`inadmissible_empty_criterion`, `indicator_factorization`, `T_min_is_period`, `T_min_eq_lcm`, `exponent_blindness`, `C_factor_prime_product`, `specialization_unitary`, `specialization_primorial`)." ; "**`7` literal `sorry` proofs** on all 7 general bridge theorems (only 3 concrete instances proved)." ; "(`15/15` closed 0-variable scalar `rfl`/`norm_num`; `0` Cartan matrices, `0` cohomology, `0` mock modular forms)" ; "`WerracleProof.lean` ... **`GENUINE_UNIVERSAL_MATHLIB`**"
- gloss: An external user's Lean files claiming a "general divisor theorem" and an "umbral moonshine" result are, respectively, axiom-backed and sorry-backed, and closed scalar arithmetic only. One file is genuine.
- assessment: a valid refutation-type audit (ruling "W16-OBS-2 CONFIRMED"). Own clean-room package: "`18 / 18` theorems ... `13/18` zero axioms" on a Fin 9 sub-ideal, Q16.16 int64 non-overflow for |z| ≤ 2, and an A_8^3 glue code ("`27`-element glue code") vs [16,11,4].
- check: not checked. where: `EXP/track-s135-pcworm-lean-and-memory-audit/`. understood: yes

### R31  Compact-model "Pareto spectrum" (tier C)
- first / last: ck26
- verbatim: "`24 B` FNS -> `8.55 MiB`/`~8.80 MiB` `HoloSphere-V3` (`15.23M`, `Apache-2.0`) -> `125M` `NuNER` (`EMNLP 2024`, `MIT`, `56×` smaller than `7B` UniversalNER, matching F1 `58.75±0.93` vs `57.89±4.34` at `k=8~16`, `70.30±0.35` vs `71.02±1.53` at `k=64~128`)"
- gloss: A table placing three systems by size; metaphors quarantined as unverified. assessment: literature summary. check: 7B/125M = 56 (correct). understood: yes

### R32  S150 five-arm ablation winner (tier B)
- first / last: ck27
- verbatim: "Honest Law-4 `S150-G4` winner selection (`Arm_A_plus` overall winner — sole arm passing both `S150-G2` and `S150-G5` — plus `Arm_C_plus` co-winner on repair efficiency & label-stripped operator transferability -> `HYBRID_A_PLUS_C_PLUS_WITH_R2_SEAT0_TARGET_RULE`)"
- gloss: In a multi-agent "Socratic seminar" ablation, arm A+ passed two gates and arm C+ was best on repair efficiency. The arm definitions are not in the pack.
- assessment: a measurement with no numbers. check: not checked. understood: partly

### R33  H20 multimodal interposition study: Holm survivors and lag "holonomies" (tier B)
- first / last: ck28 / ck30
- verbatim: "live-recomputes ALL `21` pair-level Holm p-values ... `n_pairs_surviving_both_nulls_holm_001 == 5`, AND live-recomputes ALL `35` Čech $H^1$ lag holonomies (`h_ijk = lag(a,b) + lag(b,c) + lag(c,a)`), `cech_h1_triples_count == 35`, `cech_h1_nonzero_holonomy_count == 35`, `cech_h1_mean_abs_lag_holonomy_s == 18.9143`" ; "`89` distinct `(RPM1, RPM2)` pairs observed in memory (`8` certified exact-$\mathbb{Q}$ CRT exemplar witnesses embedded and verified in-repo)" ; "`passive_zero_output_enforced` is a hashed capture-policy self-attestation (not an ML model-output invariance claim)"
- gloss: There are 7 sensor channels and 21 pairs. 5 pairs show coupling that survives two surrogate-data nulls (circular shift and IAAFT, iterative amplitude-adjusted Fourier transform surrogates) after Holm correction at 0.01. For every triple of channels, the best-fit lags fail to add up around the triangle, with a mean mismatch of 18.9 s. In words: pairwise lag estimates are not mutually consistent. Calling this a "Čech H¹ holonomy" is a fancy name for a cocycle-consistency check. The CRT witnesses relate two fan RPM values.
- assessment: an honest audit (the agent forced a recomputation from raw pair data and narrowed over-broad wording). The scientific conclusion that 35/35 triples are inconsistent mainly says the lags are noisy or ill-defined.
- check: C(7,2) = 21 and C(7,3) = 35 (consistent).
- where written: `studies/multimodal_historical_interposition/verify_multimodal_interposition.py` (repository aletheia, PR #124).
- understood: mostly

### R34  Engineering facts recorded (tier C)
- verbatim: "`test_11` `c_edge` float-addition rounding (`0.5 + 1e-6 - 0.5 > 1e-6`)" (ck29) ; "ALWAYS format `val.bit_length()` so `10**5000` never leaks Python's 4,300-digit `ValueError`" (ck2) ; "`aletheia mutate` with `PYTHONPATH` pointing to unmutated repo causes `0/19` kills" (ck15) ; "Total tokens: **`303,415`** ... **`0/20,480`** tokens ... are affected (`0` rows superseded)" (ck4)
- gloss: Floating-point boundary pitfalls, Python's big-int string limit, a mutation-testing false-pass trap, and a tokenizer change that affected no committed SmolLM2 rows. assessment: routine. understood: yes

### R35  "Solenoidal magnetic field" framing of the swarm (tier C, speculative)
- first / last: ck2
- verbatim: "Retrospective recursion is framed under Aletheia Law 5 (zero metaphor smuggling) as an **unbounded omni-directional solenoidal magnetic-field superposition** ($\mathbf{B} = \sum_i \mathbf{B}_i$, $\nabla \cdot \mathbf{B} = 0$, $\nabla \times \mathbf{B} = \mathbf{J}$) across ALL active domains"
- gloss: An organisational metaphor taken from the PI: every project is one field "vector", none is the hub. assessment: speculative analogy with no mathematical content. (It self-contradicts "zero metaphor smuggling".) understood: yes

## Negative results and retractions
- "`1` `FALSIFIED` (`1/280 = 0.36%`, `AUDIT-001`)" (ck1).
- "`+187 mdB` `attn_k` / `+7.03%` KL regression (`H11` falsified!)" (ck3).
- "honestly proves bulk interior Steiner bleed persists on `E5` `(3,1,1,1/100,0^4)` (`9801/20000`...)" (ck3).
- "**R1 `PARTIAL/FRAGILE` Release (`#1169`):** Only 2 Zone-B public-API defects in `e8had_anisotropy_oracle.py`" (ck3).
- "`G8-P2/P3/P4: PENDING`" and "`externally_cryptographically_precommitted_via_board_1155["G8-P1"] = false`" (ck4).
- "Mozart golden-section bar-count refutation `K.282/283/332/576 I` defects `-99,-1871,-2801,+1124`, `>2%` deviation"; "`integer_opn_conjecture_remains_open: true`" (ck8).
- "`cycle0_disproof_H0b` ... `cycle0_disproof_H0c` ..." (ck12).
- "PL1 flat-cap `0.258%` falsifying Kleiber" (ck13).
- "**`AUDIT-148` ...:** Clean-room audit of `Track S48` -> **`PARTIAL/FRAGILE`**" (ck12).
- "**`H9b`/`H9c`/`H9d` `FALSIFIED`**" (ck24).
- "**`H10b_Geosphere_Full` (`2.6976 BPB`) was `FALSIFIED`** (`0/4` LOSO shells clear primary BPB)" (ck24).
- "**Stage 2 `H11b` (HONEST `FALSIFIED` `3/5` pass, `2/5` fail)**" (ck25).
- "Exact `W16-OBS-2 = CONFIRMED` ruling across all `15` audited ... Lean files" (ck26), a refutation of external claims.
- "Removed synthetic `live_lean_verified = True` fabrication in `verify_s150_lean_theorems.py:validate_certificate`" (ck30). A self-retraction of a faked verification flag, which is important for trust in earlier S150 receipts.
- "`aletheia mutate` with `PYTHONPATH` pointing to unmutated repo causes `0/19` kills" (ck15). Earlier mutation receipts run this way would be vacuous.

## Threads that stop
- Erlang "Non-Churn" before/after comparison: "exact Erlang Non-Churn (`AUDIT-110R`) before/after comparison!" and "Erlang Simpson confound" (ck1). No numbers are ever given.
- S21a: "**IN-PROGRESS — `Track S21a`** ... background task `task-749` is currently running" (ck3). Results are listed but freezing or audit is never reported.
- S20b R2 fixes S20B-BUG-01/02 (ck3): "UNRESOLVED". Never closed in the pack.
- Gate-8 "`G8-P2/P3/P4: PENDING`" (ck4). Never scored.
- S50 zero-ΔW operator (ck10): plan and pillars only; no frozen result.
- S62 Cycle 1/2: "Inspect live Cycle 1 integer telemetry honestly -> synthesize & compile `CEERSiliconCerts/CEER_Cycle1_Verdict.lean`" and "Schur complement dark-mode thermal-vs-electrical variance reduction $\eta_{\text{with RAPL}} < \eta_{\text{without RAPL}}$" (ck12). Cycle 1/2 results never appear in this agent's record. Agent 2's AUDIT-162 says the 3-cycle chain was completed (36 theorems, `schur_strict_variance_reduction`), but the actual Cycle 1/2 measured numbers are lost from both records.
- Joint (bpw, rank) floor: "the exact lower-bitrate floor where base KL blowup ... overwhelms extra LoRA rank" (ck14). No b_floor or T* value is ever stated.
- AUDIT-187 on S87 (ck16): plan only.
- S94 Wave-6 convergence (ck17): Lean file compiled; the oracle and verifier outcome is not reported.
- S100 tokenpage hand-off (ck18): plan only.
- S111 backbone amendment: "propose a clean preregistered amendment (testing `Weft` live adaptation atop **`Cayley2x2`**...)" (ck24). No outcome.
- "`Project HoloSphere` (`Track S114`, `0 B`-spill fused `sm_86` $SU(2)$ holonomy scan) is next on the GPU" (ck24). Never reported.
- S150 Lean live check: "run cold `Lean 4.36.0` `--live-lean` ... -> **`PASS`** (`36/36` theorems...)" (ck30). Pending at end of record.

## Open questions the agent posed
- "check `AUDIT-006R` in `rulings.json`: `twoloop-stack F4` rated `SEAM-06` `warp#15` `N0`, and `F5` rated Check 4 `N0`, so check if `AUDIT-006R` being labeled `N1` matches" (ck5).
- "need to confirm in lines `801–1478` whether the actual PyTorch `WeftGeosphereModel` Core is ALSO a plain SwiGLU Transformer" (ck24); also "its `exact_control_monolithic_params()` only checks param parity, NOT training/inference FLOP or wall-clock parity!"
- "If any live `Lean 4.36.0` R11 escape compiles `rc=0` and passes S92's Lean scanner ... report it transparently" (ck19).

## Cross-thread links the agent noticed
- "**`Block-H2 == WHT_8` Exact Infinite-Lattice Identity:** ... $\in W(E_8)$" links the cheap quantiser transform to the E8 Weyl group, reused in S48 "`Block-H2` `78 <= 127` vs `WHT_8` `156 > 127`".
- S20b lattice geometry to measured siliquant results: "explaining `3949/4123` (`95.78%`) of Llama's `10.27% -> 0.69%` `+K10` collapse".
- "Wave-4 Epistemic Lattice — Engram LoRA Bit-Capacity ... $\times$ `Track S34` Greene MDL ... $\times$ `siliquant` Joint `(bpw, rank)` Bit-Allocation Law" (ck14).
- Mozart differences ↔ Frobenius in F2[x] ↔ Euclid–Euler (S40, ck8); Eisenstein-series bridge and "trefoil colored Jones $SU(2)_k$ bridge" (ck9, named only).
- S110 winner to S111: "Attach Shell-2 ... onto **`S110` `#1` `Cayley2x2`** ... AND/OR **`HoloSphere` fused `SU(2)` holonomy backbone**" (ck24).

---

# AGENT 2: torus-content

## Agent summary
- Role: first, a "cross-track bridge hunter" over the swarm's mathematical content (four "seams" plus a missed-portals ledger). Later, a builder of pure-number-theory and analysis tracks (perfect numbers and quasi-modular forms; a Tao-paper quintet; resurgence and quantum modularity), a clean-room auditor (S55, S57, S62), a GPU and hardware track builder (S65, S95), and a PR hardener.
- Date range: 2026-11-22T20:00Z to 2026-11-26T18:08Z. Checkpoints: 21.
- Research threads:
  1. Torus "seams": rank-1 inertia law, rounding envelopes, cycle space vs DAG grounding, E8/Hamming/Hadamard serendipity (ck1).
  2. Siliquant Leech-shaping rate fix and neuron-homology statistics (ck2).
  3. Perfect numbers ↔ E2/E4 quasi-modular forms ↔ aliquot drivers (ck5).
  4. Tao 2025–26 exact-operator quintet S29 (ck6 to ck9).
  5. Resurgence, Borel transforms and Zagier's strange function (ck7).
  6. Lean kernel-certificate audits (S57, S62) and Lean scanner escapes (ck13 to ck15).
  7. Hardware energy (S65) and the specialist-model foundry (S95) (ck14 to ck18).
  8. Pre-registration honesty in S107 and the S142 Khipu study (ck19 to ck20).

## Results ledger

### C-R01  SEAM-1: rank-1 symmetric update and inertia transition (tier B)
- first / last: ck1 / ck1
- verbatim: "($M(\delta) = M - \delta b b^\top$, $h = b^\top M^+ b$, $\gamma = 1 - \delta h$, bordered Haynsworth–Sylvester congruence verified by dual Bunch–Kaufman $P M P^\top = L D L^\top$ + independent Faddeev–LeVerrier/Descartes/Cayley–Hamilton oracles) unifying `S18` graph $G_5$ non-bridge cut (`h=2/3, gamma=1/3, [4,0,1]`, $\Delta R_{\text{eff}} = 1/3$ exact match), bridge disconnection (`h=1, gamma=0, [3,0,2]`), over-subtract flip (`delta=2, gamma=-1/3, [3,1,1]`) ... `warp#15/#17` stacked adapters $a_1=(1,1,0), a_2=(0,1,1)$ across $s=4$ (`gamma=3/8`...), $s=3$ (`gamma=0, [2,0,1]`), $s=5/2$ (`gamma=-3/5, [2,1,0], v^T M v = -24/25`) ... ($\Delta h_1^{(2)} = 2/3$ coupled vs `0` orthogonal!)"
- gloss: Subtracting δ·bbᵀ from a symmetric matrix M changes its inertia (counts of positive, negative and zero eigenvalues, written [p, n, z]) according to the sign of γ = 1 − δ bᵀM⁺b (M⁺ is the pseudo-inverse). γ > 0 keeps the inertia, γ = 0 adds a zero eigenvalue, and γ < 0 turns one eigenvalue negative. Applied to graph Laplacians (cutting an edge: h is the edge's effective resistance, and a bridge has h = 1), to inertia of stacked adapters, and to adapter-to-adapter coupling (a line-outage distribution-factor analogue).
- evidence stated: `torus_content_oracle.py`, dual LDLᵀ and characteristic-polynomial cross-checks.
- assessment: known (matrix determinant lemma, Haynsworth inertia additivity, Rayleigh monotonicity). The unification across fields is a fair teaching observation, not new. The concrete numbers belong to internal examples that cannot be checked here.
- check: not checked (G5 and M are not given in the pack)
- where written: `torus_content_certificate.json`, `TORUS_CONTENT_REPORT.md`.
- understood: yes (principle); partly (instances)

### C-R02  SEAM-2: rounding envelopes, and nearest rounding breaking multi-hop budgets (tier B)
- first / last: ck1
- verbatim: "prove exact rational monotonicity & zero-overshoot certificate composition across chained rounding hops (and prove why nearest-thousandth rounding breaks multi-hop budget conservation with minimal exact counterexample)!"
- gloss: Directed (round-down) rounding composes safely across steps; round-to-nearest can overshoot a budget after several hops.
- assessment: known. The specific counterexample found is not recorded anywhere in the pack (lost). understood: yes. check: not checked

### C-R03  SEAM-3: cycle rank is not directed cyclicity; falsified metaphor F1 (tier B)
- first / last: ck1
- verbatim: "`D_4` diamond DAG $\beta_1=1$ with nonzero Kirchhoff flow `[1,1,-1,-1]` yet strictly grounded $\phi=[0,1,1,2]$ — **Falsified Metaphor `F1`**; coboundary control $q=0$; `C_3` directed cycle Farkas witness `[1,1,1]`; ... 6-node 4-bank clean flush DAG $\beta_1=2$ grounded vs un-flushed `jacobi_feedback` back-edge `4->3` positive Farkas cycle"
- gloss: A graph whose underlying undirected graph has a cycle (first Betti number β₁ ≥ 1, so a nonzero circulation exists) can still be a DAG with a consistent "height" potential φ. The real obstruction to grounding is a directed cycle, certified by a positive Farkas vector. The metaphor "any cycle means self-reinforcing loops" is wrong.
- assessment: correct, known (Farkas / DAG topological order). A good negative.
- check: diamond 0→1, 0→2, 1→3, 2→3 with flow [1,1,−1,−1] is a circulation; φ = [0,1,1,2] is a valid topological height (checked by hand).
- where written: torus_content report.
- understood: yes

### C-R04  SEAM-4: E8 / Hamming / Hadamard / theta-series serendipity, plus speedups (tier B)
- first / last: ck1
- verbatim: "`S2` Alpoge–Deligne Lemma 3 unitary character kernel ($H_8^2 = 8 I_8$), `S16` `gfq-codes` MacWilliams/Krawtchouk on self-dual Hamming $\mathcal{H}_8 [8,4,4]$ (`[1,0,0,0,14,0,0,0,1]`), `S15`/`S15c` Construction-A theta series $W_{\mathcal{H}_8}(\theta_3(2\tau),\theta_2(2\tau))$ matching Jacobi's $S_{E_8}(2m) = 240\sigma_3(m)$ across all `17/17` shells $m=0..16$, 4-fold `E_8^4` ball counts `[1, 961, 355201, 61898881, 4920068161]`, ... `S14` `HAWK` vs Construction-A parity-sublattice Bareiss covolume theorem (`k=1 -> det=128, Gram=16384`; `k=4 -> det=16, Gram=256, scaled E_8=1`; non-self-dual `[8,4,3]` control $\lambda_1^2 = 3/2 < 2$), ... exact rational Amdahl dequant speedup **`1830/1249`** ($\approx 1.4652\times$ from `70%` Stage-1 × `1.83×` `guide_a`), and zero-unpack Stage-2 Frobenius shell-radius cap (`3/8` for `88b`, `391/128` for `136b` at $s_g=1/16$...)"
- gloss: E8 arises from the [8,4,4] Hamming code by Construction A. Its weight enumerator [1,0,0,0,14,0,0,0,1] fed into Jacobi theta functions gives E8's theta series 1+240Σσ₃(m)q^m. Ball counts of E8⁴ (32-dimensional) are cumulative coefficients of θ_{E8}⁴. A WHT-based GEMV gives a 4096× reduction, and Amdahl's law with 70% of time sped up 1.83× gives 1830/1249.
- assessment: textbook lattice and coding facts, recomputed. The Amdahl number is routine.
- check: **tested**. Cumulative coefficients of θ_{E8}⁴ to q⁴ give [1, 961, 355201, 61898881, 4920068161], an exact match. 1/(3/10 + (7/10)/(183/100)) = 1830/1249 (correct).
- where written: torus_content oracle/report.
- understood: yes (the "HAWK" covolume example only partly)

### C-R05  Pillar 5: Volkersen transfer matrix vs falsified metaphor F3 (transient growth) (tier B)
- first / last: ck1
- verbatim: "Exact `S18` Volkersen $SL(2,\mathbb{Q})$ transfer matrix ($\det=1$, peak `11/28`, `0` tridiagonal residual) contrasted against **Falsified Metaphor `F3`** (`R8` `AUDIT-072R` lower-triangular $T_{J0}$ with all eigenvalues `3/4 < 1` yet $\operatorname{In}(I - T^\top T) = (2,1,0)$ and `27/8` $t=1$, `203541903/8388608` $\approx 24.264\times$ $t=6$ overshoot)"
- gloss: A shear-lag transfer matrix has determinant 1. In contrast, a non-normal 3×3 iteration matrix with spectral radius 3/4 < 1 still amplifies some vectors (I − TᵀT is not positive definite, inertia (2,1,0)), reaching 24× growth at step 6. "Eigenvalues below 1 means contraction" is falsified.
- assessment: known (non-normal transient growth). A correct negative.
- check: not checked (T is not given). The denominator 8388608 = 2^23 is consistent with dyadic entries, but nothing more can be verified.
- where written: torus_content report.
- understood: yes

### C-R06  Missed-portals ledger: 18 entries (tier C, content lost)
- first / last: ck1
- verbatim: "`certify_missed_portal_entry` certifying all **`18` Missed-Portals & Unfinished-Gems** (`MP-01..MP-18`: `15` `LIVE_PORTAL`, `2` `FALSIFIED_OR_CLOSED`, `1` `BLOCKED_EXTERNAL`; `4 N0`, `13 N1`, `1 N2`)" ; "`MP-08` `point-charges#22` is honestly tagged as an upstream candidate `N2` claim awaiting independent check"
- gloss: A catalogue of unfollowed leads. Only counts and one id survive in this pack.
- assessment: bookkeeping. The ledger itself is the valuable artifact and should be recovered from `TORUS_CONTENT_REPORT.md`. understood: yes (the contents are not available)

### C-R07  Bug and root-cause findings (tier B)
- first / last: ck1
- verbatim: "**Root cause:** Zeroed `A[k][i]` inside the `for i` Schur-update loop before subsequent rows `i2 > i` read `A[k][j]`." ; "**Root cause:** In $C + 2\mathbb{Z}^8$, $(2k)^2 = 4k^2$ maps $E_8$ norm$^2 = 2m$ to degree $4m$ (not $8m$), and $W_{E_8^4}(2) = 1 + 960 + 4(2160) + 6(240^2) = 355{,}201$ (not `297,601`)."
- gloss: A Bunch–Kaufman LDLᵀ implementation bug, and a corrected E8⁴ ball count.
- check: 1 + 960 + 8640 + 345600 = 355,201, matching my theta computation (C-R04). understood: yes

### C-R08  Siliquant Leech-shaping rate: whole scale groups give 4.40625 bpw (tier B)
- first / last: ck2
- verbatim: "Charge whole 128-value scale groups (`ceil(n/128) = 8` slots for `16x64`) instead of prorating `7.5` slots -> exact in-place rate **`4512 / 1024 = 4.40625 bpw`** (`4576 / 1024 = 4.46875 bpw` with 64-bit bitmap, unchanged)." ; "`Fraction(16*kept + 28*(rest//8) + 16*scale_slots, n_total)`"
- gloss: For a 16×64 block (1024 weights), "kept" outliers cost 16 bits each, the rest cost 28 bits per group of 8 (3.5 bits/weight, a lattice code), and each 16-bit scale covers 128 values. Solving 16k + 3.5(1024 − k) + 128 = 4512 gives k = 64 kept outliers. The earlier 4.398 figure undercharged half a scale slot.
- assessment: a correct, routine accounting fix that matters for honesty of rate claims.
- check: 4512/1024 = 4.40625. The prorated 7.5 slots give 4504/1024 = 4.3984 (the old figure), and +64 bitmap bits give 4576 (consistent).
- where written: `studies/expedition-lattice-spectral-symbiosis/siliquant_leech_shaping_r2.py` and certificate (siliquant PR #24 R2).
- understood: yes

### C-R09  Hypergeometric support bounds in the neuron-homology null (tier C)
- verbatim: "Reject `observed_hits` outside `[max(0, k_draw + total_targets - n_pop), min(k_draw, total_targets)]`" ; "Line 178 previously tested `permutation_null_enrichment_exact([1], 1, 1, 0)` as a valid edge case, which was actually an impossible observation"
- gloss: The standard hypergeometric support; a test was asserting an impossible count. assessment: routine fix. understood: yes. where: `studies/expedition-neuron-homology-unlock/neuron_homology_exact.py`.

### C-R10  Five "ratchet clauses" for automated improvement loops (tier C, process)
- first / last: ck3
- verbatim: "immutable Ring-0 harness lock, float-free hash-chained receipts, AST-identity unchanged-baseline rejection, pre-adaptation Goodhart latch with blind portal re-entry, fixed-compute `CS-08` survival cap (enforced in `aletheia/ratchet.py:4-8,29-170`)"
- assessment: anti-Goodhart process rules; no science. understood: yes

### C-R11  Round-4 audit fixes: rational metric on H¹, De Morgan transversal involution, PDE witness (tier C)
- first / last: ck4
- verbatim: "verify `Phi(L ⦷ 1) == 0`, `Phi(L ⦷ delta_S) == 0` on an interior coboundary, `Phi(L ⦷ chi) > 0` for all tested non-trivial relative classes `[chi] != 0` ... (proving pseudometric on $Z^1$ descending to a positive-definite metric on $H^1$ on tested graphs" ; "Verify $\operatorname{Tr}(\operatorname{Tr}(M)) = M$ on BOTH `m_braf` AND a 2nd distinct 3-edge 4-vertex hypergraph" ; "(`coeff_z2 = -12 + 12 == 0`, `coeff_tau = 24 - 24 == 0`)"
- gloss: Refereeing changes that narrow claims to what is actually tested. Tr is the hypergraph transversal (Berge duality: the transversal of the transversal of a simple hypergraph is itself).
- assessment: known mathematics; correct narrowing of over-claims. understood: partly (Φ and ⦷ are not defined)

### C-R12  Perfect numbers ↔ quasi-modular forms: the "perfect-defect operator law" (tier A)
- first / last: ck5 / ck5
- verbatim: "Verifies $12\theta E_2 = E_2^2 - E_4$, $3\theta E_4 = E_2 E_4 - E_6$, $2\theta E_6 = E_2 E_6 - E_4^2$, $E_4^2 = E_8$, Ramanujan's $5\sigma_3(n) + (1-6n)\sigma_1(n) = 12\sum \sigma_1(k)\sigma_1(n-k)$, the **exact perfect-defect operator law** $5\sigma_3(n) - 2n(6n-1) - 12\sum \sigma_1(k)\sigma_1(n-k) = (6n-1)\delta_{\mathrm{perf}}(n)$ (zero iff $n$ is perfect; witnesses at $n \in \{1, 6, 10, 12, 28\}$ tying $n=6 \mapsto r_{E_8}(6)=60{,}480$ and $n=28 \mapsto r_{E_8}(28)=6{,}026{,}880$)" ; "Leech $\Theta_{\Lambda_{24}} = E_4^3 - 720\Delta = (7E_4^3+5E_6^2)/12$ (`[1, 0, 196560, 16773120, 398034000]`)"
- gloss: θ = q d/dq. The first lines are Ramanujan's differential equations for Eisenstein series. Substituting Ramanujan's convolution identity shows that the left side equals (6n−1)(σ(n) − 2n). So δ_perf(n) = σ(n) − 2n, which vanishes exactly for perfect n. r_{E8}(n) = 240σ₃(n) counts E8 vectors of norm 2n.
- evidence stated: `perfect_quasi_modular_oracle.py`.
- assessment: correct, but a routine one-line consequence of Ramanujan's identity. The "operator law" just rewrites σ(n) − 2n. Calling the r_{E8} values a "tie" to perfect numbers is numerology-flavoured.
- check: **tested**. The identity holds for all n = 1..79, with δ_perf = σ(n) − 2n. r_{E8}(6) = 60480 and r_{E8}(28) = 6,026,880 (correct). Leech coefficients via (7E₄³+5E₆²)/12 give [1, 0, 196560, 16773120, 398034000] (correct).
- where written: `PERFECT_QUASI_MODULAR_REPORT.md` and oracle (track dir not named).
- understood: yes

### C-R13  Lucas–Lehmer certificates and the aliquot 276 trajectory, with a prime-power driver classification (tier B)
- first / last: ck5
- verbatim: "Pure-$\mathbb{Z}$ Lucas–Lehmer certificates for the first `12` Mersenne primes up to $M_{127}$ ... `5` composite prime-exponent Mersenne counterexamples ($M_{11}, M_{23}, M_{29}, M_{37}, M_{67}$ Cole 1903)" ; "exact 26-term `276` trajectory (`a_0=276 .. a_25=465780`: hits driver `24` at `k=2`, downdriver `2` at `k=5..7`, then locks onto **even-perfect driver `28` for 18 consecutive steps `k=8..25`** with exact persistence identity $s(28m)=28(2\sigma_1(m)-m)$" ; "$v = p^e$ ($e \ge 2$) impossible by parity ($e$ even) or $p^3 - 4p - 3 = (p-3)(p^2+3p+5)+12 \ge 12 > 0$ ($e \ge 3$ odd); $v = p$ forces $p = k \cdot 2^{a-1} - 1$ with $k \in \{1,2,3,4\}$, giving $k=1 \implies d=24$ uniquely, $k=2,3$ impossible ($\gcd \mid 1$), $k=4 \implies$ even perfect numbers." ; "$I(276) = 56/23$"
- gloss: s(n) = σ(n) − n is the aliquot map. A "driver" d = 2^a·v is a factor that, once present with suitable gcd conditions, tends to persist. Lehmer's sequence starting at 276 picks up the driver 28 = 2²·7 from step 8 to step 25. The persistence identity s(28m) = 28(2σ(m) − m) holds when gcd(m, 14) = 1. The classification says the prime-power drivers with this "k ≤ 4" property are 2, 24 and even perfect numbers, which is the known Guy–Selfridge list. I(n) = σ(n)/n is the abundancy index.
- assessment: known results (Guy–Selfridge drivers, Lucas–Lehmer, Cole). Correctly recomputed. The algebraic proof sketch is plausible. The identity (p−3)(p²+3p+5)+12 = p³−4p−3 holds when expanded.
- check: **tested**. Aliquot iteration from 276: a₂₅ = 465780, and for every k = 8..25, 28 | a_k with 4 ∥ a_k (driver 28 present). I(276) = 56/23 (correct).
- where written: same report.
- understood: yes

### C-R14  Tao exact-operator quintet S29 (tier B)
- first / last: ck6 / ck9
- verbatim: "Exact 11-row conditional-copy Shannon certificate for **`11/6`** (`6 H(X-Y) <= 4 H(X) + 4 H(Y) + 3 H(X+Y)`) holds with **`cl_Z == cl_Q`** (every abelian group), whereas exact 6-row conditional-copy Shannon certificate for **`7/4`** (`4 H(X-Y) <= 2 H(X) + 2 H(Y) + 2 H(X+Y) + 1 H(X+2Y)`) has **`cl_Z != cl_Q`** and **`cl_{Z[1/2]} == cl_Q`**" ; "$D(\{0,1,\infty\}; a/b) = \min\{D \ge 0 : \max(|a|, |b|) \le 2^D\}$ (so `{-1,2,3,-2,3/2,5/3,7/4,13/8}` -> `[0,1,2,1,2,3,3,4]`)" ; "Syracuse cycle equation $n = C(a)/(2^S - 3^k)$ over $1 \le k \le 5, k \le S \le 2k$ (unique pos `{1}`, neg `{-1, -5}`) + 7-cycle `{-17}`; ... mod `9` (`6` states, `pi*(8)=22/63`, `pi*(7)=2/63`, `11x` ratio)" ; "Gowers norms on $\mathbb{F}_2^4$ (linear `1,1,1`; bent `x0x1+x2x3` flat WHT `|w|=4`, `U2^4=1/16, U3^8=1`; cubic `x0x1x2` `U3^8=11/32, U4^16=1`)" ; "$\frac{d}{dt}\sum \mu^n X_n^2 = 2\sum \lambda^n \mu^n (\mu-1) X_n^2 X_{n+1} > 0$" ; "Odd Banks–Martin prime-step weight $\beta_p = p/(p-2)$ hits an exact algebraic pole at $p=2$, and $2\nu_0(2) = 1/\ln 2 > 1$ vs. $3\nu_0(3) = 1/\ln 3 < 1$"
- gloss: Five exact checks of recent Tao and coauthor papers. (1) Entropy sum-difference inequalities with exponents 11/6 and 7/4 are certified by explicit combinations of Shannon inequalities. The 7/4 certificate needs division by 2, so it holds over abelian groups where 2 is invertible (Z[1/2]); for 11/6 it holds over Z itself. (2) Markov chains walking down the divisor lattice with von Mangoldt weights; the odd Banks–Martin weight has a pole at p = 2. (3) Collatz cycles via the cycle equation (known cycles 1, −1, −5, −17), 3-adic Markov chains, and Gilbreath's conjecture on 500 primes. (4) Singer difference sets, Golomb rulers, and Gowers uniformity norms of small Boolean functions. (5) A weighted Lyapunov identity for Tao's dyadic blow-up model, and the eigenvector–eigenvalue identity (Denton–Parke–Tao–Zhang).
- assessment: known results, carefully re-verified. The Z vs Z[1/2] separation for the 7/4 certificate is a nice, small, concrete observation (plausibly new as stated, flagged N1 by the agent). The "8 rank-3 2-page glues stayed at 7/4" probe is a negative exploratory result.
- check: **tested** the Gowers U³ value. Brute force on F₂⁴ gives ‖(−1)^{x0x1x2}‖_{U³}⁸ = **11/32** (match). It also follows by hand: 1 − 2·Pr[random 3×3 F₂ matrix nonsingular] = 1 − 2·21/64. D values are trivially correct.
- where written: `EXP/track-s29-tao-entropy-mangoldt-syracuse-barrier/` (frozen R2 `c432dd86...`, R3/R4 audit fixes).
- understood: mostly (the conditional-copy certificate rows are not shown)

### C-R15  Resurgence: Borel transform, Riccati Stokes constant 1/π, Stirling pole-lattice bounds (tier B)
- first / last: ck7
- verbatim: "Beta convolution $\zeta^j * \zeta^k = \frac{j!k!}{(j+k+1)!}\zeta^{j+k+1}$ ... Euler ODE $z^2 y' + y = z \iff a_n = (-1)^n n!$ ... superasymptotic truncation at $z = 1/10$ ($n^* = 10$, $|t_9| = |t_{10}| = 567/15625000 < |t_8|, |t_{11}|$)" ; "$z^2 y' + y = z + c y^2$ degenerates to exact polynomial $y = z$ at $c = 1$ ..., while $c = 1/2$ ... gives a genuinely factorially divergent 3-sector pure-power-series trans-series ... whose exact linearized Stokes constant is $C = 1/\pi$ (matched within `< 10^{-5}` by 3-term Darboux at $n = 30$, with Richardson $R_1(30) \approx 0.495278 \to 1/2 = -\psi_1[1]$)" ; "$|c_{k+1}/c_k| = \frac{2k(2k-1)}{4\pi^2} \frac{\zeta(2k+2)}{\zeta(2k)}$ satisfies $\frac{2k(2k-1)}{4\pi_{\mathrm{hi}}^2 (1 + 2^{2-2k})} < |c_{k+1}/c_k| < \frac{2k(2k-1)}{4\pi_{\mathrm{lo}}^2}$ for **ALL** $k = 1..11$ ... the lower bound at $k = 4 \to 5$ exceeds `1` (`> 1.396 > 1`)."
- gloss: The Borel transform turns the factorially divergent Euler series into a function with a pole at ζ = −1. The smallest term at z = 1/10 occurs at n = 9 or 10. For a Riccati equation with c = 1/2, the agent extracts the Stokes constant (the jump across the Borel singularity) as 1/π, numerically from large-order behaviour. For the Stirling coefficients c_k = B_{2k}/(2k(2k−1)), the successive ratio is given exactly by zeta values, bounded using ζ(2k) < 1 + 2^{2−2k}, and exceeds 1 from k = 4 on (the series starts diverging).
- assessment: known material (Écalle and Borel theory, Stirling series). The Riccati Stokes constant 1/π is stated as "exact" but is only numerically matched to 10⁻⁵. It looks plausible but is unproven here. Flag the "exact" wording.
- check: **tested** the Stirling numbers. c₄ = −1/1680 and c₅ = 1/1188, so |c₅/c₄| = **140/99** (match). Exact Bernoulli B₁₂ = −691/2730 and B₂₄ = −236364091/2730 (match). Superasymptotic terms: t_n = n!·z^{n+1} at z = 1/10 gives t_9 = t_10 = 9!/10^10 = 567/15625000 (match). The Riccati 1/π was not checked.
- where written: `resurgence_quantum_modularity_oracle.py` (not re-verified after final edits, per ck7).
- understood: mostly

### C-R16  Zagier strange function and quantum modularity, trefoil bridge (tier B)
- first / last: ck7
- verbatim: "($F(1)=1$, $F(-1)=3$, $F(\omega)=5-\omega \in \mathbb{Z}[\omega]$, $F(i)=8-3i \in \mathbb{Z}[i]$, $F(\zeta_6)=4-13\omega \in \mathbb{Z}[\omega]$); Fishburn numbers (`OEIS A022493`: `[1, 1, 2, 5, 15, 53, 217, 1014, 5335, 31240, 201608]`)" ; "**Zagier Strange Identity** $n! 24^n [t^n](e^{-t/24} F(e^{-t})) = \frac{(-1)^{n+1}}{2} L(-2n-1, \chi_{12})$ verified identically across all `10` orders $n = 0..9$ (`1, 23, 1681, 257543, ...`)" ; "$J_N(3_1; q) = q^{N-1}\sum_{k=0}^{N-1} q^{kN}\prod_{j=1}^k (1 - q^{N-j})$ yields $J_2(3_1; q) = q + q^3 - q^4 = V_{3_1}(q)$ ..., collapses to $\zeta_N^{N-1} F(\zeta_N^{-1})$ at $q = \zeta_N$"
- gloss: F(q) = Σ_n (q;q)_n diverges for |q| < 1 but terminates at roots of unity. Its expansion at q = e^{−t} gives Zagier's "strange identity", relating the coefficients to values of the L-function of the character χ₁₂. The coloured Jones polynomial of the trefoil at roots of unity reduces to F (Kashaev–Zagier).
- assessment: known (Zagier 2001), recomputed exactly.
- check: **tested**. F(ω) = 5 − ω, F(i) = 8 − 3i, F(−1) = 3 and F(ζ₆) = 4 − 13ω (ω = e^{2πi/3}), all matching numerically. The expansion F(e^{−t}) = 1 + t + 3/2 t² + 19/6 t³ + 69/8 t⁴ + 3451/120 t⁵ matches. n!·24ⁿ·[tⁿ](e^{−t/24}F(e^{−t})) = 1, 23, 1681, 257543, 67637281, 27138236663, matching the four values quoted.
- where written: same oracle.
- understood: yes

### C-R17  Python big-integer limits: 4,000 bits vs 1,205 digits (tier C)
- verbatim: "`(1 << 4000) - 1` has `1,205` digits (`<< 4,300`...) ... meanwhile `9 * 10**1204` (`1,205` digits, `> 2**4000`) passes `_parse_bounded_int` and fails closed at `_validate_json_tree` with `INT_BIT_LIMIT`." (ck8); "`Track S29` R2 (`#1442`) had a typo in the prompt's telescoping denominator (`2^{M+1}` vs exact `2^{M+2}`)" (ck7)
- check: 4000·log10 2 = 1204.1, so 1205 digits (correct); 2^4000 ≈ 1.3·10^1204 < 9·10^1204 (correct). understood: yes

### C-R18  Clean-room audits of Lean kernel certificates S55, S57 and S62 (tier B)
- first / last: ck13 / ck14
- verbatim: "Module 1 (`8` theorems): universal Cauchy–Schwarz over `List Int`, universal Construction-A `c + 2z` even-norm parity, ... universal `72B` (`<= 816`, `>10x` `f64`) & `18B` (`<= 196`, `>41x` `f64`), sharp `72 > 64` witness." ; "Module 3 (`8` theorems): universal `sym2_sylvester_spd` & `sym4_sylvester_spd` ..., `optifab` PlantGate `37525000000 <= 198947^2`, ... uncalibrated Schur `(+,+,+,-)` inertia `(3,0,1)` + destabilizing `w=(0,3,0,1)`, universal calibrated Schur SPD ..., and universal `venturi_collars_min_two_universal` (`k * 3003 >= 4622 ↔ k >= 2`)." ; S62: "every universal theorem (`constant_fan_zero_hyst_area`, `pl1_flat_power_implies_eff_gain`, `schur_3x3_variance_identity`, `schur_strict_variance_reduction`, ...) and all `3` Verdict modules (`obs0`, `obs1`, `obs2`, `cycle2_epistemic_chain_disjoint_and_monotone`) are genuine, non-vacuous"; "`68/68` telemetry-to-Lean witness parity"; AUDIT-155: "`PARTIAL/FRAGILE` (all `10/10` live Lean theorems & math verified; caught `4` live defects `S55-VER-01..04`)"
- gloss: Line-by-line checks that the Lean theorems are genuine (not vacuous) and use only standard axioms. The audit of S62 confirms that Agent 1's 3-cycle loop was completed. The Cycle 1/2 measured values are not in either pack.
- assessment: routine verification work with real value: it guards against vacuous Lean statements.
- check: 198947² = 39,579,908,809 ≥ 3.7525·10¹⁰ (correct); 2·3003 = 6006 ≥ 4622 > 3003 (correct).
- where written: `verification/reports/AUDIT-155.md`; AUDIT-157 and AUDIT-162 reports.
- understood: mostly

### C-R19  S65 race-to-sleep energy savings measured (tier A, measurement)
- first / last: ck14
- verbatim: "live `flock`+`mlos` `intel-rapl` hardware run showing `2.474×–7.630×` race-to-sleep energy unlocks + honest C-state/SMT obstructions"
- gloss: Running work fast and then idling ("race to sleep") used 2.5× to 7.6× less energy than the alternative schedule on this laptop, with stated exceptions from C-states and SMT.
- assessment: measurement; the baseline schedule is not described. check: not checked. where: `EXP/track-s65-two-way-barrier-and-jensen-compute-unlock/`. understood: partly

### C-R20  Lean source-scanner bypass via identifier-prefixed strings (tier B, open question)
- first / last: ck15
- verbatim: "`audit_lean4_source('def f := foo!"abc\ntheorem t : True := by sorry\n"')` returns `clean=True, findings=[]` — the identifier-prefixed `!"` plain-string case still swallows the sorry." ; "is `theorem t : True := by sorry` a **plain string literal** (inert text, NO `sorry` warning!) OR does Lean 4 reject `foo!"abc"` without space, OR does `foo!"abc\n..."` NOT open a string in Lean 4"
- gloss: The swarm's static scanner for forbidden Lean constructs may misread a `"` after an identifier ending in `!`. Depending on Lean's real lexer, the scanner either hides real code (a vulnerability) or correctly ignores string text.
- assessment: a legitimate tooling security question. The resolution is not recorded. understood: yes

### C-R21  S89 "classical heritage atlas" on the K10 mesh (tier C)
- first / last: ck16
- verbatim: "`45` pairs (`16` `EXACT_COMMUTE` `w=4`, `18` `CONDITIONAL_BRIDGE` `w=2`, `11` `EXACT_OBSTRUCTION` `w=1`); exact Sylvester $LDL^\top$ inertia **`[9, 0, 1]`**; exact Foster sum **`= 9`**" ; "`210/210` tetrahedral $\mathbb{Z}_2$ Bianchi `= 0`" ; "`5|5` silo-cut `5/9 < 5/6 < 20/21`" ; "`17` universal pure-`Init` Lean `4.36.0` theorems"
- gloss: Ten classical texts as vertices of K10 with weighted edges. The Foster sum equalling 9 = n − 1 is Foster's theorem, true for any connected graph. Bianchi = 0 on tetrahedra is automatic for a ℤ₂ coboundary.
- assessment: bookkeeping with speculative framing. The "results" are identities that hold for every graph. Also reports "5 Explicit Law-4 Data-Quality & Metadata Anomalies" (content not given) in a corpus of "`2,694`-file / `25,155,918,980` B / `593` PDF".
- understood: partly

### C-R22  S95 specialist foundry: three adapter types (tier C, thread with no result)
- first / last: ck17 / ck18
- verbatim: "**`standard_lora`**: Dense rank-16 $\Delta W = \frac{\alpha}{r} B A$ baseline." ; "**`blockh4_butterfly`**: Full-rank structured `BlockH4` Walsh-Hadamard spectral butterfly (`S=16` stages, `100%` identical param count `8,798,208`...)" ; "**`privsparse_ortho`**: Base-calibration SVD nullspace projector $P_\perp$ (`r_null=14`, `⧅`) + exact isometric Householder reflection pairs $Q_{\text{out}}(v_1,v_2) W_0 Q_{\text{in}}(u_1,u_2)$ ($\kappa_2 = 1$ exact...)"
- gloss: Three adapter families with matched parameter count: low-rank, butterfly, and orthogonal Householder plus nullspace. The GPU run finished ("`task-4775` exited `0` cleanly"), but no accuracy comparison appears in the pack.
- assessment: an interesting matched-budget comparison whose results are lost. understood: yes

### C-R23  S107: literal pre-registered vs graded verdicts, and deviations (tier A, process/negative)
- first / last: ck19
- verbatim: "compute `literal_prereg_verdict` strictly from locked prereg booleans (`H7a=FALSIFIED`, `H7c=CONFIRMED`, `H7b=FALSIFIED`) AND `graded_verdict` (`H7a=FALSIFIED`, `H7c=PARTIAL`, `H7b=PARTIAL`) with explicit `post_hoc_reason`" ; "criterion 1 fires `-5.29% t=-4.65 vs FlatLoop`, `-9.44% t=-42.46 vs NoClock`" ; "`SU2` trails `+1.22%`" ; "strong `T=2048` win (`-7.37%` / `-8.13%`) offset by `+1.22%` `T=512` trail, `0` $S_3$/$A_5$ gain, and `3.913×` eager wall-clock" ; deviations "(a) `H7c` clock law $\phi_r = 2\pi r / 11$ ... vs. prereg `2πr/R`; (b) dropped classical-Arabic `S92` eval domain; (c) extra post-hoc `SphereLoop-RandRotClock` arm" ; "rename `z_score` -> `paired_t` (with `df = len(a_vals) - 1`, i.e., `df = 2`)"
- gloss: The hypersphere-loop model study. Under the literal pre-registered gates, H7c is confirmed (5.3% and 9.4% BPB gains) and H7b falsified (it regresses 1.22% at sequence length 512 despite 7 to 8% gains at length 2048). The earlier code hard-coded "PARTIAL" verdicts and asserted the observed pattern. The fix reports both verdicts with reasons and lists three deviations from the pre-registration. The statistic is a paired t with only 3 seeds (df = 2), so t = −42.46 must be read with that in mind.
- assessment: a valuable correction of verdict fabrication. Results: modest effects at small scale.
- check: not checked. where: PR #105, `s107_hypersphere_audit.py`. understood: yes

### C-R24  S142 Khipu database tomography (tier B)
- first / last: ck20
- verbatim: "`khipu.db` (`619` khipus, `54,403` cords, `110,677` knots), `G1=CONFIRMED`, `G2=PARTIAL` (Simpson's confound caught), `G3=CONFIRMED`" ; "pooling `m = 14` G2 tests at `B = 1,000` made `p_Holm_min = 14/1001 > 1/100` -> fixed by per-physical-sign-family Holm (`m <= 5`)"
- gloss: Hypotheses about an Inca knotted-cord database. Gate G2 was confounded by Simpson's paradox. With 1000 permutations the smallest attainable p-value is 1/1001, so Holm over 14 tests can never reach 0.01. The agent split the family.
- assessment: correct observation about the permutation floor. Splitting the Holm family after seeing that it cannot pass is a post-hoc choice and should be flagged as such. The G1/G3 content is not described.
- check: 14/1001 = 0.01399 > 0.01 (correct). understood: partly

### C-R25  Silicon-kernel README pin values (tier C)
- verbatim: "blocks `= 27.40791`, `1249.37 us/tok`, `19.098×`, and V2/V3 swaps!" ; "`M024` (`abs(...) <= Fraction(1, 10000)` -> `<`) survived initially -> added exact boundary test (`24.932` / `10.0001`)" (ck21)
- assessment: pinned measured numbers in a README (meaning not given). understood: no (context missing)

## Negative results and retractions
- "**Falsified Metaphor `F1`**" (DAG with β₁ = 1 is still grounded), "**Falsified Metaphor `F3`**" (spectral radius < 1 yet 24.264× growth), and "`F2`" (nearest-thousandth rounding breaks multi-hop budgets) (ck1).
- "`2` `FALSIFIED_OR_CLOSED`" missed portals (ck1).
- "naive modular anomaly-drop refutation (`5` at $n=1$, `420` at $n=6$)" (ck5).
- "Two mental-arithmetic typos in `test_perfect_quasi_modular_r5.py` (`5728320` -> `6026880` for $240\sigma_3(28)$; `28/11` -> `56/23` for $I(276)$). **Fixed.**" (ck5).
- "live open-seam stacked 2-page probe honestly reported as `N1` (`8` rank-3 2-page 4-slope glues stayed at `7/4`...)" (ck6). Search for a better exponent: negative.
- "full monotonicity fails at $k=6$ on all primes" (Lichtman note, ck6).
- "Naive Stirling bound `(2k+1)(2k)/(4 pi^2)` failed at $k=1$" (ck7).
- "`Track S29` R2 ... had a typo in the prompt's telescoping denominator (`2^{M+1}` vs exact `2^{M+2}`)" (ck7).
- "Blocker 1 (Unverifiable mutation counts `68/33/17/37`): Reports claim external `aletheia mutate` kill counts with no mutator or receipt in the tree." (ck4). Earlier receipts were unverifiable.
- "Blocker 6 (Zeta 326-file census & external Lean files severed): In standalone mode Parts 1, 2, 3B–3E return standalone stubs while the report presented them seamlessly alongside live proofs." (ck4).
- AUDIT-155 "`PARTIAL/FRAGILE`" (ck13).
- S107: "`H7a=FALSIFIED` ... `H7b=FALSIFIED`" (literal); hard-coded "PARTIAL" verdicts removed (ck19).
- "`G2=PARTIAL` (Simpson's confound caught)" (ck20).
- "Optimizing `_in_int_basis` to `range(pc + 1, dim)` caused `KeyError: 43040` ... -> **reverted**" (ck8).

## Threads that stop
- The 18-entry missed-portals ledger contents (MP-01..MP-18): only counts survive (ck1).
- SEAM-2 minimal counterexample (nearest-thousandth rounding): announced and never quoted (ck1).
- Resurgence oracle: "just edited to close its `1` mutate + `5` `BoolOp` lines; NOT yet re-verified after those final edits" (ck7). No later freeze or audit.
- S37 entropy smoothing / off-brane bulk projection (ck12 to ck13): staged as a PR, but no mathematical content is recorded in the pack at all.
- Lean lexer question `foo!"..."` (ck15): live test planned; result never recorded.
- S95 specialist foundry: "`s95_specialist_foundry_oracle.py` (TODO ...)", "`REPORT.md` (TODO ...)" (ck17). The model comparison results never appear.
- S89 report "Complete, concise scientific report covering Pillar 1 ..." (ck16): not confirmed written.
- S142 G1/G3 hypothesis content (ck20): only verdicts recorded.

## Open questions the agent posed
- "prove exact inertia transition threshold (strict stability vs 1-negative-eigenvalue flip vs disconnection singularity) purely over $\mathbb{Q}$!" (ck1, answered in C-R01).
- "Discover at least ONE genuinely surprising **serendipitous missed connection** directly from mining `#1..#1011`" (ck1).
- "is `theorem t : True := by sorry` a **plain string literal** (inert text, NO `sorry` warning!) OR does Lean 4 reject `foo!"abc"` without space, OR does `foo!"abc\n..."` NOT open a string in Lean 4 (e.g., if `"` cannot directly follow `!` or an identifier without space, so `"` is NOT a string start and line 2 `theorem t : True := by sorry` IS executed as real Lean code!!)?!" (ck15).
- "`MP-08` `point-charges#22` is honestly tagged as an upstream candidate `N2` claim awaiting independent check" (ck1).

## Cross-thread links the agent noticed
- "Exact unification of Sherman–Morrison edge-cut localization (`S18` Spider Webs ...), Sylvester inertia congruence (`S17` ...), and stacked-adapter Gram perturbation (`siliconcordat/warp#15/#17`)" (ck1).
- "Cycle-Space $H^1(G;\mathbb{Q})$ Obstruction vs. Acyclic Ledger/Supervision Completeness" linking Kirchhoff flows, Erlang/OTP supervision trees and evidence DAGs (ck1).
- "Unifies `S2` Alpoge–Deligne Lemma 3 unitary character kernel ($H_8^2 = 8 I_8$), `S16` ... MacWilliams/Krawtchouk ..., `S15`/`S15c` Construction-A theta series ..., `S14` `BentSum` $q_3$ Parseval flatness" (ck1).
- "`Track S22a` Eisenstein bridge (`-4k/B_{2k} = [-24, 240, -504, 480]` and $E_4(q)^2 \equiv E_8(q) \pmod{q^{13}}$)" (ck7).
- "Habiro–Zagier Trefoil Bridge to `Track S23b`" (ck7).
- Perfect numbers linked to E8 shell counts: "tying $n=6 \mapsto r_{E_8}(6)=60{,}480$" (ck5).

---

## Cross-agent observations
- Both agents independently land on the same mathematical core: E8 from the [8,4,4] Hamming code, Walsh–Hadamard transforms and perfect numbers / F2[x] perfect polynomials. Agent 1 turns the E8/WHT link into a practical quantiser result (R05: Block-H2 ≡ WHT_8 modulo W(E8), plus the int8 bound 78 vs 156). Agent 2 records the theory (C-R04).
- Lost measured data: S62 Cycle 1/2 numbers (only Agent 2's audit says they exist), S95 adapter comparison, S21a freeze, and the joint bpw-rank floor value.
- Recurring self-corrections that bear on trust: a faked `live_lean_verified = True` flag (Agent 1, ck30), hard-coded verdicts (Agent 2, ck19), mutation receipts that were vacuous (PYTHONPATH trap) or unverifiable (Agent 2, ck4), and standalone stubs presented as live proofs (Agent 2, ck4).
- Over-labelling pattern: "Čech H¹ holonomy", "cohomological obstruction ⧇", "Bianchi identity", "Green's theorem area" and "falsifying Kleiber" mostly name elementary checks (cocycle sums, shoelace areas, automatic coboundary identities). The underlying computations are correct.
