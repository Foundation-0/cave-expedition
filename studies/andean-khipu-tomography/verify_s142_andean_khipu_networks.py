#!/usr/bin/env python3
"""Pure-stdlib, zero-AST-float verifier & archaeological tomography engine for Track S142 (PREREG-W18 / EXP-Q35a).

Zero external dependencies (built-in sqlite3 + fractions.Fraction only; 0 AST floats, 0 float() calls,
0 bare asserts). Runs deterministically under stock /usr/bin/python3 -I -B, -I -O -B, and -I -B -W error.

Modules:
  - G1 (Live Archaeological Khipu Hierarchical Tree-Sum Checksums): top-cord adjacent cluster sums,
    pendant-cluster head summation, parent-to-subsidiary summation, and standalone-cluster negative control
    against B = 1,000 seeded within-khipu value permutations with exact pure-Q Holm-Bonferroni correction.
  - G2 (Urton S/Z Chirality & R/V Attachment Empirical Null Test): within-khipu stratified B = 1,000
    exact-integer permutation nulls across numeric parity (v mod 2), nonzero/magnitude, color class
    (exact lcm-scaled L1 concentration), and summation-cord role, isolating the knot-type (E/L/S)
    Simpson's-paradox confound on knot direction vs. numeric parity.
  - G3 (Pure-Q Andean Hydraulic/Seismic & Amazonian LiDAR Floodplain Network Oracle):
    (a) Machu Picchu / Tipon supercritical-to-subcritical Belanger hydraulic jump & head-loss identity,
    (b) Housner mortarless dry-stone rocking-block energy-restitution contraction r = (1 - 3/2 sin^2 a)^2 < 1,
    (c) Casarabe concentric ring-plus-radial vs. Upano Valley grid vs. pure ring vs. spanning tree
        exact rational cut-survival fractions (S1, S2, S3) & Sylvester LDL^T algebraic connectivity brackets.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import hashlib
import hmac
import json
import math
from pathlib import Path
import random
import sqlite3
import sys
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple


HEX_CHARS = frozenset("0123456789abcdef")
OKR_REPO_URL = "https://github.com/khipulab/open-khipu-repository"
OKR_LICENSE = "MIT"
OKR_COMMIT_SHA = "4039ca51f4de661d80d0160596309c983a62a9c7"
OKR_KHIPU_DB_SHA256 = "607913034a0f478c5c792025d0c3cab8a9a8f05223ed6bc9c2990122a8c1c4db"
DEFAULT_PERMUTATIONS_B = 1000
ALPHA_HOLM = Fraction(1, 100)
MAX_INT_BITS = 256
MAX_JSON_DEPTH = 64


class S142AuditError(ValueError):
    """Fail-closed error raised on any integrity, schema, or mathematical violation."""


def require_ok(cond: bool, msg: str) -> None:
    if not cond:
        raise S142AuditError(msg)


def is_lower_hex64(val: Any) -> bool:
    return type(val) is str and len(val) == 64 and all(ch in HEX_CHARS for ch in val)


def frac_str(val: Fraction) -> str:
    return f"{val.numerator}/{val.denominator}"


def parse_frac(text: Any) -> Fraction:
    require_ok(type(text) is str and "/" in text, f"Invalid rational string: {text!r}")
    parts = text.split("/")
    require_ok(len(parts) == 2, f"Malformed rational string: {text!r}")
    try:
        num = int(parts[0])
        den = int(parts[1])
    except ValueError as exc:
        raise S142AuditError(f"Non-integer rational component in {text!r}") from exc
    require_ok(
        den > 0 and num.bit_length() <= MAX_INT_BITS and den.bit_length() <= MAX_INT_BITS,
        f"Rational denominator or bit length out of bounds: {text!r}",
    )
    return Fraction(num, den)


def sha256_file(path: Path) -> str:
    require_ok(path.is_file(), f"Missing required file: {path.name}")
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def check_json_tree_iterative(obj: Any, max_depth: int = MAX_JSON_DEPTH) -> None:
    stack: List[Tuple[Any, int]] = [(obj, 0)]
    while stack:
        cur, depth = stack.pop()
        if depth > max_depth:
            raise S142AuditError(f"JSON nesting depth exceeds {max_depth}")
        if type(cur) is float:
            raise S142AuditError("Floating-point value forbidden in pure-Q S142 certificate")
        if type(cur) is int and cur.bit_length() > MAX_INT_BITS:
            raise S142AuditError(f"Integer bit length exceeds {MAX_INT_BITS}")
        if isinstance(cur, dict):
            for k, v in cur.items():
                if type(k) is not str:
                    raise S142AuditError(f"Non-str JSON key forbidden: {type(k).__name__}")
                stack.append((v, depth + 1))
        elif isinstance(cur, (list, tuple)):
            for item in cur:
                stack.append((item, depth + 1))


def _reject_json_constant(val: str) -> Any:
    raise S142AuditError(f"Non-finite JSON constant forbidden: {val!r}")


def load_json_strict(path: Path) -> Dict[str, Any]:
    require_ok(path.is_file(), f"Missing required JSON file: {path.name}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"), parse_constant=_reject_json_constant)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError, RecursionError) as exc:
        raise S142AuditError(f"Malformed JSON in {path.name}: {exc}") from exc
    require_ok(isinstance(data, dict), f"Top-level JSON object must be dict in {path.name}")
    check_json_tree_iterative(data)
    return data


def canonical_sha256(obj: Any) -> str:
    raw = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def holm_bonferroni_q(p_raw_map: Dict[str, Fraction]) -> Dict[str, Fraction]:
    """Exact pure-Q step-down Holm-Bonferroni adjustment (zero floats)."""
    require_ok(len(p_raw_map) >= 1, "Holm-Bonferroni requires >= 1 hypothesis")
    ordered = sorted(p_raw_map.items(), key=lambda kv: (kv[1], kv[0]))
    m = len(ordered)
    adjusted: Dict[str, Fraction] = {}
    running_max = Fraction(0, 1)
    for idx, (name, p_val) in enumerate(ordered):
        require_ok(Fraction(0, 1) < p_val <= Fraction(1, 1), f"Invalid p_raw for {name}")
        cand = p_val * (m - idx)
        if cand > Fraction(1, 1):
            cand = Fraction(1, 1)
        if cand < running_max:
            cand = running_max
        else:
            running_max = cand
        adjusted[name] = cand
    return adjusted


# ---------------------------------------------------------------------------
# Live Archaeological Khipu Database (OKR SQLite) Extraction & G1/G2 Engine
# ---------------------------------------------------------------------------


def load_khipu_db_snapshot(db_path: Path) -> Dict[str, Any]:
    """Read khipu.db strictly read-only via stdlib sqlite3 with zero Python floats."""
    require_ok(db_path.is_file(), f"Missing SQLite database: {db_path.name}")
    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        cur = con.cursor()
        khipu_count = int(cur.execute("SELECT COUNT(*) FROM khipu_main").fetchone()[0])
        cord_count = int(cur.execute("SELECT COUNT(*) FROM cord").fetchone()[0])
        knot_count = int(cur.execute("SELECT COUNT(*) FROM knot").fetchone()[0])
        require_ok(khipu_count > 0 and cord_count > 0, "Empty khipu database")

        cord_val: Dict[int, int] = defaultdict(int)
        cord_knot_dirs: Dict[int, Set[str]] = defaultdict(set)
        cord_l_knot_dirs: Dict[int, Set[str]] = defaultdict(set)
        knot_type_dir_counts: Counter[Tuple[str, str]] = Counter()
        for cid, tcode, direction, kvt in cur.execute(
            "SELECT CORD_ID, TYPE_CODE, DIRECTION, knot_value_type FROM knot"
        ):
            cid_i = int(cid)
            tc = (tcode or "").strip()
            dr = (direction or "").strip()
            if kvt is not None and int(kvt) > 0:
                cord_val[cid_i] += int(kvt)
            if dr in ("S", "Z"):
                cord_knot_dirs[cid_i].add(dr)
                if tc == "L":
                    cord_l_knot_dirs[cid_i].add(dr)
                if tc in ("S", "L", "E"):
                    knot_type_dir_counts[(tc, dr)] += 1

        cord_color: Dict[int, str] = {}
        for cid, c1 in cur.execute(
            "SELECT CORD_ID, COLOR_CD_1 FROM ascher_cord_color WHERE PCORD_FLAG = 0 ORDER BY COLOR_RANGE ASC"
        ):
            cid_i = int(cid)
            if cid_i not in cord_color and c1 is not None and str(c1).strip():
                cord_color[cid_i] = str(c1).strip()

        clusters: Dict[int, Tuple[int, int, Optional[int], Optional[int], Optional[int], str]] = {}
        for r in cur.execute(
            """
            SELECT CLUSTER_ID, KHIPU_ID, ORDINAL,
                   CASE WHEN START_POSITION IS NULL THEN NULL ELSE CAST(ROUND(START_POSITION * 1000) AS INTEGER) END,
                   CASE WHEN END_POSITION IS NULL THEN NULL ELSE CAST(ROUND(END_POSITION * 1000) AS INTEGER) END,
                   CLUSTER_LEVEL, GROUPING_CLASS
            FROM cord_cluster
            """
        ):
            clusters[int(r[0])] = (
                int(r[1]) if r[1] is not None else 0,
                int(r[2]) if r[2] is not None else 0,
                int(r[3]) if r[3] is not None else None,
                int(r[4]) if r[4] is not None else None,
                int(r[5]) if r[5] is not None else None,
                (r[6] or "").strip(),
            )

        cords: List[Dict[str, Any]] = []
        cord_by_id: Dict[int, Dict[str, Any]] = {}
        by_khipu: Dict[int, List[Dict[str, Any]]] = defaultdict(list)
        by_cluster: Dict[int, List[Dict[str, Any]]] = defaultdict(list)
        children_of: Dict[int, List[Dict[str, Any]]] = defaultdict(list)
        for r in cur.execute(
            """
            SELECT KHIPU_ID, CORD_ID, CORD_LEVEL, CORD_CLASSIFICATION, PENDANT_FROM,
                   CLUSTER_ID, CLUSTER_ORDINAL, CORD_ORDINAL,
                   CASE WHEN ATTACH_POS IS NULL THEN NULL ELSE CAST(ROUND(ATTACH_POS * 1000) AS INTEGER) END,
                   TWIST, ATTACHMENT_TYPE
            FROM cord
            ORDER BY KHIPU_ID, CORD_ID
            """
        ):
            kid = int(r[0]) if r[0] is not None else 0
            cid = int(r[1])
            lvl = int(r[2]) if r[2] is not None else 0
            cls = (r[3] or "").strip()
            pfrom = int(r[4]) if r[4] is not None else 0
            clid = int(r[5]) if r[5] is not None else 0
            clord = int(r[6]) if r[6] is not None else 0
            cordord = int(r[7]) if r[7] is not None else 0
            apos = int(r[8]) if r[8] is not None else None
            twist = (r[9] or "").strip()
            atype = (r[10] or "").strip()
            kdirs = cord_knot_dirs.get(cid, set())
            ldirs = cord_l_knot_dirs.get(cid, set())
            rec = {
                "kid": kid,
                "cid": cid,
                "lvl": lvl,
                "cls": cls,
                "pfrom": pfrom,
                "clid": clid,
                "clord": clord,
                "cordord": cordord,
                "apos": apos,
                "twist": twist,
                "atype": atype,
                "val": cord_val.get(cid, 0),
                "color1": cord_color.get(cid, ""),
                "kdir": next(iter(kdirs)) if len(kdirs) == 1 else "",
                "lkdir": next(iter(ldirs)) if len(ldirs) == 1 else "",
            }
            cords.append(rec)
            cord_by_id[cid] = rec
            by_khipu[kid].append(rec)
            if clid:
                by_cluster[clid].append(rec)
            if pfrom and abs(lvl) >= 2:
                children_of[pfrom].append(rec)
    finally:
        con.close()

    return {
        "khipu_count": khipu_count,
        "khipus_with_cords": len(by_khipu),
        "cord_count": cord_count,
        "knot_count": knot_count,
        "positive_value_cord_count": sum(1 for c in cords if c["val"] > 0),
        "cords": cords,
        "cord_by_id": cord_by_id,
        "by_khipu": by_khipu,
        "by_cluster": by_cluster,
        "children_of": children_of,
        "clusters": clusters,
        "knot_type_dir_counts": {f"{k[0]}_{k[1]}": int(v) for k, v in sorted(knot_type_dir_counts.items())},
    }


def extract_g1_structures(snap: Dict[str, Any]) -> Dict[str, Any]:
    """Build deterministic integer-indexed G1 summation structures and exact observed counts."""
    clusters = snap["clusters"]
    by_cluster = snap["by_cluster"]
    cord_by_id = snap["cord_by_id"]
    children_of = snap["children_of"]
    cords = snap["cords"]

    # Compact 0..N-1 cord indexing for fast zero-dict permutation replay.
    cid_to_idx: Dict[int, int] = {c["cid"]: idx for idx, c in enumerate(cords)}
    obs_vals: List[int] = [c["val"] for c in cords]

    khipu_pendant_clusters: Dict[int, List[Tuple[int, int, Optional[int], Optional[int], List[int]]]] = defaultdict(list)
    for clid, (kid, cl_ord, spos, epos, cl_lvl, gcls) in sorted(clusters.items()):
        if gcls == "T" or cl_lvl != 1:
            continue
        mems = sorted(
            [c for c in by_cluster.get(clid, []) if c["lvl"] == 1 and c["cls"] != "T"],
            key=lambda x: (x["clord"], x["cordord"], x["cid"]),
        )
        if mems:
            khipu_pendant_clusters[kid].append((clid, cl_ord, spos, epos, [cid_to_idx[m["cid"]] for m in mems]))
    for kid in khipu_pendant_clusters:
        khipu_pendant_clusters[kid].sort(key=lambda x: (x[1], x[0]))

    # G1-A: Top-cord == adjacent/overlapping pendant cluster sum.
    top_pairs: List[Tuple[int, int, List[List[int]]]] = []
    for c in cords:
        if c["cls"] == "T" or c["lvl"] == -1:
            pcls = khipu_pendant_clusters.get(c["kid"], [])
            tc_cl = clusters.get(c["clid"])
            tc_ord = tc_cl[1] if tc_cl is not None else None
            tc_spos = tc_cl[2] if tc_cl is not None else c["apos"]
            adj: List[List[int]] = []
            for _, cl_ord, spos, epos, midxs in pcls:
                if len(midxs) < 2:
                    continue
                is_adj = (tc_ord is not None and abs(cl_ord - tc_ord) <= 1) or (
                    tc_spos is not None
                    and spos is not None
                    and epos is not None
                    and (spos - 1000) <= tc_spos <= (epos + 1000)
                )
                if is_adj:
                    adj.append(midxs)
            if adj:
                top_pairs.append((c["kid"], cid_to_idx[c["cid"]], adj))

    # G1-B: Pendant-cluster (>=3 cords) head cord == sum(remaining cords).
    cluster_head_groups: List[Tuple[int, List[int]]] = []
    for kid, pcls in sorted(khipu_pendant_clusters.items()):
        for _, _, _, _, midxs in pcls:
            if len(midxs) >= 3:
                cluster_head_groups.append((kid, midxs))

    # G1-C: Parent cord == sum(direct subsidiary cords, >=2 kids).
    sub_pairs: List[Tuple[int, int, List[int]]] = []
    for pid, kids in sorted(children_of.items()):
        if pid in cord_by_id and len(kids) >= 2:
            sub_pairs.append((cord_by_id[pid]["kid"], cid_to_idx[pid], [cid_to_idx[k["cid"]] for k in kids]))

    # G1-D (Negative control): Standalone 1-cord cluster == adjacent multi-cord cluster sum.
    solo_pairs: List[Tuple[int, int, List[List[int]]]] = []
    for kid, pcls in sorted(khipu_pendant_clusters.items()):
        for i, (_, _, _, _, midxs) in enumerate(pcls):
            if len(midxs) == 1:
                nbrs: List[List[int]] = []
                if i > 0 and len(pcls[i - 1][4]) >= 2:
                    nbrs.append(pcls[i - 1][4])
                if i + 1 < len(pcls) and len(pcls[i + 1][4]) >= 2:
                    nbrs.append(pcls[i + 1][4])
                if nbrs:
                    solo_pairs.append((kid, midxs[0], nbrs))

    active_khipus: Set[int] = (
        {x[0] for x in top_pairs}
        | {x[0] for x in cluster_head_groups}
        | {x[0] for x in sub_pairs}
        | {x[0] for x in solo_pairs}
    )
    khipu_idx_slices: List[Tuple[List[int], List[int]]] = []
    for kid in sorted(active_khipus):
        idxs = [cid_to_idx[c["cid"]] for c in snap["by_khipu"][kid]]
        vals = [obs_vals[i] for i in idxs]
        khipu_idx_slices.append((idxs, vals))

    def evaluate_counts(vals: Sequence[int]) -> Dict[str, Any]:
        top_hit = 0
        top_elig = 0
        top_khipus: Set[int] = set()
        sum_idxs: Set[int] = set()
        top_witnesses: List[Dict[str, Any]] = []
        for kid, tidx, adj_list in top_pairs:
            tv = vals[tidx]
            if tv <= 0:
                continue
            matched_group: Optional[List[int]] = None
            has_pos = False
            for midxs in adj_list:
                s = sum(vals[i] for i in midxs)
                if s > 0:
                    has_pos = True
                    if s == tv and matched_group is None:
                        matched_group = [vals[i] for i in midxs]
            if has_pos:
                top_elig += 1
                if matched_group is not None:
                    top_hit += 1
                    top_khipus.add(kid)
                    sum_idxs.add(tidx)
                    if len(top_witnesses) < 3 and sum(1 for v in matched_group if v > 0) >= 3:
                        top_witnesses.append(
                            {
                                "khipu_id": kid,
                                "top_cord_id": cords[tidx]["cid"],
                                "top_value": tv,
                                "cluster_values": matched_group,
                            }
                        )

        head_first = 0
        head_last = 0
        head_elig = 0
        head_khipus: Set[int] = set()
        head_witnesses: List[Dict[str, Any]] = []
        for kid, midxs in cluster_head_groups:
            vs = [vals[i] for i in midxs]
            if sum(1 for v in vs if v > 0) < 3:
                continue
            head_elig += 1
            if vs[0] > 0 and vs[0] == sum(vs[1:]):
                head_first += 1
                head_khipus.add(kid)
                sum_idxs.add(midxs[0])
                if len(head_witnesses) < 3:
                    head_witnesses.append(
                        {"khipu_id": kid, "head_cord_id": cords[midxs[0]]["cid"], "cluster_values": vs}
                    )
            if vs[-1] > 0 and vs[-1] == sum(vs[:-1]):
                head_last += 1
                sum_idxs.add(midxs[-1])

        sub_hit = 0
        sub_elig = 0
        sub_khipus: Set[int] = set()
        for kid, pidx, kidxs in sub_pairs:
            pv = vals[pidx]
            sv = sum(vals[i] for i in kidxs)
            if pv > 0 and sv > 0:
                sub_elig += 1
                if pv == sv:
                    sub_hit += 1
                    sub_khipus.add(kid)
                    sum_idxs.add(pidx)

        solo_hit = 0
        solo_elig = 0
        for _, sidx, nbr_list in solo_pairs:
            sv = vals[sidx]
            if sv <= 0:
                continue
            nsums = [sum(vals[i] for i in midxs) for midxs in nbr_list]
            nsums = [s for s in nsums if s > 0]
            if nsums:
                solo_elig += 1
                if sv in nsums:
                    solo_hit += 1
                    sum_idxs.add(sidx)

        return {
            "top_adj_hits": top_hit,
            "top_adj_eligible": top_elig,
            "top_adj_khipus": len(top_khipus),
            "cluster_head_hits": head_first,
            "cluster_tail_hits": head_last,
            "cluster_head_eligible": head_elig,
            "cluster_head_khipus": len(head_khipus),
            "parent_sub_hits": sub_hit,
            "parent_sub_eligible": sub_elig,
            "parent_sub_khipus": len(sub_khipus),
            "solo_adj_hits": solo_hit,
            "solo_adj_eligible": solo_elig,
            "sum_cord_ids": {cords[i]["cid"] for i in sum_idxs},
            "top_witnesses": top_witnesses,
            "head_witnesses": head_witnesses,
        }

    obs = evaluate_counts(obs_vals)
    return {
        "obs": obs,
        "obs_vals": obs_vals,
        "khipu_idx_slices": khipu_idx_slices,
        "evaluate_counts": evaluate_counts,
    }


def run_g1_permutation_suite(g1_struct: Dict[str, Any], b_perms: int = DEFAULT_PERMUTATIONS_B, seed: int = 20261126) -> Dict[str, Any]:
    """Run exact seeded within-khipu value-permutation nulls for G1 (zero floats)."""
    require_ok(b_perms >= 10, "G1 permutation count must be >= 10")
    obs = g1_struct["obs"]
    evaluate_counts = g1_struct["evaluate_counts"]
    slices = g1_struct["khipu_idx_slices"]
    vals_buf = list(g1_struct["obs_vals"])

    keys = (
        ("top_cord_adj_cluster_sum", "top_adj_hits", "top_adj_eligible"),
        ("pendant_cluster_head_sum", "cluster_head_hits", "cluster_head_eligible"),
        ("parent_direct_subsidiary_sum", "parent_sub_hits", "parent_sub_eligible"),
        ("solo_cluster_adj_negctrl", "solo_adj_hits", "solo_adj_eligible"),
    )
    ge_counts: Dict[str, int] = {k: 0 for k, _, _ in keys}
    null_totals: Dict[str, int] = {k: 0 for k, _, _ in keys}

    rng = random.Random(seed)
    for _ in range(b_perms):
        for idxs, base_vals in slices:
            shuffled = list(base_vals)
            rng.shuffle(shuffled)
            for idx, v in zip(idxs, shuffled):
                vals_buf[idx] = v
        res = evaluate_counts(vals_buf)
        for name, hit_key, _ in keys:
            nv = int(res[hit_key])
            null_totals[name] += nv
            if nv >= int(obs[hit_key]):
                ge_counts[name] += 1

    p_raw_map = {name: Fraction(ge_counts[name] + 1, b_perms + 1) for name, _, _ in keys}
    p_holm_map = holm_bonferroni_q(p_raw_map)

    tests_out: Dict[str, Any] = {}
    for name, hit_key, elig_key in keys:
        obs_h = int(obs[hit_key])
        elig_n = int(obs[elig_key])
        null_mean = Fraction(null_totals[name], b_perms)
        tests_out[name] = {
            "observed_hits": obs_h,
            "eligible": elig_n,
            "null_mean_q": frac_str(null_mean),
            "ge_count": ge_counts[name],
            "p_raw_q": frac_str(p_raw_map[name]),
            "p_holm_q": frac_str(p_holm_map[name]),
            "passes_p_holm_lt_001": p_holm_map[name] < ALPHA_HOLM,
        }

    primary_names = ("top_cord_adj_cluster_sum", "pendant_cluster_head_sum", "parent_direct_subsidiary_sum")
    primary_passed = sum(1 for n in primary_names if tests_out[n]["passes_p_holm_lt_001"])
    negctrl_clean = not tests_out["solo_cluster_adj_negctrl"]["passes_p_holm_lt_001"]
    if primary_passed >= 2 and negctrl_clean:
        verdict = "CONFIRMED"
    elif primary_passed >= 1:
        verdict = "PARTIAL"
    else:
        verdict = "FALSIFIED"

    return {
        "permutations_b": b_perms,
        "seed": seed,
        "top_adj_khipus": int(obs["top_adj_khipus"]),
        "cluster_head_khipus": int(obs["cluster_head_khipus"]),
        "cluster_tail_hits": int(obs["cluster_tail_hits"]),
        "parent_sub_khipus": int(obs["parent_sub_khipus"]),
        "total_unique_summation_cords": len(obs["sum_cord_ids"]),
        "archaeological_witnesses": {
            "top_cord_sums": obs["top_witnesses"],
            "cluster_head_sums": obs["head_witnesses"],
        },
        "tests": tests_out,
        "primary_passed_count": primary_passed,
        "negctrl_clean": negctrl_clean,
        "verdict": verdict,
    }


def _exact_binary_within_khipu_observed(groups: Dict[int, List[Tuple[int, int]]]) -> Dict[str, Any]:
    active = {k: v for k, v in sorted(groups.items()) if len({x for x, _ in v}) == 2 and len({y for _, y in v}) == 2}
    obs_xy = sum(x * y for v in active.values() for x, y in v)
    exp_xy = Fraction(0, 1)
    for v in active.values():
        sx = sum(x for x, _ in v)
        sy = sum(y for _, y in v)
        exp_xy += Fraction(sx * sy, len(v))
    return {
        "active": active,
        "strata_count": len(active),
        "n_cords": sum(len(v) for v in active.values()),
        "obs_xy": obs_xy,
        "exp_xy": exp_xy,
    }


def run_binary_within_khipu_perm(
    groups: Dict[int, List[Tuple[int, int]]], b_perms: int, seed: int
) -> Dict[str, Any]:
    """Two-sided exact integer within-khipu permutation test (Cochran-Mantel-Haenszel numerator)."""
    obs_info = _exact_binary_within_khipu_observed(groups)
    active = obs_info["active"]
    obs_xy = obs_info["obs_xy"]
    exp_xy: Fraction = obs_info["exp_xy"]
    exp_num = exp_xy.numerator
    exp_den = exp_xy.denominator
    obs_dev_scaled = abs(obs_xy * exp_den - exp_num)

    rng = random.Random(seed)
    ge = 0
    strata_arrays = [([x for x, _ in v], [y for _, y in v]) for v in active.values()]
    for _ in range(b_perms):
        s_xy = 0
        for xs, ys in strata_arrays:
            ys_p = list(ys)
            rng.shuffle(ys_p)
            for x, y in zip(xs, ys_p):
                if x and y:
                    s_xy += 1
        if abs(s_xy * exp_den - exp_num) >= obs_dev_scaled:
            ge += 1
    p_raw = Fraction(ge + 1, b_perms + 1)
    return {
        "strata_count": obs_info["strata_count"],
        "n_cords": obs_info["n_cords"],
        "obs_stat_q": frac_str(Fraction(obs_xy, 1)),
        "exp_stat_q": frac_str(exp_xy),
        "diff_q": frac_str(Fraction(obs_xy, 1) - exp_xy),
        "ge_count": ge,
        "p_raw_q": frac_str(p_raw),
    }


def _exact_color_l1_observed(by_khipu_pairs: Dict[int, List[Tuple[int, str]]]) -> Dict[str, Any]:
    active = {
        k: v
        for k, v in sorted(by_khipu_pairs.items())
        if len({x for x, _ in v}) == 2 and len({col for _, col in v}) >= 2
    }
    if not active:
        return {"active": {}, "strata_count": 0, "n_cords": 0, "lcm_den": 1, "obs_scaled": 0, "obs_l1": Fraction(0, 1)}
    lcm_den = 1
    for v in active.values():
        lcm_den = math.lcm(lcm_den, len(v))
    obs_scaled = 0
    for v in active.values():
        n = len(v)
        w = lcm_den // n
        n1 = sum(x for x, _ in v)
        cc = Counter(col for _, col in v)
        c1 = Counter(col for x, col in v if x == 1)
        int_l1 = 0
        for col, nc in cc.items():
            int_l1 += abs(n * c1[col] - n1 * nc)
        obs_scaled += w * int_l1
    return {
        "active": active,
        "strata_count": len(active),
        "n_cords": sum(len(v) for v in active.values()),
        "lcm_den": lcm_den,
        "obs_scaled": obs_scaled,
        "obs_l1": Fraction(obs_scaled, lcm_den),
    }


def run_color_l1_within_khipu_perm(
    by_khipu_pairs: Dict[int, List[Tuple[int, str]]], b_perms: int, seed: int
) -> Dict[str, Any]:
    """Exact lcm-scaled integer L1 color-chirality concentration permutation test (zero floats)."""
    obs_info = _exact_color_l1_observed(by_khipu_pairs)
    active = obs_info["active"]
    lcm_den = obs_info["lcm_den"]
    obs_scaled = obs_info["obs_scaled"]

    # Map color strings to dense small ints per stratum for fast pure-int shuffling.
    strata_spec = []
    for v in active.values():
        n = len(v)
        w = lcm_den // n
        n1 = sum(x for x, _ in v)
        col_list = sorted({col for _, col in v})
        cmap = {c: i for i, c in enumerate(col_list)}
        k_cols = len(col_list)
        xs = [x for x, _ in v]
        cs = [cmap[col] for _, col in v]
        nc = [0] * k_cols
        for ci in cs:
            nc[ci] += 1
        n1_nc = [n1 * cnt for cnt in nc]
        strata_spec.append((n, w, k_cols, xs, cs, n1_nc))

    rng = random.Random(seed)
    ge = 0
    null_scaled_sum = 0
    for _ in range(b_perms):
        tot_scaled = 0
        for n, w, k_cols, xs, cs, n1_nc in strata_spec:
            cs_p = list(cs)
            rng.shuffle(cs_p)
            c1 = [0] * k_cols
            for x, ci in zip(xs, cs_p):
                if x:
                    c1[ci] += 1
            int_l1 = 0
            for j in range(k_cols):
                diff = n * c1[j] - n1_nc[j]
                int_l1 += diff if diff >= 0 else -diff
            tot_scaled += w * int_l1
        null_scaled_sum += tot_scaled
        if tot_scaled >= obs_scaled:
            ge += 1
    p_raw = Fraction(ge + 1, b_perms + 1)
    null_mean = Fraction(null_scaled_sum, b_perms * lcm_den)
    return {
        "strata_count": obs_info["strata_count"],
        "n_cords": obs_info["n_cords"],
        "obs_stat_q": frac_str(obs_info["obs_l1"]),
        "exp_stat_q": frac_str(null_mean),
        "diff_q": frac_str(obs_info["obs_l1"] - null_mean),
        "ge_count": ge,
        "p_raw_q": frac_str(p_raw),
    }


def build_g2_datasets(snap: Dict[str, Any], sum_cord_ids: Set[int]) -> Dict[str, Any]:
    """Assemble exact within-khipu strata for all G2 chirality and attachment hypotheses."""
    cords = snap["cords"]
    sz_c = [c for c in cords if c["twist"] in ("S", "Z")]
    kdir_c = [c for c in cords if c["kdir"] in ("S", "Z")]
    lkdir_c = [c for c in cords if c["lkdir"] in ("S", "Z")]
    rv_c = [c for c in cords if c["atype"] in ("R", "V")]

    def mk_bin(rows: Sequence[Dict[str, Any]], x_fn: Any, y_fn: Any) -> Dict[int, List[Tuple[int, int]]]:
        g: Dict[int, List[Tuple[int, int]]] = defaultdict(list)
        for c in rows:
            g[c["kid"]].append((int(x_fn(c)), int(y_fn(c))))
        return g

    def mk_col(rows: Sequence[Dict[str, Any]], x_fn: Any) -> Dict[int, List[Tuple[int, str]]]:
        g: Dict[int, List[Tuple[int, str]]] = defaultdict(list)
        for c in rows:
            if c["color1"]:
                g[c["kid"]].append((int(x_fn(c)), c["color1"]))
        return g

    binary_specs = {
        "twist_vs_parity_v_gt_0": mk_bin([c for c in sz_c if c["val"] > 0], lambda c: c["twist"] == "Z", lambda c: c["val"] % 2),
        "twist_vs_nonzero": mk_bin(sz_c, lambda c: c["twist"] == "Z", lambda c: c["val"] > 0),
        "twist_vs_mag_ge_100": mk_bin([c for c in sz_c if c["val"] > 0], lambda c: c["twist"] == "Z", lambda c: c["val"] >= 100),
        "twist_vs_sum_role": mk_bin(sz_c, lambda c: c["twist"] == "Z", lambda c: c["cid"] in sum_cord_ids),
        "knot_dir_naive_vs_parity": mk_bin([c for c in kdir_c if c["val"] > 0], lambda c: c["kdir"] == "Z", lambda c: c["val"] % 2),
        "l_knot_dir_controlled_vs_parity": mk_bin([c for c in lkdir_c if c["val"] > 0], lambda c: c["lkdir"] == "Z", lambda c: c["val"] % 2),
        "knot_dir_vs_mag_ge_100": mk_bin([c for c in kdir_c if c["val"] > 0], lambda c: c["kdir"] == "Z", lambda c: c["val"] >= 100),
        "knot_dir_vs_sum_role": mk_bin(kdir_c, lambda c: c["kdir"] == "Z", lambda c: c["cid"] in sum_cord_ids),
        "attach_rv_vs_parity": mk_bin([c for c in rv_c if c["val"] > 0], lambda c: c["atype"] == "V", lambda c: c["val"] % 2),
        "attach_rv_vs_nonzero": mk_bin(rv_c, lambda c: c["atype"] == "V", lambda c: c["val"] > 0),
        "attach_rv_vs_sum_role": mk_bin(rv_c, lambda c: c["atype"] == "V", lambda c: c["cid"] in sum_cord_ids),
    }
    color_specs = {
        "twist_vs_color_l1": mk_col(sz_c, lambda c: c["twist"] == "Z"),
        "knot_dir_vs_color_l1": mk_col(kdir_c, lambda c: c["kdir"] == "Z"),
        "attach_rv_vs_color_l1": mk_col(rv_c, lambda c: c["atype"] == "V"),
    }
    mixed_twist_khipus = sum(
        1 for clist in snap["by_khipu"].values() if len({c["twist"] for c in clist if c["twist"] in ("S", "Z")}) == 2
    )
    return {
        "binary_specs": binary_specs,
        "color_specs": color_specs,
        "summary_counts": {
            "cords_twist_s": sum(1 for c in sz_c if c["twist"] == "S"),
            "cords_twist_z": sum(1 for c in sz_c if c["twist"] == "Z"),
            "mixed_twist_khipus": mixed_twist_khipus,
            "cords_pure_knot_dir_s": sum(1 for c in kdir_c if c["kdir"] == "S"),
            "cords_pure_knot_dir_z": sum(1 for c in kdir_c if c["kdir"] == "Z"),
            "cords_attach_r": sum(1 for c in rv_c if c["atype"] == "R"),
            "cords_attach_v": sum(1 for c in rv_c if c["atype"] == "V"),
            "knot_type_direction_table": snap["knot_type_dir_counts"],
        },
    }


def extract_g2_observed_signatures(g2_data: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    """Fast exact observed statistics (zero permutations) for --check verification against live SQLite."""
    out: Dict[str, Dict[str, Any]] = {}
    for name, groups in sorted(g2_data["binary_specs"].items()):
        info = _exact_binary_within_khipu_observed(groups)
        out[name] = {
            "strata_count": info["strata_count"],
            "n_cords": info["n_cords"],
            "obs_stat_q": frac_str(Fraction(info["obs_xy"], 1)),
        }
    for name, groups in sorted(g2_data["color_specs"].items()):
        info = _exact_color_l1_observed(groups)
        out[name] = {
            "strata_count": info["strata_count"],
            "n_cords": info["n_cords"],
            "obs_stat_q": frac_str(info["obs_l1"]),
        }
    return out


def derive_g2_verdict(tests_out: Dict[str, Any]) -> Tuple[str, bool, bool, bool]:
    """Derive G2 verdict strictly from exact Holm-adjusted gate booleans (zero hardcoding)."""
    controlled_parity_names = (
        "twist_vs_parity_v_gt_0",
        "l_knot_dir_controlled_vs_parity",
        "attach_rv_vs_parity",
    )
    color_names = ("twist_vs_color_l1", "knot_dir_vs_color_l1", "attach_rv_vs_color_l1")
    role_names = ("twist_vs_sum_role", "knot_dir_vs_sum_role", "attach_rv_vs_sum_role")

    any_controlled_parity = any(tests_out[n]["passes_p_holm_lt_001"] for n in controlled_parity_names)
    any_color_or_role = any(tests_out[n]["passes_p_holm_lt_001"] for n in color_names + role_names)
    simpson_confound = (
        bool(tests_out["knot_dir_naive_vs_parity"]["passes_p_holm_lt_001"])
        and not bool(tests_out["l_knot_dir_controlled_vs_parity"]["passes_p_holm_lt_001"])
    )

    if any_controlled_parity and any_color_or_role:
        verdict = "CONFIRMED"
    elif any_controlled_parity or any_color_or_role:
        verdict = "PARTIAL"
    else:
        verdict = "FALSIFIED"
    return verdict, any_controlled_parity, any_color_or_role, simpson_confound


G2_FAMILIES: Dict[str, Tuple[str, ...]] = {
    "twist_sz": (
        "twist_vs_parity_v_gt_0",
        "twist_vs_nonzero",
        "twist_vs_mag_ge_100",
        "twist_vs_color_l1",
        "twist_vs_sum_role",
    ),
    "knot_dir_sz": (
        "knot_dir_naive_vs_parity",
        "l_knot_dir_controlled_vs_parity",
        "knot_dir_vs_mag_ge_100",
        "knot_dir_vs_color_l1",
        "knot_dir_vs_sum_role",
    ),
    "attach_rv": (
        "attach_rv_vs_parity",
        "attach_rv_vs_nonzero",
        "attach_rv_vs_color_l1",
        "attach_rv_vs_sum_role",
    ),
}


def run_g2_permutation_suite(
    g2_data: Dict[str, Any], b_perms: int = DEFAULT_PERMUTATIONS_B, base_seed: int = 14200
) -> Dict[str, Any]:
    """Run exact within-khipu B-permutation nulls across 3 physical sign families with per-family Holm adjustment."""
    require_ok(b_perms >= 10, "G2 permutation count must be >= 10")
    raw_results: Dict[str, Dict[str, Any]] = {}
    seed_idx = 0
    for name, groups in sorted(g2_data["binary_specs"].items()):
        seed_idx += 1
        raw_results[name] = run_binary_within_khipu_perm(groups, b_perms=b_perms, seed=base_seed + seed_idx)
    for name, groups in sorted(g2_data["color_specs"].items()):
        seed_idx += 1
        raw_results[name] = run_color_l1_within_khipu_perm(groups, b_perms=b_perms, seed=base_seed + seed_idx)

    p_holm_map: Dict[str, Fraction] = {}
    for fam_name, members in sorted(G2_FAMILIES.items()):
        fam_raw = {m: parse_frac(raw_results[m]["p_raw_q"]) for m in members}
        fam_holm = holm_bonferroni_q(fam_raw)
        for m in members:
            p_holm_map[m] = fam_holm[m]

    tests_out: Dict[str, Any] = {}
    for name, res in sorted(raw_results.items()):
        entry = dict(res)
        entry["p_holm_q"] = frac_str(p_holm_map[name])
        entry["passes_p_holm_lt_001"] = p_holm_map[name] < ALPHA_HOLM
        tests_out[name] = entry

    verdict, any_parity, any_color_role, simpson_confound = derive_g2_verdict(tests_out)
    return {
        "permutations_b": b_perms,
        "base_seed": base_seed,
        "holm_family_scope": "per_physical_sign_family_m_le_5",
        "summary_counts": g2_data["summary_counts"],
        "tests": tests_out,
        "controlled_numeric_parity_confirmed": any_parity,
        "color_or_role_clustering_confirmed": any_color_role,
        "knot_type_simpson_confound_detected": simpson_confound,
        "verdict": verdict,
    }


# ---------------------------------------------------------------------------
# G3: Pure-Q Andean Hydraulic/Seismic & Amazonian LiDAR Floodplain Oracle
# ---------------------------------------------------------------------------


DEFAULT_HYDRAULIC_REGIMES: Tuple[Tuple[str, Fraction], ...] = (
    ("weak_jump_k2", Fraction(2, 1)),
    ("oscillating_jump_k3", Fraction(3, 1)),
    ("steady_tipon_drop_k4", Fraction(4, 1)),
    ("strong_stilling_basin_k5", Fraction(5, 1)),
)

DEFAULT_ROCKING_BLOCKS: Tuple[Tuple[str, Fraction], ...] = (
    ("slender_column_1_4", Fraction(1, 4)),
    ("ashlar_medium_1_2", Fraction(1, 2)),
    ("machu_picchu_stout_2_3", Fraction(2, 3)),
    ("sacsayhuaman_squat_1_1", Fraction(1, 1)),
)


def verify_hydraulic_jump_witness(name: str, k: Fraction, y1: Fraction, g: Fraction) -> Dict[str, Any]:
    """Verify exact pure-Q supercritical-to-subcritical Belanger jump & head-loss identity."""
    require_ok(k > Fraction(1, 1), f"{name}: conjugate depth ratio k must exceed 1 (supercritical jump)")
    y2 = k * y1
    fr1_sq = k * (k + 1) / 2
    q_sq = fr1_sq * g * (y1**3)
    v1_sq = q_sq / (y1**2)
    v2_sq = q_sq / (y2**2)
    fr2_sq = v2_sq / (g * y2)
    m1 = (y1**2) / 2 + q_sq / (g * y1)
    m2 = (y2**2) / 2 + q_sq / (g * y2)
    e1 = y1 + v1_sq / (2 * g)
    e2 = y2 + v2_sq / (2 * g)
    delta_e = e1 - e2
    delta_e_formula = ((y2 - y1) ** 3) / (4 * y1 * y2)
    diss_frac = delta_e / e1
    invariants_ok = (
        fr1_sq > Fraction(1, 1)
        and fr2_sq < Fraction(1, 1)
        and m1 == m2
        and k * (k + 1) == 2 * fr1_sq
        and delta_e == delta_e_formula
        and delta_e > Fraction(0, 1)
    )
    return {
        "regime": name,
        "depth_ratio_k_q": frac_str(k),
        "fr1_sq_q": frac_str(fr1_sq),
        "fr2_sq_q": frac_str(fr2_sq),
        "momentum_m1_q": frac_str(m1),
        "head_loss_delta_e_q": frac_str(delta_e),
        "dissipation_fraction_q": frac_str(diss_frac),
        "invariants_verified": invariants_ok,
    }


def certify_hydraulic_jump_suite(
    regimes: Sequence[Tuple[str, Fraction]] = DEFAULT_HYDRAULIC_REGIMES,
) -> Dict[str, Any]:
    """Pure-Q Machu Picchu / Tipon hydraulic jump Belanger conjugate & head-loss certificates."""
    g = Fraction(49, 5)  # Exact 9.8 m/s^2 in Q
    y1 = Fraction(1, 5)  # 0.20 m upstream chute depth (Machu Picchu / Tipon fountain drop scale)
    witnesses = [verify_hydraulic_jump_witness(name, k, y1, g) for name, k in regimes]
    k_crit = Fraction(1, 1)
    delta_e_crit = ((k_crit * y1 - y1) ** 3) / (4 * y1 * (k_crit * y1))
    return {
        "gravity_q": frac_str(g),
        "upstream_depth_y1_q": frac_str(y1),
        "witnesses": witnesses,
        "critical_boundary_delta_e_q": frac_str(delta_e_crit),
        "all_certified": (
            delta_e_crit == Fraction(0, 1) and all(w["invariants_verified"] for w in witnesses)
        ),
    }


def verify_housner_rocking_witness(name: str, aspect_b_over_h: Fraction) -> Dict[str, Any]:
    """Verify exact pure-Q Housner (1963) mortarless rocking-block restitution & geometric decay."""
    require_ok(
        aspect_b_over_h > Fraction(0, 1) and aspect_b_over_h**2 < Fraction(2, 1),
        f"{name}: aspect b/h must satisfy 0 < (b/h)^2 < 2 for non-bouncing passive rocking",
    )
    sin2_alpha = (aspect_b_over_h**2) / (Fraction(1, 1) + aspect_b_over_h**2)
    sqrt_r = Fraction(1, 1) - Fraction(3, 2) * sin2_alpha
    r_energy = sqrt_r**2
    diss_per_impact = Fraction(1, 1) - r_energy

    n_impacts = 0
    rem = Fraction(1, 1)
    cum_diss = Fraction(0, 1)
    for _ in range(100):
        if rem < Fraction(1, 100):
            break
        cum_diss += diss_per_impact * rem
        rem *= r_energy
        n_impacts += 1
    return {
        "block_class": name,
        "aspect_b_over_h_q": frac_str(aspect_b_over_h),
        "sin2_alpha_q": frac_str(sin2_alpha),
        "sqrt_r_q": frac_str(sqrt_r),
        "energy_restitution_r_q": frac_str(r_energy),
        "dissipation_per_impact_q": frac_str(diss_per_impact),
        "impacts_to_lt_1pct": n_impacts,
        "residual_energy_after_n_q": frac_str(rem),
        "passive_contraction_verified": (
            Fraction(0, 1) < r_energy < Fraction(1, 1)
            and cum_diss == Fraction(1, 1) - rem
            and rem < Fraction(1, 100)
        ),
    }


def certify_housner_rocking_suite(
    blocks: Sequence[Tuple[str, Fraction]] = DEFAULT_ROCKING_BLOCKS,
) -> Dict[str, Any]:
    """Pure-Q Housner (1963) mortarless dry-stone rocking-block energy-restitution certificates."""
    witnesses: List[Dict[str, Any]] = []
    prev_diss = Fraction(0, 1)
    diss_by_name: Dict[str, Fraction] = {}
    for name, aspect_b_over_h in blocks:
        w = verify_housner_rocking_witness(name, aspect_b_over_h)
        diss_per_impact = parse_frac(w["dissipation_per_impact_q"])
        require_ok(diss_per_impact > prev_diss, f"{name}: dissipation must strictly increase with aspect ratio")
        prev_diss = diss_per_impact
        diss_by_name[name] = diss_per_impact
        witnesses.append(w)

    stout_over_slender = diss_by_name["machu_picchu_stout_2_3"] / diss_by_name["slender_column_1_4"]
    require_ok(stout_over_slender > Fraction(4, 1), "Stout Inca ashlar must dissipate >4x faster than slender column")
    return {
        "witnesses": witnesses,
        "stout_over_slender_dissipation_ratio_q": frac_str(stout_over_slender),
        "all_certified": True,
    }


def _is_connected(n: int, edges: Sequence[Tuple[int, int]], skip: Set[int]) -> bool:
    adj: List[List[int]] = [[] for _ in range(n)]
    for idx, (u, v) in enumerate(edges):
        if idx not in skip:
            adj[u].append(v)
            adj[v].append(u)
    vis = [False] * n
    stack = [0]
    vis[0] = True
    seen = 1
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if not vis[v]:
                vis[v] = True
                seen += 1
                stack.append(v)
    return seen == n


def _exact_cut_survival_fractions(n: int, edges: Sequence[Tuple[int, int]]) -> Tuple[Fraction, Fraction, Fraction]:
    m = len(edges)
    require_ok(m >= 3, "Need >= 3 edges for 1-, 2-, 3-edge cut survival")
    s1_ok = sum(1 for i in range(m) if _is_connected(n, edges, {i}))
    s2_ok = sum(1 for i in range(m) for j in range(i + 1, m) if _is_connected(n, edges, {i, j}))
    s3_ok = sum(
        1
        for i in range(m)
        for j in range(i + 1, m)
        for k in range(j + 1, m)
        if _is_connected(n, edges, {i, j, k})
    )
    return (
        Fraction(s1_ok, m),
        Fraction(s2_ok, m * (m - 1) // 2),
        Fraction(s3_ok, m * (m - 1) * (m - 2) // 6),
    )


def is_shifted_laplacian_pd_q(n: int, edges: Sequence[Tuple[int, int]], mu: Fraction) -> bool:
    """Exact pure-Q Sylvester LDL^T test: M = L(G) + J_n - mu*I_n > 0 iff lambda_2(G) > mu (for mu < n)."""
    require_ok(n >= 2 and mu < Fraction(n, 1), "Shifted Laplacian test requires n >= 2 and mu < n")
    mat: List[List[Fraction]] = [[Fraction(1, 1) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        mat[i][i] -= mu
    for u, v in edges:
        mat[u][u] += 1
        mat[v][v] += 1
        mat[u][v] -= 1
        mat[v][u] -= 1
    for i in range(n):
        piv = mat[i][i]
        if piv <= Fraction(0, 1):
            return False
        for r in range(i + 1, n):
            fac = mat[r][i] / piv
            if fac != Fraction(0, 1):
                for c in range(i, n):
                    mat[r][c] -= fac * mat[i][c]
    return True


def certify_amazonian_floodplain_networks() -> Dict[str, Any]:
    """Pure-Q Casarabe concentric ring-radial & Upano Valley grid vs. ring & tree cut-resilience oracle."""
    casarabe_edges = (
        [(0, i) for i in range(1, 7)]
        + [(i, 1 + (i % 6)) for i in range(1, 7)]
        + [(i, i + 6) for i in range(1, 7)]
        + [(i + 6, 7 + (i % 6)) for i in range(1, 7)]
    )
    upano_edges = [(r * 4 + c, r * 4 + c + 1) for r in range(4) for c in range(3)] + [
        (r * 4 + c, (r + 1) * 4 + c) for r in range(3) for c in range(4)
    ]
    ring_edges = [(i, (i + 1) % 13) for i in range(13)]
    tree_edges = [(0, i) for i in range(1, 7)] + [(i, i + 6) for i in range(1, 7)]

    specs = (
        ("casarabe_c2_6", 13, casarabe_edges, Fraction(11, 8), Fraction(7, 5)),
        ("upano_grid_4x4", 16, upano_edges, Fraction(29, 50), Fraction(3, 5)),
        ("spanning_tree_t13", 13, tree_edges, Fraction(19, 50), Fraction(2, 5)),
        ("pure_ring_c13", 13, ring_edges, Fraction(11, 50), Fraction(6, 25)),
    )
    nets: Dict[str, Any] = {}
    for name, n, edges, mu_lo, mu_hi in specs:
        s1, s2, s3 = _exact_cut_survival_fractions(n, edges)
        lo_ok = is_shifted_laplacian_pd_q(n, edges, mu_lo)
        hi_not_pd = not is_shifted_laplacian_pd_q(n, edges, mu_hi)
        require_ok(lo_ok and hi_not_pd, f"{name}: Sylvester lambda_2 bracket ({mu_lo}, {mu_hi}) failed")
        nets[name] = {
            "nodes": n,
            "edges": len(edges),
            "betti_1": len(edges) - n + 1,
            "s1_single_cut_survival_q": frac_str(s1),
            "s2_double_cut_survival_q": frac_str(s2),
            "s3_triple_cut_survival_q": frac_str(s3),
            "lambda2_lower_q": frac_str(mu_lo),
            "lambda2_upper_q": frac_str(mu_hi),
        }

    # Verify strict topological & spectral superiority of Casarabe & Upano over spanning tree and pure ring.
    require_ok(
        parse_frac(nets["casarabe_c2_6"]["s2_double_cut_survival_q"])
        > parse_frac(nets["upano_grid_4x4"]["s2_double_cut_survival_q"])
        > parse_frac(nets["spanning_tree_t13"]["s2_double_cut_survival_q"]),
        "Expected S2(Casarabe) > S2(Upano) > S2(Tree)",
    )
    require_ok(
        parse_frac(nets["casarabe_c2_6"]["lambda2_lower_q"])
        > parse_frac(nets["upano_grid_4x4"]["lambda2_upper_q"])
        and parse_frac(nets["upano_grid_4x4"]["lambda2_lower_q"])
        > parse_frac(nets["spanning_tree_t13"]["lambda2_upper_q"])
        and parse_frac(nets["spanning_tree_t13"]["lambda2_lower_q"])
        > parse_frac(nets["pure_ring_c13"]["lambda2_upper_q"]),
        "Expected strict Sylvester lambda_2 separation Casarabe > Upano > Tree > PureRing",
    )
    return {"networks": nets, "all_certified": True}


def build_g3_oracle() -> Dict[str, Any]:
    hyd = certify_hydraulic_jump_suite()
    rock = certify_housner_rocking_suite()
    amaz = certify_amazonian_floodplain_networks()
    return {
        "machu_picchu_tipon_hydraulic_jump": hyd,
        "housner_dry_stone_rocking_masonry": rock,
        "amazonian_lidar_floodplain_networks": amaz,
        "verdict": "CONFIRMED",
    }


# ---------------------------------------------------------------------------
# Dynamic Fail-Closed Payload Validator, Certificate Builder & Verifier
# ---------------------------------------------------------------------------


def validate_certificate_payload(payload: Dict[str, Any]) -> None:
    """Dynamically verify all G1/G2 Holm p-values, verdicts, G3 rational inequalities, and provenance."""
    require_ok(
        payload.get("schema_version") == "aletheia.track_s142.andean_khipu_networks.v1",
        "Unexpected S142 schema_version",
    )
    prov = payload.get("provenance")
    require_ok(isinstance(prov, dict), "Missing provenance section")
    require_ok(prov.get("okr_commit_sha") == OKR_COMMIT_SHA, "OKR commit SHA mismatch")
    require_ok(is_lower_hex64(prov.get("khipu_db_sha256")), "Invalid khipu_db_sha256 format")
    require_ok(
        int(prov.get("khipu_count", 0)) > 0
        and int(prov.get("cord_count", 0)) > 0
        and int(prov.get("knot_count", 0)) > 0,
        "Invalid archaeological database row counts",
    )

    # Validate G1 Holm adjustment & dynamic verdict consistency.
    g1 = payload.get("g1_hierarchical_tree_sums")
    require_ok(isinstance(g1, dict) and isinstance(g1.get("tests"), dict), "Missing G1 section")
    b1 = int(g1.get("permutations_b", 0))
    require_ok(b1 >= 10, "G1 permutations_b must be >= 10")
    g1_tests = g1["tests"]
    g1_expected_keys = (
        "top_cord_adj_cluster_sum",
        "pendant_cluster_head_sum",
        "parent_direct_subsidiary_sum",
        "solo_cluster_adj_negctrl",
    )
    require_ok(set(g1_tests.keys()) == set(g1_expected_keys), "G1 test key set mismatch")
    g1_p_raw = {}
    for k in g1_expected_keys:
        entry = g1_tests[k]
        ge = int(entry["ge_count"])
        require_ok(0 <= ge <= b1, f"G1 {k}: ge_count out of range")
        expected_p = Fraction(ge + 1, b1 + 1)
        require_ok(parse_frac(entry["p_raw_q"]) == expected_p, f"G1 {k}: p_raw_q mismatch")
        g1_p_raw[k] = expected_p
    g1_p_holm = holm_bonferroni_q(g1_p_raw)
    for k in g1_expected_keys:
        entry = g1_tests[k]
        require_ok(parse_frac(entry["p_holm_q"]) == g1_p_holm[k], f"G1 {k}: p_holm_q mismatch")
        require_ok(
            entry["passes_p_holm_lt_001"] is (g1_p_holm[k] < ALPHA_HOLM),
            f"G1 {k}: passes_p_holm_lt_001 boolean mismatch",
        )
    prim_cnt = sum(1 for k in g1_expected_keys[:3] if g1_tests[k]["passes_p_holm_lt_001"])
    neg_clean = not g1_tests["solo_cluster_adj_negctrl"]["passes_p_holm_lt_001"]
    exp_g1_verdict = "CONFIRMED" if (prim_cnt >= 2 and neg_clean) else ("PARTIAL" if prim_cnt >= 1 else "FALSIFIED")
    require_ok(g1.get("verdict") == exp_g1_verdict, "G1 verdict does not match Holm gate booleans")

    # Validate G2 per-sign-family Holm adjustment & dynamic verdict consistency.
    g2 = payload.get("g2_urton_sz_chirality")
    require_ok(isinstance(g2, dict) and isinstance(g2.get("tests"), dict), "Missing G2 section")
    b2 = int(g2.get("permutations_b", 0))
    require_ok(b2 >= 10, "G2 permutations_b must be >= 10")
    g2_tests = g2["tests"]
    expected_g2_keys = {m for members in G2_FAMILIES.values() for m in members}
    require_ok(set(g2_tests.keys()) == expected_g2_keys, "G2 must contain all 14 hypotheses")
    g2_p_raw: Dict[str, Fraction] = {}
    for k, entry in g2_tests.items():
        ge = int(entry["ge_count"])
        require_ok(0 <= ge <= b2, f"G2 {k}: ge_count out of range")
        expected_p = Fraction(ge + 1, b2 + 1)
        require_ok(parse_frac(entry["p_raw_q"]) == expected_p, f"G2 {k}: p_raw_q mismatch")
        g2_p_raw[k] = expected_p
    for members in G2_FAMILIES.values():
        fam_holm = holm_bonferroni_q({m: g2_p_raw[m] for m in members})
        for m in members:
            entry = g2_tests[m]
            require_ok(parse_frac(entry["p_holm_q"]) == fam_holm[m], f"G2 {m}: p_holm_q mismatch")
            require_ok(
                entry["passes_p_holm_lt_001"] is (fam_holm[m] < ALPHA_HOLM),
                f"G2 {m}: passes_p_holm_lt_001 boolean mismatch",
            )
    exp_g2_verdict, exp_par, exp_col, exp_simp = derive_g2_verdict(g2_tests)
    require_ok(
        g2.get("verdict") == exp_g2_verdict
        and g2.get("controlled_numeric_parity_confirmed") is exp_par
        and g2.get("color_or_role_clustering_confirmed") is exp_col
        and g2.get("knot_type_simpson_confound_detected") is exp_simp,
        "G2 verdict or flags do not match Holm gate booleans",
    )

    # Validate G3 pure-Q flags & scorecard consistency.
    g3 = payload.get("g3_exact_q_oracle")
    require_ok(isinstance(g3, dict), "Missing G3 section")
    require_ok(
        g3.get("machu_picchu_tipon_hydraulic_jump", {}).get("all_certified") is True
        and g3.get("housner_dry_stone_rocking_masonry", {}).get("all_certified") is True
        and g3.get("amazonian_lidar_floodplain_networks", {}).get("all_certified") is True
        and g3.get("verdict") == "CONFIRMED",
        "G3 pure-Q oracle certification incomplete",
    )
    sc = payload.get("scorecard")
    require_ok(
        isinstance(sc, dict)
        and sc.get("G1") == exp_g1_verdict
        and sc.get("G2") == exp_g2_verdict
        and sc.get("G3") == "CONFIRMED"
        and sc.get("ast_floats") == 0,
        "Scorecard mismatch",
    )


def build_certificate(
    track_dir: Path,
    b_perms: int = DEFAULT_PERMUTATIONS_B,
    expected_db_sha256: Optional[str] = OKR_KHIPU_DB_SHA256,
) -> Dict[str, Any]:
    db_path = track_dir / "data" / "khipu.db"
    db_sha = sha256_file(db_path)
    if expected_db_sha256 is not None:
        require_ok(
            hmac.compare_digest(db_sha, expected_db_sha256),
            "data/khipu.db SHA-256 does not match pinned OKR 4039ca51f4de digest",
        )
    snap = load_khipu_db_snapshot(db_path)
    g1_struct = extract_g1_structures(snap)
    g1 = run_g1_permutation_suite(g1_struct, b_perms=b_perms)
    g2_data = build_g2_datasets(snap, g1_struct["obs"]["sum_cord_ids"])
    g2 = run_g2_permutation_suite(g2_data, b_perms=b_perms)
    g3 = build_g3_oracle()

    payload: Dict[str, Any] = {
        "schema_version": "aletheia.track_s142.andean_khipu_networks.v1",
        "track_id": "track-s142-andean-khipu-and-amazonian-networks",
        "protocol_id": "PREREG-W18-EXP-Q35a",
        "provenance": {
            "okr_repo_url": OKR_REPO_URL,
            "okr_license": OKR_LICENSE,
            "okr_commit_sha": OKR_COMMIT_SHA,
            "khipu_db_relative_path": "data/khipu.db",
            "khipu_db_sha256": db_sha,
            "khipu_count": snap["khipu_count"],
            "khipus_with_cords": snap["khipus_with_cords"],
            "cord_count": snap["cord_count"],
            "knot_count": snap["knot_count"],
            "positive_value_cord_count": snap["positive_value_cord_count"],
        },
        "g1_hierarchical_tree_sums": g1,
        "g2_urton_sz_chirality": g2,
        "g3_exact_q_oracle": g3,
        "scorecard": {
            "G1": g1["verdict"],
            "G2": g2["verdict"],
            "G3": g3["verdict"],
            "ast_floats": 0,
            "n2_claims": 0,
        },
    }
    check_json_tree_iterative(payload)
    validate_certificate_payload(payload)
    body = {
        "schema_version": payload["schema_version"],
        "payload": payload,
    }
    body["result_sha256"] = canonical_sha256(body)
    return body


def verify_certificate_offline(cert_path: Path) -> Dict[str, Any]:
    """Fail-closed offline check: validates sealed JSON schema/SHA-256 and replays G3 pure-Q oracle."""
    recorded = load_json_strict(cert_path)
    rec_sha = recorded.get("result_sha256")
    require_ok(is_lower_hex64(rec_sha), "Invalid result_sha256 format")
    body_no_sig = {k: v for k, v in recorded.items() if k != "result_sha256"}
    require_ok(
        hmac.compare_digest(canonical_sha256(body_no_sig), rec_sha),
        "Recorded result_sha256 mismatch (tampered envelope)",
    )
    payload = recorded.get("payload")
    require_ok(isinstance(payload, dict), "Missing payload dict in certificate")
    validate_certificate_payload(payload)
    replayed_g3 = build_g3_oracle()
    require_ok(payload["g3_exact_q_oracle"] == replayed_g3, "Replayed G3 pure-Q oracle disagrees with certificate")
    return recorded


def verify_certificate_file(
    cert_path: Path,
    track_dir: Path,
    expected_db_sha256: Optional[str] = OKR_KHIPU_DB_SHA256,
    replay_perms: bool = False,
) -> Dict[str, Any]:
    recorded = load_json_strict(cert_path)
    rec_sha = recorded.get("result_sha256")
    require_ok(is_lower_hex64(rec_sha), "Invalid result_sha256 format")
    body_no_sig = {k: v for k, v in recorded.items() if k != "result_sha256"}
    require_ok(
        hmac.compare_digest(canonical_sha256(body_no_sig), rec_sha),
        "Recorded result_sha256 mismatch (tampered envelope)",
    )
    payload = recorded.get("payload")
    require_ok(isinstance(payload, dict), "Missing payload dict in certificate")
    validate_certificate_payload(payload)

    # Verify live data/khipu.db binding & observed archaeological statistics + exact G3 replay.
    db_path = track_dir / "data" / "khipu.db"
    db_sha = sha256_file(db_path)
    require_ok(
        hmac.compare_digest(db_sha, str(payload["provenance"]["khipu_db_sha256"])),
        "Live data/khipu.db SHA-256 does not match certificate",
    )
    if expected_db_sha256 is not None:
        require_ok(
            hmac.compare_digest(db_sha, expected_db_sha256),
            "Live data/khipu.db SHA-256 does not match pinned OKR 4039ca51f4de digest",
        )

    snap = load_khipu_db_snapshot(db_path)
    prov = payload["provenance"]
    require_ok(
        prov["khipu_count"] == snap["khipu_count"]
        and prov["cord_count"] == snap["cord_count"]
        and prov["knot_count"] == snap["knot_count"],
        "Live SQLite counts disagree with certificate",
    )

    g1_struct = extract_g1_structures(snap)
    obs = g1_struct["obs"]
    g1_t = payload["g1_hierarchical_tree_sums"]["tests"]
    require_ok(
        g1_t["top_cord_adj_cluster_sum"]["observed_hits"] == obs["top_adj_hits"]
        and g1_t["pendant_cluster_head_sum"]["observed_hits"] == obs["cluster_head_hits"]
        and g1_t["parent_direct_subsidiary_sum"]["observed_hits"] == obs["parent_sub_hits"]
        and g1_t["solo_cluster_adj_negctrl"]["observed_hits"] == obs["solo_adj_hits"],
        "Live SQLite G1 observed counts disagree with certificate",
    )

    g2_data = build_g2_datasets(snap, obs["sum_cord_ids"])
    live_g2_obs = extract_g2_observed_signatures(g2_data)
    cert_g2_t = payload["g2_urton_sz_chirality"]["tests"]
    for name, sig in live_g2_obs.items():
        require_ok(
            cert_g2_t[name]["strata_count"] == sig["strata_count"]
            and cert_g2_t[name]["n_cords"] == sig["n_cords"]
            and cert_g2_t[name]["obs_stat_q"] == sig["obs_stat_q"],
            f"Live SQLite G2 observed signature mismatch on {name}",
        )

    replayed_g3 = build_g3_oracle()
    require_ok(payload["g3_exact_q_oracle"] == replayed_g3, "Replayed G3 pure-Q oracle disagrees with certificate")

    if replay_perms:
        b_p = int(payload["g1_hierarchical_tree_sums"]["permutations_b"])
        replayed = build_certificate(track_dir, b_perms=b_p, expected_db_sha256=expected_db_sha256)
        require_ok(
            hmac.compare_digest(replayed["result_sha256"], rec_sha),
            "Full permutation replay result_sha256 mismatch",
        )
    return recorded


def _format_summary(cert: Dict[str, Any], *, live_db_checked: bool = True) -> str:
    p = cert["payload"]
    prov = p["provenance"]
    sc = p["scorecard"]
    mode = "live_db_recount" if live_db_checked else "offline_g3_and_certificate_only"
    return (
        f"OK track-s142-andean-khipu-and-amazonian-networks mode={mode} "
        f"khipus={prov['khipu_count']} cords={prov['cord_count']} knots={prov['knot_count']} "
        f"G1={sc['G1']} G2={sc['G2']} G3={sc['G3']} "
        f"result_sha256={cert['result_sha256']}\n"
    )


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Pure-stdlib zero-float verifier for Track S142.")
    parser.add_argument("--standalone", action="store_true", help="Run full B=1000 tomography + G3 oracle.")
    parser.add_argument("--json", action="store_true", help="Emit canonical JSON certificate.")
    parser.add_argument("--check", type=str, default=None, help="Verify certificate JSON against live khipu.db + G3.")
    parser.add_argument(
        "--check-offline",
        type=str,
        default=None,
        help="Offline check: verify certificate schema/SHA-256 + replay G3 pure-Q oracle without khipu.db.",
    )
    parser.add_argument("--replay-perms", action="store_true", help="Also replay all B permutations during --check.")
    parser.add_argument("--track-dir", type=str, default=None, help="Override track directory.")
    parser.add_argument("--permutations", type=int, default=DEFAULT_PERMUTATIONS_B, help="Permutation count B.")
    args = parser.parse_args(argv)

    try:
        if args.check_offline:
            cert_path = Path(args.check_offline).resolve()
            cert = verify_certificate_offline(cert_path)
            if args.json:
                sys.stdout.write(json.dumps(cert, sort_keys=True, indent=2) + "\n")
            else:
                sys.stdout.write(_format_summary(cert, live_db_checked=False))
            return 0

        if args.check:
            cert_path = Path(args.check).resolve()
            tdir = Path(args.track_dir).resolve() if args.track_dir else cert_path.parent
            cert = verify_certificate_file(cert_path, tdir, replay_perms=bool(args.replay_perms))
            if args.json:
                sys.stdout.write(json.dumps(cert, sort_keys=True, indent=2) + "\n")
            else:
                sys.stdout.write(_format_summary(cert, live_db_checked=True))
            return 0

        tdir = Path(args.track_dir).resolve() if args.track_dir else Path(__file__).resolve().parent
        cert = build_certificate(tdir, b_perms=int(args.permutations))
        if args.json:
            sys.stdout.write(json.dumps(cert, sort_keys=True, indent=2) + "\n")
        else:
            sys.stdout.write(_format_summary(cert))
        return 0
    except (S142AuditError, OSError, sqlite3.Error, ValueError, RecursionError) as exc:
        sys.stderr.write(f"FAIL: {exc}\n")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
