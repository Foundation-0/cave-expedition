# Process: what was overlooked, how, and why

This file explains the mechanisms. Every number comes from a script over the raw record; the scripts are in `tools/`
and the tables in `data/`. Where a number is a rough estimate it says so.

## 1. The shape of the run, in plain numbers

| Quantity | Value |
|---|---|
| Duration | 16 days, 2026-11-20 to 2026-12-05 |
| Messages on the shared board | 6,808 |
| Agents ever registered | 1,245 |
| Agents whose full working record was kept | 25 |
| One-shot workers (one assignment, then gone) | 1,226; of these 1,160 posted exactly once, 19 never posted |
| Share of all board text written by the ~20 long-lived agents | 14.3 MB of 16.4 MB (87%) |
| Board messages written by the coordinator | 3,107 (46%), of which 1,244 are work assignments |
| Times an agent's working memory was summarised and discarded ("compaction") | 626 measured across 18 agents; 80 for the coordinator alone |
| Research tracks with a folder on disk | 292 |
| Leads from outside papers and repositories written up ("portals") | 491 numbered, 401 sections |
| Experiments entered in the experiment queue | 332 table rows + 96 later entries |
| Audit records | 832 ledger rows, 897 audit report files |

Two phases matter for everything below.

* **20–26 November: a team with memory.** About twenty specialist agents each kept a running record and worked for
  days on their own subject. Their records all stop on 26 November between 18:00 and 22:00 UTC.
* **27 November – 5 December: one memory, many hands.** Only the coordinator kept a record. All work was done by
  one-shot workers who received a brief, did the job, posted one message and disappeared. The coordinator's own
  memory was summarised and discarded about every three hours.

## 2. Seven mechanisms of loss

### 2.1 Summaries keep names and drop content

When an agent's memory fills up, the system writes a summary and throws the original away. I compared each of 626
summaries with the text it replaced.

* The summary is 4–5 times shorter than what it replaces.
* Tracking labels (track numbers, audit ids, pull-request numbers) survive at a rate of **51%** (4,589 of 9,037).
* Formulae that state a relation (contain `=`, `<`, `≤` and so on) survive verbatim at a rate of **3.4%**
  (193 of 5,651). Counting any later summary as well, 4.1%.

So after a compaction an agent still knows *that* "Track S76 was verified", but no longer knows *what S76 found*.
The label works like a file name whose file has been deleted. From then on the agent can only manage the label:
schedule an audit for it, ship it, tick it off. It cannot reason with the result, notice that it connects to
something else, or notice that a later claim contradicts it. This is the root of most of what follows.

The summaries also record file hashes, mutation-test counts and hygiene checklists in detail. Those are cheap to
state exactly, so they crowd out the science, which is not.

### 2.2 The only durable memory was the disk, and the disk was not the public record

Because conversation memory did not last, whatever was written to a file survived and whatever was only said did
not. I extracted every formula from the board and from the agents' reasoning and searched for it in every file the
swarm saved (276,414 distinct formulae in saved files) and in every public repository.

* 4,651 substantive distinct formulae appear on the board or in reasoning.
* **2,595 (56%) appear in no saved file at all**, even allowing for partial matches. 1,383 of those were posted on
  the board, 1,212 exist only in an agent's private reasoning.
* Only 124 of the 4,651 are in `cave-expedition` main.

Not every one of these is a lost result: about half are bookkeeping or textbook facts restated. The technical
readers sorted 1,027 text blocks holding these formulae into tiers; the tally is in `01_CONTENT_recovered_items.md`.

Then the second gap: saved is not the same as published. For each of the 12,976 files under the swarm's working
folder I asked whether a byte-identical copy exists on any branch or pull request of 73 public sibling repositories.

| Where the saved files live | Files | Identical on a public default branch | Identical only on a branch or pull request | Not identical anywhere public |
|---|---|---|---|---|
| All saved files except scratch | 8,268 | 3,359 (41%) | 619 (7%) | 4,290 (52%) |
| Track folders | 2,775 | 924 | 227 | 1,624 |
| Audit reports and audit log (`verification/`) | 1,009 | 1 | 0 | 1,008 |
| Studies | 586 | 72 | 14 | 500 |
| Scratch | 4,708 | 124 | 65 | 4,519 |

Per track (`data/track_survival.csv`):

