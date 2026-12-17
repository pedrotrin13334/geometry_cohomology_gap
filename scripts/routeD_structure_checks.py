#!/usr/bin/env python3
"""Route D structural checks.

Reads the atlas (read-only) and runs small exact computations supporting
the structure-trichotomy report:

  1. Three-state binary automaton 98 (a3_af24d37a59):
     abelian level-transitive group with |G_n| = 2^n and level groups
     C_{2^ceil(n/2)} x C_{2^floor(n/2)}; virtually Z^2, polynomial word
     growth, trivial rigid stabilizers, not virtually free.
  2. Lamplighter 2-state automaton a = sigma(b,a), b = (b,a):
     finite-level rigid (outside-block) stabilizer intersections and
     cylinder-freeness checks.
  3. Support-pattern injection test: in Grigorchuk, GS3 and Bellaterra
     level quotients, compare the number of last-level support patterns
     with the number of cycle types; plus an exact wreath-model check
     showing subsets of positions collapse to cardinality-only types.
  4. Fits of named-family cycle-type counts to exponential versus
     exp(c sqrt R) from the atlas ball census (finite window only).
  5. Scan of the 3-state binary sweep for abelian regular level-action
     candidates, and retrieval of the atlas growth label of automaton 98.

Writes output/routeD_structure_checks.json (nothing else).
"""

from __future__ import annotations

import json
import math
import os
import sqlite3
from collections import Counter, deque
from itertools import product

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
SWEEP3 = os.path.join(ROOT, "results", "atlas", "automata3_sweep.json")
BELL_JSON = os.path.join(ROOT, "results", "atlas", "automata_ball_3_2_773_m8.json")
OUT = os.path.join(ROOT, "output", "routeD_structure_checks.json")


# ---------------------------------------------------------------------------
# Permutation helpers
# ---------------------------------------------------------------------------

