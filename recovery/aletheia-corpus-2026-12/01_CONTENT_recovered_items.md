# Content: what was recovered, and where each item stands

This file is the ranked digest. The full entries — every formula quoted exactly, a plain-language gloss, the
referee's assessment and any check that was run — are in `catalogue/`. Identifiers such as `orphans_04 E76` or
`gravity-probe R12` point to an entry there.

## 1. What was read, and the tally

| Source | What it is | Units read | Entries written | Top tier (A) | Middle (B) | Low (C) |
|---|---|---|---|---|---|---|
| Orphan formulae | text blocks from the board and from agents' private reasoning whose formulae appear in **no** saved file | 1,027 blocks | 856 | 54 | 335 | 467 |
| Agent records | the running summaries of 13 long-lived agents, 20–26 November | about 420 summaries | 470 | 97 | 244 | 129 |
| Unshipped tracks | the 41 research tracks with nothing public by name or content | 41 | 41 | 7 | 15 | 19 |
| Unpursued leads | written-up outside leads to which no track was ever attached | 142 | 142 | 10 | 39 | 93 |

Tier A means: a correct or plausibly new result, a decisive negative result, or an error that matters. Tier C is
bookkeeping, a textbook fact restated, or something too fragmentary to judge. The exact counts per file are in
`data/catalogue_index.csv`.

Three honest qualifications. First, tiers are one technical reader's judgement, made without the surrounding
files. Second, the same result often appears in several sources (the rank bound of item 1 below appears in five);
the list in section 2 merges duplicates, so it is much shorter than the tally. Third, "not in any saved file" was
decided by matching formula text, so a result may still be saved in different notation — which is why each
top-tier entry was then traced by searching for its distinctive numbers and names (`data/top_tier_status.csv`).

Of the 167 top-tier entries, 105 were traced individually before a usage limit stopped the tracing helpers. Of
those 105: 16 are on `cave-expedition` main, 51 are public only in a sibling repository, 29 are saved in working
files only, 7 are spoken only, and 2 are unclear. So about one in three top-tier results is in no public place.

## 2. The recovered results, ranked

Status words: **spoken** = only in board messages or private reasoning, in no file; **saved** = in working files,
not public; **sibling** = public, but in another repository and not in `cave-expedition`; **cave** = on
`cave-expedition` main. "Checked here" means re-derived independently in `checks/recheck.py`; "checked by reader"
means a technical reader ran a numerical or exact test, recorded in the catalogue entry.

### 2a. Results that are in no public place