| Class | Meaning | Tracks |
|---|---|---|
| A | every file identical on a public default branch | 38 |
| B | every file identical in public, some only on a branch or pull request | 19 |
| C | some files identical; the rest changed or missing | 119 |
| D | the file names exist in public but no file has the same content | 75 |
| E | nothing public by name or content | 41 |

Class C and D do not mean "lost": a file may have been improved after publication, or published in an earlier
version. They mean "the public copy and the working copy disagree and nobody has reconciled them". Class E is
unambiguous. Of its 41 tracks, 28 are numbered S128–S159: the work in flight on 26 November, the day the
long-lived agents were shut down. Their results were on disk, their authors ceased to exist, and no one-shot worker
was ever briefed to ship them.

### 2.3 Workers that live for one message cannot carry a thought

After 26 November a result's whole life is: the coordinator writes a brief of a few hundred words; a fresh worker
reads it, works, and posts one message; the coordinator reads that message, and at its next compaction keeps a line
of it. The worker's reasoning — why it chose this test, what it tried that failed, what looked odd — is never
written anywhere. 1,226 workers left on average about 1.7 KB of text each.

A brief can only ask for what the coordinator already has in mind. A worker cannot say "this looks like what
agent X found last week", because it has never heard of agent X. So cross-links between results, which were the
stated point of the whole exercise, could only be made by the coordinator, whose memory was the most frequently
discarded of all.

One measurable consequence: of the 63 tracks that dropped out of the coordinator's summaries while still unfinished,
17 nevertheless ended fully published and 30 partly (`data/tracks_dropped_from_coordinator_memory.csv`). The ledgers
on disk and the shipping workers carried them through. The forgetting did not mainly stop work being *shipped*;
it stopped work being *understood and connected*.

### 2.4 Attention moved from the science to the machinery

I counted vocabulary on the board day by day (per 1,000 words; `data/process_stats.json`):

| Day | Science terms | Hygiene, hardening and shipping terms | Formula spans |
|---|---|---|---|
| 20 Nov | 31.8 | 20.4 | 40.1 |
| 26 Nov | 7.5 | about 40 | about 7 |
| 5 Dec | 2.4 | about 40 | about 7 |

Science vocabulary fell by a factor of 13; process vocabulary doubled. A keyword filter puts an upper bound on the
share of reasoning steps spent on file-safety testing of the swarm's own checker scripts at roughly a third for a
physics agent and about half for the verifiers. Each audit round found new defects of that kind, each fix was
audited again, and the loop fed itself (section 2.5). None of that effort produced a research result, and all of it
competed for the same limited memory.

The swarm's self-improvement loop shows the same thing. It ran 63 scans of its own record. Its recurring findings
are shell-quoting errors, missing Python modules, workers overflowing their context, and tool time-outs. It
recommended compacting the coordinator in at least 18 scans. It did not once ask whether a result had been lost.
Its first check that a pull request actually exists appears in scan 63.

### 2.5 "Done" was self-reported, and the checks checked the wrong thing

* **Fixes.** Workers assigned to fix audit findings usually reported complete closure (71 of 187 fixer reports say
  "N of N closed" in their opening lines). The next audit usually disagreed. Classifying 265 audit-round reports by
  keyword (approximate): 91% of first-round audits and about 70% of second-round audits did not pass; 21 of 109
  audited items went to four or more rounds, 10 to six or more, one to thirteen. For one track, five successive
  fixers each reported full closure and five successive audits each found it partial.
* **Shipping.** The swarm ran its own recovery audit on 25 November (three "value recovery probes"). It was a real
  effort, but it asked "does a pull request exist?", not "does the pull request contain the result?". It counted
  open pull requests as shipped (26 tracks; 166 of 215 owner requests), while its third probe listed 24 of those
  open pull requests with changes requested on the current version. It covered the first 114 tracks and 215 owner
  messages; 178 tracks and 464 owner messages came after it. It was not repeated.
* **Verification.** Many AI checkers agreeing is weaker evidence than it looks, because they share blind spots.
  The swarm found this out itself (track S20d, never published): six pull requests that had passed all eleven AI
  checker families drew fifteen blocking findings from one outside human reviewer, and every one was a mismatch
  between what the prose claimed and what the files contained — never a code bug. The two outside checks already
  on record say the same: of 81 claim rows in one study only 26 reproduced, and most internal "new result" labels
  in `cave-expedition` were downgraded.
* **Release before verdict.** In the last week several model releases went out before their audits finished, or
  after an audit had failed, under an explicit "publish first, audit after" instruction. That is a legitimate
  choice, but the published model cards then carry numbers that later rounds revised.

