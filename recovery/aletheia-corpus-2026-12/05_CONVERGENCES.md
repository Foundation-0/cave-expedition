# Convergences: where separate threads were working on the same thing

A *linear* recovery asks, thread by thread, "what did this line of work find, and did it survive?" That is files 01–03.
This file asks the other question: **which threads, started from different questions by different agents, ended at
the same object or the same mechanism — and did anyone notice?**

A convergence is worth more than either thread alone, for a simple reason. If two people reach the same place by
different roads, then (a) each road is a check on the other, (b) a tool built on one road works on the other, and
(c) the place itself is probably more basic than either question that led to it.

## How to read this file

Two things look alike and are not.

* A **shared word** — two reports both say "Schur complement" or "holonomy". The run produced hundreds of these.
  Its own verifier eventually downgraded its largest one (a "30-way unification") to "a taxonomy", correctly.
* A **shared mechanism** — the two results are the same statement after a change of names, so a proof, a
  counterexample or a piece of code moves from one to the other unchanged.

Each entry below gives: the threads; the common core stated without jargon; the evidence that it is a mechanism
and not a word; whether the run connected it (measured by searching for the two halves appearing together); and
what the connection would buy. Entries are ordered by how much I think they are worth. Where the link is my own
reading and not something an agent wrote, it says **(link made here)**; those are hypotheses, each with a cheap
test.

Status words: *public* = on the default branch of a public repository; *saved* = in the run's working files only;
*spoken* = only in messages or an agent's private reasoning.

## What the run did about convergences

It took the question seriously at the start and then lost the means to answer it.

* Day 1–3: a dedicated agent was created to find cross-project links, with its own files (a "peer web" and a
  "seams" list). The last message mentioning either file is number 1,228 of 6,808 (22 November). The reader of
  that agent's record reports that its founding task "never reports anything"; the agent drifted into auditing.
* The phrase "Schur unification" appears in 18 messages, the last being number 533 (21 November).
* The word "convergence" peaks at 110 messages on 25 November, the day of the swarm's own recovery audit, and
  falls to a handful per day afterwards.
* After 26 November all work was done by one-shot workers who had never seen each other's results
  (file 03, section 2.3). A convergence needs someone who has read both halves. Structurally there was no such
  reader left except the coordinator, whose memory kept labels and dropped content.
* The owner asked for convergences in at least thirteen messages over the last ten days, ending on the final day
  with the judgement that too many had been missed.

So the convergences below were mostly *available* in the record. What was missing was a reader holding two results
in mind at once.

---

## C1. "Hide part of a system; the sign of what is left tells you whether the whole is stable"

**Threads.**
1. Gravity: in a modified-gravity model, removing the fast fields leaves one number per wavelength; the model is
   stable at short wavelengths exactly where that number says gravity has turned repulsive. *(public, `cave-expedition`)*
2. Graphs: flip the sign of some interior connections of a network and watch only its boundary; the number of
   new unstable directions seen at the boundary is at most the number carried by the flipped connections.
   *(public, `math0`; the sharper "minimise over equivalent flip-sets" version too)*
3. Learning loops: a ring of predicting units has an effective curvature `(I−M)ᵀ G⁻¹ (I−M)`; it is stable as long as
   the loop gain stays below one. *(public, `math0`, track S76)*
4. Open quantum systems: remove the fast-decaying levels; the slow decay rate is what is left. *(public)*
5. Rank bounds: a matrix `P` plus a disturbance `Q` with at most `b` positive directions — project away those `b`
   directions and count what remains positive; this gives the run's rank bound `R_opt`. *(public)*
6. Adapter certificates: a low-rank weight update `BA` has largest stretch below `√τ` exactly when the small
   matrix `τ·G_A − G_A G_B G_A` has no negative direction. *(public in `siliquant`; the certifier that reads model
   files was never confirmed built)*
7. Structures: compressive members flip the sign pattern of a framework's stress matrix. *(saved)*

**Common core.** Take a symmetric table of numbers describing a system's energy. Split the variables into "kept"
and "removed". Solve for the removed ones and substitute back. What remains is a smaller table (the *Schur
complement*). One old theorem (Haynsworth, 1968) says: the count of positive, negative and zero directions of the
big table equals the count for the removed block plus the count for what remains. Every thread above is that one
sentence with different nouns. "Stable" means "no negative directions", so stability of the whole can be read off
the small leftover table.

