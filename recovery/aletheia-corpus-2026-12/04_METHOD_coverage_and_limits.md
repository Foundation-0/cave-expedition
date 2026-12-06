# Method, coverage and limits

This recovery was itself done by AI agents reading a very large record under memory limits — the same conditions
that caused the losses it describes. This file says how the work was arranged to resist those conditions, what was
read fully, what was read in part, what was not read, and how far each kind of statement can be trusted.

## 1. The record

The private repository `aletheia-corpus` (one unmerged import branch) contains:

* the shared board: 6,808 messages;
* the member list: 1,245 agents;
* full working records of 25 agents (every reasoning step and tool result);
* 766 task logs (about half are audits by outside model families, the rest test runs and git operations);
* the working folder: 12,976 files — 292 track folders, studies, 897 audit reports and the audit log, ledgers of
  leads and experiments, the run's own recovery probes, and 4,708 scratch files.

Reference points: `cave-expedition` (all branches) and 73 other public repositories of the same organisations
(default branch for text search; every branch and pull request for the identity test).

## 2. Design: keep the cutting mechanical and the judging technical

The risk in any summarise-then-summarise pipeline is the one measured in file 03: content turns into labels. Three
rules were used against it.

1. **Scripts cut; agents do not choose what to read.** Every pack handed to a reader was produced by a script from
   the raw record, with fixed rules, and every block in a pack carries its source label (message number, agent,
   time). A checker confirms that every block label of a pack appears in that pack's output
   (`tools/coverage_check.py`); all eleven orphan-formula packs pass with zero blocks missing.
2. **Mathematics goes to technical readers, bookkeeping to indexers.** Anything containing formulae, measurements or
   arguments was read by the larger model tier under a brief (`tools/BRIEF_TECH.md`) requiring, for every block:
   the formula quoted exactly, a gloss, an assessment, a cheap numerical check where one exists, and an explicit
   "understood: yes / partly / no". A reader that does not follow something must say so instead of paraphrasing.
   Coordinator summaries, the self-improvement log, process documents and the late board were indexed by the smaller
   tier under a brief that forbids interpretation: quote, tabulate, and tag technical passages for a technical
   reader (`tools/BRIEF_CLERK.md`).
3. **Survival is decided by search, not by reading.** Whether something is public was never taken from the run's
   own ledgers. Files were compared by content hash against every branch and pull request of the 74 repositories;
   results were traced by searching for their distinctive numbers and names.

The editor (the session that wrote these files) did the ranking, the merging of duplicates, the process
statistics, the convergence analysis and the independent re-checks in `checks/recheck.py` (28 checks, all pass,
standard library only).

## 3. What was read, and how completely

| Material | How it was covered | Not covered |
|---|---|---|
| Board, 20–26 November | every message whose formulae are in no saved file was read by a technical reader (1,027 blocks, with reasoning-trace blocks) | messages whose formulae *are* saved were not re-read; long messages were cut to 2,600 characters and work briefs to 500 |
| Board, 27 November – 5 December | indexed in nine packs by the smaller tier: per-track ledger, numbers, negative results, problems | technical passages were tagged (about 490 tags) but **not** re-read by a technical reader |
| Agents' private reasoning | mined by script for formulae; orphan formulae read as above | reasoning without formulae was not read except where it fell inside a memory summary |
| Agents' memory summaries | 13 agents, every summary, by technical readers | one agent (a routing agent) not read |
| Coordinator's memory summaries | every second summary, indexed | the others |
| The owner's 679 messages | all, by technical readers | — |
| Track folders | file-level identity test for all 292; the 41 with nothing public were read (file list and the first 4,500 characters of the main report) | the other 251 track reports were not read for content |
| Leads ("portals") | all 401 parsed for status; the 142 with no track read (each cut to 3,500 characters) | the 259 with a track |
| Experiment queue, audit log | parsed by script for status counts | individual entries not read; queue statuses may be stale |
| 897 audit reports, 766 task logs | counted and hashed | not read |
| Scratch (4,708 files) | hashed | not read |
| Other private repositories of the organisations | — | not examined: "not public" in these files does not exclude "present in a private repository" |

