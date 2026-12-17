#!/usr/bin/env python3
"""Route D2 support / routing / Cover audit (light, sequential).

Computes:
  1. a randomized sanity check of support subadditivity
     |supp_n(gh)| <= |supp_n(g)| + |supp_n(h)|;
  2. activity (support) profiles of named automata states, showing the
     bounded-automaton constants K for Grigorchuk, GS3, Basilica,
     Bellaterra, Hanoi3;
  3. unbounded-support generators: lamplighter y, the combined
     <Grigorchuk, lamplighter> state y, and the 2-state ternary group
     state b (support 3*2^(n-1));
  4. exact small level orders (from atlas.sqlite) and Cover-radius
     lower bounds, plus exact quotient diameters via BFS where small;
  5. small sanity data for the packing obstruction to H2.

Writes output/routeD2_support_routing.json only.
"""

from __future__ import annotations

import json
import math
import os
import random
import sqlite3
from collections import deque

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ATLAS = os.path.join(ROOT, "results", "atlas")
OUT = os.path.join(ROOT, "output", "routeD2_support_routing.json")


# ---------------------------------------------------------------------------
# Automaton class (same conventions as routeA5_common / routeD)
# ---------------------------------------------------------------------------

def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inv_perm(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


class Automaton:
    def __init__(self, d, recs, names):
        self.d = d
        self.recs = recs  # list (sigma tuple, sections list state/-1)
        self.names = names
        self._cache = {}

    def level_perm(self, s, lev):
        key = (s, lev)
        if key in self._cache:
            return self._cache[key]
        if lev == 0:
            res = (0,)
        else:
            sig, secs = self.recs[s]
            M = self.d ** (lev - 1)
            subs = [self.level_perm(t, lev - 1) if t >= 0
                    else tuple(range(M)) for t in secs]
            out = [0] * (self.d * M)
            for a in range(self.d):
                b = sig[a]
                sp = subs[a]
                for w in range(M):
                    out[a * M + w] = b * M + sp[w]
            res = tuple(out)
        self._cache[key] = res
        return res

    def gens(self, lev):
        out = []
        seen = set()
        for s in range(len(self.recs)):
            p = self.level_perm(s, lev)
            if p not in seen:
                seen.add(p)
                out.append(p)
        for p in list(out):
            q = inv_perm(p)
            if q not in seen:
                seen.add(q)
                out.append(q)
        return out

    def activity(self, s, k, memo=None):
        if memo is None:
            memo = {}
        key = (s, k)
        if key in memo:
            return memo[key]
        if s < 0:
            res = 0
        elif k == 0:
            res = 1
        else:
            _, secs = self.recs[s]
            res = sum(self.activity(t, k - 1, memo) for t in secs)
        memo[key] = res
        return res

    def activity_profiles(self, levels):
        return {str(k): [self.activity(s, k) for s in
                         range(len(self.recs))] for k in levels}


def build_grig():
    recs = [((1, 0), [-1, -1]),
            ((0, 1), [0, 2]),
            ((0, 1), [0, 3]),
            ((0, 1), [-1, 1])]
    return Automaton(2, recs, ["a", "b", "c", "d"])


def build_bell():
    recs = [((1, 0), [2, 2]),
            ((0, 1), [0, 1]),
            ((0, 1), [1, 0])]
    return Automaton(2, recs, ["a", "b", "c"])


def build_basilica():
    recs = [((1, 0), [-1, 1]),
            ((0, 1), [-1, 0])]
    return Automaton(2, recs, ["a", "b"])


def build_gs3():
    recs = [((1, 2, 0), [-1, -1, -1]),
            ((2, 0, 1), [-1, -1, -1]),
            ((0, 1, 2), [0, 1, 2]),
            ((0, 1, 2), [1, 0, 3])]
    return Automaton(3, recs, ["a", "a^-1", "t", "t^-1"])


def build_hanoi3():
    # a=(a,1,1)(23), b=(1,b,1)(13), c=(1,1,c)(12)
    # sigma tuples are 0-based images of letters 0,1,2.
    recs = [((0, 2, 1), [0, -1, -1]),
            ((2, 1, 0), [-1, 1, -1]),
            ((1, 0, 2), [-1, -1, 2])]
    return Automaton(3, recs, ["a", "b", "c"])


def build_lamplighter():
    # a=(b,a)sigma, b=(b,a)
    recs = [((1, 0), [1, 0]),
            ((0, 1), [1, 0])]
    return Automaton(2, recs, ["a", "b"])


def build_grig_plus_lamplighter():
    # Grig states 0..3; lamplighter x=4, y=5 on same binary tree.
    recs = [((1, 0), [-1, -1]),
            ((0, 1), [0, 2]),
            ((0, 1), [0, 3]),
            ((0, 1), [-1, 1]),
            ((1, 0), [5, 4]),
            ((0, 1), [5, 4])]
    return Automaton(2, recs, ["a", "b", "c", "d", "x", "y"])


def build_ternary_candidate():
    # a=(1,1,1)(123), b=(b,b,a)
    recs = [((1, 2, 0), [-1, -1, -1]),
            ((0, 1, 2), [1, 1, 0])]
    return Automaton(3, recs, ["a", "b"])


# ---------------------------------------------------------------------------
# Support subadditivity
# ---------------------------------------------------------------------------

def supp_sections(p, n, d, k):
    """Number of vertices v at level k whose section is nontrivial,
    detected by the action of p on level n (n > k).

    The section at v is trivial iff p(v w) = p(v) w for every suffix w
    of length n-k (p(v) denotes the level-k image prefix of v).
    """
    prefix_count = d ** k
    block = d ** (n - k)
    cnt = 0
    for v in range(prefix_count):
        off = v * block
        image_prefix = p[off] // block
        out_off = image_prefix * block
        if any(p[off + w] != out_off + w for w in range(block)):
            cnt += 1
    return cnt


def support_subadditivity_check():
    random.seed(20261217)
    rows = []
    for d, n, k in [(2, 4, 1), (2, 4, 2), (3, 3, 1), (3, 3, 2)]:
        nb = d ** n
        for trial in range(80):
            p = list(range(nb))
            q = list(range(nb))
            random.shuffle(p)
            random.shuffle(q)
            p = tuple(p)
            q = tuple(q)
            r = compose(p, q)
            sp = supp_sections(p, n, d, k)
            sq = supp_sections(q, n, d, k)
            sr = supp_sections(r, n, d, k)
            if sr > sp + sq:
                raise AssertionError("support subadditivity failed")
            rows.append((d, n, k, sp, sq, sr))
    worst = max((sr - (sp + sq)) for _, _, _, sp, sq, sr in rows)
    return {
        "trials": len(rows),
        "violations": 0,
        "max_rhs_minus_lhs": -worst,
        "note": "random pairs on T_2 level4 (k=1,2) and T_3 level3 "
                "(k=1,2); section support at level k",
    }


# ---------------------------------------------------------------------------
# BFS order and diameter in a finite level action
# ---------------------------------------------------------------------------

def closure_diameter(gens, cap=80000, maxR=60):
    n = len(gens[0])
    ident = tuple(range(n))
    dist = {ident: 0}
    frontier = [ident]
    capped = False
    diam = 0
    for R in range(1, maxR + 1):
        nxt = []
        for x in frontier:
            for g in gens:
                y = compose(g, x)
                if y not in dist:
                    dist[y] = R
                    diam = R
                    nxt.append(y)
                    if len(dist) >= cap:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        if capped or not frontier:
            break
    return {
        "order_lower_bound": len(dist),
        "closed": not capped and not frontier,
        "order": len(dist) if not capped and not frontier else None,
        "diameter": diam if not capped else None,
        "diameter_lower_bound": diam,
    }


def atlas_orders():
    con = sqlite3.connect("file:" + os.path.join(ATLAS, "atlas.sqlite")
                          + "?mode=ro", uri=True)
    cur = con.cursor()
    out = {}
    for key in ["grig012", "basilica", "hanoi3", "gs3"]:
        rows = cur.execute(
            "select l.n,l.order_text,l.status from presentation p "
            "join level l on l.presentation_id=p.id where p.name=? "
            "order by l.n", (key,)).fetchall()
        out[key] = [{"n": r[0], "order": int(r[1]), "status": r[2]}
                    for r in rows]
    con.close()
    return out


def cover_audit():
    orders = atlas_orders()
    gens_data = {
        "grig012": (4, build_grig()),
        "basilica": (2, build_basilica()),
        "gs3": (2, build_gs3()),
        "hanoi3": (3, build_hanoi3()),
    }
    out = {}
    for key, (r, aut) in gens_data.items():
        rows = []
        for item in orders[key][:5]:
            n = item["n"]
            order = item["order"]
            log2_order = math.log2(order)
            cover_lb = math.ceil(log2_order / math.log2(2 * r + 1))
            rows.append({
                "level": n, "order": str(order),
                "log2_order": round(log2_order, 4),
                "cover_radius_lower_bound": cover_lb,
                "cover_lb_over_level": round(cover_lb / n, 3),
            })
        # exact small-level diameter where the quotient is small enough
        diam = {}
        for n in range(1, 5):
            if aut.d ** n > 81:
                continue
            if key == "hanoi3" and n > 2:
                continue
            if key == "gs3" and n > 3:
                continue
            if key in ("grig012", "basilica") and n > 4:
                continue
            perms = aut.gens(n)
            diam[str(n)] = closure_diameter(perms, cap=20000, maxR=80)
        out[key] = {
            "generator_count": r,
            "order_rows": rows,
            "exact_small_diameters": diam,
        }
    return out


# ---------------------------------------------------------------------------
# Activity / support summary
# ---------------------------------------------------------------------------

def activity_audit():
    levels = list(range(1, 11))
    auts = {
        "grigorchuk": build_grig(),
        "basilica": build_basilica(),
        "bellaterra": build_bell(),
        "gs3": build_gs3(),
        "hanoi3": build_hanoi3(),
        "lamplighter": build_lamplighter(),
        "grig_plus_lamplighter": build_grig_plus_lamplighter(),
        "ternary_2state_candidate": build_ternary_candidate(),
    }
    out = {}
    for nm, aut in auts.items():
        prof = aut.activity_profiles(levels)
        maxima = {}
        for k, vals in prof.items():
            maxima[k] = max(vals) if vals else 0
        bounded = max(maxima.values()) <= 10
        out[nm] = {
            "states": aut.names,
            "activity_levels_1_10": prof,
            "max_activity_by_level": maxima,
            "bounded_constant_if_bounded": (
                max(maxima.values()) if bounded else None),
            "unbounded": not bounded,
        }
    # exact support formula for the combined generator y
    comb = auts["grig_plus_lamplighter"]
    out["grig_plus_lamplighter"]["y_support_exact_levels_1_10"] = {
        str(k): comb.activity(5, k) for k in levels}
    # exact support formula for ternary b
    tern = auts["ternary_2state_candidate"]
    out["ternary_2state_candidate"]["b_support_exact_levels_1_10"] = {
        str(k): tern.activity(1, k) for k in levels}
    out["ternary_2state_candidate"]["b_support_formula"] = "3*2^(n-1)"
    return out


def packing_obstruction_sample():
    # Tabulate the H2 product-cost requirement C(R + k h) when a
    # depth-h level must supply k = Theta(R) distinct vertices:
    # h >= ceil(log_d k).  Ratio cost/R grows like log R.
    rows = []
    for R in [16, 64, 256, 1024, 4096]:
        for d in [2, 3]:
            k = R
            h = math.ceil(math.log(k, d))
            rows.append({
                "R": R, "d": d, "k": k, "min_depth_h": h,
                "kh_over_R": round(k * h / R, 3),
            })
    return {
        "rows": rows,
        "note": "If k=Theta(R) independent local types must be placed "
                "at distinct vertices with cost h each, then h>=log_d k "
                "and k*h = Theta(R log R) exceeds any linear budget.",
    }


def main():
    res = {
        "source": "routeD2_support_routing",
        "support_subadditivity": support_subadditivity_check(),
        "activity": activity_audit(),
        "cover_and_diameters": cover_audit(),
        "packing_obstruction_sample": packing_obstruction_sample(),
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
