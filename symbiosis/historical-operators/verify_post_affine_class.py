#!/usr/bin/env python3
"""Post's affine class and the Bamana RM(1, 4) code: a companion check for historical-operators.

Standalone pure Python 3 standard-library verifier (int only; zero AST float
literals, zero float() calls, zero math.log, zero bare asserts, CPU-only). It
imports one sibling module, verify_historical_operators.py, to bind every
statement below to the code as that package constructs it.

Background, all of it known mathematics (novelty N0):

  E. L. Post classified every class of Boolean functions that is closed under
  composition. A set of connectives generates every Boolean function exactly
  when it lies inside none of five classes: the functions that send all-false
  to false, those that send all-true to true, the monotone functions, the
  self-dual functions, and the affine functions (sums modulo 2 of inputs and a
  constant). The affine functions of m inputs are the first-order Reed-Muller
  code RM(1, m).

  verify_historical_operators.py already certifies, as its Bamana item, the 32
  affine Boolean functions on GF(2)^4 (bamana_rm14_codewords = 32). This check
  states what that family is inside Post's classification and recomputes it by
  routes that share no code with the package's formula.

Three families of exact witnesses:

  P1. The Bamana code is Post's affine class at four inputs.
     - Route A (package formula): c0 + a.x on the package's own 16 points.
     - Route B (exhaustive): every one of the 65,536 four-input functions is
       put through the binary Moebius transform; exactly those with no term of
       degree two or more are kept.
     - Route C (composition): the four inputs are closed under XOR and NOT
       until nothing new appears.
     All three give the same 32 truth tables, with weights 1 x 0, 30 x 8 and
     1 x 16, pairwise distances 8 or 16, and closure under addition. Controls:
     degree at most two gives 2,048 functions, none of the 512 one-bit changes
     of a codeword stays in the family, and a point order that repeats a point
     is refused.

  P2. Post's five-class test on every set of two-input connectives.
     - For each of the 65,535 non-empty sets of the 16 two-input connectives,
       the closure under composition is computed by brute force and compared
       with Post's test. They agree on every set.
     - Controls: the test with any one class left out is run against the same
       closures, and the number of sets it gets wrong is recorded. At two inputs
       the self-dual class lies inside the affine class, so leaving it out
       changes nothing there; a three-input witness (majority with NOT) shows
       that it is needed.

  P3. The affine class as an obstruction on the two-input slice.
     - XOR and the constant true generate exactly the 8 affine two-input
       connectives; adding any one of the other 8 generates all 16.
     - Each affine two-input connective, applied to any two of the four
       inputs, is one of the 32; no other two-input connective ever is.

Scope: the link to Bamana sand divination is the encoding that the sibling
package already certifies. This file adds no ethnographic claim.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import verify_historical_operators as vho  # noqa: E402  (sibling package verifier)


SCHEMA_VERSION = "cave-expedition.historical-operators-post-affine-class.v1"
ARITHMETIC_DOMAIN = "exact_Z_F2_stdlib_zero_floats_zero_logs"
SCOPE_STATEMENT = (
    "Known mathematics (N0). The 32 affine Boolean functions on GF(2)^4 that the sibling "
    "package certifies as its Bamana RM(1,4) code are Post's affine class at four inputs. "
    "The link to Bamana divination is the sibling package's encoding; no ethnographic claim is added."
)
NOVELTY_CLASS = "N0_known_post_1941_classification_and_first_order_reed_muller_code"
PACKAGE_MODULE = "verify_historical_operators"
PACKAGE_FIELD_COUNT = "t2_parity_sona_biruni.bamana_rm14_codewords"
PACKAGE_FIELD_ORTH = "t2_parity_sona_biruni.bamana_rm14_orth_a16_verified"

DEFAULT_CERT_PATH = SCRIPT_DIR / "post_affine_class_certificate.json"

N_INPUTS = 4
N_POINTS = 1 << N_INPUTS
N_TABLES = 1 << N_POINTS
FULL_TABLE = N_TABLES - 1

# Two-input connectives as 4-bit truth tables: bit p holds f(x, y) for p = 2x + y.
BINARY_COUNT = 16
BINARY_FULL_MASK = (1 << BINARY_COUNT) - 1
PROJ_X = 0b1100
PROJ_Y = 0b1010
CONN_FALSE = 0b0000
CONN_NOR = 0b0001
CONN_XOR = 0b0110
CONN_NAND = 0b0111
CONN_AND = 0b1000
CONN_OR = 0b1110
CONN_TRUE = 0b1111
BINARY_NAMES: tuple[str, ...] = (
    "FALSE",
    "NOR",
    "NOT_X_AND_Y",
    "NOT_X",
    "X_AND_NOT_Y",
    "NOT_Y",
    "XOR",
    "NAND",
    "AND",
    "XNOR",
    "Y",
    "X_IMPLIES_Y",
    "X",
    "Y_IMPLIES_X",
    "OR",
    "TRUE",
)
POST_CLASS_ORDER: tuple[str, ...] = (
    "zero_preserving",
    "one_preserving",
    "monotone",
    "self_dual",
    "affine",
)


# ---------------------------------------------------------------------------
# Fail-Closed Primitives
# ---------------------------------------------------------------------------


def require_ok(cond: bool, msg: str) -> None:
    """Fail-closed runtime invariant check preserved under python3 -O."""
    if not cond:
        raise ValueError(msg)


def is_exact_int(val: Any) -> bool:
    """Return True iff val is an int and not a bool."""
    return isinstance(val, int) and not isinstance(val, bool)


def is_hex64(val: Any) -> bool:
    """Return True iff val is a 64-character lowercase hexadecimal string."""
    return isinstance(val, str) and len(val) == 64 and set(val) <= frozenset("0123456789abcdef")


def canonical_json_bytes(obj: Any) -> bytes:
    """Deterministic UTF-8 canonical JSON serialization."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def sha256_bytes(data: bytes) -> str:
    """Lowercase SHA-256 hex digest."""
    return hashlib.sha256(data).hexdigest()


