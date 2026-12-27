# How independent are our checks?

**Status:** exploratory. Every idea here is `hypothesis` / `N0`. No prior-art search was done, so nothing is claimed to be new. No ledger row is added, and nothing under `verification/` is changed.

This folder holds the work of one session, 2026-12-27. It began as an open question about what a language model might notice that nobody has written down ([`IDEAS.md`](IDEAS.md)). It narrowed to one practical question: when several agents check each other's work, how many independent checks is that really worth?

## 1. A small theorem, and the conjecture it replaced

**First version, which was wrong.** The conjecture was that no communication rule can improve a group's accuracy without reducing its ability to estimate that accuracy from its own opinions, "unless the agents also track where each opinion came from". It came with its own test: "A single counterexample would sink it."

**The counterexample.** Each agent keeps a share `r` of its own opinion and takes the rest from the group mean: `y_i = r*x_i + (1-r)*mean(x)`. If `r` is known and not zero, individuals get more accurate and the original disagreements can be recovered exactly. The agents need one number, not the origin of every opinion.

**What does hold**, for this mixing rule, over exact rationals ([`HiddenMixing.lean`](HiddenMixing.lean)):

| Theorem | Statement |
|---|---|
| `disagreements_identical` | If `r` is unknown, a world with every original error `t` times larger shows exactly the same disagreements, when that group kept `r/t` instead of `r` |
| `group_error_scales` | In that world the group's total error, and so its mean error, is also `t` times larger, for any group size |
| `recoverable` | If `r` is known and not zero, the original disagreements are recovered exactly |
| `consensus_blind` | At `r = 0` all disagreement is gone, whatever the errors were |

In a seeded simulation (`sampled`), three groups of ten show the same visible variance, 0.25, while the squared error of their means is 0.10, 0.40 and 1.62.

**Scope.** This covers one linear mixing rule, a single question, no prior knowledge of the answer and no feedback on the truth. The algebra is elementary and close to known work on herding and opinion averaging.

## 2. What the audit log says

A read-only pass over `verification/AUDIT_LOG.md`, `verification/OUTSIDE_RULINGS_INDEX.md` and `verification/outside/`.

**Truth held up better than novelty.** The outside check reports that the "mathematics was right in every row" (`OUTSIDE_AUDIT.md`, section 2). Its labels for the 18 rated results:

| Internal label | Results | Kept | Lowered, wholly or partly | Raised |
|---|---|---|---|---|
| `N2` | 12 | 1 | 11 | 0 |
| `N1` | 6 | 3 | 3 | 0 |

These count results, not ledger rows, and include AUDIT-020R, which is not on `main`. They are the outside team's labels, from bounded searches.

**What could settle each of the 37 outside rulings** ([`classification.json`](classification.json)):

| Settled by | Rulings |
|---|---|
| Computation or a counterexample | 16 |
| Literature search | 15 |
| Judgement about wording or scope | 6 |

The factual core of three of the 16 was recomputed here with new code (zerolog F3, twoloop-stack F3, leech-sheaf F3) and holds. So does one correction the advocate made to the evaluator (spectral F2). The other 13 were not rechecked.

**Evidence on whether same-model checks repeat each other's mistakes is mixed.**

- Against: the outside evaluator and advocate were the same model (`OUTSIDE_AUDIT.md`, Disclosure), yet only 14 of 37 rulings stood as first written. Giving the same model an opposing role changed results.
- For: after both passes, a reviewer from another team still found eight items (`REVIEW-RESPONSE.md`). They include a downgrade with no source and a check that could not fail. That reviewer's model, if any, is not recorded.

**The log cannot give a number**, for three reasons:

1. None of its 22 rows names the model that did the audit.
2. The checks were not blind. The outside passes worked from the ledger's verdicts, and the advocate from the evaluator's findings.
3. `rulings.json` lists only findings that narrowed a claim. There is no matching list of what every checker got right, or of what all of them missed.

## 3. Proposed next steps (not started)

- **A blind test.** About 200 new true-or-false claims with mechanical answers, modelled on the 16 cases above. They have to be new because the existing answers are public. Each checker judges alone, and the claims should be hard enough that a single checker is often wrong. At that size a 95 percent interval on an error correlation near zero is about plus or minus 0.14. A 40-claim pilot would set the difficulty first.
- **What would count against the worry:** same-model reviewers in different roles making mostly unrelated mistakes.
- **Two fields for future audits:** which model did the check, and whether it had seen an earlier verdict. This is a proposal for the owner. Existing rows would stay as they are.

## Limits

- One AI agent did all of this, and no human had reviewed it when it was written. The agent expected the truth-versus-novelty pattern before reading the log.
- The sorting in `classification.json` is one reader's judgement. `tally_rulings.py` checks that it is complete and matches the outside files, not that each ruling is in the right group.
- CI does not run this folder's scripts or its Lean file.

## Reproduction

Python standard library only. Each script gave the same output in all three modes. The Lean file needs Lean 4.36.0 and no Mathlib.

```bash
cd studies/independence-of-checks
for flags in "-I -B" "-I -O -B" "-I -B -W error"; do
  python3 $flags simulate_mixing.py    # about 5 seconds; RESULT simulate_mixing: PASS
  python3 $flags recheck_rulings.py    # RESULT recheck_rulings: PASS
  python3 $flags tally_rulings.py      # RESULT tally_rulings: PASS
done
lean HiddenMixing.lean                 # exit 0, no sorryAx in the printed axioms
lean HiddenMixingMustFail.lean         # control: must exit 1
```
