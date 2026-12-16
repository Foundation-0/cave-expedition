# Task: find out where each recovered result ended up

You are given a file of entries. Each entry describes one research result that a referee judged valuable. The results came from
a 16-day multi-agent research run. Your job: for each entry, decide by search whether the result survives anywhere durable.

## The search tool
`$WORK/work/tr.sh "<string>"` searches (case-insensitive, fixed string) five places and prints one line:
- `board N (first..last)`  — number of messages on the shared message board containing it
- `reasoning-files`        — number of agent working-record files containing it
- `saved N [folders]`      — number of files the run saved to disk (excluding scratch) containing it, and the top folders
- `scratch`                — number of scratch files containing it
- `cave-main`              — number of files on the main branch of the public reference repository containing it
- `public N [repos]`       — number of files on the default branch of ~74 public sibling repositories containing it, and which
Pass ONE string per call for an OR-free exact search; passing two strings requires BOTH in the same file/message.
Each call takes about a second. Run as many as you need (expect 3–6 per entry).

## How to choose search strings
A result may be written in different notation in different places. Pick strings that any write-up of THIS result would have to contain:
- unusual exact numbers (try variants: `24,142,482` and `24142482`; `31/45`; `0.9764`)
- named objects or coined names (`affine Gabidulin`, `loop-Schur`)
- distinctive short phrases; file names or track ids quoted in the entry (e.g. `S105`) combined with a second term
Avoid generic words. If a string gives thousands of hits it is not distinctive — choose another or combine two.
If the first strings find nothing, try at least two more variants (plain text vs LaTeX, different spellings) before concluding "not found".

## Verdict for each entry (exactly one)
- `PUBLIC_CAVE`      — the result itself (not just the topic) is on cave-main
- `PUBLIC_OTHER`     — the result itself is on the default branch of another public repo (name it)
- `SAVED_ONLY`       — in saved files but not found public
- `SCRATCH_ONLY`     — only in scratch files
- `SPOKEN_ONLY`      — only on the board and/or in reasoning records; in no file
- `UNCLEAR`          — hits exist but you cannot tell whether they are this result
A topic match is not a result match: if only the track id or the general subject is public but the specific formula/number is not,
say `PUBLIC_OTHER (topic only)` or `SAVED_ONLY` as fits, and explain in the note. When in doubt look at a hit:
`rg -i -F -l "<string>" $WORK/pub | head` then `rg -i -F -n -m3 "<string>" <file>`
(saved files are under $WORK/corpus/tree/expedition). Read only a few lines; do not read whole files.

## Output
Write one JSON file at the path given in your instructions: a list of objects
`{"src":..., "id":..., "title": "<short plain title>", "verdict":..., "where": "<repo or folder names>", "searches": [["string", board, saved, cave, public], ...], "note": "<one or two plain sentences: what is and is not preserved>"}`.
One object per entry, in the order given. Do not skip entries. Do not copy personal names, user names, e-mail addresses or local
home paths into the output. Do not edit any other file. Work straight through; when done, hand back a five-line summary with the verdict counts.
