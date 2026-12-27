#!/usr/bin/env python3
"""Recount this study's tables and tie them to the outside files they describe.

Fails if classification.json misses, repeats or invents a ruling, or if an internal label
or row name differs from the table in verification/outside/OUTSIDE_AUDIT.md, section 2.
It cannot check whether a ruling was sorted into the right group. Run: python3 -I -B tally_rulings.py
"""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTSIDE = HERE.parents[1] / "verification" / "outside"


def problems_and_tables():
    mine = json.loads((HERE / "classification.json").read_text(encoding="utf-8"))
    rulings = json.loads((OUTSIDE / "rulings.json").read_text(encoding="utf-8"))
    text = (OUTSIDE / "OUTSIDE_AUDIT.md").read_text(encoding="utf-8")
    problems = []
    theirs = {f"{a['area']}/{f['id']}": f["ruling"] for a in rulings["areas"] for f in a["findings"]}
    sorted_ids = [i for ids in mine["settled_by"].values() for i in ids]
    if Counter(sorted_ids) != Counter(theirs.keys()):
        problems.append("classification.json and rulings.json do not list the same rulings once each")
    section = text.split("## 2. Labels after both passes", 1)[1].split("## 3.", 1)[0]
    table = {}
    for line in section.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
        if line.startswith("| ") and cells[0] != "Result":
            table[cells[0]] = cells[1]
    if {x["row"] for x in mine["labels"]} != set(table):
        problems.append("label rows differ from OUTSIDE_AUDIT.md section 2")
    for x in mine["labels"]:
        if x["internal"] not in table.get(x["row"], ""):
            problems.append(f"internal label differs: {x['row']}")
    return problems, mine, theirs


def main():
    problems, mine, theirs = problems_and_tables()
    print("rulings:", len(theirs), dict(sorted(Counter(theirs.values()).items())))
    for kind, ids in mine["settled_by"].items():
        print(f"settled by {kind}: {len(ids)}", dict(sorted(Counter(theirs.get(i, "?") for i in ids).items())))
    for label in ("N2", "N1"):
        got = Counter(x["outcome"] for x in mine["labels"] if x["internal"] == label)
        print(f"internal {label}: {sum(got.values())} kept={got['kept']} lowered={got['lowered']} raised={got['raised']}")
    for p in problems:
        print("PROBLEM", p)
    print("RESULT tally_rulings:", "FAIL" if problems else "PASS")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