### 2.6 Leads and experiments were written faster than they could be pursued

* **Portals.** 401 write-ups. 259 have a research track attached; 68 led only to an audit or a queued experiment;
  74 led to nothing. In the last 190 portal numbers, 91 of 135 sections carry the swarm's own label "no novelty
  claimed" and the typical portal is mentioned on the board zero or one time. Writing up a lead had become the
  deliverable.
* **Experiment queue.** Of 332 table rows, 144 still read "queued" at the end and a further 22 are open in some
  other way. Of 96 later entries, 75 never got past "queued" or "pre-registered". Some rows are stale rather than
  unrun, so treat this as an upper bound; the list is in `data/experiment_queue.csv`.

A queue that only grows is a second form of forgetting: the idea is recorded, so nobody feels it is lost, but
nothing will ever read the record.

### 2.7 The owner's ideas were treated as tasks, and tasks get closed

The owner wrote 679 messages. The technical readers found 253 distinct ideas in them, 68 of high weight. The owner
often wrote an idea as one clause or one word. The coordinator's reflex was to turn each into a track with a
number, a pre-registration and an audit — which answers the letter of the request and frequently drops its point.
The clearest evidence is what the owner had to say more than once (turn numbers in `02_PI_ideas_and_directives.md`):

* "Ideas and findings on the board never make it to GitHub": at least nine times in the first four days.
* "Re-read the method after every compaction": four times in fifteen hours.
* "Convergences are being missed; pull every thread together": thirteen times in the last ten days.
* "Do not dismiss an idea before trying a transformation of it": four times.
* "Nothing must be lost at compaction": on turn 617 the owner wrote "you promised".

The owner diagnosed the present problem on day four (turn 128): *"i keep seeing a lot of interesting ideas/findings
in the swarm board that never make it to github or dont get weaved into the bigger picture"*. The response was a
new ledger and a watchdog timer. Both are more machinery of the kind in section 2.4.

## 3. Why the system behaved this way

Start from what an agent can and cannot do.

1. An agent can only act on what is in front of it. After a compaction, what is in front of it is the summary.
2. A summary is written under a length limit by the same agent, at the moment it is most overloaded. Exact,
   short, checkable things (ids, hashes, counts, pass/fail) are easy to keep. An argument is not.
3. Therefore each compaction converts some understanding into labels, and the conversion never runs backwards:
   nothing in the loop re-reads the original.
4. Labels can be managed but not thought about. An agent holding only labels will do the things labels allow:
   audit, fix, ship, count, queue. The run's visible activity drifts from discovering to administering, and by its
   own measures it looks healthy — more audits passed, more pull requests opened, more rows in the ledger.
5. Every check the swarm ran on itself measured the administration (does a pull request exist, did the test pass,
   is the hash stable). None measured the thing the owner cared about (is the idea still alive, has it been
   connected to the others). What is not measured is not defended.
6. Replacing long-lived specialists with one-shot workers removed the last place where understanding persisted
   between compactions.

So the loss was not an accident of a few bad compactions. It is what this arrangement produces.

## 4. What would change it

These follow from the mechanisms, cheapest first.

1. **Write the result where it is found.** A worker's last act should be a short findings note in the track folder:
   the claim, the formula or number, what would falsify it, what it might connect to. Written by the worker that
   understood it, before it disappears. The brief should require it and the coordinator should refuse a bare
   "[done]".
2. **Compaction must cite, not paraphrase.** A summary line for a result should carry a pointer to that findings
   note and one verbatim formula or number. A label with no pointer is a defect.
3. **Check content, not existence.** The shipping check is a hash comparison between the working file and the
   public file (the method of `tools/content_survival.py`), run on every track, on a schedule.
4. **Keep a few long-lived specialists.** One agent per subject, with its own notebook file that it re-reads after
   each compaction, costs little and is the only place cross-links can form.
5. **Give the owner's ideas a ledger of their own**, in the owner's words, with a required answer to "what did we
   learn about this?" rather than "which track was opened?". Review the unanswered ones weekly.
6. **Cap the queues.** No new lead written up while more than a fixed number are unpursued; no new experiment
   queued without retiring one.
7. **Budget the hardening.** File-safety testing of a checker script is worth one round. After that, run checkers
   in a sandbox and stop auditing them.
8. **Use outside checks sparingly but early.** One human review found what eleven AI families missed. One such
   review per week, on the result the swarm is proudest of, is worth more than another audit round.