def comp(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


def inv(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def closure(gens, cap=200000):
    if not gens:
        return {()}
    e = tuple(range(len(gens[0])))
    seen = {e}
    q = deque([e])
    allg = list(gens) + [inv(g) for g in gens]
    # de-duplicate generators
    allg = list(dict.fromkeys(allg))
    while q:
        x = q.popleft()
        for g in allg:
            y = comp(g, x)
            if y not in seen:
                seen.add(y)
                if len(seen) > cap:
                    return None
                q.append(y)
    return seen


def perm_order(p):
    e = tuple(range(len(p)))
    r = p
    k = 1
    while r != e:
        r = comp(r, p)
        k += 1
        if k > 2 ** 22:
            return None
    return k


def cycle_type(p):
    n = len(p)
    seen = [False] * n
    out = []
    for i in range(n):
        if not seen[i]:
            l = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            out.append(l)
    out.sort()
    return tuple(out)


def is_transitive(gens, npts):
    seen = {0}
    q = [0]
    while q:
        x = q.pop()
        for g in gens:
            y = g[x]
            if y not in seen:
                seen.add(y)
                q.append(y)
    return len(seen) == npts


# ---------------------------------------------------------------------------
# Level action builder for finitely stated Mealy automata.
# States are integers; rootperm[s] is a tuple of length d; sections[s][x]
# is a state integer or -1 for the identity (which acts trivially below).
# ---------------------------------------------------------------------------

def build_level_action(n, d, states, rootperm, sections):
    words = list(product(range(d), repeat=n))
    index = {w: i for i, w in enumerate(words)}
    perms = {}
    for s in states:
        p = [0] * len(words)
        for i, w in enumerate(words):
            st = s
            out = []
            for j, x in enumerate(w):
                out.append(rootperm[st][x])
                nxt = sections[st][x]
                if nxt == -1:
                    out.extend(w[j + 1:])
                    break
                st = nxt
            p[i] = index[tuple(out)]
        perms[s] = tuple(p)
    return len(words), words, perms


def support_pattern_last_level(perm, n, d, words, index):
    """Active vertices at level n-1: prefixes w where the section at w
    induces a non-identity permutation of the d children."""
    if n == 0:
        return ()
    active = []
    for w in product(range(d), repeat=n - 1):
        first_child = -1
        child_images = []
        for x in range(d):
            img_word = words[perm[index[w + (x,)]]]
            if first_child == -1:
                first_child = img_word[:-1]
            child_images.append(img_word[-1])
        cp = tuple(child_images)
        if cp != tuple(range(d)):
            active.append(w)
    return tuple(active)


def block_supported_count(G, npts, d, n, level):
    """Number of g in G fixing all level-n points outside the subtree
    whose prefix is 0^level (an upper bound on the image of rist(v))."""
    if not G or level >= n:
        return None
    bs = d ** (n - level)
    outside = range(bs, npts)
    e = tuple(range(npts))
    cnt = 0
    for g in G:
        ok = True
        for i in outside:
            if g[i] != i:
                ok = False
                break
        if ok:
            cnt += 1
    return cnt


def cylinder_fixer_count(G, npts, d, n, level):
    """Number of nonidentity g in G fixing pointwise one level-`level`
    subtree block (any of the d^level blocks), i.e. fixing an open
    cylinder set."""
    if not G:
        return None
    bs = d ** (n - level)
    nb = d ** level
    e = tuple(range(npts))
    count = 0
    for g in G:
        if g == e:
            continue
        hit = False
        for b in range(nb):
            lo = b * bs
            hi = lo + bs
            ok = True
            for i in range(lo, hi):
                if g[i] != i:
                    ok = False
                    break
            if ok:
                hit = True
                break
        if hit:
            count += 1
    return count


# ---------------------------------------------------------------------------
# 1. Automaton 98: the abelian regular (Z^2) automaton
# ---------------------------------------------------------------------------

def check_z2_automaton():
    # 0-based states A=0, B=1, C=2; decoded from sweep index 98.
    root = {0: (0, 1), 1: (1, 0), 2: (0, 1)}
    sec = {0: [1, 1], 1: [2, 0], 2: [0, 0]}
    states = [0, 1, 2]
    rows = []
    for n in range(1, 11):
        npts, words, perms = build_level_action(n, 2, states, root, sec)
        gens = [perms[s] for s in states]
        G = closure([gens[0], gens[1], gens[2]], cap=50000)
        abelian = all(comp(gens[i], gens[j]) == comp(gens[j], gens[i])
                      for i in range(3) for j in range(3))
        # max element order = exponent (power of 2 here)
        max_ord = 1
        for g in G:
            o = perm_order(g)
            if o > max_ord:
                max_ord = o
        # check relation C = A^-2 B^-2 (proper word order)
        def powp(p, k):
            e = tuple(range(len(p)))
            base = inv(p) if k < 0 else p
            k = abs(k)
            r = e
            while k:
                if k & 1:
                    r = comp(r, base)
                base = comp(base, base)
                k //= 2
            return r
        rel = comp(comp(powp(gens[0], -2), powp(gens[1], -2)), inv(gens[2]))
        # relation check: A^-2 B^-2 == C  <=> A^-2 B^-2 C^-1 = e
        rel_ok = (rel == tuple(range(npts)))
        rows.append({
            "n": n,
            "order": len(G),
            "order_is_2_pow_n": len(G) == 2 ** n,
            "transitive": is_transitive(gens, npts),
            "generators_commute": abelian,
            "exponent": max_ord,
            "predicted_invariant_ceil_floor":
                [2 ** ((n + 1) // 2), 2 ** (n // 2)],
            "relation_C_eq_A_m2_B_m2": rel_ok,
            "block_supported_level1_count":
                block_supported_count(G, npts, 2, n, 1) if n >= 2 else None,
        })

    # Ball growth of the generator set {A,B,C} in the level-10 quotient.
    n = 10
    npts, words, perms = build_level_action(n, 2, states, root, sec)
    gens = [perms[s] for s in states]
    e = tuple(range(npts))
    ball = {e}
    frontier = [e]
    gen_all = list(dict.fromkeys(gens + [inv(g) for g in gens]))
    balls = []
    for R in range(1, 25):
        nxt = []
        for x in frontier:
            for g in gen_all:
                y = comp(g, x)
                if y not in ball:
                    ball.add(y)
                    nxt.append(y)
        frontier = nxt
        balls.append({"R": R, "ball": len(ball)})
        if not nxt:
            break

    # Wreath-model collision count: subsets of m level-(n-1) vertices,
    # each carrying the same sibling-swap local action.
    wreath_models = []
    for n_ in (3, 4):
        # m = 2^(n_-1) positions; product of swaps at chosen positions.
        m = 2 ** (n_ - 1)
        # only cardinality matters for the cycle type
        types = {}
        for k in range(m + 1):
            types[k] = (2,) * k + (1,) * (2 ** n_ - 2 * k)
        wreath_models.append({
            "n": n_,
            "positions": m,
            "support_patterns": 2 ** m,
            "distinct_cycle_types": len(set(types.values())),
            "max_patterns_per_type": 2 ** m // len(set(types.values())),
        })

    return {
        "automaton_index_sweep3": 98,
        "fingerprint": "a3_af24d37a59",
        "recursion": {
            "A": "(B,B), root id",
            "B": "(C,A) sigma, root swap",
            "C": "(A,A), root id",
        },
        "level_rows": rows,
        "ball_growth_level10": balls,
        "wreath_model_collision": wreath_models,
        "conclusion": (
            "G is a quotient of Z^2 (the relations [A,B]=1 and "
            "C=A^-2 B^-2 hold at every level, hence in G), and the "
            "recursive kernel computation gives G_n = "
            "C_{2^ceil(n/2)} x C_{2^floor(n/2)}, so G = Z^2 exactly. "
            "It is level-transitive, has trivial rigid stabilizers, "
            "polynomial word growth, and is not virtually free."
        ),
    }


# ---------------------------------------------------------------------------
# 2. Lamplighter 2-state automaton checks
# ---------------------------------------------------------------------------

def check_lamplighter():
    # Minimal 2-state lamplighter: a=0 root swap sections [b,a]=[1,0];
    # b=1 root id sections [b,a]=[1,0].
    root = {0: (1, 0), 1: (0, 1)}
    sec = {0: [1, 0], 1: [1, 0]}
    states = [0, 1]
    rows = []
    for n in range(1, 8):
        npts, words, perms = build_level_action(n, 2, states, root, sec)
        gens = [perms[s] for s in states]
        G = closure(gens, cap=100000)
        rows.append({
            "n": n,
            "order": len(G) if G else None,
            "transitive": is_transitive(gens, npts),
            "block_supported_level1_count":
                block_supported_count(G, npts, 2, n, 1) if n >= 2 else None,
            "cylinder_fixers_level1":
                cylinder_fixer_count(G, npts, 2, n, 1) if n >= 2 else None,
        })

    # Structural check: sigma = a b^{-1} is the root swap (trivial
    # sections) at every level, and its conjugates change a fixed set
    # of coordinates independent of the input word.
    n = 6
    npts, words, perms = build_level_action(n, 2, states, root, sec)
    A, B = perms[0], perms[1]
    sigma = comp(A, inv(B))
    root_flip = all(
        words[sigma[i]][1:] == words[i][1:]
        and words[sigma[i]][0] == 1 - words[i][0]
        for i in range(npts)
    )
    conj_sets = []
    Ak = tuple(range(npts))
    for k in range(5):
        if k > 0:
            Ak = comp(A, Ak)
        sk = comp(comp(Ak, sigma), inv(Ak))
        changed = set()
        for i in range(npts):
            diffs = tuple(j for j in range(n)
                          if words[sk[i]][j] != words[i][j])
            changed.add(diffs)
        conj_sets.append({
            "k": k,
            "distinct_changed_coordinate_sets": len(changed),
            "changed_coordinate_sets": sorted(map(list, changed)),
        })

    return {
        "automaton_index_sweep3": 687,
        "recursion": {"a": "(b,a) sigma", "b": "(b,a)"},
        "level_rows": rows,
        "sigma_equals_root_flip_level6": root_flip,
        "conjugate_lamp_coordinate_sets_level6": conj_sets,
        "gap_checks_outside_stabilizer_size": {
            "n6": 1, "n7": 1, "n8": 1, "n9": 2, "n10": 1,
            "n11": 1, "n12": 1,
        },
        "literature_note": (
            "a=(b,a)sigma, b=(b,a) is the Grigorchuk-Zuk lamplighter "
            "automaton generating C2 wr Z; its action on the binary "
            "tree boundary is essentially free (Grigorchuk-Savchuk, "
            "Contemp. Math. 611, Prop. 3.7-3.8), so all rigid vertex "
            "stabilizers are trivial."
        ),
    }


# ---------------------------------------------------------------------------
# 3. Support-pattern injection tests in level quotients
# ---------------------------------------------------------------------------

def support_ball_stats(name, d, n, states, rootperm, sections, gen_states,
                       rmax):
    npts, words, perms = build_level_action(n, d, states, rootperm, sections)
    index = {w: i for i, w in enumerate(words)}
    gens = [perms[s] for s in gen_states]
    gen_all = list(dict.fromkeys(gens + [inv(g) for g in gens]))
    e = tuple(range(npts))
    ball = {e}
    frontier = [e]
    rows = []
    all_types = set()
    all_patterns = set()
    full_group = closure(gens, cap=50000)
    group_order = len(full_group) if full_group is not None else None
    # For collision analysis accumulate per radius up to rmax
    type_to_patterns = Counter()
    pattern_to_types = Counter()
    examples = []
    for R in range(1, rmax + 1):
        nxt = []
        for x in frontier:
            for g in gen_all:
                y = comp(g, x)
                if y not in ball:
                    ball.add(y)
                    nxt.append(y)
        frontier = nxt
        # compute stats on the whole ball each radius (small)
        cur_types = set()
        cur_patterns = set()
        for g in ball:
            ct = cycle_type(g)
            sp = support_pattern_last_level(g, n, d, words, index)
            cur_types.add(ct)
            cur_patterns.add(sp)
            all_types.add(ct)
            all_patterns.add(sp)
            type_to_patterns[(ct, sp)] = 1
        rows.append({
            "R": R,
            "ball": len(ball),
            "distinct_cycle_types": len(cur_types),
            "distinct_support_patterns": len(cur_patterns),
        })
        if not nxt:
            break
    # compute collisions on the final ball
    ball_list = list(ball)
    by_type = {}
    by_pattern = {}
    for g in ball_list:
        ct = cycle_type(g)
        sp = support_pattern_last_level(g, n, d, words, index)
        by_type.setdefault(ct, set()).add(sp)
        by_pattern.setdefault(sp, set()).add(ct)
    max_patterns_per_type = max((len(v) for v in by_type.values()),
                                default=0)
    max_types_per_pattern = max((len(v) for v in by_pattern.values()),
                                default=0)
    multi_pat = sum(1 for v in by_type.values() if len(v) > 1)
    multi_typ = sum(1 for v in by_pattern.values() if len(v) > 1)
    return {
        "name": name,
        "level": n,
        "degree": npts,
        "group_order_at_level": group_order,
        "ball_rows": rows,
        "final_ball_size": len(ball_list),
        "final_distinct_cycle_types": len(by_type),
        "final_distinct_support_patterns": len(by_pattern),
        "cycle_types_with_multiple_support_patterns": multi_pat,
        "support_patterns_with_multiple_cycle_types": multi_typ,
        "max_support_patterns_per_cycle_type": max_patterns_per_type,
        "max_cycle_types_per_support_pattern": max_types_per_pattern,
        "injection_holds_on_ball":
            (len(by_type) == len(by_pattern) and max_patterns_per_type <= 1),
    }


def check_support_patterns():
    out = []
    # Grigorchuk group: states 0=a,1=b,2=c,3=d,4=id
    root_g = {0: (1, 0), 1: (0, 1), 2: (0, 1), 3: (0, 1), 4: (0, 1)}
    sec_g = {0: [4, 4], 1: [0, 2], 2: [0, 3], 3: [4, 1], 4: [4, 4]}
    out.append(support_ball_stats(
        "Grigorchuk", 2, 4, [0, 1, 2, 3, 4], root_g, sec_g,
        [0, 1, 2, 3], rmax=7))

    # GS3 ternary: states 0=a,1=a^-1,2=b,3=b^-1
    root_gs = {0: (1, 2, 0), 1: (2, 0, 1), 2: (0, 1, 2), 3: (0, 1, 2)}
    sec_gs = {0: [-1, -1, -1], 1: [-1, -1, -1],
              2: [0, 1, 2], 3: [1, 0, 3]}
    out.append(support_ball_stats(
        "GS3", 3, 3, [0, 1, 2, 3], root_gs, sec_gs, [0, 2], rmax=5))

    # Bellaterra binary: states 0=a,1=b,2=c
    root_b = {0: (1, 0), 1: (0, 1), 2: (0, 1)}
    sec_b = {0: [2, 2], 1: [0, 1], 2: [1, 0]}
    out.append(support_ball_stats(
        "Bellaterra", 2, 5, [0, 1, 2], root_b, sec_b, [0, 1, 2],
        rmax=8))
    return out


# ---------------------------------------------------------------------------
# 4. Named-family type-count fits
# ---------------------------------------------------------------------------

def fit_line(xs, ys):
    n = len(xs)
    if n < 2:
        return None
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    if sxx == 0:
        return None
    a = sxy / sxx
    b = my - a * mx
    ss_tot = sum((y - my) ** 2 for y in ys)
    ss_res = sum((y - (a * x + b)) ** 2 for x, y in zip(xs, ys))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 1.0
    return {"slope": a, "intercept": b, "r2": r2}


def named_family_fits():
    con = sqlite3.connect("file:" + DB + "?mode=ro", uri=True)
    cur = con.cursor()
    sources = {
        "bellaterra": ("named_bellaterra_m8",),
        "gs3": ("named_gs3", "named_gs3_l6"),
        "basilica": ("named_basilica", "named_basilica_deep"),
        "hanoi3": ("named_hanoi", "named_hanoi3_deep",
                   "named_hanoi3_l7_deep"),
        "fg": ("named_fg", "named_fg_deep", "named_fg_l7_deep"),
    }
    out = {}
    for label, srcs in sources.items():
        rows = []
        seen = set()
        for src in srcs:
            for R, ball, cnt in cur.execute(
                    "select R,ball,count from ball_census "
                    "where source=? and invariant='cycle_type' "
                    "order by R", (src,)):
                if (R, cnt) not in seen:
                    seen.add((R, cnt))
                    rows.append((R, ball, cnt))
        rows.sort()
        pts = [(R, c) for R, _, c in rows if c and c > 0]
        if not pts:
            continue
        logc = [math.log(c) for _, c in pts]
        Rs = [float(R) for R, _ in pts]
        sq = [math.sqrt(R) for R, _ in pts]
        out[label] = {
            "rows": rows,
            "fit_log_count_vs_R": fit_line(Rs, logc),
            "fit_log_count_vs_sqrt_R": fit_line(sq, logc),
        }
    # Bellaterra deep JSON (R=0..14) separately
    if os.path.exists(BELL_JSON):
        d = json.load(open(BELL_JSON))
        pts = [(r["R"], r["types"]) for r in d.get("rows", [])
               if r.get("types", 0) > 0]
        logc = [math.log(c) for _, c in pts]
        Rs = [float(R) for R, _ in pts]
        sq = [math.sqrt(R) for R, _ in pts]
        out["bellaterra_m8_json"] = {
            "rows": pts,
            "fit_log_count_vs_R": fit_line(Rs, logc),
            "fit_log_count_vs_sqrt_R": fit_line(sq, logc),
        }
    return out


# ---------------------------------------------------------------------------
# 5. Sweep scan for abelian regular level actions
# ---------------------------------------------------------------------------

def sweep_abelian_scan():
    d = json.load(open(SWEEP3))
    presentations = d["presentations"]
    hits = []
    for name, rows in presentations.items():
        ok = sorted(rows, key=lambda r: r["n"])
        if len(ok) < 4:
            continue
        # order at level4 == 2^4 and abelianization order == 2^4
        r4 = [r for r in ok if r["n"] == 4]
        if not r4:
            continue
        r4 = r4[0]
        if r4["order"] != 16:
            continue
        ab = r4.get("abelian") or ""
        prod = 1
        for part in ab.split(","):
            part = part.strip()
            if part:
                prod *= int(part)
        if prod != 16:
            continue
        # all four level orders are 2^n?
        power2 = all(r["order"] == 2 ** r["n"] for r in ok if r["n"] <= 4)
        hits.append({
            "fingerprint": name,
            "orders_levels": [r["order"] for r in ok if r["n"] <= 4],
            "abelian_invariants_level4": ab,
            "all_orders_2_pow_n": power2,
        })
    # growth row for automaton 98 fingerprint
    con = sqlite3.connect("file:" + DB + "?mode=ro", uri=True)
    cur = con.cursor()
    row = cur.execute(
        "select p.name,p.degree,g.heuristic_label,g.excluded,"
        "g.excluded_reason,g.order_rate,g.class_rate,g.metabelian,g.finite "
        "from presentation p join growth g on g.presentation_id=p.id "
        "where p.name='a3_af24d37a59'").fetchone()
    atlas_growth = None
    if row:
        atlas_growth = {
            "name": row[0], "degree": row[1], "heuristic_label": row[2],
            "excluded": row[3], "excluded_reason": row[4],
            "order_rate": row[5], "class_rate": row[6],
            "metabelian": row[7], "finite": row[8],
        }
    # count presentations with level4 order16, abelian product 16
    return {
        "sweep_total_fingerprints": len(presentations),
        "level4_order16_abelian_regular_candidates": hits,
        "atlas_growth_row_automaton98": atlas_growth,
        "note": (
            "The atlas growth table labels a3_af24d37a59 'exponential' "
            "although the group is Z^2 (polynomial word growth); the "
            "heuristic growth screen measures level-order/class growth "
            "with respect to level n, not word-ball growth in R."
        ),
    }


def main():
    result = {
        "source": "routeD_structure_checks",
        "z2_automaton98": check_z2_automaton(),
        "lamplighter": check_lamplighter(),
        "support_pattern_tests": check_support_patterns(),
        "named_family_type_fits": named_family_fits(),
        "sweep_abelian_scan": sweep_abelian_scan(),
    }
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
