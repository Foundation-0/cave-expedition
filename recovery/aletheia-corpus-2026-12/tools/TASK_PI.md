# Task layout: the PI's messages (use together with BRIEF_TECH.md; this file overrides its output format)

The pack holds every message the human owner ("the PI") typed to the swarm coordinator, in time order, each
headed `##### turn N | step S | timestamp`. Boilerplate that the chat client attaches (skill text, metadata) may
follow a message; ignore it. The PI's own words are the data. The PI often thinks in compressed, technical,
sometimes metaphorical language: an idea may be one clause inside a long message. Your job is to make sure
no idea, question, hypothesis, instruction or correction of the PI is lost.

Rules
1. Every turn gets a row in the turn table, even "continue" (one line).
2. Every distinct technical idea, hypothesis, analogy, proposed experiment, design principle, or question gets
   its own entry in "Ideas", quoted VERBATIM (the PI's exact words, enough of them to stand alone), followed by
   a plain restatement. If you are not sure what the PI means, say `understood: partly/no` and keep the quote.
3. Every instruction about HOW the swarm should work (process, priorities, what to stop doing, what to always
   do) goes in "Directives", verbatim plus one-line restatement.
4. Corrections and complaints (the PI saying the swarm misunderstood, drifted, over-claimed, wasted effort,
   lost something) go in "Corrections", verbatim, with what was being corrected.
5. You cannot see what the swarm did in response. Do NOT guess the fate of an idea. Instead give, for each idea,
   3-6 distinctive search terms (words, symbols, names of objects) that a script can use to trace it.
6. No personal details: no names of people, usernames, e-mail addresses, home paths, hostnames, account names,
   or names of private repositories (if a repository or product name appears and you cannot tell whether it is
   public, write `[repo]`). Call the human "the PI".
7. Rate each idea: weight = H (a substantive research idea or hypothesis that could by itself seed a line of
   work), M (useful angle or refinement), L (passing remark).

Output file layout
```
## Pack summary  (turn range, dates, counts of ideas/directives/corrections, 5-10 themes)
## Turn table    | turn | time | one-line gist | kinds present (idea/directive/correction/question/routine) |
## Ideas
### I<turn>.<k>  <short title>   (weight H/M/L)
- verbatim: "..."
- restated: ...
- field: ...
- what a faithful follow-through would have produced: one line
- search terms: a, b, c
- understood: yes/partly/no
## Directives     (D<turn>.<k>: verbatim + restated + standing or one-off)
## Corrections    (C<turn>.<k>: verbatim + what was being corrected)
## Questions the PI asked that need an answer   (Q<turn>.<k>: verbatim)
## Observations   (recurring concerns of the PI across turns; ideas the PI repeats — a repeat usually means it
                   was not acted on the first time: list those with all their turn numbers)
```
When finished, reply with at most 15 lines: counts, the ten highest-weight ideas (id + one line), and the ideas
the PI had to repeat.