def _no_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    """JSON object hook refusing a repeated key."""
    out: dict[str, Any] = {}
    for key, val in pairs:
        require_ok(key not in out, f"duplicate JSON key: {key}")
        out[key] = val
    return out


def _reject_json_number(text: str) -> Any:
    """JSON hook refusing floats, NaN and Infinity."""
    raise ValueError(f"forbidden JSON number: {text}")


def loads_strict_json(raw_text: Any) -> Any:
    """Parse JSON text while refusing duplicate keys, floats and non-finite constants."""
    require_ok(isinstance(raw_text, str), "raw_text must be str")
    return json.loads(
        raw_text,
        object_pairs_hook=_no_duplicate_keys,
        parse_float=_reject_json_number,
        parse_constant=_reject_json_number,
    )


def popcount(val: int) -> int:
    """Number of one bits of a non-negative int."""
    require_ok(is_exact_int(val), "popcount needs int")
    require_ok(val >= 0, "popcount needs a non-negative int")
    return bin(val).count("1")


def table_hex(table: int) -> str:
    """Four lowercase hex digits for a 16-bit truth table."""
    require_ok(is_exact_int(table), "table must be int")
    require_ok(0 <= table <= FULL_TABLE, "table out of 16-bit range")
    return format(table, "04x")


# ---------------------------------------------------------------------------
# P1: the Bamana code and Post's affine class at four inputs
# ---------------------------------------------------------------------------


def point_index(point: Any) -> int:
    """Index of a point (x0, x1, x2, x3) of GF(2)^4: x0 + 2*x1 + 4*x2 + 8*x3."""
    require_ok(isinstance(point, tuple), "point must be tuple")
    require_ok(len(point) == N_INPUTS, "point must have 4 coordinates")
    idx = 0
    for pos, bit in enumerate(point):
        require_ok(is_exact_int(bit), "point coordinate must be int")
        require_ok(bit in (0, 1), "point coordinate must be 0 or 1")
        idx |= bit << pos
    return idx


def package_points() -> list[tuple[int, ...]]:
    """The 16 points in the order the sibling package lists them (Pingala nasta)."""
    return [vho.pingala_nasta_bits(N_INPUTS, k) for k in range(1, N_POINTS + 1)]


def require_point_order(points: Any) -> list[int]:
    """Require 16 distinct points covering GF(2)^4 and return their indices in order."""
    require_ok(isinstance(points, list), "points must be list")
    require_ok(len(points) == N_POINTS, "points must list 16 entries")
    indices = [point_index(pt) for pt in points]
    require_ok(sorted(indices) == list(range(N_POINTS)), "points must cover GF(2)^4 exactly once")
    return indices


def package_formula_tables(points: Any) -> list[int]:
    """Route A: c0 + a.x over the given points, as the sibling package builds its codewords."""
    indices = require_point_order(points)
    tables: list[int] = []
    for c0 in (0, 1):
        for a0 in (0, 1):
            for a1 in (0, 1):
                for a2 in (0, 1):
                    for a3 in (0, 1):
                        coeffs = (a0, a1, a2, a3)
                        table = 0
                        for pos, pt in enumerate(points):
                            bit = (c0 ^ sum(coeffs[j] * pt[j] for j in range(N_INPUTS))) & 1
                            table |= bit << indices[pos]
                        tables.append(table)
    return tables


def moebius_low_masks(n_inputs: int) -> tuple[tuple[int, int], ...]:
    """For each step 1, 2, 4, ...: the mask of table positions whose index lacks that bit."""
    require_ok(is_exact_int(n_inputs), "n_inputs must be int")
    require_ok(1 <= n_inputs <= N_INPUTS, "n_inputs out of bounded range 1..4")
    size = 1 << n_inputs
    out: list[tuple[int, int]] = []
    step = 1
    while step < size:
        low = 0
        for i in range(size):
            if (i & step) == 0:
                low |= 1 << i
        out.append((step, low))
        step <<= 1
    return tuple(out)


def degree_masks(n_inputs: int) -> tuple[int, ...]:
    """Entry d is the mask of monomial indices of degree exactly d, for d = 0..n_inputs."""
    require_ok(is_exact_int(n_inputs), "n_inputs must be int")
    require_ok(1 <= n_inputs <= N_INPUTS, "n_inputs out of bounded range 1..4")
    masks = [0] * (n_inputs + 1)
    for i in range(1 << n_inputs):
        masks[popcount(i)] |= 1 << i
    return tuple(masks)


MOEBIUS_LOW_MASKS = {n: moebius_low_masks(n) for n in range(1, N_INPUTS + 1)}
DEGREE_MASKS = {n: degree_masks(n) for n in range(1, N_INPUTS + 1)}


