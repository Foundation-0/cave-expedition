# Referee digest: peer-weaver memory checkpoints

Privacy note: collaborator handles, the host machine name, a git identity and personal home paths appear in the source. They are left out here. Where a verbatim quote held a handle, it has been replaced by `[handle]` or `[reviewer]`. Organisation prefixes are dropped, and projects are called by their short names (siliquant, warp-drive, aletheia, weft, holosphere, bayt-al-hikma, math0, ...).

## Agent summary
- **Role.** A cross-project "symbiosis" agent. It read peer and external repositories, pulled out "typed operators" (concrete formulas, gates and checkers), wrote exact-arithmetic (pure-Q) audit scripts, and filed findings against other projects. From about checkpoint 30 it mostly shipped PRs and releases: reviewer-closure commits, PR bodies, HF model uploads and leak-scrubbing rules.
- **Dates and size.** 2026-11-21T03:03Z to 2026-11-26T20:13Z, 45 checkpoints. After checkpoint 35 the science content becomes thin.
- **Research threads.**
  1. Anytime-valid statistics for promoting code changes: a Beta-mixture sign test, a two-sided/multiplicity bug in an autotuner, and bootstrap degeneracy in a distillation gate.
  2. Exact (rational) admission gates for numeric kernels and adapters: an RMS-only gate defeated by an L∞ spike or by outlier masking, and exact LoRA Frobenius/spectral certificates read from GGUF bytes.
  3. Number theory: odd perfect numbers (OPN) via cyclotomic branch-and-bound, solitary and friendly numbers, abundancy "outlaws".
  4. Ramanujan-themed exact checks: Ramanujan sums on N=24, a Ramanujan-graph PSD certifier, and float64 "mirage" counterexamples.
  5. Combinatorial designs as quantization rotations: circulant weighing matrices W(n,k) and Hadamard matrices as sparse orthogonal outlier rotations; Construction-A lattices from codes.
  6. A loss-function bug: an upper-clipped KL distillation loss gives an anti-teacher gradient; fixed by a Bregman-normalised clip.
  7. Verifier methodology ("Aletheia" laws): R6/R7 pinned-and-measured checks, two-direction R3, "exact arithmetic ≠ exact oracle", a Gate-8 col(Φ) latch, and claim-to-witness binding.
  8. Measurement audits of quantization results by others (siliquant #85 lattice atlas, #97/#98) and a 2D speculative-decoding / multipole-attention formula synthesis.
  9. A raw-Arabic co-occurrence "mesh" (K_12, Schur/Laplacian, translation edge loss). It was partly retracted after review.
  10. Security and trust-boundary bugs in third-party tools: a git plan-gate bypass that leads to code execution, math-grader brace stripping, and Lean SafeVerify blind spots.

## Results ledger

### R01  SEAM-01 rank envelope with boundary guards   (tier B)
- first/last: cp1 / cp1
- verbatim: "Discovered `SEAM-01` scale-invariant chimeric rank envelope $R_{\mathrm{opt}}(u,t,S,b)$" ; "Raw `SEAM-01` `R_opt` missed 2 boundary guards caught by `@verifier` (`AUDIT-002`): `u<=0 or u+t<=0 -> 0` first (avoids `0/0`), and `max(0, (u+t)^2/S - b)` clamp -> both fixed and verified."
- gloss: The pack only shows the clamped form R_opt = max(0, (u+t)^2/S − b), set to 0 when u ≤ 0 or u+t ≤ 0. The meaning of u, t, S and b is never given. A prior-art audit of an arXiv paper ("2610.08965v1") is cited as confirming novelty grade N2.
- evidence stated: audit id AUDIT-002 VERIFIED N2; a later checkpoint mentions `check_003_seam01_ropt.py`.
- assessment: cannot judge. The quoted fragment is an elementary rational expression. The N2 ("new") grade rests on an audit that is not visible here.
- check: not checked
- written: `peer-web/raw/arxiv_2610_08965.txt` (prior-art text); `check_003_seam01_ropt.py` in the cave-expedition repo (cp42)
- understood: partly (the variables are undefined)

### R02  Omitted-variable "Latch" regime and Pythagorean inflation   (tier B)
- first/last: cp1 / cp1 (cp8–cp9 for the related Gate-8 rule, see R16)
- verbatim: "*Exact Rational Omitted-Variable Latch Regime* (pure `Fraction` — zero floats! Directly instantiates `AUDIT-005` $0 < \rho_\Phi/\kappa_\perp < 2$): proves vanilla greedy ratchet AND fork-and-flush monotonically improve the proxy score while driving the held-out outside anchor strictly worse (Pythagorean inflation $\|r_{\mathrm{adapt}}\|^2 = \|r^*\|^2 + e_1^2/\|p_1\|^2$), whereas Aletheia Ratchet halts adaptation at step 1 via pre-adaptation Latch + triggers spec revision contracting true anchor error strictly!"
- gloss: A toy model of greedy hill-climbing against a proxy score. If the proxy omits a variable, adapting to the proxy makes the true residual r_adapt larger than the best residual r* by an orthogonal term e_1²/‖p_1‖², where e_1 is the error along the omitted direction p_1. That is Pythagoras for orthogonal components. ρ_Φ/κ_⊥ is a ratio window from AUDIT-005 whose definition is not shown.
- evidence stated: `aletheia_ratchet.py` and tests; AUDIT-026R VERIFIED N1, 42/42 mutants killed
- assessment: routine. This is a constructed linear-algebra example of Goodhart drift. The identity is ordinary orthogonal decomposition. As an illustration it is fine; it is not a theorem about ratchets in general.
- check: not checked
- written: `symbiosis/agentic-research/aletheia_ratchet.py`, `SYMBIOSIS_AGENTIC_RESEARCH.md`
- understood: partly

### R03  Math-answer grader bugs: brace erasure and assert-dependent parsing   (tier B, refutation of third-party software)
- first/last: cp2 / cp2
- verbatim: "**B2 — `grader.py:143-147` (Destructive Brace/Paren Erasure):** Strips ALL `{`, `}`, `(`, `)` from both strings before equality check -> grades **`"(x+1)*2" == "x+1*2"`**, **`"1/(x+1)" == "1/x+1"`**, **`"(-1)^2" == "-1^2"`**, AND **`"\\frac{1}{23}" == "\\frac{12}{3}"`** (`1/23 == 4`!!) as **`True`**!" ; "B7 — `parser.py:22,53` ... Under `python3 -O`, `_fix_fracs("\\frac1")` crashes with `IndexError` ..."
- gloss: An external maths-evaluation grader deletes every bracket before comparing strings. Expressions with different values therefore compare equal. "\frac{1}{23}" and "\frac{12}{3}" both become "\frac123".
- evidence stated: file:line citations; described as live-reproduced
- assessment: a concrete and plausible bug report. The brace-stripping consequence follows directly from the description. It matters for any benchmark scored with that grader.
- check: not checked (stripping "{}" from both strings does give the same string, so the logic holds)
- written: `EXP/symbiosis/round3/qwen-mistral-nous/` (AUDIT-038R)
- understood: yes

### R04  Lean SafeVerify blind spots and their pairing with a static gate   (tier B)
- first/last: cp2 / cp2
- verbatim: "`L147` ONLY pushes `ci.kind ∈ ["theorem", "def"]` into `ret` (skips `opaque`, `axiom`, `inductive` declarations from target comparison!) and `L28-46` does NOT replay imported modules (`README.md:29`: "only replays the content of the file, not the imports")!" ; strength noted: "`--allow-negation` mode (`tval₂.type == Not tval₁.type` — lets a prover either prove OR disprove a conjecture!)"
- gloss: A Lean proof-checking harness compares only theorem and def declarations, and replays only the file, not its imports. Opaque, axiom and inductive declarations, and anything hidden in imports, escape comparison. The agent proposes running its own static source scan alongside, so that the two checks cover each other.
- evidence stated: line citations, commit-pinned clones
- assessment: a plausible security finding. The "only replays the content of the file" point is quoted from the tool's own README, so it is a documented limitation rather than a hidden bug.
- check: not checked
- written: `symbiosis/round3/qwen-mistral-nous/`
- understood: yes

### R05  Exact Ramanujan sums and circulant projectors on N=24   (tier C)
- first/last: cp3 / cp4
- verbatim: "Exact integer Ramanujan sums $c_q(n)$ & circulant orthogonal projectors $P_q = M_q / 24$ on $N = 24$ (`8` divisors), zero $\pi$/floats, exact Parseval (`3552 = 624 + 2928`), exact `24/24` cyclic-shift equivariance (vs. float64 DCT-II `2016.0` max drift), exact $C = 10^{30}$ DC invariance (vs. float64 `100%` total erasure at $C = 10^{18}$)"
- gloss: The DFT on Z_24 splits into 8 orthogonal projectors P_q, one per divisor q of 24. Their kernels are built from the integer-valued Ramanujan sums c_q(n). Doing this in integers avoids float drift.
- evidence stated: script plus AUDIT-048R (59/59 mutants)
- assessment: known mathematics (Ramanujan-sum expansions, Ramanujan–Fourier transforms). The float comparison is a demonstration, not a result.
- check: not checked (24 does have 8 divisors; 624+2928=3552)
- written: `ramanujan_symbiosis_results.json`, `RAMANUJAN_CROSS_ORG_SYMBIOSIS.md`; packaged into ramanujan PR #1
- understood: yes

### R06  Exact Ramanujan-graph PSD certifier and a "two-condition spectral + ordered-layer obstruction"   (tier B)
- first/last: cp3 / cp4
- verbatim: "Zero-float exact symmetric PSD Ramanujan graph certifier `4(d-1)N^2 I - (N A_perp)^2 >= 0` (certifying Petersen, Heawood, Paley(13), $N=24$ `(0,1,3,7)`/`(0,1,4,6)`, rejecting connected $N=24$ bottleneck) + depth-4 exact rational `20-21-29` Pythagorean Givens mixers (`48` gates, `Q^T Q = I_24`, `Tr = 123`, barycenter `41/8 = 5.125`) proving the **Two-Condition Spectral + Ordered-Layer Obstruction** (`(0,1,3,7)` `8.4852` vs colliding Ramanujan `(0,1,4,6)` `28.1573` vs non-Ramanujan bottleneck `56.4231`, while order-free 2-step lazy walk variance is identical `749/6144 < 761/6144` for both Ramanujan graphs)."
- gloss: A d-regular graph on N vertices is Ramanujan when every nontrivial adjacency eigenvalue λ satisfies |λ| ≤ 2√(d−1). Here A_perp is A with the constant (all-ones) direction removed; scaled by N it has integer entries. The condition λ² ≤ 4(d−1) on every eigenvalue then becomes a single integer PSD test that needs no square roots. Givens rotations with cos = 20/29 and sin = 21/29 are exactly orthogonal over Q. The "obstruction" says two graphs can both be Ramanujan and share the same order-free walk statistics, yet behave differently once the mixers are applied in a fixed layer order.
- evidence stated: script; AUDIT-048 → 048R (fixed bipartite handling, where the Petersen graph was wrongly rejected, see Negatives)
- assessment: the certifier is a correct and neat exact reformulation, and routine. The "obstruction" numbers are not interpretable from the text. 8.4852 ≈ 6√2 = 8.48528 is suggestive, but the quantity is not defined. Calling it an "obstruction" is speculative.
- check: the algebra of the certifier is correct (with N·A_perp integer, the eigenvalues of (N A_perp)² are N²λ²). 20²+21²=29². The rest is not checked.
- written: `symbiosis/round4/ramanujan-web/`; ramanujan PR #1 @ 9bafe2c7
- understood: partly

### R07  Float64 "mirages": Fibonacci ratio, Pell convergent, CF decoy   (tier B)
- first/last: cp3 / cp4 (label corrected in cp4)
- verbatim: "$F_{40}/F_{39} = 165580141/102334155$ bit-identical to $\phi$ with float64 `r^2 - r - 1 == 0.0` yet exact Pell residual `+1 != 0`; `131836323/93222358` bit-identical to `sqrt(2)` yet `p^2 - 2q^2 == +1`" ; cp4: "+ `F_41/F_40` label"
- gloss: Some rationals round to exactly the same double as an irrational constant, so float-based constant recognition (PSLQ, Ramanujan-Machine-style searches) cannot tell them apart. Exact integer residuals (Cassini/Pell) can.
- evidence stated: script; corrected under AUDIT-048R
- assessment: a known phenomenon and a good teaching example. The original label was wrong: 165580141/102334155 is F41/F40, not F40/F39. The agent fixed this.
- check: **tested.** F40 = 102334155 and F41 = 165580141, so the ratio is F41/F40. In float64 it equals φ, r²−r−1 evaluates to 0.0, and the exact Cassini value is +1. Also 131836323² − 2·93222358² = +1, and the float ratio equals the double nearest √2. All confirmed.
- written: `RAMANUJAN_CROSS_ORG_SYMBIOSIS.md`
- understood: yes

### R08  canculus/OnCo bridge: Schur-complement feedback, cross-ratio, tropical closure, float boundary flip   (tier B)
- first/last: cp3 / cp4
- verbatim: "Linear feedback release is an exact $2 \times 2$ Schur complement ($S = 1 + \alpha g h$, $r + h y \equiv u$, `SF-01 #22`) AND 1D $PGL(2, \mathbb{Q})$ Möbius map (`CR(alpha) == CR(r) == CR(y) == 3/2`, `SF-02`)." ; "**`CANC-B3` ... At `(u=1, g=3, h=3, theta=0.3)`, exact $\alpha_{\mathrm{crit}} = 7/27$ satisfies $r(7/27) = 3/10 \equiv \theta$ (`r >= theta` is `True`). In live Node.js on unmodified `calculus.ts`, `r(alphaCrit) = 0.<h> (`diff = -5.55e-17`) $\implies$ **`r >= theta` flips to `false`**!" ; "Route antichains & minimal transversals obey exact Free Distributive Lattice De Morgan involution $\operatorname{Tr}(\operatorname{Tr}(M)) \equiv M$." ; "Timed closure is exact tropical $(\min,\max,+)$ hyperpath relaxation (`SF-05`)"
- gloss: A feedback loop with gains α, g, h gives response r = u/(1+αgh). As a function of α this is a Möbius map, so cross-ratios are preserved. At the critical α the threshold test r ≥ θ is exactly an equality, and float rounding flips it. Taking the minimal transversal of an antichain twice returns the antichain (a known hypergraph-duality involution). Earliest activation times are a Bellman–Ford style (min,max,+) closure.
- evidence stated: script, live Node.js reproduction, AUDIT-050 (33/33 mutants)
- assessment: routine exact re-derivations of known facts (Schur complement, Möbius invariance, transversal involution, tropical shortest paths). The float flip at an exact equality boundary is a real but generic bug class. Bugs CANC-B2a/B2b/B4 are software findings: guard tested only at the top element, a missing universe giving `rulesEncoded=0`, and a non-deduplicating route key with "+" delimiter collision.
- check: by hand, r(7/27) = 1/(1 + (7/27)·9) = 1/(10/3) = 3/10. Consistent.
- written: `canculus_onco_bridge.py`, `JUDEGOMILA_CANCULUS_ONCO_REPORT.md`; packaged into math0 PR #17 @ 273ff84d
- understood: yes (except Prop. 7.8, which is not stated)

### R09  Farkas-2 sharp ceiling η_d < 1/3 (Euler/"buckmaster" study)   (tier B)
- first/last: cp4 / cp4
- verbatim: "Self-caught `Farkas-2` exact sharp ceiling `eta_d < 1/3` (via `E3 + E9 + 2*E1`, verified against `7/24` feasible & `1/3` rejected)"
- gloss: An LP feasibility certificate. A combination E3 + E9 + 2·E1 of constraints shows that η_d must be below 1/3; the value 7/24 is shown feasible. Neither η_d nor E1..E9 is defined in the pack.
- evidence stated: symbolic SymPy check_043; AUDIT-053R
- assessment: cannot judge without context. The pattern (a Farkas certificate plus a feasible witness) is sound.
- check: not checked
- written: `symbiosis/round4/buckmaster-euler-cc/`; math0 PR #17
- understood: no

### R10  (entry withheld from the public copy)   (tier A, security finding)
- A finding about ways around a command gate in an agent tool. Kept with the private record; not mathematics.

### R11  Beta-mixture anytime-valid sign test (Ville), with the two-sided and multiplicity bug in an autotuner (MAG-03)   (tier A)
- first/last: cp6 / cp7
- verbatim: "Distribution-free uniform-Beta mixture likelihood ratio $M_n(s) = \int_{1/2}^1 2(2p)^s(2(1-p))^{n-s}\,dp = \frac{1}{(n+1)\binom{n}{s}}\sum_{j=0}^s \binom{n+1}{j}$, valid under optional stopping by Ville's inequality; resolves in minimum $n=7$ rounds all ahead at $\alpha=0.05$ ($M_7(7) = 255/8 = 31.875 \ge 20 > 127/7 = M_6(6)$)." ; "`Tally::verdict` (`statistics.rs:202-206`) tests BOTH `Leads` (`ahead`) and `Trails` (`behind`) at **full `rate`** — giving a two-sided anytime Type-I error bound of **$2\alpha$**" ; "enforces exact two-sided $\alpha/2$ split (`M_n(ahead) >= 2/alpha` and `M_n(behind) >= 2/alpha`, needing $n=8$ at $\alpha=0.05$: $M_8(8)=511/9 \ge 40 > 255/8=M_7(7)$!), Bonferroni/alpha-spending multiplicity across $K$ candidates (`threshold = 2*K/alpha`)" ; "inflates family-wise false promotion to $1 - (1-\alpha)^K$ (e.g. $K=20, \alpha=0.05 \implies 64.15\%$!)"
- gloss: Pair the timings of candidate and incumbent. Let s be the number of rounds (out of n) where the candidate wins. Under the null "win probability ≤ 1/2", the mixture over p ∈ [1/2,1] of the likelihood ratio (2p)^s(2(1−p))^{n−s} is a nonnegative supermartingale. By Ville's inequality, P(sup M_n ≥ 1/α) ≤ α, so the test stays valid however long you look. Testing "ahead" and "behind" each at level α doubles the error, hence the α/2 split. With K candidates, Bonferroni uses threshold 2K/α.
- evidence stated: exact `Fraction` computation; file:line citations in the autotuner; audited later (19/19 anchors)
- assessment: the closed form is a correct routine Beta integral. The test is a known mixture-martingale construction. The bug report (two one-sided tests at full α → 2α; no multiplicity control) is a concrete, correct refutation of the autotuner's guarantee. The suggested fix is standard. A small wording slip: "1 − (1−α)^K" assumes independent tests; Bonferroni bounds it by Kα either way.
- check: **tested.** The closed form equals the integral exactly for all 0 ≤ s ≤ n < 20 (rational arithmetic). The minimum all-ahead n is 7 for threshold 20, 8 for 40 and 9 for 80, with M_6(6)=127/7, M_7(7)=255/8, M_8(8)=511/9, M_9(9)=1023/10. 1−0.95^20 = 0.6415. All match.
- written: `magnitude_autotune_bridge_audit.py`, `MAGNITUDE_AUTOTUNE_AUDIT_REPORT.md` (`EXP/symbiosis/round7/arm1-magnitude`)
- understood: yes

### R12  RMS-only kernel admission gate defeated by an L∞ spike or outlier masking (MAG-01); f32 judged on a bf16 step (MAG-02)   (tier A)
- first/last: cp6 / cp6
- verbatim: "gating purely on global RMS ratio $\sqrt{\sum (c_i-d_i)^2 / \sum (w_T(d_i)^2/12)} \le \alpha$." ; "*(a) Localized $L_\infty$ spike:* Over $N=4096$ uniform BF16 elements at $1.5$ ($w_{\text{BF16}} = 2^{-7}$), corrupting **1 single channel/logit** by $\Delta = \alpha\sqrt{N/12}\,w_T$ passes at $\alpha=8$ with error **$>147.8$ BF16 ULPs** ($+77\%$ on a single channel/top logit!) while `ratio <= 8.0`!" ; "*(b) Heavy-tail outlier masking ...* If 1 outlier channel has magnitude $1024$ while $N-1$ normal channels have magnitude $1$, the outlier's $w_T^2/12$ inflates `step_power` by $>10^6\times$" ; "judging `f32` outputs/recurrent states ... against `bf16` rounding steps ($2^{-7}$ vs $2^{-23} = 2^{16} = 65{,}536\times$ coarser!)"
- gloss: The gate compares the squared error between candidate output c and reference d against the variance w²/12 of rounding noise at each element's grid spacing w. A global RMS test lets all the error sit in one element: Δ = α·√(N/12)·w lands exactly on the threshold. A single large-magnitude element (large w) also inflates the allowance for every other element. Separately, comparing f32 state against bf16 spacing loosens the tolerance by 2^16.
- evidence stated: exact rationals; source citations; cited upstream unit test showing an f32 tensor off by 16,384 steps is admitted
- assessment: correct and useful refutations. The arithmetic is elementary but the conclusion is load-bearing for anyone using such gates. The proposed fix (a per-element L∞ ceiling, the state's own grid, outlier split) is sensible.
- check: **tested.** 8·√(4096/12) = 147.80 ULPs, and 147.80·2^−7/1.5 = 0.770 (+77%). The bf16 vs f32 spacing ratio is 2^16. Confirmed.
- written: same as R11
- understood: yes

### R13  Clipped-KL distillation loss: anti-teacher gradient and Gibbs violation; Bregman fix (SNG-01); bootstrap degeneracy (SNG-02)   (tier A)
- first/last: cp7 / cp7
- verbatim: "Asymmetric upper-only clipping $\sum_v \min(p_v\ln(p_v/q_v), \tau)$ at default `vocab_clip=1.0` causes **anti-teacher gradient reversal** (`P=(1/2,1/2)`: `Q=(1/16,15/16)` loss `0.685696` $>$ `Q'=(1/32,31/32)` loss `0.669301`; exact saturated softmax gradient `+1/128 > 0` driving $q_0 \to 0$) AND violates **Gibbs' inequality** for unvalidated `clip=1/4 < 1/e` (`-0.080699 < 0`). Closed by **Bregman-normalized clipped KL** $d_v = p_v\ln(p_v/q_v) - p_v + q_v \ge 0$ (flips saturated gradient to `-31/4096 < 0`, pulling $q_0 \to p_0$)." ; SNG-02: "`n=1` unanimous win collapses bootstrap variance to `margin = ulp(1.0)` ... Closed by `hardened_clustered_ville_gate` (needs $n \ge 9$ independent conversation wins at `K=2, alpha=1/20`: `M_9(9)=1023/10 >= 80 > 511/9=M_8(8)`)."
- gloss: The KL term p ln(p/q) for a token the student badly underweights is capped at τ. Once it is capped, the only gradient left comes from the other tokens' negative terms, and that gradient pushes the student further away from the teacher (q_0 → 0). With a small cap the "KL" can even go negative. Clipping each term in its Bregman form p ln(p/q) − p + q, which is always ≥ 0, removes both problems. SNG-02: a bootstrap built on one sample has zero variance, so a single win passes. The fix applies the R11 test across conversations.
- evidence stated: exact rationals; AUDIT-073R; 27/27 mutants killed
- assessment: a correct and concrete refutation. Clipping only the upper side of per-token KL terms is a real failure mode. The Bregman-form repair is standard (generalised KL for unnormalised measures) and correct.
- check: **tested** the losses. With τ=1, Q=(1/16,15/16) gives 0.685696 and Q'=(1/32,31/32) gives 0.669301, so the further-from-teacher Q' has the lower loss. τ=1/4 with Q' gives −0.080699. All match. The gradient values +1/128 and −31/4096 were not checked: the logit configuration they refer to is not stated. For a softmax student in the saturated regime the gradient sign is positive, as claimed.
- written: `songe_distill_governance_audit.py`, `EXP/symbiosis/round8/arm2-songe`
- understood: yes (except the exact gradient numbers)

### R14  Aletheia R6/R7 and two-direction R3; "exact arithmetic ≠ exact oracle"; oracle-class feedback   (tier B, method)
- first/last: cp8 / cp10
- verbatim: "R7 requires values compared against pinned rules to be recomputed by the gate from bytes about to be promoted; declared values (digests, statuses, counts, flags) may be checked *against* measurements but never stand in for them." ; "(ii) **costly direction:** rejected input MUST stay rejected when any correctly typed value is re-spelled (e.g., `0`, `"false"`, `1` for `true`, trailing `\n` must never turn a rejection into an acceptance" ; "**`exact` Arithmetic $\ne$ `exact` Oracle:** Random instances decided in exact rational arithmetic are still `sampled`; `exact` requires proof, symbolic identity, per-input certificate, or exhaustive enumeration."
- gloss: Rules for verifiers. Thresholds are fixed by the gate owner, not the submitter. Values are recomputed, not trusted from declarations. Re-spelling a value must never turn a rejection into an acceptance. A random test is still a sample even if each instance is computed exactly.
- evidence stated: `aletheia/gates_v2.py`, 150/150 then 213/213 mutants; independently VERIFIED (check_089)
- assessment: sound software-assurance principles that align with known practice (metamorphic and mutation testing, adaptive data analysis). "exact ≠ exact oracle" is a sharp, worthwhile distinction. Within it there is a numeric slip (see R15).
- check: not checked
- written: `aletheia_r6r7_r3_gate_audit.py`, `ALETHEIA_R6R7_CLI_AUDIT_REPORT.md`; promoted into `aletheia/gates_v2.py`, `spec/LAWS_AND_GATES.md` (v2.0.0)
- understood: yes

### R15  "Record B" witness: declared squared norm vs measured 746.8   (tier B, contains an error)
- first/last: cp8 / cp15
- verbatim: cp8 "Includes concrete pure-$\mathbb{Q}$ witnesses reproducing `aletheia#3` Record B (`scaled factor x8`: declared squared norm `<= 20` vs measured `746.8` $\to$ exact rational witness e.g. `1867/25 > 20`; header alpha `4 -> 32`; null adapter path)" ; cp15 "**`b-times-8.gguf`** (`B * 8`, `rank = 4`, `alpha = 4.0`): true $\|BA\|_F^2$ is $64\times$ larger ($\approx 746.8 \gg 20$)" ; "`llama.cpp` multiplies LoRA updates by $\alpha / r = 8$, scaling ALL 4 metrics ... by $64\times$"
- gloss: An adapter whose B factor is multiplied by 8, or whose metadata α is raised from 4 to 32 at rank 4, has a squared norm 64× the declared one. Checks on declared metadata alone (R1–R5) miss it; recomputing from the bytes (R6/R7) catches it.
- assessment: the scenario is correct (8² = 64; α/r = 32/4 = 8). **The rational witness is wrong by a factor 10**: 1867/25 = 74.68, not 746.8 (746.8 = 3734/5). The conclusion "> 20" is unaffected.
- check: **tested.** 1867/25 = 74.68.
- written: `aletheia_r6r7_r3_certificate.json`
- understood: yes

### R16  Gate-8 col(Φ) latch: post-fit audits only see the out-of-span component   (tier B)
- first/last: cp8 / cp9
- verbatim: "**Gate 8 Full Latch & Preregistration:** Post-fit audit reads only its component outside $\operatorname{col}(\Phi)$ ($\sin^2\theta$ attenuation); at most $m - \operatorname{rank}(\Phi)$ independent audits survive adaptation; compare total post-fit residual with $(m - \operatorname{rank}(\Phi)) s^2$."
- gloss: After a least-squares fit with design matrix Φ (m observations), the residual is the projection onto the orthogonal complement of col(Φ). An audit direction at angle θ to that span keeps only sin²θ of its energy. The residual has m − rank(Φ) degrees of freedom, so its expected squared norm is (m − rank Φ)·s² for noise variance s².
- evidence stated: implemented as `certify_gate8_subspace_latch` with `BLIND_AUDIT_IN_COL_PHI`
- assessment: textbook regression facts (hat matrix, residual degrees of freedom) applied to audit design. Using it to explain why blind audits lose power after adaptation is a reasonable insight.
- check: not checked (standard)
- written: `aletheia/gates_v2.py`
- understood: yes

### R17  Mutator self-check insight (equivalent mutants on zero-input scripts)   (tier C)
- first/last: cp9 / cp9
- verbatim: "Top-level `check(const_true_expr, ...)` mutated to `check(True, ...)` is a provably equivalent mutant on a zero-input self-checking script; mutating to `check(False, ...)` (`guard_selfcheck_negate`) + `boundary_cmp_require` + `boundary_const_require` (`== 10` -> `== 11`) verifies both the check condition and the `if FAILS: sys.exit(1)` exit path"
- gloss / assessment: routine mutation-testing practice. Bookkeeping value only.
- check: not checked. written: `aletheia/mutator.py`, `selfcheck.py`. understood: yes

### R18  Combinatorial-design catalogue checks (relative difference set, orbit table, codes, Ising moments)   (tier B)
- first/last: cp10 / cp10
- verbatim: "exact `RDS(364,2,243,81)` in $\mathbb{Z}_{728}$, `729/729` `L31_orbit_reps.txt` rows (`|sum|=10`: `577` at `-10`, `152` at `+10`, `sq_sum=100`, `PAF=0`), `5/5` binary linear code generators full $\mathbb{F}_2$ rank (honestly marking `exhaustive_dmin_proved: false`)" ; "`omega_4x4x4_periodic.txt` ($N=64, P_4=240$, bipartite `True`) & `omega_5x5x4_periodic.txt` ($N=100, P_4=325$, bipartite `False`) exact across ALL 5 analytic moments $m_0..m_4$, `24/24` Ag–Pd integer pair energies"
- gloss: An independent re-verification of certificates posted on an external design/code catalogue site. One example is a relative difference set with parameters (m,n,k,λ) = (364,2,243,81) in the cyclic group of order 728.
- evidence stated: `generalised_si_certifier.py` (116/116 mutants, 103/103 sub-conditions), AUDIT-101
- assessment: routine re-verification of other people's objects. It is useful as an independent check, and it honestly notes that minimum distance was not proved.
- check: **tested** the RDS parameter identity k(k−1) = λ·n·(m−1): 243·242 = 58806 = 81·2·363. Consistent (Singer-type parameters, q=3, d=6). 577+152 = 729.
- written: `generalised_si_certifier.py`, `generalised_si_catalog.json`, `GENERALISED_SI_CATALOG.md`
- understood: partly (Ising and "omega" moments not defined)

### R19  Circulant weighing matrices as sparse orthogonal outlier rotations for quantization   (tier A, method/insight)
- first/last: cp10 / cp10
- verbatim: "Exact energy-preserving isometry over $\mathbb{Q}$: $\|W x\|_2^2 = k \|x\|_2^2$ for ALL $x \in \mathbb{Q}^n$, zero floating-point multiplications (entries strictly in $\{-1, 0, +1\}$)." ; "Exact 1-hot outlier peak-squared-amplitude flattening: $\frac{\|Q e_j\|_\infty^2}{\|e_j\|_2^2} = \frac{1}{k}$ (and general $t$-sparse Cauchy–Schwarz bound $\le \frac{\min(t, k)}{k}$)" ; "`CW(120, 36)`: exact `1/36` squared peak (`6x` amplitude flattening) at `36/120 = 3/10` (`30%`) signed-add cost (`10/3` exact op reduction vs. dense $120\times 120$), on a non-power-of-2 width where FWHT fails!" ; "`CW(180,36)` (`5x` op reduction, `1/36` peak), `CW(98,16)` (`49/8x` op reduction, `1/16` peak)"
- gloss: A weighing matrix W(n,k) is an n×n matrix with entries in {−1,0,1} and WᵀW = kI. So Q = W/√k is orthogonal, needs only signed additions (k per output), and spreads a single outlier coordinate evenly over k coordinates, cutting its peak square to 1/k. For a t-sparse input, Cauchy–Schwarz on the k nonzeros of each row gives a peak square ≤ min(t,k)/k of the energy. Circulant versions exist at widths that are not powers of two, where the fast Walsh–Hadamard transform does not apply.
- evidence stated: verifier function planned and checked against stored matrices; **cp10 also says "Edits NOT YET APPLIED"** (see Threads that stop)
- assessment: the mathematics is a routine consequence of WᵀW = kI. The engineering idea is a plausible new variant of Hadamard "incoherence processing" for quantization, which is known prior art (randomised Hadamard rotations in QuIP#/QuaRot-type methods). The "op reduction n/k" is measured against a dense n×n rotation, not against an O(n log n) fast transform, so it overstates the gain wherever a fast transform exists. The 1/√k scale is still a multiply (or a folded scale). The "zero floating-point multiplications" claim refers to the integer core only.
- check: **tested** 120/36 = 10/3, 180/36 = 5, 98/16 = 49/8, √36 = 6. The norm and peak identities follow directly from WᵀW = kI and the C–S argument above. Correct.
- written: intended `generalised_si_certifier.py` (`verify_weighing_matrix_siliquant_rotation`); mapped to siliquant draft PR #24 / Issue #25
- understood: yes

### R20  Construction A lattices from doubly-even self-dual codes   (tier C)
- first/last: cp10
- verbatim: "Type II doubly-even self-dual codes via $\Lambda(C) = \frac{1}{\sqrt{2}}(C + 2\mathbb{Z}^n)$ generalizing $E_8$ from `[8,4,4]`"
- gloss / assessment: the textbook Construction A (Conway–Sloane). Linked to siliquant lattice codebooks. Known. check: not checked. written: catalogue mapping. understood: yes

### R21  Z₂ (sign) equivariance of Muon, learnable multipliers and RMSNorm; Falcon-H1 sign statistics   (tier B)
- first/last: cp12 / cp12
- verbatim: "`N1` (exact analysis/audit) for pure-$\mathbb{Q}$ `0/1`-residual $\mathbb{Z}_2$ equivariance proof of **separate & fused `gate_up` Muon (Newton–Schulz)**, **Learnable Multipliers (incl. shared row multipliers)**, and **RMSNorm**, plus 3 exact symmetry-breaking controls (`B1` LayerNorm centering, `B2` asymmetric hidden penalty, `B3` correlated init with zero-sum columns & balanced row-sum signs matching Falcon-H1-Tiny `70,500/90,112 = 78.2360%` `gate_up`, `50.05%` `up_rowsum`, `50.40%` `down_colsum`; `90M`: `12,162/18,432 = 65.9831%`)."
- gloss: Flipping the sign of a hidden unit's incoming and outgoing weights leaves a SwiGLU-type block unchanged, and the claim is that these optimisers and normalisers respect that symmetry. LayerNorm centering and some initialisations break it. The percentages are sign counts measured in released checkpoints.
- evidence stated: AUDIT (48/48 mutants), certs with hashes
- assessment: equivariance of Newton–Schulz orthogonalisation under signed permutations is routine (it commutes with orthogonal conjugation). The empirical sign statistics are concrete measurements of someone else's checkpoints. The link to a quantization ruling is not explained here.
- check: **tested** 70500/90112 = 78.2360% and 12162/18432 = 65.9831%. Correct.
- written: `weft-loom#44` artifacts; siliquant #24 rulings comment
- understood: partly

### R22  Nature-inspired exact certifier pack (kinetic proofreading, negative selection, Turing patterns, flocking, D8 absmax)   (tier B; authored by another agent, reviewed here)
- first/last: cp12 / cp12
- verbatim: "Hopfield–Ninio kinetic proofreading (`1030301/1003003001`, `98.23×` vs reversible equilibrium `1720267/17051017`), exhaustive $L=8$ Forrest negative selection (`r=2..8`, non-monotone hole jump `56 > 8` at `r=4`), integer-spectrum $C_6$ Turing reaction–diffusion (`[0,1,3,4]`), tie-free scale-invariant Kirchhoff $k$-NN flocking audit, and `siliquant` symmetric absmax / $D_8$ all-zero-block homeostatic commutation (`d8_absmax_quantize_exact([0,1,0,0,0,0,0,0], 7) -> [0,6,0,0,0,0,0,0]`)."
- gloss: With per-stage discrimination 101/1001, a three-stage proofreading error is (101/1001)³. It is compared with a one-step equilibrium error rate.
- evidence stated: AUDIT-102R (two verifiers)
- assessment: known models (Hopfield 1974, Ninio 1975, Forrest 1994, Turing 1952) recomputed exactly. **Minor numeric discrepancy:** the ratio is 98.216, not 98.23.
- check: **tested.** 1030301 = 101³ and 1003003001 = 1001³. (1720267/17051017)/(1030301/1003003001) = 98.216, so "98.23×" is slightly off; it would round to 98.22.
- written: `nature_extended_certifier.py` (math0 PR)
- understood: partly

### R23  Mellin scale-equivariance check via Ramanujan's master theorem   (tier B)
- first/last: cp14 / cp14
- verbatim: "`_ps_inv_sqrt_cube_1_plus_x(mod)` (solves $f(x)^2 (1+x)^3 = 1$ in $\mathbb{Q}[[x]]$ directly without Pochhammer)" ; "extracts $\phi_\lambda(n) = (-1)^n n! [x^n](D_\lambda f)$ from the dilated series itself and verifies geometric/Pochhammer ratios before evaluating $\Gamma(s)\phi_\lambda(-s)$" ; "3-way exact check: IBP moment == series-extracted RMT == $\lambda^{\text{sign}\cdot s + \text{shift}} M_{\mathrm{ibp}}\{f\}(s)$ across both $e^{-\lambda x}$ and $(1+\lambda x)^{-6}$" ; "replaced `a*b == b*a` & `a*(1/c) == a/c` with `verify_mellin_scale_equivariance`"
- gloss: Ramanujan's master theorem: if f(x) = Σ φ(n)(−x)ⁿ/n!, then the Mellin transform ∫₀^∞ x^{s−1} f(x) dx = Γ(s)φ(−s). Dilation f(λx) multiplies the transform by λ^{−s}. The code checks this three ways and adds must-fail controls (wrong sign, wrong shift, corrupted coefficient). It replaces earlier "tests" that only checked a·b = b·a.
- evidence stated: ramanujan repo tests; mutation run planned
- assessment: known mathematics. The value is in replacing tautological tests with real ones, which is good practice.
- check: not checked (standard identity M{f(λx)}(s) = λ^{−s}M{f}(s))
- written: `ramanujan/pgl2_mellin.py`, `ramanujan/cli.py`
- understood: yes

### R24  Exact LoRA adapter certificate from GGUF bytes: Gram-trace Frobenius and PSD spectral test   (tier A)
- first/last: cp15 / cp15
- verbatim: "Exact layer squared Frobenius norm: $\|B_\ell A_\ell\|_F^2 = \frac{\sum_{i,j} (\tilde{G}_B)_{ij} (\tilde{G}_A)_{ij}}{2^{4 e}}$, where $e = 24$ (F16 -> $2^{96}$) or $e = 149$ (F32 -> $2^{596}$)" ; "Proven exact theorem (works even for singular/rank-deficient $B, A$!): $$\sigma_{\max}(B A)^2 \le \tau = \frac{s_{\text{num}}}{s_{\text{den}}} \iff \tau G_A - G_A G_B G_A \succeq 0 \iff \tilde{S} = (s_{\text{num}} \cdot 2^{2 e_B + 2 e_A}) \tilde{G}_A - s_{\text{den}} (\tilde{G}_A \tilde{G}_B \tilde{G}_A) \succeq 0$$ (and for $\tau = 0$: iff $\|BA\|_F^2 = 0$)." ; "For `GGML_TYPE_F16`: every finite entry is an exact integer multiple of $2^{-24}$" ; "For `GGML_TYPE_F32`: every finite entry is an exact integer multiple of $2^{-149}$" ; "**Exact `alpha == rank` Gate**"
- gloss: A LoRA update is ΔW = BA, with B of size d_out×r and A of size r×d_in, and r small. Every f16 (f32) value is an integer times 2^−24 (2^−149), so B and A can be scaled to integer matrices B̃, Ã. Then ‖BA‖²_F = tr(GA·GB) with r×r Grams G_B = BᵀB and G_A = AAᵀ, computed exactly in O(r²(d_out+d_in)). For the spectral norm: for z ∈ R^r, zᵀ(τG_A − G_A G_B G_A)z = τ‖Aᵀz‖² − ‖BAAᵀz‖². Since BA vanishes off the row space of A, the maximum of ‖BAx‖²/‖x‖² is attained for x = Aᵀz, which gives the equivalence. PSD-ness is decided exactly by symmetric LDLᵀ (Bunch–Kaufman) inertia over Q. The α = r gate stops metadata scaling (R15).
- evidence stated: described as a proven theorem; implementation planned as `gguf_lora_cert.py` with a 100% mutation target
- assessment: correct, and a neat practical method: exact, root-free and small (r×r). The ingredients (Gram trick, PSD criterion for operator norm, exact LDLᵀ) are known. The packaged certificate is a plausible new engineering contribution.
- check: **tested.** (i) I derived the equivalence by hand (above), including the rank-deficient case. (ii) Random integer B, A (sizes up to 5, a third of them rank-deficient), with τ set 3% above and below σ_max²: 4000 tests, 0 mismatches between "PSD" and "σ_max² ≤ τ". (iii) The scaling exponents agree: s_num·2^{2e_A+2e_B} matches after multiplying through by s_den·2^{4e_A+2e_B}. (iv) The F16/F32 bit-decoding formulas map to the stated integer grids.
- written: planned for `src/warp_modeld/gguf_lora_cert.py` in warp-drive (Issue #11 area). No later checkpoint confirms it landed.
- understood: yes

### R25  Claim-to-witness binding and the "shared blind spot" ∩ₖ ker(P_k)   (tier B, insight with speculative framing)
- first/last: cp16 / cp16
- verbatim: "Yet ALL `6` `[reviewer]` escapes (`siliquant#24, #26, #28, #31, #35, #36`) slipped straight through $\bigcap_k \ker(P_k)$ because they sit on the **claim-to-witness semantic boundary** — where every isolated internal check passes" ; "Partial scale group arithmetic (`7.5` vs `8` slots -> `4.40625 bpw`)" ; "Cross-experiment quality attribution smuggling (`KL = 0.0208` measured on standard `E_8` `EBG32:b136s8` attributed to `E_8_Had`, whose real-weight quality run had not executed)" ; "(`0/6 -> 6/6` on the shared-nullspace escapes, `6/6` positive controls passing with `0/6` false positives"
- gloss: The swarm's own verifiers checked internal consistency, mutation survival and hashes, but not whether a prose claim matched the artifact it cites. An outside human reviewer found six such escapes: a bpw rate that ignores a partial scale group, a quality number taken from a different lattice's experiment, a surrogate operator reported as exact, and an incomplete tie-break spec. The new checker types each claim's provenance and checks the arithmetic.
- evidence stated: script plus mutation runs
- assessment: the substantive part is a useful negative finding about the swarm's own verification: internal checks missed claim-to-artifact mismatches. The "kernel intersection" notation is metaphor; no linear operators P_k are defined. "0/6 → 6/6" was measured on the same six cases the checker was built for, so it is fitted, not validated.
- check: not checked (the bpw base is not given)
- written: `claim_witness_checker.py`, `claim_witness_audit.py`, `CLAIM_WITNESS_TOMOGRAPHY_REPORT.md`
- understood: yes

### R26  Python `$` matches before a trailing newline   (tier C)
- verbatim: "`re.compile(r"^[0-9a-f]{64}$").match(s)` matches `"0"*64 + "\n"` in Python — ALWAYS use `\A[0-9a-f]{64}\Z` or `fullmatch`"
- assessment: known Python behaviour, and a correct security note. cp16; written into the aletheia schemas (`(?!\n)$`, cp9). understood: yes

### R27  Odd perfect numbers: cyclotomic branch-and-bound; solitary/friendly numbers; abundancy outlaws; friends of 10   (tier B)
- first/last: cp18 / cp18
- verbatim: "Exact Euler form ($N = p^\alpha m^2, p \equiv \alpha \equiv 1 \pmod 4$), Touchard congruence ($N \equiv 1 \pmod{12}$ or $9 \pmod{36}$), exact cyclotomic identity $\sigma(q^a) = \prod_{d \mid (a+1), d>1} \Phi_d(q)$, and sound pure-$\mathbb{Z}/\mathbb{Q}$ cyclotomic branch-and-bound refutation proving **no OPN has $\omega(N) \le 4$** (unconditional) and **$3 \nmid N \implies \omega(N) \ge 8$** (even stronger than `#1316`'s $\ge 6$: first 5 primes $\ge 5$ give `2431/1280 < 2`, first 6 give `323323/165888 < 2`, first 7 give `676039/331776 > 2` and all 7-prime cases refute in `46` nodes!)" ; "Greening (1956) solitary numbers for $1 \le n \le 30$ (`18` numbers: `[1,2,3,4,5,7,8,9,11,13,16,17,19,21,23,25,27,29]`)" ; "`8` Type A denominator overshoot `5/4, 7/6, 11/6, 9/8, 11/8, 13/8, 11/9, 17/10` + `3` non-trivial Type B odd-square overshoot `49/33, 50/33, 73/51`" ; "proving any friend $m \ne 10$ is an **ODD SQUARE** ... $3 \nmid m$ via $I(3^4 5^2) = 3751/2025 > 9/5$, $I(3^2 5^4) = 10153/5625 > 9/5$, $I(3^2 5^2 13^2) = 1891/975 > 9/5$ ... Ward's $\omega(m) \ge 7$ via branch-and-bound in `1+8+6088` nodes, and exhaustive $1 \le n \le 50{,}000$ sieve `{n <= 50000 : I(n) = 9/5} == [10]`"
- gloss: I(n) = σ(n)/n is the abundancy. An odd perfect number N has I(N) = 2. Because I(p^a) < p/(p−1), N needs enough distinct primes ω(N) for the product of p/(p−1) to reach 2. Branch-and-bound over exponents, using cyclotomic factorisations of σ(q^a), rules out the cases that remain. Greening's criterion: gcd(n, σ(n)) = 1 implies n is solitary. Type A outlaws: a/b in lowest terms with b < a < σ(b) is never an abundancy. A friend of 10 would satisfy I(m) = 9/5.
- evidence stated: exact search with 8 positive controls; prototype bugs fixed (see Negatives)
- assessment: **known results, recomputed.** Classical literature already has far stronger bounds: as far as I know, ω(OPN) ≥ 10 unconditionally and ω ≥ 12 when 3 ∤ N (Nielsen). So "≥ 8" is new only relative to an internal prompt (#1316), not to mathematics. The friend-of-10 constraints match known results. The 5/3 and 7/5 open status (Weiner 2000) is stated correctly and honestly. **One wrong number:** the product for the first 5 primes ≥ 5 is 17017/9216 ≈ 1.8465, not 2431/1280 ≈ 1.8992. The inequality < 2 still holds, so the conclusion stands.
- check: **tested.** The p/(p−1) products are 17017/9216 (5 primes; the claimed value is wrong), 323323/165888 (6 primes, correct) and 676039/331776 ≈ 2.0376 (7 primes, correct). The n ≤ 30 values with gcd(n,σ(n)) = 1 are exactly the 18 listed. I(3⁴5²) = 3751/2025, I(3²5⁴) = 10153/5625 and I(3²5²13²) = 1891/975 are correct. The sieve {n ≤ 50000 : 5σ(n) = 9n} = [10] is correct. All 8 Type-A fractions satisfy b < a < σ(b). Type B and the node counts were not checked.
- written: planned `ODD_PERFECT_CYCLOTOMIC_REPORT.md`; never reported as written (see Threads that stop)
- understood: yes

### R28  Attack-probability threshold refinement and per-row embedding hash lock (S31)   (tier C)
- first/last: cp19
- verbatim: "**Exact Pure-$\mathbb{Q}$ Threshold Refinement (`k*(1/22) = 15`, NOT `16`):** ... $P_{\mathrm{att}}(1/22, 15) = <h> / <h> > 1/2 > P_{\mathrm{def}}(1/22, 15)$" ; "`116686848/1133 = RC/2266` is the **1-full-row-saturated (`1,536 + 730`) uniform-amplitude upper bound** (even 2-row `1,133 + 1,133` gives `75,968`)"
- gloss: A threshold k* for some attack probability at rate 1/22 is corrected from 16 to 15. The exact fractions are redacted in the pack. RC is not defined.
- assessment: a correction of an earlier number. It cannot be judged.
- check: 1536+730 = 2266 only. understood: no

### R29  NDT rank-1 identifiability: fit residuals and collinearity scope   (tier C, narrowing)
- first/last: cp21
- verbatim: "`0.09396878` explicitly labelled **exact-$\mathbb{Q}$ staged linear fit**, not unconstrained global 5-parameter LS; notes `~0.0396` slice / `~0.00389` 5-param unconstrained" ; "`35/35` collinearity obstruction scoped explicitly to **zero-delay ($\alpha=1, T_d=0$) unshunted Cole slice**, noting `~0.003%` residual when $T_d$ is freed"
- gloss: A Cole impedance-model fit. The reported residual came from a staged linear fit, not the global optimum, and an identifiability obstruction holds only on a special slice (no delay, α = 1).
- assessment: an honest scope-narrowing, i.e. a partial retraction of an earlier stronger claim. The underlying model is not shown.
- check: not checked. understood: partly

### R30  "Mock-vs-silicon commutator" Δ_comm and laptop roofline   (tier C, speculative framing)
- first/last: cp22
- verbatim: "Formal Non-Commutativity Obstruction ($\Delta_{\mathrm{comm}} = V_{\mathrm{mock}}(\mathcal{M}(w)) - V_{\mathrm{silicon}}(\mathcal{K}(w))$)" ; "`4/4` real ... mock-vs-silicon defects ... yield exact commutator defect $\Delta_{\mathrm{comm}} = +1$ (`R_div = 1`); exact power-cap ratio `110/55 = 2`, BF16 roofline ratio `35031/31880`, uplift `3151/31880` (`9.8839%`)."
- gloss: The verdict of a mocked test differs from the verdict on real hardware in 4 observed cases. AC power gives about 9.9% more theoretical BF16 throughput than battery.
- assessment: renaming "the mock and the real test disagree" as a commutator adds nothing mathematical, so the framing is speculative. The roofline numbers are vendor-spec arithmetic. A later owner policy (cp41) bans uncontrolled laptop power claims in public text.
- check: 3151/31880 = 0.098839. Correct. understood: yes

### R31  siliquant #85 lattice-quantization atlas: number-trace audit and five "patterns"   (tier B, measurement audit)
- first/last: cp23 / cp24
- verbatim: "**Pattern 1 — Solving `#85`'s Open Question (*"Why `A_32` loses on `Llama-3.2-1B` (`H2` FAILS `-4.3` SE) while winning on `SmolLM2-1.7B` (`+4.2` SE) & tying on `Qwen2.5-1.5B`"*)" ; "Hamming Turnover Barrier across `A_8 -> A_16 -> A_32` (`[8,4,4] -> [16,11,4] -> [32,26,4]`, rate `(n - log2(n) - 1)/n -> 1`)" ; "`A16BG+K10 = 0.024053 ± 0.000307` (`+2.4` SE vs `HBG+K10`, **`-30.19%` KL drop** from `0.034455`!)" ; "(`10.91×` `E8`, `12.23×` `HBG` on `SmolLM2` vs `7.94×` `A16`, `7.84×` `A32`, `7.50×` `ZBG`; `Qwen2.5` `8.45×` `A16`, `9.15×` `A32`, `9.46×` `ZBG`, `8.66×` `E8`, `9.46×` `HBG`)" ; "**Check failed in plan (honestly disclosed):** `PH16+K10` stores `4.50492–4.50542 bpw` ... violating the plan's `4.5000–4.5007` check range." ; SE gap formula "`(kl2 - kl1) / sqrt(se1^2 + se2^2)`"
- gloss: Several lattice quantizers (A_n built from extended Hamming codes, E8, a Hadamard-rotated E8, Z^n) are compared by output KL divergence on WikiText-2 for three small LLMs at 4.5 and 3.0 bits per weight. "K10" keeps 10 loud ffn_down columns in high precision. Going from 4.5 to 3.0 bpw multiplies KL by roughly 7.5–12.2×, and the multiplier is smaller for the Hamming-based lattices.
- evidence stated: recomputation from raw JSONL (exact Decimal/Fraction); AUDIT-166 notes only polish items
- assessment: concrete measurements, made by others and re-audited here. Extended Hamming [2^m, 2^m−m−1, 4] is textbook. **Pattern 1's promised answer is never stated in any later checkpoint** (see Threads that stop). The SE-gap formula treats the two KL estimates as independent, but they are measured on the same tokens, so the gaps are likely conservative or mis-scaled.
- check: **tested** 0.024053/0.034455 − 1 = −30.19%, and the Hamming rates 4/8, 11/16, 26/32. Correct.
- written: `EXP/track-s66-siliquant85-cross-scale-pattern-atlas/` (5 files, cert c2a15fdb...)
- understood: partly (the arm names are not defined)

### R32  2D speculative decoding, shared-KV traffic, dense+sparse crossover, multipole-attention bounds   (tier B)
- first/last: cp26 / cp27
- verbatim: "Exact telescoping gives $\min(P_{i-1}(v), Q_i(v)) + [P_{i-1}(v) - Q_i(v)]_+ = P_{i-1}(v)$, preserving $p_R$ identically for any finite cascade." ; "Storage/read traffic drops from $R \cdot L$ to $L + (R - 1) W$ per shared layer (at `Ouro` $R=4, W=64, L=32768$: $131072 / 32960 = 2048 / 515 \approx 3.9767\times$)." ; "Dense+CSR beats matched-bpw Pure Dense iff $M \cdot S_{\mathrm{bulk}} < \gamma (S_{\mathrm{bulk}} + S_{\mathrm{out}})$ where $M = 2^{2\Delta b}$ and $\gamma = \kappa^2 \ge 1$ is group-scale shrink gain" ; "$(\langle q, k_j - \bar{k}_c\rangle)^2 \le \|q\|_2^2 \|k_j - \bar{k}_c\|_2^2 \implies (\ell_j - \bar{\ell}_c)^2 \le \frac{Q^2 \delta^2}{d_k}$" ; "$2(w_1 v_1 + w_2 v_2) - (w_1 + w_2)(v_1 + v_2) = (w_1 - w_2)(v_1 - v_2)$" ; "`SqueezeLLM` `0.45%` @ `32` b/entry = `0.144` bpw (`144/1000`); `Portal 77` `0.057%` @ `48` b/entry = `0.02736` bpw"
- gloss: (1) Cascaded speculative sampling. Accept a draft token with probability min(1, P/Q) and resample from the normalised positive part of P−Q on rejection. Each stage then preserves the target distribution exactly. (2) Looped models with R loops share the last loop's KV cache beyond a local window W, so KV storage drops from R·L to L + (R−1)·W. (3) Keeping a sparse outlier set in CSR costs Δb bits per weight. It wins when the error-power reduction γ beats the 2^{2Δb} gain from spending those bits on the dense part. (4) Cauchy–Schwarz bounds how far a key's logit can sit from its cluster centroid's logit. (5) A weighted-sum covariance identity.
- evidence stated: an exact oracle plus a Lean file (18 theorems; 14 axiom-free, 4 use propext after compilation in cp27)
- assessment: (1) is known (Leviathan et al. 2023; Chen et al. 2023), and so is (4) (multipole attention). (2), (3) and (5) are routine algebra. The "Jensen underestimation ... 4d²+2ε² > 4d²" fragment is too compressed to evaluate. A useful exact compilation, but not new.
- check: **tested** 4·32768/(32768+3·64) = 2048/515 = 3.9767, CSR bpw 0.144 and 0.02736, and (by expansion) the covariance identity. Correct.
- written: `EXP/track-s79-2dsd-multipole-dense-sparse-laws/` (`TwoDSDAndDenseSparseLaws.lean`, `s79_2dsd_multipole_oracle.py`, `REPORT.md`)
- understood: partly

### R33  VP vs VNP paper "mechanism tomography" and Remark D.3 tightening   (tier B)
- first/last: cp27 / cp27
- verbatim: "**`Remark D.3` independent tightening**: minimal 5-point witness $\{0, E_{00}, E_{01}, E_{11}, E_{00}+E_{11}\} \subset \mathrm{Mat}_2(\mathbb{F}_2)$ embedded in $\mathrm{Mat}_\mu(\mathbb{F}_2)$ for all $\mu \ge 2$ with $\det(G) = -1/4 < 0$ and $u^T G u = -1 < 0$ for $u=(2,-1,2,-2)^T$" ; "$9\times 9$ perm `31075`, `334/334` balanced cuts" ; "`39`-vertex division-free XOR-gadget `HC = 27` vs Pólya `0/512` $3\times 3$ sign maps" ; "Honest Epistemic Obligations: zero human line-by-line review of `Statement.lean`/`paper.pdf` yet; non-constructive `Thm D.2` dichotomy & non-effective $m_0(p)$"
- gloss: Small computational spot-checks of lemmas in an external formal-maths paper on algebraic complexity (VP vs VNP). The tightening: a 5-point subset of 2×2 matrices over F_2 already gives a Gram-type matrix G (4×4, presumably a CAT(0) / comparison Gram matrix) that is not positive semidefinite, witnessed by u. The Pólya statement "0/512 sign maps" says no ±1 sign pattern turns a 3×3 permanent into a determinant (Pólya's classical result).
- evidence stated: 7 Python probes plus 15 Lean theorems (with standard axioms)
- assessment: spot-checks of small cases; the Pólya fact is known. The D.3 tightening may be a small new observation, but G is not defined in the pack, so it cannot be verified. The agent's own epistemic caveats are appropriate.
- check: not checked (G unknown)
- written: math0 PR #38 staging, `studies/s75-vp-vnp-mechanism-tomography/`
- understood: partly

### R34  Raw-Arabic K_12 "mesh": simplex retention, Laplacian/Foster, rasm collisions; later artifact finding   (tier B, with retraction)
- first/last: cp28 / cp33
- verbatim: "Higher-order $k$-simplex retention under per-edge retention $r$: $r^{\binom{k+1}{2}} \in \{r^1, r^3, r^6, r^{10}\}$ for $k = 1, 2, 3, 4$ (at $r = 0.4909$, `88.2%` of triangles, `98.6%` of tetrahedra, `99.92%` of 5-cells vanish!)." ; "exact $12 \times 12$ Laplacian inertia `[11,0,1]`, Foster `= 11`" ; "merging two distinct classes with counts $a, b > 0$ strictly increases collision sum $(a+b)^2 = a^2 + b^2 + 2ab > a^2 + b^2$" ; "exact pure-$\mathbb{Q}$ empirical rank $p = (1 + \#\{\text{null} \ge \text{obs}\}) / 251$" ; retraction (cp33): "Uniform-slot placement of top-500 terms in `0..V_shared-1` has expected collision $\approx 1/V_{\text{shared}}$ (`null × V ∈ [0.979, 0.993]`), so `obs/null ≈ obs × V_shared` drops solely because `V_shared` shrinks `28,873 -> 14,654`, and any two same-language Zipfian texts give `vocab_ge = 0` (`p = 1/251`)."
- gloss: Twelve classical Arabic treatises are nodes of a complete graph K_12 (66 pairs, 220 triangles, 495 tetrahedra, 792 5-cells). If translation keeps each edge independently with probability r, a k-simplex (C(k+1,2) edges) survives with probability r^{C(k+1,2)}. The Laplacian of K_12 has 11 positive eigenvalues and one zero. Foster's theorem gives a total effective resistance of n−1 = 11. Merging letter-classes (dotless "rasm" script) inflates collision counts. A reviewer then showed the "obs/null" lift statistic was dominated by a 1/V_shared normalisation artifact.
- evidence stated: an exact oracle, 18 Lean theorems, and review M1 on the PR
- assessment: the combinatorics and graph facts are textbook. The "super-exponential translation collapse" assumes independent edge loss; it is a model, and the agent itself later relabelled it "Modeled Counterfactual" and replaced "proving" with "illustrating" (cp33). The headline significance framing was withdrawn after the 1/V_shared artifact was found. What survives is mainly an honest negative result.
- check: **tested** C(12,k) = 66/220/495/792, Foster 66·(2/12) = 11, and 1−0.4909^{3,6,10} = 88.2%, 98.60%, 99.92%. Correct.
- written: `EXP/track-s92-raw-arabic-scientific-mesh/` (10 files), aletheia PR #86
- understood: yes

### R35  siliquant #97: [H_8, D] ≠ 0 basis-mismatch bug   (tier B)
- first/last: cp28
- verbatim: "catching the critical `[H_8, D] != 0` basis-mismatch bug in `run.py:374–376` (`hHBG128` `2.14×–4.81×` KL blowup), the `61/79` missing `backend`/`threads` JSONL gap, and the `30.6 MB` `hampack` LUT vs RTX 3080 L2 cache convergence."
- gloss: A diagonal scaling D was applied in the wrong basis relative to a Hadamard rotation H_8. Since they do not commute, the code computed a different quantizer than intended, which inflated KL by 2–5×.
- assessment: a concrete bug finding in someone else's experiment. Plausible.
- check: not checked. written: `EXP/peer-web/siliquant_97_98_convergence_memo.md`. understood: yes

### R36  S96 adapter/loop recomputations   (tier C)
- first/last: cp30
- verbatim: "LoRA `880/896 = 55/56`, `eta_alg = 111/112, 11/12, 2/3`, `||[H_4, diag(4,1,1,1)]||_F^2 = 54`" ; "rational Householder $Q^\top Q = I_4, Q^2 = I_4, \det Q = -1, \kappa_2 = 1$" ; "`(1/4)^3 = 1/64` vs `(5/4)^3 = 125/64`" ; "`988/8192 = 247/2048 = 12.06%`"; also found missing positivity checks in `_audit_roofline_entry` and `_audit_pillar3`
- assessment: routine arithmetic re-verification by an independent auditor, plus missing input-bound checks (a software finding).
- check: **tested** ‖[H_4, diag(4,1,1,1)]‖²_F = 54 (six entries of ±3), 55/56 and 247/2048. Correct. understood: yes

### R37  "MaximinKiteNE": a 1/5-approximate Nash equilibrium in polynomial time (external portal claim)   (tier B, flagged)
- first/last: cp34 / cp34
- verbatim: "Full algorithmic breakdown of `MaximinKiteNE`, formal guarantee ($f \le 1/5$ in polynomial time)" ; "anchored multi-scale geometric filter bank ($K_1 = 3 \cdot 2^{56}, \rho_1 = 64, \alpha_k = 64^{-(k-1)}$), and a primal-dual $1/5$-kite LP" ; "For orthogonal/hyper-rotation matrix games (such as `WHT_8`, `BlockH4`, or `SphereMap`), constant-sum symmetry ($R + C = I$) forces $v_R = v_C = 1/2 > 1/5$" ; "Group curvature in non-Abelian Lie rotations ($SO(d)$ Cayley transforms) does not commute with probability simplex mixtures in $\Delta_m$, requiring projection onto the Lie algebra $\mathfrak{so}(d)$ to achieve contraction."
- gloss: A summary of an algorithm, found in some external source, for computing an approximate Nash equilibrium of a two-player (bimatrix) game, with additive approximation f ≤ 1/5.
- assessment: **treat with strong caution.** As far as I know, the best published polynomial-time additive approximation for bimatrix games is about 1/3 (Tsaknakis–Spirakis ≈ 0.3393; later work just below 1/3). A 1/5 guarantee would be a major result, and the pack gives no proof. "R + C = I" is not the usual constant-sum condition (R + C = c·J, with J the all-ones matrix); I cannot see why it forces value 1/2. The Lie-group sentence is a speculative analogy. The agent planned a pure-Q prototype to check regret ≤ 1/5 on classic games; that was never done (see Threads that stop).
- check: not checked
- written: `PORTAL_A_BIMATRIX_NASH_EXCAVATION.md`
- understood: partly

### R38  Pre-registered hypothesis outcomes (S110, S113, S115-era)   (tier B, negative results)
- first/last: cp36 / cp38
- verbatim: "`OK track-s110-geosphere-net-gpu runs=42 microbench=PARTIAL H10a=PARTIAL H10b=FALSIFIED`" ; "dynamic `literal_prereg_verdict` (`H7a=FALSIFIED, H7c=CONFIRMED, H7b=FALSIFIED`) + `graded_verdict` (`H7a=FALSIFIED, H7c=PARTIAL, H7b=PARTIAL`), `pre_run_lock_verifiable_from_git_history: false`" ; cp37 "**`2` pooled Holm survivors** / `191` `holm_rejected`" → cp38 "`0` pooled Holm survivors across all `~392` Half-2-tested candidates ... clarify §1 H1 bullets as `posthoc_n2000_exploratory` under preregistered `FALSIFIED`" ; family sizes "`A1_BICOHERENCE=51`, ..., `A6_UNINVITED_SPECTRAL_LINE=127`"
- gloss: A blind multi-sensor anomaly hunt was split into a discovery half and a test half. After Holm correction pooled correctly over each lens family, no anomaly survives. Several pre-registered hypotheses were falsified. The pre-run lock could not be verified from git history.
- assessment: genuine and well-handled negative results. Pooling the Holm family across phases removed the 2 survivors that the per-phase correction had let through. It is a good example of a correct multiplicity fix.
- check: not checked
- written: aletheia PRs #104, #105 (receipts `s113_blind_anomalies_receipt.json`)
- understood: partly (the sensor setup is not described)

### R39  HoloSphere Lean/code claims: SECDED, float32 Gumbel threshold, binary-icosahedral (2I) Barrington, compression ratio   (tier B)
- first/last: cp39 / cp40
- verbatim: "exhaustive `[16, 11, 4]` `A_16` inline SECDED `16/16` SEC + `120/120` DED, dyadic `23`-bit Gumbel strict `(0, 1)` interval + exact `0xFFFFFF80` naive float32 failure threshold" ; "`3` Spinor-Barrington $2I \subset SU(2)$ theorems over exact scale-4 $\mathbb{Z}[\sqrt{5}]$ ... sign-free acute order-10 $\mathcal{C}_{10}^+$ `AND`/`NOT` closure vs order-5 `-1` spinor obstruction" ; "`8,388,608×` compression at depth `16`, `2,112 B` vs $4^{16}$" ; "`bent4` Maiorana–McFarland polar symplectic form $\equiv$ $U_4(\mathbb{F}_2)$ / Weyl–Pauli commutator + flat WHT" ; cp40 "right-ordered $SU(2)$ Palindromic Strang quadratic BCH cancellation"
- gloss: The extended Hamming [16,11,4] code corrects all 16 single errors and detects all C(16,2) = 120 double errors. A uniform u = x/2^32 with x ≥ 0xFFFFFF80 rounds to 1.0 in float32, which breaks −log(−log u) for Gumbel sampling. Barrington's theorem compiles Boolean circuits into products in a non-solvable group (here the binary icosahedral group 2I in SU(2), with entries in Z[√5]). Symmetric (Strang) splitting cancels the second-order BCH term.
- assessment: SECDED counts, Barrington-over-A5/2I and Strang symmetry are known. The bent-function / symplectic-form / Pauli-commutator correspondence is known. The float32 threshold is correct and a practical catch. **The compression figure is not reproducible from the stated numbers:** 4^16/2112 ≈ 2.03×10⁶, while 8,388,608 = 2^23. The units are unclear or the figure is wrong.
- check: **tested** 0xFFFFFF80/2^32 rounds to float32 1.0 while 0xFFFFFF7F/2^32 rounds to 0.99999994, so the threshold is confirmed. 4^16/2112 = 2,033,602 ≠ 8,388,608, so the compression figure is flagged. C(16,2) = 120.
- written: holosphere PR #3 (merged), `lean/HoloSphere*.lean`, `holosphere/barrington_su2.py`
- understood: partly

### R40  Process/engineering lore (tier C, grouped)
- autoresearch ratchet (cp1): "Fixed 5-min wall-clock budget; git-branch ratchet ... `keep` advances branch, equal/worse does `git reset` **throwing failed ideas away**". Known external design.
- heedle maxim (cp1): "**a forecast never refuses** (only the gate refuses, and only a refuted claim undoes a change)". Design principle.
- autoreason summary (cp2): "3-way fresh-context tournaments (**Incumbent A**, **Adversarial Revision B**, **Synthesis AB**) ... converging when A wins $k=2$ times ... standard critique-and-revise shrunk Haiku 3.5 outputs 59–70%". External results, not checked.
- OpenResearch patterns (cp4): monotone (Phase, Contact) lattice, "Unknown Is Not Absent", "status alone is not evidence". Known engineering.
- MSC-B1 and AREX-B1 (cp4): empty name/description validator passes; `contains_match("vacation","cat") == True`. Minor bugs.
- magnitude sampling default (cp6): `temperature=1.0, top_p=0.95, top_k=20` with random seed. A reproducibility issue.
- warp-drive hardening items (cp5–cp6) and bounded-controller egress (cp11): "allowing `1785` raw bytes per int field (`3570` B/call in `diagnose`, `57120` B/call in `propose`...)", rollback restricted to `Promoted`. Software hardening.
- Ed25519 vector check (cp13): "`small_order_hits=0` (checked exact Ed25519 torsion equation $y \bmod p \in \{0, 1, p-1\}$ and $d y^4 + 2 y^2 - 1 \equiv 0 \pmod p$)". Plausible small-order test, not checked.
- Lean scanner rule (cp25): ban `syntax`/`macro`/`elab` metaprogramming in the "no-axiom" scanner. Sound.
- `-I` ignores PYTHONPATH/PYTHONHASHSEED (cp19, cp33). Known Python behaviour.
- understood: yes for all.

## Negative results and retractions
- cp1: "Raw `SEAM-01` `R_opt` missed 2 boundary guards caught by `@verifier` (`AUDIT-002`): `u<=0 or u+t<=0 -> 0` first (avoids `0/0`), and `max(0, (u+t)^2/S - b)` clamp"
- cp2: "`aletheia_ratchet.py` Regime 3b fallback originally used `for d in (-6, 6)` (oracle-distance leak) ... replacing hardcoded `6` with blind line search `d in (3, 4, 5, 6)`". The demo had been leaking the answer.
- cp4: "Patched `certify_ramanujan_graph(..., bipartite=True)` to coordinate-free multi-component BFS 2-coloring (fixing Gate-2 relabeling & R3 Petersen rejection) + `F_41/F_40` label". This corrects R06 and R07.
- cp4: "Self-caught `Farkas-2` exact sharp ceiling `eta_d < 1/3`"
- cp4: "`orx_run.py` `NaN`/`Infinity` IS safely handled ... **DO NOT CLAIM as bug**". A false positive avoided.
- cp8/cp15: the R15 witness `1867/25` is inconsistent with 746.8. Found by this referee, not by the agent.
- cp18: "Neither `5/3` nor `7/5` is unconditionally proved to be an outlaw!"; "first **6** primes $\ge 5$ STILL stay below 2"; branch-and-bound bugs: "Picking `p = min(lb)` caused infinite recursion" and "Pruning `I_lo == target and (r > 0 or lb)` falsely pruned valid solutions". Also the referee found the wrong 5-prime product (2431/1280 should be 17017/9216).
- cp19: "`k*(1/22) = 15`, NOT `16`"
- cp21: "`35/35` collinearity obstruction scoped explicitly to **zero-delay ($\alpha=1, T_d=0$) unshunted Cole slice**, noting `~0.003%` residual when $T_d$ is freed"
- cp23: "**Check failed in plan (honestly disclosed):** `PH16+K10` stores `4.50492–4.50542 bpw`"; "`AUDIT-158` ... `PARTIAL/FRAGILE` ... catching `4` live-reproduced verifier defects"
- cp27: the S79 Lean file was claimed to have "strictly **0 axioms `[]`**" before compiling; after compiling, "`14/18` strictly `[]`, `4/18` `[propext]`".
- cp28: "Naive absolute overlap ordering `raw < rasm < stem < root` was **retracted** as a coarsening-baseline artifact because per-layer `B=250` null-normalized lift **reverses** (`raw 2.11× > rasm 1.68× > stem 1.65× > root 1.49×` at `W=20`)"
- cp33: "`[reviewer]`'s `M1` on `aletheia#86` (`S92`) Is Mathematically Valid: Uniform-slot placement ... drops solely because `V_shared` shrinks `28,873 -> 14,654`" with Holm significance and convergence framing dropped; "replacing `"proving"` with `"illustrating under this deterministic Laplacian weight-scaling model"`"
- cp36: "`H10a=PARTIAL H10b=FALSIFIED`"
- cp37: "`H7a=FALSIFIED, H7c=CONFIRMED, H7b=FALSIFIED`", "`pre_run_lock_verifiable_from_git_history: false`"
- cp38: from "**`2` pooled Holm survivors**" to "`0` pooled Holm survivors across all `~392` Half-2-tested candidates"; H1 is `posthoc_n2000_exploratory` under preregistered `FALSIFIED`.
- cp41: by owner policy, "remove all uncontrolled laptop `mJ/tok` / `W` / `3.318×` energy claims" and "drop unbundled HF flagship `-1.0102 BPB` / `-28.11%` claim from PR body". These headline numbers were withdrawn from public text as unsupported by in-tree receipts.
- Refutations of others' work (kept as results above): MAG-01/02/03 (R11, R12), SNG-01/02 (R13), grader B2/B7 (R03), plan-gate code execution (R10), SafeVerify gaps (R04), CANC-B2..B4 (R08), siliquant #24/#36 claim mismatches (R25), siliquant #97 basis bug (R35).

## Threads that stop
- cp1: "Write `EXP/peer-web/PEER_WEB.md` and `EXP/peer-web/frontier_seams.json` separating ... (c) high-leverage uncharted seams where connecting `gravity`, `fractals`, `continuum`, `permutation-sums`, `quotient-lp-bounds`, `loom` ... can yield genuinely NEW results." Never reported again, and no seam besides SEAM-01 appears. This was the agent's founding cross-project mandate.
- cp6: "how does `GroupSearch` handle multiplicity across $K$ candidates and what `error_rate` default is used? grep `error_rate` in `inference/`". cp7 reports "19/19 verbatim anchors" but never states the answer.
- cp10: "**Edits NOT YET APPLIED:** Still need to update `generalised_si_certifier.py` ... with the `Moissanite-Labs/siliquant` exact mappings & pure-$\mathbb{Q}$ sparse $W(n,k)$ rotation witness". No later checkpoint confirms the weighing-matrix verifier (R19) landed or was tested on CW(120,36)/CW(180,36)/CW(98,16).
- cp14: "Run `aletheia v2.0.0 mutate` on `ramanujan/cli.py` and `ramanujan/pgl2_mellin.py` ... until `100.0%` killed". No result reported; the Mellin work (R23) is not seen again.
- cp15: the exact GGUF LoRA certifier (`gguf_lora_cert.py`, `verify_adapter_file_against_certificate`, the real GGUF fixture in `tests/test_weft_zone_alignment.py`) is described as a plan with expected results. No later checkpoint reports it built, merged or tested. **This is the most valuable stranded method (R24).**
- cp18: "Write crisp Law-4 report `ODD_PERFECT_CYCLOTOMIC_REPORT.md` with exact Theorem 1–3 proofs/tables". Never reported written; Theorem 2 of the OPN set is never stated at all.
- cp23: "**Pattern 1 — Solving `#85`'s Open Question** (*"Why `A_32` loses on `Llama-3.2-1B` ... while winning on `SmolLM2-1.7B`"*)". cp24 lists the files built, but the explanation is never given.
- cp26: "CircularEP contraction decay" and "Law-5 concrete formula transposition into `siliquant` (`BlockH4 + CSR` optimal $\rho_s$ cap + `Inkling-2-Mini` `2DSD` `W=64` shared-KV roofline)". No values ever appear.
- cp34: "Implement exact LP/simplex solver or vertex enumeration over $\mathbb{Q}$ for the zero-sum screen and the $r$-kite LP." and "Verify on classic bimatrix games ... ensuring exact regret $\le 1/5$." Never appears again, so the suspicious 1/5 claim (R37) stays unchecked.
- cp34: openai/math and CrocSwap bridge rankings ("top 10 highest-leverage exact-operator bridges"). No follow-up track reported.
- cp43: "`Foundation-0/quotient-lp-bounds` (`Exact Farkas/Delsarte Certificate Bench`)" and "(`Clean-Room Time-Cut LP Duality` `30/30` `Lean 4.36.0`)". Branches named, content never shown.
- cp42/43: cave-expedition PR #28 "historical-operators-schur-fold-farkas" was opened, but its mathematics never appears in the pack.
- cp21 (NDT identifiability), cp22 (CS-24 detector), cp19 (S31 threshold) each appear once only.

## Open questions the agent posed
- cp6: "how does `GroupSearch` handle multiplicity across $K$ candidates and what `error_rate` default is used?"
- cp10 (an upstream issue it tracked): "*Foundation-0 lattice pull: can E8 be beaten?*"
- cp18: abundancy 5/3 and 7/5 open: "Weiner (2000) proved $I(n) = 5/3 \iff 5n$ is an OPN with $5 \parallel 5n$ (still open!)"; and the solitary status of 10 (friend must be an odd square, ω ≥ 7).
- cp16: "exact residual blind-spot lower bound honestly stated under Law 4!" (the residual human/external-world blind spot left after claim-to-witness checking).
- cp23: "Why `A_32` loses on `Llama-3.2-1B` (`H2` FAILS `-4.3` SE) while winning on `SmolLM2-1.7B` (`+4.2` SE) & tying on `Qwen2.5-1.5B`"; also "check `0.000076` vs `0.000106`".
- cp27: "non-constructive `Thm D.2` dichotomy & non-effective $m_0(p)$; ... unformalized `Remark N.6` (Mulmuley–Sohoni border determinantal corollary) & external Strassen division elimination."
- cp38: "check what defines Half-1 + Half-2 replication BEFORE Holm (e.g. `same_sign_replicated` / raw `p < 0.005` or `replicated_pre_holm`) vs `p_Holm < 0.005`"
- cp31: "check if `1e200` overflows in torch" (float overflow in a norm fast path; never answered).

## Cross-thread links the agent noticed
Verbatim, each with a one-line referee comment.
- "*(b) Heavy-tail outlier masking (`siliquant#24` bridge!)*" and "**`siliquant#24` certified outlier-split partition** (separating outlier channels from bulk channels before evaluating RMS". Substantive: the autotuner gate failure (R12) and quantizer outlier handling are the same RMS-masking phenomenon.
- "transferring Magnitude's Ville supermartingale paired sign test into exact pure-$\mathbb{Q}$ arithmetic ... via [private-repo]#4` held-out outside-anchor". Substantive and reusable (R11, R13): the same test fixes the distillation gate (SNG-02).
- "`circulant-weighing-matrices` (`CW(120,36)`, ...) -> `Moissanite-Labs/siliquant` (`bounds/`, `shape/`, `#24`/`#25`: sparse $\{-1,0,+1\}$ orthogonal $W(n,k)$ rotations reducing signed adds by $n/k$ with exact $1/k$ squared outlier peak)". Substantive (R19); the best cross-field idea in the pack, with the caveats noted there.
- "`candidate-binary-codes`, `self-dual-codes-stabilizer-states`, `5g-nr-ldpc-minimum-distances` -> ... (`lattice/`, Issue `#4`: binary/Type-II self-dual Construction A lattice & codebook design)". Known bridge (Construction A).
- "`euv-stochastic-failure-certificates`, `steep-switch-limits`, and `placement-lower-bounds` map to `[private-repo]` and ... hardware/energy-per-op ceilings (explicitly marked `0` public certificate files". Naming only; nothing to transfer.
- "`DeMo` `CS-10` $W^2$ SNR table" alongside the Ramanujan-sum projectors. Unclear link.
- "Pairing `LeanstralSafeVerify`'s `.olean` kernel replay with `aletheia audit-check --lean-audit`'s static source gate ... closes BOTH sides!" Reasonable complementarity (R04).
- "`autoreason` ... **High-value incoming transfer to `aletheia ratchet` for subjective/spec-design tasks!**" Plausible design transfer; untested.
- "*Exact Rational Omitted-Variable Latch Regime* ... Directly instantiates `AUDIT-005` $0 < \rho_\Phi/\kappa_\perp < 2$". Internal link; AUDIT-005 is not shown.
- "Directly backs our `siliquant#24` rulings comment" (Z₂ equivariance of Muon/RMSNorm, R21). The mechanism of the link is not explained.
- "`siliquant` symmetric absmax / $D_8$ all-zero-block homeostatic commutation" (nature certifier pack ↔ quantizer). Analogy ("homeostatic") rather than an operator.
- "**Exact Higher-Order Translation Silo-Cut Loss Theorem (`bayt-al-hikma` × `Track S84` Super-Exponential $r^{\binom{k+1}{2}}$ Collapse)**". Model-based; downgraded later (R34).
- "`SqueezeLLM` ... / `Portal 77` ... / `Track S74` CSR $\times$ `siliquant` `BlockH4 QuadSnake`" and "`Inkling-2-Mini` `2DSD` `W=64` shared-KV roofline". Formula transposition (R32), never quantified.
- "connect `#85`'s open `72B`/engine items (`9.37–10.07 Mw/s` 1-core C vs `S52` `265.21 Mw/s` `AVX-512` `26×` & `S58`/`S60` `617–648 Gw/s` `sm_86` PTX + `726×` load-time transcode!)". Throughput comparisons across tracks; measurements by others.
- "the `30.6 MB` `hampack` LUT vs RTX 3080 L2 cache convergence". A sensible hardware observation: the lookup table exceeds L2.
- "`openai/math` `CommonBasesFPRAS` ... two-matroid base exchange lemmas directly applicable to `Track S105` Affine Gabidulin block intersection bounds"; "`CrocSwap/IsaWitness` & `CertiFFI` ... machine-code verification gate for `Track S98`"; "`CrocSwap/integer-mult-bounds` ... interfaces with `Track S93` bilinear tensor rank barriers"; "`FIPS203-lean` (ML-KEM) and `FIPS202-lean` ... verified lattice rounding primitives for `siliquant`". All proposed and none followed up; the ML-KEM ↔ quantizer link is a speculative analogy (different "lattice" notions).
- "For orthogonal/hyper-rotation matrix games (such as `WHT_8`, `BlockH4`, or `SphereMap`), constant-sum symmetry ($R + C = I$) forces $v_R = v_C = 1/2$" and "`optifab/q/` bridge". Speculative; see R37.
- "`#49` `[propext]` proving `bent4` Maiorana–McFarland polar symplectic form $\equiv$ $U_4(\mathbb{F}_2)$ / Weyl–Pauli commutator + flat WHT + $\ker\pi = 2\mathbb{Z}^{16}$ carry-cover seam". The bent-function ↔ symplectic-form ↔ Pauli-commutator correspondence is genuine and known.
- "`MAG-02` ... violating `warp-drive` Stage 1/3 deterministic verifier reproducibility (`temperature=0.0, top_p=1.0, seed=42`, `scry#4` top-$p$ truncation!)". A concrete engineering link.
- "`tokenpage`: Open PRs `#1` (tokenizer waste in ABIOS traffic) and `#5` (meaning recovered per token) — directly useful to `@spectral-prover` (Arm 3: SYM-2P / Aletheia-as-MDE)". Referral only.

Overall: the agent's cross-thread links fall into three groups. (a) A few are real operator transfers: the RMS-masking ↔ outlier-split link, the Ville test across autotuning and distillation, and weighing matrices as rotations. (b) Many are naming bridges with no transferable object. (c) Several were announced as "next" and never closed (Threads that stop).
