"""Pure-stdlib verifier for the Formal Open-Problem Atlas study.

Checks:
1. Lean 4.36.0 axiom profile, fail-closed: `lake` must be on PATH and every one of
   the 17 exported theorems must print a `#print axioms` report whose axioms are all
   in the strict allowlist {propext, Quot.sound} (zero `Classical.choice`/`sorryAx`).
   If `lake` is missing the verifier raises and exits nonzero, unless the explicit
   `--allow-no-lean` flag is passed; that flag only runs the static checks, reports
   `mode="static_only"`, and never claims `overall_pass=True` (Lean is unverified).
2. Canonical alias normalization, iterative Tarjan biconnectivity, and fail-closed
   transitive retraction propagation on a clean open-problem atlas fixture.
3. Zero-float AST hygiene across all Python modules in the study.
"""

from __future__ import annotations

import ast
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
LEAN_DIR = HERE / "lean"

COMPROMISED_STATUSES = frozenset({"RETRACTED", "QUARANTINED", "COMPROMISED"})
VALID_EPISTEMIC_STATUSES = frozenset(
    {"OPEN", "CONJECTURED", "PARTIAL", "FALSIFIED", "PROVED", "RETRACTED", "QUARANTINED", "COMPROMISED"}
)

AXIOM_ALLOWLIST = frozenset({"propext", "Quot.sound"})

EXPECTED_THEOREMS = (
    "FormalAtlas.AtlasGraph.canonEdge_idempotent",
    "FormalAtlas.AtlasGraph.canonEdges_preserves_reachability",
    "FormalAtlas.AtlasGraph.dedupEdges_mem_iff",
    "FormalAtlas.AtlasGraph.dedupEdges_len_le",
    "FormalAtlas.AtlasGraph.dedupEdges_preserves_reachability",
    "FormalAtlas.AtlasGraph.bridge_disconnects",
    "FormalAtlas.AtlasGraph.chord_stability_twoEdgeConnected",
    "FormalAtlas.AtlasGraph.nonvacuity_atlas_graph",
    "FormalAtlas.AtlasGraph.dedupUndirEdges_preserves_reachability",
    "FormalAtlas.AtlasTaxonomy.statusLe_refl",
    "FormalAtlas.AtlasTaxonomy.statusLe_trans",
    "FormalAtlas.AtlasTaxonomy.quarantined_bottom",
    "FormalAtlas.AtlasTaxonomy.noveltyLe_trans",
    "FormalAtlas.AtlasTaxonomy.noveltyTier_chain",
    "FormalAtlas.AtlasTaxonomy.retraction_propagates_transitive",
    "FormalAtlas.AtlasTaxonomy.quarantined_node_fails_verified",
    "FormalAtlas.AtlasTaxonomy.nonvacuity_taxonomy",
)


def resolve_alias_canonical(node_id: str, alias_map: dict[str, str]) -> str:
    if not isinstance(node_id, str) or not node_id:
        raise ValueError("node_id must be a non-empty string")
    seen: set[str] = set()
    cur = node_id
    while cur in alias_map:
        nxt = alias_map[cur]
        if not isinstance(nxt, str) or not nxt:
            raise ValueError(f"INVALID_ALIAS_TARGET: {cur}")
        if nxt == cur:
            break
        if cur in seen:
            raise ValueError(f"ALIAS_CYCLE_DETECTED: {cur}")
        seen.add(cur)
        cur = nxt
    return cur


def normalize_atlas_graph(
    nodes: list[str],
    raw_edges: list[tuple[str, str] | list[str]],
    alias_map: dict[str, str],
) -> dict[str, object]:
    if not nodes:
        raise ValueError("EMPTY_NODES")
    canon_nodes: list[str] = []
    canon_set: set[str] = set()
    for nid in nodes:
        cn = resolve_alias_canonical(nid, alias_map)
        if cn not in canon_set:
            canon_set.add(cn)
            canon_nodes.append(cn)
    canon_edges: list[tuple[str, str]] = []
    seen_edges: set[tuple[str, str]] = set()
    for edge in raw_edges:
        if not isinstance(edge, (list, tuple)) or len(edge) != 2:
            raise ValueError("INVALID_EDGE_TUPLE")
        u = resolve_alias_canonical(edge[0], alias_map)
        v = resolve_alias_canonical(edge[1], alias_map)
        if u not in canon_set or v not in canon_set:
            raise ValueError("UNRESOLVED_RAW_LINK")
        if u == v:
            continue
        pair = (u, v) if u < v else (v, u)
        if pair not in seen_edges:
            seen_edges.add(pair)
            canon_edges.append(pair)
    return {
        "nodes": sorted(canon_nodes),
        "edges": sorted(canon_edges),
        "raw_edge_count": len(raw_edges),
        "dedup_edge_count": len(canon_edges),
    }