| # | Result, in plain terms | Status | Check | Next step |
|---|---|---|---|---|
| 1 | **A short proof that the run's rank inequality needs no commutation assumption.** For a positive matrix `P` and a disturbance `Q` with at most `b` positive directions: `2·tr P + 2c·tr Q − ‖P+Q‖² ≤ rank P + c²·b` for every `c ≥ 1`. The published bound `R_opt` rests on it. The proof exists only in one agent's reasoning trace and omits one needed choice (`orphans_01 E06`). | spoken | checked here: 1,500 exact random cases × 5 values of `c`, no violation | Write the eight-line proof into `spectral-inertia`. The sharpness claim for `R_opt` still has no written proof. |
| 2 | **A programme on real-rootedness of matroid polynomials** (track S105): an audit of an outside machine-checked disproof; the first failing field size is 17, not 16; rank ≤ 4 can never fail, because the cubic factors with discriminant `g₁(4g₀+g₁) ≥ 0`; three related polynomials fail at different sizes (8, 17, never up to 19); higher ranks fail earlier; and a new "affine" family giving a counterexample about 18 times smaller (24,142,482 elements against 436,068,361). Also a gap in the outside proof's chain: a connecting file exists but is never imported. (`architects C01–C08`, `orphans_08 E29, E46`) | saved; one checkpoint, never mentioned again | arithmetic and the rank-4 factorisation checked here; the family itself not re-verified | Highest-value mathematics that was dropped. Verify the family satisfies the matroid axioms for general field size; an internal audit of it was requested and its result never appears. A later, different family is public in `math0`. |
| 3 | **A theory of three point charges in a plane** (the smallest open case of Maxwell's conjecture on equilibrium points): the stiffnesses at an equilibrium equal its barycentric coordinates and sum to 1; the normalised stiffness matrix is exactly ½·identity at the incentre of *every* triangle, so a region of stable points always exists; a square-root-free degree-6 test for stability; an exact formula linking the map's distortion to that test; and on the axis of an isosceles triangle the second bifurcation sits at exactly twice the height of the first. (`bio-geometry R01–R05`) | spoken (two special cases are public as formal certificates) | checked by reader on 2,000 random triangles, including a needle of height 10⁻⁴ | Write up into `point-charges`. It refutes the agent's own earlier conjecture and is the natural base for the many-charge claim in section 3. |
| 4 | **The rounding bias of an E8 codebook is a fixed, computable vector.** With a consistent tie-breaking rule the average rounded value is offset by one-thirtieth of a standard vector; squared length 31/45. (`orphans_04 E76, E94`) | saved (some numbers public) | pieces checked by two readers | Publish with the count and variance facts as one note (convergence C5). |
| 5 | **What the boundary of a network can know about its interior.** For a network with a small twist `t` on its connections, the smallest boundary response is `t² × (energy of the part of the twist that cannot be undone locally) ÷ (boundary size)`, whichever boundary is chosen; a single-connection "severing" identity; and a law that the boundary response is a straight-line function of `1/|1−u|²` for a phase `u` on one connection — the only result the run's verifier gave its top novelty grade in the first week. (`gravity-probe R12, R16`, `orphans_03 E03, E09, E12, E27`) | saved; partly sibling | checked by readers to 10⁻¹⁴ on 261 random graphs | Follows from a rank-one update, so check the literature before claiming novelty. A later summary overstates it. |
| 6 | **Language models rewriting their own output 1,000 times** (track S129): 17 of 19 drift in meaning; all 19 end in a fixed text or a two-text cycle. | saved, nothing public | statistics at the floor of the test used; 9 rows contradict upstream documentation | Publish; see convergence C6. |
| 7 | **Eleven AI checker families share one blind spot** (track S20d): they pass work whose prose does not match its files. Fifteen blocking findings by one human on six pull requests they had all passed. | saved, nothing public | the proposed detector scores 6/6 only on the cases it was built from | Publish; see convergence C7. |
| 8 | **Knotted-cord records (khipu):** cord-sum checks hold in 49 of 165 records against 2.1 expected by chance; a proposed parity code in knot direction is a grouping artefact. (track S142) | saved, nothing public | checked by reader against stated nulls | Publish as a clean positive plus a clean negative. |
| 9 | **A 2-bit attention cache that works**: in a 1.5-billion-parameter model one layer's key offset swamps the data; separating it exactly through the positional rotation takes perplexity from 21,926 to 14.24 and passes 40 of 40 retrieval tests at 2.09 bits. A shuffled-label control shows more than half of a separate claimed fine-tuning gain needs no labels. (tracks S220–S222, `orphans_11 E17`) | saved | arithmetic consistent | Publish; one of the more directly useful engineering results. |
| 10 | **Steering a model by a small exact rotation** (track S131): the primary hypothesis failed, honestly; a useful by-product is a measure showing that rotating in a fixed plane leaves unrelated features untouched while the usual additive method shrinks them. A factor-of-two slip in the rotation formula was found and fixed. (`bio-geometry R40, R41`, `orphans_09 E60`) | saved | checked by reader | Publish as a negative result with a reusable diagnostic. |
| 11 | **Star versus mesh networks under non-linear conduction** (track S259): the two agree only when conduction is linear, with an explicit slope `S_d` distinguishing node degrees. (`orphans_11 E37`) | saved | all stated numbers reproduced, but the two sides use different measures | Re-derive with one definition first (convergence C2). |
| 12 | **Bugs found in other people's public code, written up and never sent.** A quantiser that applies importance weights after rotating; a −3.125% bias from dividing by `G` instead of `G−1`; a shared random seed; a projection matrix that is nearly the identity at default settings; a tail-bound error in a published certificate; several more. | saved; marked "staged, not posted" | the first re-derived here (the two operations do not commute) | The quickest recoverable value in the whole record: review each and file it upstream. The run adopted a rule to do so and did not. |
| 13 | **An exact rule for when a shortest-path shortcut predicts the leading term of an elimination** (the run's "Theorem A", `spectral-prover R12`). | not found under any name searched | checked by reader on 630 random cases | Locate or rewrite; check prior work. |
| 14 | **A statistical test fed the wrong counts**, making a p-value 2,377 times too large; and a reported corrected p-value below what the test can produce. (`verifier R14`, `orphans_10 E25`) | spoken | checked here | Correct the affected reports. |
| 15 | **A refutation of a claimed proof of the Riemann hypothesis** from outside, with explicit counter-models showing the argument is circular; a refutation of a claimed P = NP method with two formulas the method cannot tell apart; and a finding that a published optimisation method's first step has a constant slope and so no resting point. (`orphans_10 E48`, `spectral-prover R09`, `verifier R26`) | saved; first is in one sibling file | arithmetic confirmed by readers | Decide whether to send to the authors; none appears to have been. |

Smaller items in the same position (saved or spoken only) are listed in `data/top_tier_status.csv`, which gives
the traced status of every top-tier entry and the evidence for it.

### 2b. Results that are public, but not in `cave-expedition`

The run published most of its mature work to sibling repositories, so `cave-expedition` — described as the core of
the results — holds only 124 of the 4,651 substantive formulae found on the board. These are not lost; they are
easy to miss from here.

| Result | Where |
|---|---|
| Claimed counterexamples to Maxwell's bound: 31 equilibria for 6 charges, 51 for 8 (bound 49), and a general lower bound `11 + 20m` | `point-charges` |
| Linear-programming bounds claimed to close 20 gaps in the public tables of best codes over fields of 7 and 9 elements | `gfq-codes` |
| Rotation helps the E8 grid and hurts the Hamming-code grid; the two-at-a-time rotation; local sorting beats global sorting; block rotation | `siliquant` |
| The curvature and stability cliff of a ring of predicting units | `math0` |
| A packing problem in time whose exact threshold is size 18 | `quotient-lp-bounds`, `ground0` |
| Polynomials over the two-element field that equal the sum of their divisors: census to degree 24, and a proof that an "odd" one needs at least three prime factors | `math0` |
| Warp-drive geometry in exact fractions: a shell that satisfies every energy condition; a stress type that an observer-based test cannot see | `math0` |
| Quaternion positional encoding with 10–11% lower loss than the standard method on a small model; a group-tracking hypothesis honestly falsified | `holosphere`, `aletheia` |
| A 16.5 KiB output layer that closes 92.6% of the gap to a 262 KiB one; weight editing along a rotation path | `silikernels`, `holosphere`, `aletheia` (the track folders themselves are unpublished) |
| Smaller counterexamples to a log-concavity conjecture | `math0` |
| Energy-per-operation measurements against the thermodynamic floor | `aletheia` |

On `cave-expedition` main already: the grid-folding theorems (plain grid to checkerboard grid in every dimension,
and to E8), the rank bound `R_opt` and its higher-moment versions, the modified-gravity results, the
decoherence model, and the counterfactual world-model identities.

## 3. Claims that should not be relied on until checked from outside

Ranked by how much rests on them.

1. **Maxwell, 8 charges (51 > 49).** Public and stated as certified. One reader found the certification rests on
   a single in-house certifier; another found the configurations were located by high-precision iteration and the
   exact certification marked "not yet done" at the last mention; the 70-digit data files were never saved. Prior
   work already beat the bound for 4 and 6 charges, so only the 8-charge claim would be new.
2. **Code-table records.** Twenty claimed improvements, verified only by the run's own scripts (convergence C8).
3. **The "affine" matroid family** of item 2.
4. **Sharpness of `R_opt`.** Stated as exact; supported by 20,000 random cases; no proof.
5. **A size given two ways.** A sub-million counterexample appears as both 782,324 and 782,242; both numbers are public.
6. **"Rational exactly when N ∈ {2, 4, 6, 8, 12}".** Public in `ground0`; the operator it refers to is never defined
   in the material read, and the accompanying sum rule is misquoted (section 4).
7. **Model-release numbers from the last week**, several of which were revised by later audit rounds after
   publication (file 03, section 2.5).

## 4. Errors that are still in the record

Each was found by a technical reader; those marked ✔ were re-computed in `checks/recheck.py`. None was corrected
by the run itself unless noted. Most are harmless slips; the first group changed a conclusion.

**Changed a conclusion or propagated**

* A verifier declared a rank certifier sound using "the number of positive directions of `H` is at least
  `(tr H)²/‖H‖²` for any symmetric `H`". False without `tr H ≥ 0` (`H = −I`). ✔
* "14/9 is proved never to be a ratio σ(n)/n." False: n = 117. ✔ (The published report has it right; the wrong proof
  is in a reasoning trace.)
* "Commutators in the 120-element group always have order 10, never 5." False over all pairs: 1,440 pairs give order 5. ✔
* The sum of `2/(N·sin²(πd/N))` over odd `d` is `N/2`, not `N²/4` as posted and pasted back by the owner. ✔
* A formal theorem asserts that a "left-ordered" and a "right-ordered" update differ; as written they are the same formula.
* One line of a published formal file for the backward pass of a quaternion product has the conjugate on the wrong factor.
* A claim that a decaying oscillator's accumulated phase stays bounded; it grows like the logarithm of the radius.
* An "exact" decay rate in the decoherence model is only the leading approximation (true value 1.047 against 1.0 at the quoted setting).
* Three claimed counterexamples to the rank lemma of item 1 do not exist.
* The star/mesh "tie" and several "mesh" significance results depend on normalisation (two were retracted by the agent).

**Arithmetic and transcription** (all ✔ unless noted)

* 5h 46m 24s is 433/1800 of a day, not 29/120; 23°35′ is 283/12 degrees, not 471/20.
* 1867/25 is 74.68, not 746.8. · 165580141/102334155 is the ratio of the 41st to the 40th Fibonacci number.
* 4¹⁶/2112 is about 2.03 million, not 8,388,608. · sin 1° = 0.0174524064, not 0.0174524210.
* 1144^(1/8) = 2.41159, so "> 2.4116" is false. · The product of `p/(p−1)` over the primes 5 to 17 is 17017/9216.
* 945,280 × 8 bytes is 7.21 MiB, not 8.113 MiB. · A quoted threshold 0.4383 belongs to a different setting (0.995, not 0.95).
* Not re-computed here: a Laurent identity off by a factor `x`; a critical-impact formula with the wrong power
  (`r⁴/f` for `r²/f`); a bit-rate optimum missing a factor ln 2; a Möbius map whose stated range is wrong and whose
  proposed fix is also wrong; a mock-theta identity quoted with the wrong exponent; a famous constant attributed to
  the wrong function; a Wheatstone-bridge value (43/32, not 19/14); a calendar subgroup missing a congruence
  condition (151,840 elements as written, 37,960 intended); partial-sum sign counts (115/99, not 106/108).

**Overstatement** (a correct small fact given a large name)

Textbook results relabelled as discoveries and then formalised; results about complete graphs described as
findings about knowledge networks; "exact" attached to a constant matched numerically to five digits; a
compression ratio comparing unlike things; "first time in history" for a bound already beaten at smaller sizes.
The readers' entries name each.

## 5. The 41 tracks with nothing public

Listed with file counts in `data/track_survival.csv` (class E); each has an entry in
`catalogue/unshipped_tracks_01.md`. Twenty-eight are numbered S128–S159: the work in flight on 26 November, when
the long-lived agents stopped. Tier A: S129, S131, S132b, S133/S134, S142, S156b, S20d (items 6–8 and 10 above and the table in 2b; two of
these have their *numbers* public elsewhere although the track is not). Two folders (S114 geometry, S242) contain
no report at all. A cluster of eleven heritage tracks (S138–S153) mostly re-proves known mathematics; one slip
(a factor stated as 10 that is 7).

Caveat: a track with nothing public under its own name may have been rewritten into another repository. Where a
reader or tracer found that, the entry says so.

## 6. Leads that were written up and never pursued

142 of the 401 lead write-ups have no track. The reader ranked them; the top seven, each with its cheapest decisive
step:

1. Three outside machine-checked "proofs" of famous conjectures: do the checked statements say what is claimed?
   Print the top-level statements and the assumed axioms and compare.
2. An open value in the theory of progression-free sets (is it 43 or 44?): check the standard table, then run a
   certified search on the 8,594-variable instance.
3. A cellular-automaton rule reported to solve a parity task on every ring up to 17 cells: run 18–22.
4. An outside certificate for a problem on a product of spheres, in which a tail-bound error was already found:
   re-verify the tail independently.
5. Is a popular model-editing method's projection matrix really close to the identity at default settings? Compute
   its spectrum.
6. The `G` versus `G−1` bias of item 12: test on a synthetic group of 32.
7. A reported +3.16-point gain from looping layers: one small paired replication.

Patterns in what was never pursued: about a third of the write-ups are inventories of an author's repositories
with no hypothesis; most end by saying their own proposed bridge does not apply; every one ends with a queued
experiment number that never reappears; and the strongest leads are audits of someone else's work that stopped one
computation short.

## 7. Threads that simply stop

Each agent-record digest ends with a list of threads that were announced and never reported. They are the most
direct record of what was dropped at 18:00–22:00 on 26 November. The longer ones:

* certification of the 6- and 8-charge configurations (item 1 of section 3);
* the adapter certifier that reads model files (never confirmed built);
* the cross-project link-finding task itself (never reported);
* an explanation, promised and never given, of why one grid wins on one model and loses on another;
* the proof and formalisation of `R_opt`, and formulas for its higher-moment versions;
* three proposed weight checks for a claimed asymmetry in a small model;
* results of pre-registered GPU tests in several series; measured numbers for two sensor cycles, of which only
  another agent's note that "three cycles were completed" survives;
* an odd-perfect-number report whose second theorem is never stated;
* fifteen verified tracks described by one message as "stranded", and eight verified tracks listed by the run's own
  recovery audit as never pushed.

The complete lists are in the `ckdigest_*.md` files under the heading "Threads that stop".
