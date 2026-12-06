Pack type: compaction summaries of the swarm's coordinator (what it was left remembering after each memory wipe).
Each summary starts `######## CHECKPOINT n | step s | time`. Only every second summary is included.

Output sections:
## Checkpoints covered            (numbers and times)
## PI requests listed             every numbered item from each summary's list of user requests, verbatim, de-duplicated; for each give the first and last checkpoint number in which it appears in this pack
## Threads                        one line per distinct work thread named anywhere (a track "Snn", a portal, an audit, a pull request, an experiment, a wave, a release, a promised follow-up): id/name | what it is (neutral, <= 12 words) | state at first sighting (verbatim words) | state at last sighting (verbatim words) | checkpoint numbers where it appears. Mark `VANISHED` when a thread that was not finished appears in an earlier summary and in none of the later ones in this pack.
## Pending and next-step items    every item from "next steps" / "pending" / "in flight" / "blocked" / "queued" sections, verbatim, with checkpoint number
## TECH passages                  every formula, theorem-like claim, measured number with its conditions, refutation, hypothesis or cross-field link, verbatim, with checkpoint number (tag TECH or TECH-UNCLEAR)
## Incidents                      crashes, power loss, killed or stalled agents, lost or overwritten files, forgotten or repeated instructions, cost or quota problems — verbatim with checkpoint number
## Rules in force                 standing rules/constraints the summary tells the coordinator to obey (verbatim, de-duplicated, first/last checkpoint)