def moebius_transform(table: int, n_inputs: int) -> int:
    """Binary Moebius transform: bit i of the result is the coefficient of the monomial prod_{j in i} x_j."""
    require_ok(is_exact_int(table), "table must be int")
    require_ok(is_exact_int(n_inputs), "n_inputs must be int")
    require_ok(1 <= n_inputs <= N_INPUTS, "n_inputs out of bounded range 1..4")
    require_ok(0 <= table < (1 << (1 << n_inputs)), "table out of range for n_inputs")
    coeff = table
    for step, low in MOEBIUS_LOW_MASKS[n_inputs]:
        coeff ^= (coeff & low) << step
    return coeff


def algebraic_degree(table: int, n_inputs: int) -> int:
    """Degree of the polynomial over GF(2) for a truth table; -1 for the zero function."""
    coeff = moebius_transform(table, n_inputs)
    best = -1
    for degree, mask in enumerate(DEGREE_MASKS[n_inputs]):
        if coeff & mask:
            best = degree
    return best


def four_input_degrees() -> list[int]:
    """Degree of every one of the 65,536 four-input truth tables, in table order."""
    return [algebraic_degree(t, N_INPUTS) for t in range(N_TABLES)]


def tables_of_degree_at_most(max_degree: int, degrees: Any) -> list[int]:
    """Route B: every four-input truth table whose polynomial has degree at most max_degree."""
    require_ok(is_exact_int(max_degree), "max_degree must be int")
    require_ok(-1 <= max_degree <= N_INPUTS, "max_degree out of range -1..4")
    require_ok(isinstance(degrees, list), "degrees must be list")
    require_ok(len(degrees) == N_TABLES, "degrees must list 65,536 entries")
    return [t for t in range(N_TABLES) if degrees[t] <= max_degree]


def projection_table(var: int) -> int:
    """Truth table of the function that returns input number var."""
    require_ok(is_exact_int(var), "var must be int")
    require_ok(0 <= var < N_INPUTS, "var out of range 0..3")
    table = 0
    for i in range(N_POINTS):
        if (i >> var) & 1:
            table |= 1 << i
    return table


def close_under_xor_and_not(seed: Any) -> list[int]:
    """Route C: smallest set of four-input tables holding seed and closed under XOR and NOT."""
    require_ok(isinstance(seed, list), "seed must be list")
    require_ok(len(seed) >= 1, "seed must be non-empty")
    for t in seed:
        require_ok(is_exact_int(t), "seed table must be int")
        require_ok(0 <= t <= FULL_TABLE, "seed table out of 16-bit range")
    found = set(seed)
    frontier = list(found)
    while frontier:
        fresh: list[int] = []
        members = list(found)
        for a in frontier:
            for cand in [a ^ FULL_TABLE] + [a ^ b for b in members]:
                if cand not in found:
                    found.add(cand)
                    fresh.append(cand)
        frontier = fresh
    return sorted(found)


def weight_distribution(tables: list[int]) -> dict[str, int]:
    """Count tables by number of ones, keyed by decimal string."""
    out: dict[int, int] = {}
    for t in tables:
        w = popcount(t)
        out[w] = out.get(w, 0) + 1
    return {str(k): out[k] for k in sorted(out)}


def is_bamana_affine_identity(
    route_a: list[int], route_b: list[int], route_c: list[int], live_count: Any, live_orth: Any
) -> bool:
    """True iff the three routes give one set of 32 tables and the package's live fields agree."""
    return all(
        (
            len(route_a) == 32,
            len(set(route_a)) == 32,
            sorted(route_a) == sorted(route_b),
            sorted(route_b) == sorted(route_c),
            is_exact_int(live_count) and live_count == len(route_b),
            live_orth is True,
        )
    )


def run_theorem_p1() -> dict[str, Any]:
    """Certify that the package's Bamana code is Post's affine class at four inputs."""
    points = package_points()
    route_a = package_formula_tables(points)
    degrees = four_input_degrees()
    route_b = tables_of_degree_at_most(1, degrees)
    route_c = close_under_xor_and_not([projection_table(v) for v in range(N_INPUTS)])

    live_t2 = vho.run_theorem_t2()
    live_count = live_t2.get("bamana_rm14_codewords")
    live_orth = live_t2.get("bamana_rm14_orth_a16_verified")
    identity_ok = is_bamana_affine_identity(route_a, route_b, route_c, live_count, live_orth)

    # The statistics below are taken on the family only once the three routes agree.
    members = route_b if identity_ok else []
    family = frozenset(members)
    weights = weight_distribution(members)
    distances: dict[int, int] = {}
    for i, a in enumerate(members):
        for b in members[i + 1 :]:
            d = popcount(a ^ b)
            distances[d] = distances.get(d, 0) + 1
    closed_under_addition = len(members) == 32 and all(
        (a ^ b) in family for a in members for b in members
    )

    one_bit_changes_inside = sum(
        1 for a in members for bit in range(N_POINTS) if (a ^ (1 << bit)) in family
    )
    degree_counts = [len(tables_of_degree_at_most(d, degrees)) for d in range(-1, N_INPUTS + 1)]

    passed = all(
        (
            identity_ok,
            weights == {"0": 1, "8": 30, "16": 1},
            distances == {8: 480, 16: 16},
            closed_under_addition,
            one_bit_changes_inside == 0,
            len(members) * N_POINTS == 512,
            degree_counts == [1, 2, 32, 2048, 32768, 65536],
        )
    )
    return {
        "affine_class_tables_hex": [table_hex(t) for t in members],
        "closed_under_addition": closed_under_addition,
        "control_one_bit_changes_checked": len(members) * N_POINTS,
        "control_one_bit_changes_still_in_family": one_bit_changes_inside,
        "counts_by_max_degree_minus1_to_4": degree_counts,
        "four_input_functions_checked": N_TABLES,
        "novelty_class": NOVELTY_CLASS,
        "package_live_bamana_rm14_codewords": live_count,
        "package_live_bamana_rm14_orth_a16_verified": live_orth,
        "pairwise_distance_distribution": {str(k): distances[k] for k in sorted(distances)},
        "passed": passed,
        "route_a_package_formula_count": len(route_a),
        "route_b_moebius_degree_count": len(route_b),
        "route_c_xor_not_closure_count": len(route_c),
        "three_routes_one_set": identity_ok,
        "weight_distribution": weights,
    }


