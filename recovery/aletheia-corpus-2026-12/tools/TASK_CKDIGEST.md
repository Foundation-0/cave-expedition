# Task layout: an agent's memory summaries (use together with BRIEF_TECH.md; this file overrides its output format)

The pack holds, for ONE long-running research agent, the science-bearing lines of each of its successive memory
summaries ("checkpoints"), in time order, with lines already seen in an earlier checkpoint removed. So each
checkpoint section shows what was NEW in that summary. When a result stops being repeated in later checkpoints
the agent has, in effect, forgotten it. Lines about file hygiene, hashes, security hardening and audits were
filtered out as far as a script could; skip any that remain.

Your job: reconstruct the agent's research record as a referee would, and flag what looks unfinished or lost.

Output file layout
```
## Agent summary   (role in two lines; date range; number of checkpoints; 5-10 research threads)
## Results ledger
### R<nn>  <short plain title>   (tier A/B/C as in the brief)
- first checkpoint / last checkpoint in which it appears
- verbatim: the key formula(e), numbers and at most two sentences, copied exactly
- gloss: plain words, every symbol defined
- evidence stated: script name / exact arithmetic / numeric fit / audit id / none
- assessment: known / routine / new computation / plausible new claim / speculative / wrong — with reason
- check: what you tested and the result, or "not checked"   (at most ten checks in total; pick the weightiest)
- where it was said to be written (file or track id, as stated), or "nowhere stated"
- understood: yes/partly/no
## Negative results and retractions   (verbatim, checkpoint)
## Threads that stop   (work described as in progress, planned or "next" that never shows a result later:
                        verbatim, checkpoint where last seen)
## Open questions the agent posed   (verbatim, checkpoint)
## Cross-thread links the agent noticed  (verbatim)
```
Every science-bearing statement must land in one of the sections. When finished, reply with at most 15 lines:
counts, the five weightiest results, anything found wrong, and the threads that stop.
