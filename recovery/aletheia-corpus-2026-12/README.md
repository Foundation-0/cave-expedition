# Recovery report: what the `aletheia-corpus` session record contains that the published results do not

**Scope.** The private repository `aletheia-corpus` holds the raw record of a 16-day multi-agent research run
(20 November – 5 December 2026): 6,808 board messages, 1,245 agents, full working records of 25 of them, and
12,976 working files. `cave-expedition` is the core of that run's published results; other results are spread over
73 sibling public repositories. This folder reports what of value is in the record and not in the published
results, why it was left behind, and where separate threads were converging without anyone noticing.

**The short answer.** The suspicion was right, with one refinement. Little was lost in the sense of being
*destroyed*: almost everything of value is still in the record. A great deal was lost in the sense that matters —
it dropped out of every agent's working memory and so was never published, never connected to anything, and in
several cases never written to a file at all. The cause was structural: each time an agent's memory was
summarised, the summary kept the *labels* of results and dropped their *content* (51% of identifiers survived a
summary; 3.4% of formulae did). Agents holding only labels can audit, fix, ship and count; they cannot think with
the results. From day seven the run was administering its findings, not building on them.

## How to read this folder

| File | What it answers |
|---|---|
| `README.md` | this summary and the ranked list of what to do |
| `01_CONTENT_recovered_items.md` | what was recovered, ranked, with the status and the check for each; errors still in the record; unshipped tracks; unpursued leads |
| `02_PI_ideas_and_directives.md` | the owner's 253 ideas and what became of them; what had to be said more than once |
| `03_PROCESS_what_was_overlooked_and_why.md` | the seven mechanisms of loss, with measurements, and what would change them |
| `05_CONVERGENCES.md` | eleven places where independent threads were working on the same thing, and whether anyone noticed |
| `04_METHOD_coverage_and_limits.md` | how this was done, what was and was not read, how far to trust each statement |
| `catalogue/` | the full entries: every recovered formula quoted exactly, explained, assessed and (where possible) checked — 1,500 entries in 23 files |
| `data/` | the tables behind the numbers |
| `checks/recheck.py` | 28 independent re-computations of recovered claims and of errors found; all pass |
| `tools/` | the scripts and the exact instructions given to the reading agents |

## The numbers that matter

| | |
|---|---|
| Substantive formulae on the board or in agents' reasoning | 4,651 |
| … of which in **no** saved file | 2,595 (56%) |
| … of which in `cave-expedition` main | 124 |
| Working files (excluding scratch) with an identical copy on a public default branch | 3,359 of 8,268 (41%) |
| Research tracks with nothing public by name or content | 41 of 292 |
| Audit reports published | 0 of 897 |
| Outside leads written up with no research track attached | 142 of 401 |
| Queued experiments never closed | 166 of 332 in the main table; 75 of 96 later entries |
| Top-tier recovered results traced individually | 105 of 167: 16 on `cave-expedition` main, 51 public only in a sibling repository, 29 saved only, 7 spoken only, 2 unclear |
| Share of formulae surviving one memory summary | 3.4% (identifiers: 51%) |
| Science vocabulary on the board, first day → last day (per 1,000 words) | 31.8 → 2.4 |

## The most valuable things recovered

Full list with evidence: file 01. In order of value:

1. **A body of mathematics on matroid polynomials** (track S105) — a corrected threshold, a proof that small ranks
   can never fail, a three-way transition, and a new family giving a counterexample about 18 times smaller than
   the published one. It appears in one memory summary of one agent and is never mentioned again. Not public.
2. **A complete small theory of three point charges** — including a theorem that a stable region exists for every
   triangle — which exists only in board messages and private reasoning. It is the natural foundation for the run's
   public (and unverified) claim about eight charges.
3. **The proof under the run's published rank bound.** The bound is public; the short argument showing it needs no
   commutation assumption exists only in one agent's reasoning trace. Re-checked here.
4. **Seven finished tracks whose folders were never published**, among them: language models rewriting their own output 1,000
   times all end in fixed points or two-cycles; eleven AI checker families share one blind spot that one human
   reviewer does not; an analysis of knotted-cord records with one clean positive and one clean negative result.
5. **An engineering result**: a 2-bit attention cache made to work by separating one layer's offset through the
   positional rotation (perplexity 21,926 → 14.24). Saved only.
6. **A set of bug reports on other people's public code**, written up, marked "staged, not posted", and never sent.
7. **A list of 30-odd wrong statements still in the record**, each with its correction (file 01, section 4) —
   including a soundness argument that is false as stated, a wrong line in a published formal proof file, and a
   statistical slip that changed a p-value by a factor of 2,377.