# ---------------------------------------------------------------------------
# P2: Post's five-class test on every set of two-input connectives
# ---------------------------------------------------------------------------


def compose_binary(f: int, g: int, h: int) -> int:
    """Truth table of f(g(x, y), h(x, y)) for two-input connectives f, g, h."""
    for name, val in (("f", f), ("g", g), ("h", h)):
        require_ok(is_exact_int(val), f"{name} must be int")
        require_ok(0 <= val < BINARY_COUNT, f"{name} out of range 0..15")
    out = 0
    for p in range(4):
        q = 2 * ((g >> p) & 1) + ((h >> p) & 1)
        out |= ((f >> q) & 1) << p
    return out


def composition_table() -> list[int]:
    """All 4,096 compositions f(g, h), stored at index 256*f + 16*g + h."""
    return [
        compose_binary(f, g, h)
        for f in range(BINARY_COUNT)
        for g in range(BINARY_COUNT)
        for h in range(BINARY_COUNT)
    ]


def close_binary_set(mask: int, table: Any) -> int:
    """Closure under composition of a set of two-input connectives (bit f of mask means f is in the set)."""
    require_ok(is_exact_int(mask), "mask must be int")
    require_ok(0 <= mask <= BINARY_FULL_MASK, "mask out of range")
    require_ok(isinstance(table, list), "table must be list")
    require_ok(len(table) == BINARY_COUNT**3, "table must list 4,096 compositions")
    members = [f for f in range(BINARY_COUNT) if (mask >> f) & 1]
    changed = True
    while changed:
        changed = False
        for f in members[:]:
            for g in members[:]:
                for h in members[:]:
                    r = table[256 * f + 16 * g + h]
                    if not (mask >> r) & 1:
                        mask |= 1 << r
                        members.append(r)
                        changed = True
    return mask


def post_class_masks() -> dict[str, int]:
    """The five classes of Post's test, each as a mask over the 16 two-input connectives."""
    t0 = t1 = mono = dual = aff = 0
    for f in range(BINARY_COUNT):
        b = [(f >> p) & 1 for p in range(4)]  # b[0]=f(0,0), b[1]=f(0,1), b[2]=f(1,0), b[3]=f(1,1)
        if b[0] == 0:
            t0 |= 1 << f
        if b[3] == 1:
            t1 |= 1 << f
        if b[0] <= b[1] and b[0] <= b[2] and b[1] <= b[3] and b[2] <= b[3]:
            mono |= 1 << f
        if b[3] == 1 - b[0] and b[2] == 1 - b[1]:
            dual |= 1 << f
        if (b[0] ^ b[1] ^ b[2] ^ b[3]) == 0:
            aff |= 1 << f
    return {
        "zero_preserving": t0,
        "one_preserving": t1,
        "monotone": mono,
        "self_dual": dual,
        "affine": aff,
    }


def escapes_every_class(mask: int, class_masks: list[int]) -> bool:
    """Post's test: True iff the set has a member outside each listed class."""
    require_ok(is_exact_int(mask), "mask must be int")
    require_ok(isinstance(class_masks, list), "class_masks must be list")
    return all((mask & ~cls & BINARY_FULL_MASK) != 0 for cls in class_masks)


def all_binary_closures() -> list[int]:
    """Closure of {X, Y} together with each of the 65,536 sets of two-input connectives."""
    base = (1 << PROJ_X) | (1 << PROJ_Y)
    table = composition_table()
    memo: dict[tuple[int, int], int] = {}
    closure = [0] * (1 << BINARY_COUNT)
    closure[0] = close_binary_set(base, table)
    for mask in range(1, 1 << BINARY_COUNT):
        low = mask & (-mask)
        f = low.bit_length() - 1
        key = (closure[mask ^ low], f)
        if key not in memo:
            memo[key] = close_binary_set(key[0] | (1 << f), table)
        closure[mask] = memo[key]
    return closure


def class_signatures(class_masks: Any) -> list[int]:
    """For each set of connectives: bit c is set iff the whole set lies inside class number c."""
    require_ok(isinstance(class_masks, list), "class_masks must be list")
    require_ok(len(class_masks) == len(POST_CLASS_ORDER), "class_masks must list five classes")
    out = [0] * (1 << BINARY_COUNT)
    for mask in range(1, 1 << BINARY_COUNT):
        sig = 0
        for pos, cls in enumerate(class_masks):
            if (mask & ~cls & BINARY_FULL_MASK) == 0:
                sig |= 1 << pos
        out[mask] = sig
    return out