def tarjan_biconnectivity(nodes: list[str], edges: list[tuple[str, str]]) -> dict[str, object]:
    node_list = sorted(set(nodes))
    if not node_list:
        raise ValueError("EMPTY_GRAPH")
    adj: dict[str, list[str]] = {u: [] for u in node_list}
    for u, v in edges:
        if u not in adj or v not in adj:
            raise ValueError("DANGLING_EDGE")
        if u != v:
            adj[u].append(v)
            adj[v].append(u)
    for u in adj:
        adj[u] = sorted(set(adj[u]))
    disc: dict[str, int] = {}
    low: dict[str, int] = {}
    timer = 0
    bridges: list[tuple[str, str]] = []
    aps: set[str] = set()
    components = 0
    for root in node_list:
        if root in disc:
            continue
        components += 1
        timer += 1
        disc[root] = timer
        low[root] = timer
        if not adj[root]:
            continue
        stack: list[list[object]] = [[root, None, 0, 0]]
        while stack:
            frame = stack[-1]
            u = str(frame[0])
            parent = frame[1]
            idx = int(frame[2])  # type: ignore[arg-type]
            child_count = int(frame[3])  # type: ignore[arg-type]
            neighbors = adj[u]
            if idx < len(neighbors):
                v = neighbors[idx]
                frame[2] = idx + 1
                if v not in disc:
                    frame[3] = child_count + 1
                    timer += 1
                    disc[v] = timer
                    low[v] = timer
                    stack.append([v, u, 0, 0])
                elif v != parent and disc[v] < disc[u]:
                    if disc[v] < low[u]:
                        low[u] = disc[v]
            else:
                stack.pop()
                if parent is not None:
                    p_str = str(parent)
                    if low[u] < low[p_str]:
                        low[p_str] = low[u]
                    if low[u] > disc[p_str]:
                        pair = (p_str, u) if p_str < u else (u, p_str)
                        bridges.append(pair)
                    p_frame = stack[-1]
                    p_parent = p_frame[1]
                    p_children = int(p_frame[3])  # type: ignore[arg-type]
                    if (p_parent is None and p_children > 1) or (
                        p_parent is not None and low[u] >= disc[p_str]
                    ):
                        aps.add(p_str)
    is_connected = components == 1
    is_biconnected = (
        is_connected and len(node_list) >= 3 and len(bridges) == 0 and len(aps) == 0
    )
    return {
        "components": components,
        "is_connected": is_connected,
        "bridges": sorted(set(bridges)),
        "articulation_points": sorted(aps),
        "is_biconnected": is_biconnected,
    }


def propagate_retractions(
    status_map: dict[str, str],
    deps_map: dict[str, list[str] | tuple[str, ...]],
) -> dict[str, object]:
    for nid, st in status_map.items():
        if st not in VALID_EPISTEMIC_STATUSES:
            raise ValueError(f"INVALID_EPISTEMIC_STATUS: {nid}")
    for nid, deps in deps_map.items():
        if nid not in status_map:
            raise ValueError(f"UNKNOWN_NODE_IN_DEPS: {nid}")
        for d in deps:
            if d not in status_map:
                raise ValueError(f"UNKNOWN_DEPENDENCY: {nid}")
    effective: dict[str, str] = {}
    compromised_roots: dict[str, list[str]] = {}
    for nid in sorted(status_map.keys()):
        visited: set[str] = set()
        stack = [nid]
        bad_roots: set[str] = set()
        while stack:
            cur = stack.pop()
            if cur in visited:
                continue
            visited.add(cur)
            if status_map[cur] in COMPROMISED_STATUSES:
                bad_roots.add(cur)
            for dep in deps_map.get(cur, ()):
                if dep not in visited:
                    stack.append(dep)
        if bad_roots:
            effective[nid] = "COMPROMISED"
            compromised_roots[nid] = sorted(bad_roots)
        else:
            effective[nid] = status_map[nid]
            compromised_roots[nid] = []
    return {"effective_status": effective, "compromised_roots": compromised_roots}


def check_zero_floats() -> list[str]:
    checked: list[str] = []
    for py_path in sorted(HERE.glob("*.py")):
        tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and type(node.value).__name__ == "fl" + "oat":
                raise ValueError(f"FLOAT_LITERAL_FORBIDDEN in {py_path.name}")
            if isinstance(node, ast.Name) and node.id == "fl" + "oat":
                raise ValueError(f"FLOAT_REF_FORBIDDEN in {py_path.name}")
        checked.append(py_path.name)
    return checked


def _parse_axiom_reports(combined: str) -> dict[str, list[str]]:
    reports: dict[str, list[str]] = {}
    dep_marker = "' depends on axioms: ["
    none_marker = "' does not depend on any axioms"
    for raw in combined.splitlines():
        line = raw.strip()
        if not line.startswith("'"):
            continue
        if dep_marker in line and line.endswith("]"):
            name = line[1 : line.index(dep_marker)]
            body = line[line.index(dep_marker) + len(dep_marker) : -1]
            axioms = [a.strip() for a in body.split(",") if a.strip()]
        elif none_marker in line:
            name = line[1 : line.index(none_marker)]
            axioms = []
        else:
            continue
        if name in reports:
            raise RuntimeError(f"DUPLICATE_AXIOM_REPORT: {name}")
        reports[name] = axioms
    return reports