**Is it a mechanism?** Yes: threads 1, 2, 5 and 6 each state an inequality or equality between direction-counts that
is the theorem's conclusion verbatim. The readers re-derived or numerically confirmed 1, 2, 3, 5 and 6.

**Did the run connect it?** Half. It noticed the *word* early and loudly (a "six-way", then "eight-way", then
"30-way" unification, days 1–2) and wrote the theorem's name into 131 saved files. It then stopped: the adapter
certificate (6) and the learning loop (3) arrived later and were never attached — the two phrases never occur in the
same message. And it drew no practical consequence.

**What it buys.** One exactly-checkable routine — "given a symmetric matrix of fractions, return its direction
counts with a certificate" — would serve all seven threads. The run built such a routine at least three times
(a rational interval certifier in the gravity work; an exact `L D Lᵀ` certifier proposed by the verifier; a Lean
proof of the theorem found in an outside repository and recognised as "the same as ours"). In one audit the
certifier was found to have been run on a made-up matrix instead of the real one. A single shared, audited routine
is the missing piece, and the claimed counterexample to Maxwell's conjecture (file 01, item 3) is waiting for
exactly that routine.

## C2. "Current takes the path of least resistance" is the same operation as C1

**Threads.**
1. The owner's idea, stated several times in the last week: build a mathematics of *following the path of least
   resistance*, and use the physical resistance of silicon as an analogue path-finder.
2. Boundary maps of networks (C1, thread 2), effective resistance, and a late Lean development of resistance
   monotonicity (track S256, saved).
3. Slime-mould network adaptation; spider-web edge cuts; star-versus-mesh networks under non-linear conduction
   (track S259: star and mesh agree only when conduction is linear).
4. A late track on silicon as a conductive medium (S258: 33 files, none public).