TERNARY_FULL = 0b11111111
TERNARY_X = 0b11110000
TERNARY_Y = 0b11001100
TERNARY_Z = 0b10101010


def close_under_majority_and_not() -> list[int]:
    """Every three-input function built from the inputs with majority and NOT, as 8-bit tables."""
    found = {TERNARY_X, TERNARY_Y, TERNARY_Z}
    changed = True
    while changed:
        changed = False
        members = sorted(found)
        for a in members:
            cands = [a ^ TERNARY_FULL]
            for b in members:
                for c in members:
                    cands.append((a & b) | (a & c) | (b & c))
            for cand in cands:
                if cand not in found:
                    found.add(cand)
                    changed = True
    return sorted(found)


def is_self_dual_ternary(table: int) -> bool:
    """True iff f(not x, not y, not z) = not f(x, y, z) for an 8-bit truth table."""
    require_ok(is_exact_int(table), "table must be int")
    require_ok(0 <= table <= TERNARY_FULL, "table out of 8-bit range")
    return all(((table >> p) & 1) != ((table >> (7 - p)) & 1) for p in range(8))


def self_dual_witness() -> dict[str, Any]:
    """Majority with NOT: outside four classes, inside the self-dual class, and not complete."""
    majority = (TERNARY_X & TERNARY_Y) | (TERNARY_X & TERNARY_Z) | (TERNARY_Y & TERNARY_Z)
    negation = TERNARY_X ^ TERNARY_FULL
    closure = close_under_majority_and_not()
    majority_escapes = {
        "affine": algebraic_degree(majority, 3) >= 2,
    }
    negation_escapes = {
        "zero_preserving": (negation & 1) == 1,
        "one_preserving": ((negation >> 7) & 1) == 0,
        "monotone": (negation & 1) > ((negation >> 7) & 1),
    }
    return {
        "all_self_dual": all(is_self_dual_ternary(t) for t in closure),
        "closure_size": len(closure),
        "generators": ["MAJORITY", "NOT"],
        "majority_escapes": majority_escapes,
        "negation_escapes": negation_escapes,
        "three_input_functions": TERNARY_FULL + 1,
    }


def run_theorem_p2() -> dict[str, Any]:
    """Certify Post's five-class test against brute-force closure on all 65,535 sets."""
    classes = post_class_masks()
    class_list = [classes[name] for name in POST_CLASS_ORDER]
    closure = all_binary_closures()
    signature = class_signatures(class_list)
    all_masks = range(1, 1 << BINARY_COUNT)

    agree = 0
    complete = 0
    for mask in all_masks:
        is_complete = closure[mask] == BINARY_FULL_MASK
        if is_complete is escapes_every_class(mask, class_list):
            agree += 1
        complete += int(is_complete)
    sets_checked = (1 << BINARY_COUNT) - 1

    sole = [BINARY_NAMES[f] for f in range(BINARY_COUNT) if closure[1 << f] == BINARY_FULL_MASK]

    # Control: leave one class out of the test and count the sets it then gets wrong.
    wrong_without: dict[str, int] = {}
    only_obstruction: dict[str, int] = {}
    for pos, name in enumerate(POST_CLASS_ORDER):
        bit = 1 << pos
        wrong_without[name] = sum(
            1
            for mask in all_masks
            if ((signature[mask] & ~bit) == 0) is not (closure[mask] == BINARY_FULL_MASK)
        )
        only_obstruction[name] = sum(1 for mask in all_masks if signature[mask] == bit)

    members = {name: popcount(classes[name]) for name in POST_CLASS_ORDER}
    distinct_closures = len(set(closure))
    witness = self_dual_witness()
    witness_ok = all(
        (
            witness["all_self_dual"] is True,
            witness["closure_size"] < witness["three_input_functions"],
            all(v is True for v in witness["majority_escapes"].values()),
            all(v is True for v in witness["negation_escapes"].values()),
        )
    )

    passed = all(
        (
            agree == sets_checked,
            complete == 64800,
            sole == ["NOR", "NAND"],
            distinct_closures == 26,
            members
            == {
                "zero_preserving": 8,
                "one_preserving": 8,
                "monotone": 6,
                "self_dual": 4,
                "affine": 8,
            },
            wrong_without == only_obstruction,
            wrong_without["affine"] > 0,
            (classes["self_dual"] & ~classes["affine"]) == 0,
            witness_ok,
        )
    )
    return {
        "class_members_among_16_connectives": members,
        "complete_sets": complete,
        "control_sets_misjudged_when_class_left_out": wrong_without,
        "distinct_closures_containing_both_inputs": distinct_closures,
        "incomplete_sets": sets_checked - complete,
        "novelty_class": NOVELTY_CLASS,
        "passed": passed,
        "post_test_agrees_with_closure_on": agree,
        "self_dual_class_inside_affine_class_at_two_inputs": (classes["self_dual"] & ~classes["affine"]) == 0,
        "self_dual_witness_three_inputs": witness,
        "sets_blocked_by_this_class_alone": only_obstruction,
        "sets_checked": sets_checked,
        "single_connectives_complete_alone": sole,
    }


# ---------------------------------------------------------------------------
# P3: the affine class as an obstruction on the two-input slice
# ---------------------------------------------------------------------------


