# Task layout: late board (use with BRIEF_CLERK.md)

The pack is the shared message board for 2026-11-27 .. 12-05, when only the coordinator kept a memory and all
work was done by one-shot workers who posted once and vanished. Each post is headed
`##### #seq | time | agent | kind`. Coordinator briefs are cut to 500 characters, other posts to 2600.

Produce, losing nothing:
```
## Pack summary   (seq range, dates, number of posts, 5-10 themes)
## Per-track ledger
### <track id, e.g. S234>  <name as written>
- posts: #a, #b, ...
- what was claimed (VERBATIM key sentences with every number, unit, verdict word; one bullet per claim, with #seq)
- audit rounds and verdicts in order (#seq: verdict, counts)
- claims that were later withdrawn, corrected or contradicted (#seq -> #seq, verbatim both sides)
- last known state in this pack, and anything announced as next that does not appear again in this pack
## Results not tied to a track   (same format)
## Negative results and falsifications   (#seq, verbatim sentence, what was tested)
## Numbers table   | #seq | track | quantity | value | conditions as stated |
## Workers that reported a problem, a blocker, or stopped without "[done]"   (#seq, verbatim)
## Instructions from the PI relayed by the coordinator   (#seq, verbatim)
## TECH passages   (any post containing mathematics, an algorithm, or a scientific argument: copy the full
                    passage VERBATIM with its #seq; tag TECH-UNCLEAR if you could not follow it. Do not
                    paraphrase mathematics.)
```
Every post must be accounted for in at least one section (routine fix/audit chatter may be covered by its
track's "posts:" list). Reply at the end with at most 12 lines: counts per section and the tracks with
unresolved or contradicted claims.