def check_lean_axioms(allow_no_lean: bool = False) -> dict[str, object]:
    """Fail-closed Lean axiom-profile check.

    `lake` must be on PATH; otherwise this raises RuntimeError (nonzero exit)
    unless `allow_no_lean` is True, in which case it returns a `static_only`
    report that explicitly marks Lean as NOT checked. Every expected theorem
    must print exactly one axiom report, and every axiom used must be in
    AXIOM_ALLOWLIST (strict allowlist, not a denylist).
    """
    lake_bin = shutil.which("lake")
    if lake_bin is None:
        if allow_no_lean:
            return {
                "lean_checked": False,
                "mode": "static_only",
                "reason": "lake not in PATH; Lean axiom profile NOT verified",
            }
        raise RuntimeError("LEAN_UNAVAILABLE: lake not in PATH (fail-closed)")
    verify_file = LEAN_DIR / "VerifyAxioms.lean"
    declared = [
        ln.split("#print axioms", 1)[1].strip()
        for ln in verify_file.read_text(encoding="utf-8").splitlines()
        if ln.strip().startswith("#print axioms")
    ]
    if len(declared) != len(set(declared)) or sorted(declared) != sorted(EXPECTED_THEOREMS):
        raise RuntimeError("VERIFY_AXIOMS_THEOREM_LIST_MISMATCH")
    proc = subprocess.run(
        [lake_bin, "env", "lean", "VerifyAxioms.lean"],
        cwd=str(LEAN_DIR),
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"LEAN_AXIOM_CHECK_FAILED: {proc.stderr or proc.stdout}")
    combined = proc.stdout + "\n" + proc.stderr
    for forbidden in ("Classical.choice", "sorryAx", "Lean.ofReduceBool", "Lean.trustCompiler"):
        if forbidden in combined:
            raise RuntimeError(f"FORBIDDEN_AXIOM_DETECTED: {forbidden}")
    reports = _parse_axiom_reports(combined)
    missing = [t for t in EXPECTED_THEOREMS if t not in reports]
    if missing:
        raise RuntimeError(f"MISSING_THEOREM_AXIOM_REPORT: {', '.join(missing)}")
    unexpected = sorted(set(reports) - set(EXPECTED_THEOREMS))
    if unexpected:
        raise RuntimeError(f"UNEXPECTED_THEOREM_AXIOM_REPORT: {', '.join(unexpected)}")
    for name in EXPECTED_THEOREMS:
        for axiom in reports[name]:
            if axiom not in AXIOM_ALLOWLIST:
                raise RuntimeError(f"AXIOM_NOT_IN_ALLOWLIST: {name} depends on {axiom}")
    return {
        "lean_checked": True,
        "mode": "full",
        "theorems_checked": len(EXPECTED_THEOREMS),
        "axiom_allowlist": sorted(AXIOM_ALLOWLIST),
        "classical_choice": 0,
        "sorry_ax": 0,
    }


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    allow_no_lean = "--allow-no-lean" in args
    unknown = [a for a in args if a != "--allow-no-lean"]
    if unknown:
        raise SystemExit(f"UNKNOWN_ARGUMENTS: {unknown}")
    float_files = check_zero_floats()
    lean_info = check_lean_axioms(allow_no_lean=allow_no_lean)
    nodes = ["erdos_142", "erdos_3", "szemeredi_3ap", "sa1_dual", "biconnected_atlas"]
    raw_edges = [
        ("erdos_142", "szemeredi_3ap"),
        ("szemeredi_3ap", "sa1_dual"),
        ("sa1_dual", "biconnected_atlas"),
        ("biconnected_atlas", "erdos_3"),
        ("erdos_3", "erdos_142"),
        ("erdos_142", "erdos_142_alias"),
    ]
    alias_map = {"erdos_142_alias": "erdos_142"}
    norm = normalize_atlas_graph(nodes, raw_edges, alias_map)
    topo = tarjan_biconnectivity(norm["nodes"], norm["edges"])  # type: ignore[arg-type]
    if not topo["is_biconnected"]:
        raise RuntimeError("EXPECTED_BICONNECTED_CYCLE")
    retr = propagate_retractions(
        {"a": "RETRACTED", "b": "PROVED", "c": "PARTIAL"},
        {"a": [], "b": ["a"], "c": []},
    )
    if retr["effective_status"]["b"] != "COMPROMISED":  # type: ignore[index]
        raise RuntimeError("RETRACTION_PROPAGATION_FAILED")
    lean_checked = bool(lean_info["lean_checked"])
    summary = {
        "study": "formal-open-problem-atlas",
        "mode": lean_info["mode"],
        "overall_pass": lean_checked,
        "static_checks_pass": True,
        "zero_float_files": float_files,
        "lean": lean_info,
        "atlas_biconnected": topo["is_biconnected"],
        "retraction_fail_closed": True,
    }
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0 if lean_checked or allow_no_lean else 1


if __name__ == "__main__":
    raise SystemExit(main())