def embed_binary(conn: int, var_x: int, var_y: int) -> int:
    """Four-input truth table of conn applied to inputs var_x and var_y."""
    require_ok(is_exact_int(conn), "conn must be int")
    require_ok(0 <= conn < BINARY_COUNT, "conn out of range 0..15")
    for name, var in (("var_x", var_x), ("var_y", var_y)):
        require_ok(is_exact_int(var), f"{name} must be int")
        require_ok(0 <= var < N_INPUTS, f"{name} out of range 0..3")
    require_ok(var_x != var_y, "var_x and var_y must differ")
    table = 0
    for i in range(N_POINTS):
        p = 2 * ((i >> var_x) & 1) + ((i >> var_y) & 1)
        table |= ((conn >> p) & 1) << i
    return table


def run_theorem_p3() -> dict[str, Any]:
    """Certify the affine class as a maximal obstruction on the two-input slice."""
    classes = post_class_masks()
    affine_mask = classes["affine"]
    affine_by_degree = 0
    for f in range(BINARY_COUNT):
        if algebraic_degree(f, 2) <= 1:
            affine_by_degree |= 1 << f
    affine_conns = [f for f in range(BINARY_COUNT) if (affine_mask >> f) & 1]
    other_conns = [f for f in range(BINARY_COUNT) if not (affine_mask >> f) & 1]

    base = (1 << PROJ_X) | (1 << PROJ_Y)
    table = composition_table()
    xor_true = base | (1 << CONN_XOR) | (1 << CONN_TRUE)
    xor_true_closure = close_binary_set(xor_true, table)
    completes = [
        BINARY_NAMES[g]
        for g in other_conns
        if close_binary_set(xor_true | (1 << g), table) == BINARY_FULL_MASK
    ]
    compositions_inside = sum(
        1
        for f in affine_conns
        for g in affine_conns
        for h in affine_conns
        if (affine_mask >> table[256 * f + 16 * g + h]) & 1
    )

    and_xor_closure = close_binary_set(base | (1 << CONN_AND) | (1 << CONN_XOR), table)
    and_xor_true_closure = close_binary_set(
        base | (1 << CONN_AND) | (1 << CONN_XOR) | (1 << CONN_TRUE), table
    )

    family = frozenset(close_under_xor_and_not([projection_table(v) for v in range(N_INPUTS)]))
    pairs = [(x, y) for x in range(N_INPUTS) for y in range(N_INPUTS) if x != y]
    affine_embedded = [embed_binary(f, x, y) for f in affine_conns for (x, y) in pairs]
    other_embedded = [embed_binary(g, x, y) for g in other_conns for (x, y) in pairs]
    affine_embedded_inside = sum(1 for t in affine_embedded if t in family)
    other_embedded_inside = sum(1 for t in other_embedded if t in family)
    reached = frozenset(affine_embedded)
    linear_mask = sum(1 << (1 << v) for v in range(N_INPUTS))
    need_three_or_more = sum(
        1 for t in family if popcount(moebius_transform(t, N_INPUTS) & linear_mask) >= 3
    )

    passed = all(
        (
            affine_mask == affine_by_degree,
            len(affine_conns) == 8,
            xor_true_closure == affine_mask,
            len(completes) == len(other_conns) == 8,
            compositions_inside == 512,
            and_xor_closure == classes["zero_preserving"],
            and_xor_true_closure == BINARY_FULL_MASK,
            affine_embedded_inside == len(affine_embedded) == 96,
            other_embedded_inside == 0,
            len(family) == 32,
            len(reached) == 22,
            reached <= family,
            need_three_or_more == len(family) - len(reached) == 10,
        )
    )
    return {
        "affine_connectives": [BINARY_NAMES[f] for f in affine_conns],
        "affine_compositions_checked": len(affine_conns) ** 3,
        "affine_compositions_staying_affine": compositions_inside,
        "and_xor_closure_is_zero_preserving_class": and_xor_closure == classes["zero_preserving"],
        "and_xor_true_complete": and_xor_true_closure == BINARY_FULL_MASK,
        "embedded_affine_connectives_checked": len(affine_embedded),
        "embedded_affine_connectives_in_the_32": affine_embedded_inside,
        "embedded_other_connectives_checked": len(other_embedded),
        "embedded_other_connectives_in_the_32": other_embedded_inside,
        "non_affine_connectives_that_complete_xor_true": completes,
        "novelty_class": NOVELTY_CLASS,
        "of_the_32_needing_three_or_four_inputs": need_three_or_more,
        "of_the_32_reached_by_one_connective_on_two_inputs": len(reached),
        "parity_test_equals_degree_test": affine_mask == affine_by_degree,
        "passed": passed,
        "xor_true_closure_is_affine_class": xor_true_closure == affine_mask,
    }


# ---------------------------------------------------------------------------
# Certificate
# ---------------------------------------------------------------------------


def all_three_families_certified(p1_ok: Any, p2_ok: Any, p3_ok: Any) -> bool:
    """True iff each family reports the literal True."""
    return p1_ok is True and p2_ok is True and p3_ok is True