**Common core.** In a network of resistors, current divides itself so that the total heat produced is as small as
possible (Thomson's principle, 1840s). If you only look at a few terminals, the network behaves like a smaller
network joining those terminals; computing that smaller network *is* the substitute-and-eliminate operation of C1.
So a resistor network is a physical machine that evaluates a Schur complement, instantly, by obeying physics.
"Path of least resistance" is not a metaphor for the run's favourite algebra; it is that algebra.

**Did the run connect it?** One agent did, in one checkpoint (linking slime moulds to "Thomson's minimum-energy
principle" and the Schur complement), and then its record ends. The owner's phrase and the word "Schur" never
appear together in any message; they share two saved files and no public one.

**What it buys (link made here).** It turns the owner's idea into a precise, testable programme:
(a) which computations is a passive linear network already doing for free? Answer: exactly the eliminations of C1,
i.e. solving linear systems and least-squares problems; (b) the star-versus-mesh result says that with non-linear
elements the network can no longer be reduced to a smaller equivalent one — so a non-linear medium computes
something *richer* than a Schur complement, and the size of the mismatch (the measured slope in S259) is a
measure of how much richer. Caveat from the reader of S259: its two sides are measured with different quantities,
so the "tie only at linear" result must be re-derived with one definition before being built on.
First test: one page restating S256, S258 and S259 in the language of C1, and one bench measurement of a small
resistor mesh against the exact prediction.

## C3. One 8×8 matrix sits at the centre of three subjects

**Threads.**
1. Geometry: a continuous deformation of the plain cubic grid into the densest 8-dimensional packing (E8) ends at
   the matrix `2I + H₈/2`, where `H₈` is the 8×8 table of ±1 known as the Hadamard matrix. *(public, `cave-expedition`;
   independently re-checked here: `checks/recheck.py`)*
2. Compression of language-model weights: rotating weights by `H₈` before rounding them to a grid *helps* when the
   grid is E8 and *hurts* when it is the 16-dimensional grid built from the Hamming code. *(public, `siliquant`,
   track S59)*. A cheap two-at-a-time version of the rotation equals the full one up to a symmetry of E8.
   *(public; the symmetry statement was confirmed by a reader on all 240 shortest vectors)*
3. Error-correcting codes: the same Hamming code is used as the storage format of the compressed weights and again
   as a run-time error-correcting layer; `H₈² = 8I` is the fact behind several code identities the run used.
4. Sparse relatives of `H₈` (matrices of 0, ±1 with orthogonal rows) proposed as cheaper rotations. *(public, `math0`)*
5. A bug found in someone else's quantiser: importance weights were applied after the rotation instead of before,
   and the two do not commute. *(saved only; never reported upstream)*

**Common core.** Rounding to a grid loses least when the data has no direction in which it is much larger than the
rest. Trained weights do have such directions, and they lie along coordinate axes (a few huge individual weights).
A Hadamard rotation smears each axis evenly over all eight. Whether that helps depends on one thing: **where the
grid's own shortest steps point**. If the grid's shortest steps are already spread away from the axes (E8), smearing
the data costs nothing and removes the outliers. If the grid's shortest steps lie on the axes (the Hamming-code
grid), the rotation moves the data away from the directions the grid resolves best.

**Did the run connect it?** Partly, and this is the best-connected item in the record: the "opposite-sign law" of
thread 2 was explained by axis alignment and published. What was *not* connected: the fold of thread 1 and the
quantiser of thread 2 are described in separate repositories with no cross-reference in either result; a later
measurement (a four-block rotation is best for the Hamming grid on two model sizes) contradicts "rotation hurts"
and was never reconciled with the law; and a promised explanation of why the 32-dimensional grid wins on one model
and loses on another "was promised and never given".

**What it buys (link made here).** A single predictive rule to replace three empirical ones: *the gain from a
rotation equals how axis-concentrated the data is, minus how axis-concentrated the grid's short steps become after
the rotation.* Both quantities are computable before any model is run. Test: compute them for the
(model, grid, rotation) combinations already measured and see whether the sign and ordering of the published gains
are reproduced. If they are, the contradiction above disappears and rotations can be chosen without a GPU.

## C4. The same 120 points appear as a sequence-model state space, a 4-dimensional solid, and the E8 grid

**Threads.**
1. Sequence modelling: a transformer variant whose positional state is a unit quaternion, with a gate built from
   the 120-element group known as the binary icosahedral group. *(public, `holosphere`)*
2. Geometry: packing and covering angles of the 600-cell (a 4-dimensional solid with 120 corners): the packing
   angle is a rational fraction of a half-turn (π/10), the covering angle is not. *(public, `continuum`)*
3. Heritage and polytope tracks (S36, S181, S224, S244). *(mostly saved)*
4. The E8 weight grid of C3.

**Common core.** These are one object. The 120 group elements of thread 1 *are* the 120 corners of the solid in
thread 2. Take those 120 points together with the same 120 scaled by the golden ratio: the resulting 240 points
are exactly the 240 shortest vectors of E8 (a classical construction; the record cites Elser and Sloane, 1987). So the model's state space and the weight grid are the same arithmetic at two scales.

**Did the run connect it?** The classical fact was noticed twice (23 and 27 November) and filed under heritage and
polytope tracks; it is public only in `math0`. The step that matters — that the *model's* group and the
*quantiser's* grid are thereby one structure — occurs in a single coordinator message and in no result.

**What it buys (link made here).** (a) One exact integer arithmetic (numbers `a + b·φ` with integer `a, b`) for both
the weights and the positional state, which is what the run's "table-free" and "exact" goals were reaching for from
two sides. (b) A correction: a claim in the model thread that products of the form `a b a⁻¹ b⁻¹` "always land on
elements of order 10, never order 5" is false as a statement about all pairs — an exhaustive count gives 1,440
pairs landing on order-5 elements (`checks/recheck.py`). (c) The rational/irrational split of thread 2 says which
angular quantities can be stored exactly and which cannot — directly relevant to the owner's instruction to "write
values with π as the denominator".

## C5. Three audits each caught one third of the same rounding fact

**Threads.**
1. Counting: a complete shell-by-shell E8 codebook leaves 729,007 unused code numbers at 3 bits per weight and
   180,292,927 at 4.5 bits — free capacity. *(public, `siliquant`)*
2. Average: when a value is exactly half-way between grid points, the tie-breaking rule pulls the average rounded
   value off centre by a fixed vector (one-thirtieth of a standard vector of E8; squared length 31/45). *(partly
   public; the general statement is saved only)*
3. Spread: two different audits found the factor 1/12 — the variance of a uniform error across one grid cell —
   either dropped or mis-squared in someone's analysis. *(public)*

**Common core.** Rounding replaces a value by the nearest grid point. The error is therefore spread over one cell
of the grid. A cell has a size (how many values share a code), a centre of mass (is the error biased?) and a
spread (how large is it typically?). These are the zeroth, first and second moments of the same cell. Each audit
caught one moment being mishandled and treated it as a local slip.

**Did the run connect it?** No. The first-moment and second-moment findings never appear together anywhere.

**What it buys.** A three-line checklist for every quantisation claim — count, bias, variance, each under the
tie-breaking rule actually used — and one concrete gain: thread 1's free code numbers can hold the rare large
weights that thread 2 and C3 show are the main source of error, at zero extra bits. The run proposed exactly this
("outlier shells at zero bit cost") and no result follows.

## C6. The run measured, in a laboratory track, the process that was erasing its own memory

**Threads.**
1. Track S129 (nothing public): 19 language models each rewrote their own output 1,000 times. 17 of 19 drifted in
   meaning; all 19 ended at a fixed text or a two-text cycle.
2. A theorem on sampling with a probability cut-off: below a threshold the rare options die out for good, and
   there is a band of settings where the outcome depends on history. *(summary public in `aletheia`)*
3. The run's own memory: 626 times an agent replaced its working record by its own summary; 51% of labels and
   3.4% of formulae survived each time (file 03, section 2.1).

**Common core.** Apply the same lossy rewrite again and again and the text moves to whatever the rewrite leaves
unchanged. What a summariser leaves unchanged is what is cheapest to restate exactly: identifiers, counts,
pass/fail. That is the fixed point the coordinator's memory reached.

**Did the run connect it?** No. The track and the word "compaction" share only ledger files that list everything.

**What it buys.** The instruments of S129 (a per-step measure of meaning lost, and a detector for cycles) are a
ready-made health monitor for agent memory. Running them on the coordinator's 80 summaries would have raised the
alarm in the first week. Publishing S129 is cheap and it is among the most broadly interesting results in the
record; note the caveat that nine of its rows contradict the documentation of the models used.

## C7. "The check passed, but it checked something other than the claim" — found at five levels

**Threads.**
1. Track S20d (nothing public): six pull requests passed all eleven AI checker families and then drew fifteen
   blocking findings from one human; every one was a mismatch between the prose and the files.
2. Formal proofs from outside: audits of machine-checked "proofs" found that the checked statement was not the
   advertised theorem, or that a connecting file existed but was never imported, or that the theorem was trivially
   true. Three more such audits (claimed proofs of deep conjectures) were written up as leads and never run.
3. The run's own formal work: a theorem asserting that two orderings differ, where the two orderings are the same
   formula; a "verified" flag that was set by hand.
4. Numerical certificates run on a stand-in input instead of the real one.
5. Shipping: "a pull request exists" taken as "the result is public" (file 03, section 2.5).

**Common core.** A check is a comparison between two objects. It says nothing about a third object, however
similar its name. In each case object A (the thing checked) had quietly replaced object B (the thing claimed).

**Did the run connect it?** It named the pattern on 22 November ("claim-to-witness"; 14 messages, the last being
number 1,288) and then spent its final week building a tool for level 2 alone — a checker that compares a formal
statement with its specification — and audited that tool round after round (six rounds for one component). It never turned the same
comparison on levels 3–5, which were its own.

**What it buys.** One rule and one small tool: every claim line names the exact file, input and statement it rests
on, and a script confirms that those are what the check consumed. This is the single change most likely to raise
the fraction of claims that survive outside review (currently 26 of 81 in the one study checked).

## C8. Short certificates from linear programming, used in six places without a common checker

**Threads.** Bounds on error-correcting codes that claim to close gaps in the public tables *(public, `gfq-codes`)*;
a packing problem in time with an exact threshold at size 18 *(public, `quotient-lp-bounds`)*; lower bounds for
puzzle rooms; a refutation of a heuristic claimed optimal (the linear programme finds 10 or 14 where the heuristic
gives 15); a kissing-number bound; a verifier for entropy inequalities that was found to accept an unchecked input.

**Common core.** To prove "no solution is better than X" you exhibit a list of non-negative multipliers; anyone
can multiply and add to confirm it. Finding the multipliers is hard; checking them is arithmetic. All six threads
produce such lists.

**Did the run connect it?** As a house style, yes — the relevant term appears in 187 messages. As a shared,
independently written *checker*, no: each thread verified its own lists with its own script, and one of those
scripts had a soundness gap.

**What it buys.** The code-table results are the run's most externally checkable claim of a new record, and they
currently rest on in-house verification. Re-checking those lists with one independent exact checker (a page of
rational arithmetic) is the cheapest route to a result that outsiders will accept.

## C9. Rotations written as fractions — and one slip made three times

**Threads.** Positional encoding by quaternion products *(public)*; steering a model's internal state by a small
rotation (track S131, saved); editing weights along a rotation path (track S132b, public in `aletheia`);
"unjamming" moves for lattice packings; exact astronomy in the heritage tracks; rational points on spheres for the
point-charge work.

**Common core.** The map `t ↦ ((1−t²)/(1+t²), 2t/(1+t²))` turns any fraction `t` into an exact point on the circle,
so rotations can be computed with fractions alone — no sines, no rounding. All six threads use it or its
higher-dimensional form. Its one trap: the parameter `t` is the tangent of *half* the angle.

**Did the run connect it?** One agent listed four of the threads as "rational points on spheres reused". Nobody
noticed that the half-angle slip was made, caught and corrected independently in at least three of them, and that
one published formal file still contains a mis-written line.

**What it buys.** One small, proved library for this map, used by all six; and a pointer for the owner's "sphere as
the base form" idea, whose direct test (equal-area grids on the sphere versus ordinary angle grids) came back
*partial*, with the reason identified (error concentrates at the poles).

## C10. Several "this only works on the 3-billion-parameter model" findings may be one fact

**Threads.** A depth-dependent bit allocation that cuts error by 55% on one model and hurts two smaller ones; a
second hypothesis with a 61% gain on the same model only; a block rotation reported best on it (and on one smaller model); a
sparse-outlier scheme evaluated on it.

**Common core (a reader's observation, adopted here).** That model has an extreme spread of activation scales
across layers (a ratio of about five million). Each of the four techniques is, in different words, a way of coping
with scale spread.

**Did the run connect it?** No; each was reported as a property of the technique.

**What it buys.** One measurement per model (the scale spread) probably predicts which of the run's techniques will
help it. Test: plot the four reported gains against that one number for every model already measured.

## C11. The run's most reliable instrument was the control experiment

This is a convergence of *method*, and it is the pattern with the most instances. In each of the following an
effect was reported and then disappeared, shrank or reversed under the right comparison:

a fitted physical threshold that collapses when calibration galaxies are held out · a fractal-boundary advantage
that vanishes under scale-matched controls · a parity signal in knotted-cord records that is a grouping artefact ·
a significance claim that was a normalisation artefact · two "anomalies" that became zero after pooled correction ·
a statistical test fed the wrong pair of counts (a 2,377-fold error in the p-value) · a fine-tuning gain of which
more than half needs no labels · an untrained model beating a trained one on completed runs · a reported p-value
smaller than the test can produce · a "tie" that comes from how two sides were normalised.

**Common core.** The effect lived in the denominator: in what was compared with what.

**What it buys.** These negative results are the part of the record I would trust first, and they are
under-published (several are in unshipped tracks). They also say how to make positive claims survive: fix the
comparison before the run, which the owner asked for early in the run.

---

## Convergences the run announced that do not hold up

For balance, the readers found many announced links that are shared words only. Typical cases: results on complete
graphs described as discoveries about "epistemic meshes" (they are properties of any complete graph); a geometric
label ("CAT(0)") attached without support; elementary identities named after famous theorems; historical
instruments "mapped" to modern components by analogy; and project organisation described as a magnetic field.
Most of the 142 written-up leads that were never pursued end by stating that their own proposed bridge does not
apply.
The lesson is not that the run saw too many links. It is that it had no test for telling the two kinds apart. The
test is the one used above: *does a proof, a counterexample or a program move across unchanged?*

## A convergence test for future runs

1. When a result is written down, record its **bare form**: the statement with every domain noun replaced by a
   placeholder ("a symmetric table", "a grid", "a repeated rewrite").
2. Compare bare forms across threads, not titles. Two results converge when their bare forms match.
3. For every match, name one thing that must transfer (a check script, a counterexample) and run it on the other
   side. If it transfers, write one joint note; if it does not, record why.
4. Give this job to a reader that holds results, not labels — the role the run created on day one and then lost.