Two pack-building artefacts to know about. Paragraphs dominated by file-safety and sandbox-testing vocabulary were
blanked when packs were cut (to keep readers on the research content); in the late-board packs this removed
between 15 and 35 messages per pack. And an earlier attempt to read one agent's raw record was stopped by an
automated safety filter because that record is full of adversarial test inputs for file-handling code; that agent
was then covered through its memory summaries instead, with such material excluded. Neither affects the
mathematics, but security-flavoured findings are under-represented here, and one such entry (ways around a
command gate in an agent tool) is omitted from the public catalogue and kept with the private record.

## 4. What stopped early

Usage limits ended three pieces of work before completion:

* tracing of top-tier entries: 105 of 167 traced (`data/top_tier_status.csv` marks the rest `NOT_TRACED`);
* the strict audit of high-weight owner ideas (file 02, section 2): prepared, not run;
* the technical re-read of tagged passages in the late board (table above).

All three can be resumed from the files in `tools/`.

## 5. How far to trust each kind of statement

* **Counts in file 03** come from scripts over the whole record and are reproducible. Two are approximate by
  construction and labelled so: the audit-round statistics (classified by keyword) and the share of effort spent on
  hardening (an upper bound from a keyword filter).
* **The identity test** is strict. "Not identical anywhere public" includes files that were improved before
  publication. Only class E ("nothing public by name or content") is unambiguous, and even there a result may have
  been rewritten into a differently named file; where a reader or tracer saw that, it is noted.
* **"In no saved file"** for a formula means no match after normalising notation. The same result may be saved in
  other notation; top-tier entries were therefore traced a second way.
* **Tiers and assessments** are one technical reader's judgement of an excerpt. "Checked by reader" means a
  numerical or exact test of the stated formula, not a proof and not a literature search. "Plausibly new" means the
  reader did not recognise it; nothing here establishes novelty.
* **Term traces** (file 02) show where words occur. They bound follow-through from above.
* **Convergences** marked "(link made here)" are the editor's hypotheses, each with a stated test.
* **The errors list** (file 01, section 4) is the most reliable part: each item is a specific wrong statement with
  its correction, and those marked ✔ were recomputed independently.

## 6. Privacy

`cave-expedition` is public and the record is not. These files therefore contain no personal names, account names,
addresses, machine paths, credentials or names of private repositories, and the owner's messages are not quoted
beyond two short phrases about the process itself. A scrub was applied to every file and the result was scanned
for the patterns above before publication. The verbatim evidence — reader outputs for the coordinator, the late
board, the process documents and the owner's messages — is on a branch of the private record repository with the
same name as this pull request's branch.

## 7. Reproducing

```
python3 -I checks/recheck.py          # 28 independent checks, about 3 seconds, standard library only
```

The scripts in `tools/` expect a checkout of the private record and local mirrors of the public repositories;
paths at the top of each script must be set. They are included to document exactly what was computed:

| Script | Computes |
|---|---|
| `blobindex.py`, `content_survival.py` | content-hash index of every branch and pull request; per-file and per-track survival classes |
| `formulas2.py` | formula extraction and the orphan test |
| `packs_orphans.py`, `packs_more.py` | the packs given to readers |
| `coverage_check.py` | every block of a pack is answered in its output |
| `process_stats.py`, `ckpt.py`, `cdiff.py` | board statistics, memory-summary retention |
| `portals.py`, `track_status.py` | lead and track status tables |
| `trace.py`, `tr.sh`, `pi_trace.py` | where a term occurs: board, reasoning, saved, scratch, public |
| `tierx.py` | index of reader entries by tier |
| `BRIEF_*.md`, `TASK_*.md` | the exact instructions given to readers, indexers and tracers |