def verify_core_invariants(core: Any) -> None:
    """Field-by-field invariant checks on a certificate core or sealed certificate."""
    require_ok(isinstance(core, dict), "certificate must be a JSON object")
    require_ok(core.get("schema_version") == SCHEMA_VERSION, "schema_version mismatch")
    require_ok(core.get("arithmetic_domain") == ARITHMETIC_DOMAIN, "arithmetic_domain mismatch")
    require_ok(core.get("scope_statement") == SCOPE_STATEMENT, "scope_statement mismatch")
    binding = core.get("package_binding")
    require_ok(isinstance(binding, dict), "package_binding must be an object")
    require_ok(binding.get("module") == PACKAGE_MODULE, "package module mismatch")
    require_ok(binding.get("count_field") == PACKAGE_FIELD_COUNT, "package count field mismatch")
    require_ok(binding.get("orthogonality_field") == PACKAGE_FIELD_ORTH, "package orth field mismatch")

    theorems = core.get("theorems")
    require_ok(isinstance(theorems, dict), "theorems must be an object")
    p1 = theorems.get("p1_bamana_code_is_post_affine_class")
    p2 = theorems.get("p2_post_five_class_test_two_inputs")
    p3 = theorems.get("p3_affine_class_as_obstruction")
    for name, block in (("p1", p1), ("p2", p2), ("p3", p3)):
        require_ok(isinstance(block, dict), f"{name} must be an object")
        require_ok(block.get("passed") is True, f"{name} passed must be True")
        require_ok(block.get("novelty_class") == NOVELTY_CLASS, f"{name} novelty_class mismatch")

    count = p1.get("package_live_bamana_rm14_codewords")
    require_ok(is_exact_int(count), "p1 live count must be int")
    require_ok(count == 32, "p1 live count must be 32")
    require_ok(p1.get("package_live_bamana_rm14_orth_a16_verified") is True, "p1 live orth flag")
    require_ok(p1.get("three_routes_one_set") is True, "p1 three routes flag")
    for key in (
        "route_a_package_formula_count",
        "route_b_moebius_degree_count",
        "route_c_xor_not_closure_count",
    ):
        require_ok(is_exact_int(p1.get(key)), f"p1 {key} must be int")
        require_ok(p1.get(key) == 32, f"p1 {key} must be 32")
    tables = p1.get("affine_class_tables_hex")
    require_ok(isinstance(tables, list), "p1 tables must be list")
    require_ok(len(tables) == 32, "p1 tables must list 32 entries")
    require_ok(p1.get("weight_distribution") == {"0": 1, "8": 30, "16": 1}, "p1 weight distribution")
    require_ok(
        p1.get("pairwise_distance_distribution") == {"8": 480, "16": 16}, "p1 distance distribution"
    )
    require_ok(p1.get("closed_under_addition") is True, "p1 closure flag")
    flips = p1.get("control_one_bit_changes_still_in_family")
    require_ok(is_exact_int(flips), "p1 one-bit control must be int")
    require_ok(flips == 0, "p1 one-bit control must be 0")

    for key, want in (
        ("sets_checked", 65535),
        ("post_test_agrees_with_closure_on", 65535),
        ("complete_sets", 64800),
        ("incomplete_sets", 735),
        ("distinct_closures_containing_both_inputs", 26),
    ):
        require_ok(is_exact_int(p2.get(key)), f"p2 {key} must be int")
        require_ok(p2.get(key) == want, f"p2 {key} must be {want}")
    require_ok(p2.get("single_connectives_complete_alone") == ["NOR", "NAND"], "p2 sole connectives")
    wrong = p2.get("control_sets_misjudged_when_class_left_out")
    alone = p2.get("sets_blocked_by_this_class_alone")
    require_ok(isinstance(wrong, dict), "p2 control must be an object")
    require_ok(isinstance(alone, dict), "p2 sole-obstruction counts must be an object")
    require_ok(sorted(wrong) == sorted(POST_CLASS_ORDER), "p2 control keys")
    require_ok(sorted(alone) == sorted(POST_CLASS_ORDER), "p2 sole-obstruction keys")
    for name in POST_CLASS_ORDER:
        require_ok(is_exact_int(wrong[name]), f"p2 control {name} must be int")
        require_ok(is_exact_int(alone[name]), f"p2 sole-obstruction {name} must be int")
        require_ok(wrong[name] == alone[name], f"p2 control and sole-obstruction differ for {name}")
    require_ok(wrong["affine"] > 0, "p2 affine control must be positive")
    require_ok(
        p2.get("self_dual_class_inside_affine_class_at_two_inputs") is True,
        "p2 self-dual inside affine flag",
    )
    witness = p2.get("self_dual_witness_three_inputs")
    require_ok(isinstance(witness, dict), "p2 witness must be an object")
    require_ok(witness.get("all_self_dual") is True, "p2 witness closure must be self-dual")
    require_ok(is_exact_int(witness.get("closure_size")), "p2 witness closure size must be int")
    require_ok(witness.get("three_input_functions") == 256, "p2 witness function count")
    require_ok(witness.get("closure_size") < 256, "p2 witness closure must be incomplete")
    require_ok(
        witness.get("majority_escapes") == {"affine": True}, "p2 witness majority escapes"
    )
    require_ok(
        witness.get("negation_escapes")
        == {"zero_preserving": True, "one_preserving": True, "monotone": True},
        "p2 witness negation escapes",
    )

    require_ok(p3.get("xor_true_closure_is_affine_class") is True, "p3 xor-true closure flag")
    require_ok(p3.get("parity_test_equals_degree_test") is True, "p3 parity-degree flag")
    require_ok(p3.get("and_xor_closure_is_zero_preserving_class") is True, "p3 and-xor flag")
    require_ok(p3.get("and_xor_true_complete") is True, "p3 and-xor-true flag")
    completes = p3.get("non_affine_connectives_that_complete_xor_true")
    require_ok(isinstance(completes, list), "p3 completing connectives must be list")
    require_ok(len(completes) == 8, "p3 all 8 non-affine connectives must complete")
    for key, want in (
        ("affine_compositions_checked", 512),
        ("affine_compositions_staying_affine", 512),
        ("embedded_affine_connectives_checked", 96),
        ("embedded_affine_connectives_in_the_32", 96),
        ("embedded_other_connectives_checked", 96),
        ("embedded_other_connectives_in_the_32", 0),
        ("of_the_32_reached_by_one_connective_on_two_inputs", 22),
        ("of_the_32_needing_three_or_four_inputs", 10),
    ):
        require_ok(is_exact_int(p3.get(key)), f"p3 {key} must be int")
        require_ok(p3.get(key) == want, f"p3 {key} must be {want}")

    require_ok(core.get("overall_passed") is True, "overall_passed must be True")