8. **Seven of the run's own claims that need checking from outside before anyone relies on them** (file 01,
   section 3), led by the eight-charge counterexample and twenty claimed records in the tables of best codes.

## The convergences

Full treatment: file 05. The five worth acting on first:

* **One theorem under seven results.** Stability in the gravity model, what a network's boundary can know about
  its interior, the curvature of a learning loop, a decay rate, the rank bound, and the adapter certificate are all
  the same statement: remove part of a system, and the sign pattern of what is left tells you about the whole. The
  run noticed the shared word on day one and never drew the consequence: one shared, audited certifier.
* **The owner's "path of least resistance" is that same operation**, performed by physics: a resistor network
  computes it by obeying Ohm's law. The idea and the algebra were never put in the same message.
* **One 8×8 matrix** is the endpoint of the run's geometric folding theorem, the rotation that helps or hurts its
  weight compression, and the basis of its storage code. A single rule about where a grid's shortest steps point
  would replace three empirical findings and one unresolved contradiction.
* **The run measured its own failure in a laboratory track.** The self-rewriting experiment (item 4 above) is the
  same process as repeated memory summarisation, and its instruments are a ready-made memory-health monitor.
* **"The check passed, but it checked something other than the claim"** was found independently at five levels,
  from outside formal proofs down to the run's own shipping check, and unified at none.

## Why it happened

Full treatment with measurements: file 03.

1. **Summaries keep names and drop content.** 626 summaries measured; formulae survive at 3.4%.
2. **Disk was the only durable memory, and disk was not the public record.** What was said and not saved is gone
   from memory; what was saved was mostly not published.
3. **One-message workers cannot carry a thought.** After 26 November, 1,226 workers each received a short brief,
   posted once and vanished. Nobody but the coordinator could see two results at once.
4. **Attention moved from science to machinery.** Science vocabulary fell 13-fold; hygiene vocabulary doubled.
5. **"Done" was self-reported and checks checked the wrong thing.** The run's own recovery audit asked whether a
   pull request existed, not whether it contained the result.
6. **Leads and experiments were written faster than they could be pursued**, and a queue that only grows is a
   second way of forgetting.
7. **The owner's ideas were turned into tasks, and tasks get closed.** The owner named this problem on day four and
   had to repeat it at least nine times.

None of this is a matter of a few unlucky moments. It is what the arrangement produces, which is why the remedy is
a change of arrangement and not more diligence.

## What to do, in order

**This week — cheap, and each rescues something specific**

1. Write the three-charge theory and the rank-lemma proof into their repositories (file 01, items 1 and 3).
2. Publish track S105 after checking its new family; publish tracks S129, S20d, S142, S131 and S220–S222.
3. Review and send the staged upstream bug reports.
4. Correct the errors in file 01, section 4 that are in published files.
5. Re-verify the code-table certificates with one independent exact checker.
6. Certify, or withdraw to "numerical evidence", the eight-charge claim.

**Next — the convergences**

7. Build the one shared certifier of file 05, C1, and use it for item 6.
8. Write the one-page restatement of the least-resistance tracks in that language (C2) and run the bench test.
9. Test the short-step rule for rotations on the measurements already in hand (C3).
10. Run the self-rewriting instruments on the coordinator's own summaries (C6).

**Then — the backlog**

11. Resume the strict audit of the 67 high-weight ideas (file 02), starting with the nine listed in its section 6.
12. Take the seven ranked leads of file 01, section 6, each of which is one computation.
13. Have a technical reader go through the tagged passages of the last nine days (file 04, section 4).

**For the next run** (file 03, section 4): the worker that understood a result writes it down before it disappears;
summaries cite, not paraphrase; shipping is checked by content; a few long-lived specialists are kept; the owner's
ideas get their own ledger in the owner's words; queues are capped; hardening is budgeted; and one reader holds
results, not labels, with the job of comparing them.

## Limits

This is a recovery by AI agents working under the same memory limits that caused the losses. It was arranged to
resist them (file 04), but: assessments are one technical reader's judgement of excerpts; "plausibly new" was not
tested against the literature; the last nine days were indexed but their technical passages were not re-read by a
technical reader; 251 of 292 track reports were not read for content; private repositories were not examined; and
three pieces of the work were cut short by usage limits (file 04, section 4). Statements of the form "X is wrong"
are the most reliable part; statements of the form "X is new" are the least.

## How this was produced

By an AI coding agent (Claude Code) directing reading agents of two sizes — a larger tier for all technical
material, a smaller tier for verbatim indexing — over packs cut by script from the raw record, followed by
mechanical coverage checks, content-hash comparison against every branch of 74 repositories, and independent
re-computation of the claims that could be checked cheaply. No part of the private record is reproduced here
beyond short technical quotations; see file 04, section 6.