def build_certificate() -> dict[str, Any]:
    """Execute P1, P2, P3, verify invariants, and seal the canonical certificate."""
    p1 = run_theorem_p1()
    p2 = run_theorem_p2()
    p3 = run_theorem_p3()
    overall = all_three_families_certified(p1["passed"], p2["passed"], p3["passed"])
    core: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "arithmetic_domain": ARITHMETIC_DOMAIN,
        "scope_statement": SCOPE_STATEMENT,
        "package_binding": {
            "module": PACKAGE_MODULE,
            "count_field": PACKAGE_FIELD_COUNT,
            "orthogonality_field": PACKAGE_FIELD_ORTH,
        },
        "theorems": {
            "p1_bamana_code_is_post_affine_class": p1,
            "p2_post_five_class_test_two_inputs": p2,
            "p3_affine_class_as_obstruction": p3,
        },
        "overall_passed": overall,
    }
    verify_core_invariants(core)
    payload_sha = sha256_bytes(canonical_json_bytes(core))
    sealed = dict(core)
    sealed["payload_sha256"] = payload_sha
    sealed["certificate_sha256"] = sha256_bytes(canonical_json_bytes(sealed))
    return sealed


def validate_certificate(cert: Any) -> None:
    """Validate invariants, both digests, and byte equality with a fresh recomputation."""
    verify_core_invariants(cert)
    payload_sha = cert.get("payload_sha256")
    cert_sha = cert.get("certificate_sha256")
    require_ok(is_hex64(payload_sha), "payload_sha256 must be 64-hex")
    require_ok(is_hex64(cert_sha), "certificate_sha256 must be 64-hex")
    unsigned = {
        k: v for k, v in cert.items() if k not in ("payload_sha256", "certificate_sha256")
    }
    require_ok(
        payload_sha == sha256_bytes(canonical_json_bytes(unsigned)),
        "payload_sha256 digest mismatch",
    )
    with_payload = dict(unsigned)
    with_payload["payload_sha256"] = payload_sha
    require_ok(
        cert_sha == sha256_bytes(canonical_json_bytes(with_payload)),
        "certificate_sha256 digest mismatch",
    )
    recomputed = build_certificate()
    require_ok(
        canonical_json_bytes(cert) == canonical_json_bytes(recomputed),
        "certificate diverges from freshly recomputed exact oracle",
    )


def format_canonical_certificate_json(cert: dict[str, Any]) -> str:
    """Format a validated certificate deterministically with 2-space indent."""
    validate_certificate(cert)
    return json.dumps(cert, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def check_certificate_file(cert_path: Path) -> dict[str, Any]:
    """Validate an on-disk certificate against the validator and the canonical formatting."""
    require_ok(isinstance(cert_path, Path), "cert_path must be Path")
    require_ok(cert_path.is_file(), f"certificate file not found: {cert_path.name}")
    raw_bytes = cert_path.read_bytes()
    require_ok(b"\r" not in raw_bytes, "certificate file holds a carriage return")
    raw_text = raw_bytes.decode("utf-8")
    loaded = loads_strict_json(raw_text)
    validate_certificate(loaded)
    require_ok(
        raw_text == format_canonical_certificate_json(loaded),
        "on-disk certificate formatting is not canonical",
    )
    return loaded


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint supporting default check, --check, --write, and --json."""
    parser = argparse.ArgumentParser(
        description="Verify Post's affine class against the Bamana RM(1,4) code of historical-operators."
    )
    mode = parser.add_mutually_exclusive_group(required=False)
    mode.add_argument("--check", action="store_true", help="Validate existing certificate JSON.")
    mode.add_argument("--write", action="store_true", help="Write canonical certificate JSON.")
    mode.add_argument("--json", action="store_true", help="Print canonical certificate JSON to stdout.")
    parser.add_argument("--cert-path", type=Path, default=DEFAULT_CERT_PATH, help="Certificate path.")
    args = parser.parse_args(argv)

    if args.write:
        cert = build_certificate()
        args.cert_path.write_text(format_canonical_certificate_json(cert), encoding="utf-8")
        print(f"WROTE {args.cert_path.name} certificate_sha256={cert['certificate_sha256']}")
        return 0
    if args.json:
        cert = build_certificate()
        sys.stdout.write(format_canonical_certificate_json(cert))
        return 0
    cert = check_certificate_file(args.cert_path)
    print(f"PASS {args.cert_path.name} certificate_sha256={cert['certificate_sha256']}")
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
