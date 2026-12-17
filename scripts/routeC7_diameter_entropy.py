#!/usr/bin/env python3
"""Route C7 critical-depth ball growth: diameter/entropy criterion.

Theorem C7-1: if diam(G_n) <= C a^n and log|G_n| >= gamma a^n, then
|B_{a^n}(G_n)| = |G_n| >= exp((gamma/C) a^n), so C5-2's critical-depth
hypothesis holds with c=gamma/C.  Conversely critical ball growth with c
implies log|G_n| >= c a^n (positive entropy).

Computes exact diameters/critical ball sizes for small branch quotients
and for the 2-state 3-letter finite-state automaton a2t_e18bc378b8
(levels 2 and 3), plus atlas entropy ratios for named branch families.

Writes only output/routeC7_diameter_entropy.json.
"""
import json
import math
import os
import sqlite3
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
OUT = os.path.join(ROOT, "output", "routeC7_diameter_entropy.json")


def exact_small_group(name, lev, cap=6000):
    auto = C.build_named_automaton(name)
    a = auto.A
    gens = auto.level_gens(lev, unique=True)
    G, ok = C.group_closure(gens, cap=cap)
    dist, comp = C.ball_distances(gens, 40, cap=cap)
    diam = max(dist.values())
    Rcrit = a ** lev
    ball_crit = sum(1 for x, dd in dist.items() if dd <= Rcrit)
    return {
        "name": name, "level": lev, "alphabet": a,
        "group_order": len(G), "diameter": diam,
        "critical_radius": Rcrit,
        "ball_at_critical_or_full": ball_crit,
        "entropy_ln_over_an": math.log(len(G)) / Rcrit,
        "critical_log_ball_over_R": math.log(ball_crit) / Rcrit,
        "diameter_over_an": diam / Rcrit,
        "diameter_bound_C": max(1.0, diam / Rcrit),
    }


def numpy_ball_levels(gens, Rmax, cap=750000):
    deg = len(gens[0])
    garr = [np.array(g, dtype=np.int16) for g in gens]
    garr += [np.array(C.inv(g), dtype=np.int16) for g in gens]
    start = np.arange(deg, dtype=np.int16)
    seen = {start.tobytes()}
    front = [start]
    rows = {0: 1}
    for R in range(1, Rmax + 1):
        nxt = []
        capped = False
        for x in front:
            for g in garr:
                y = g[x]
                ky = y.tobytes()
                if ky not in seen:
                    seen.add(ky)
                    nxt.append(y)
                    if len(seen) >= cap:
                        capped = True
                        break
            if capped:
                break
        front = nxt
        rows[R] = len(seen)
        if capped or not front:
            break
    return rows, len(seen), (not capped and not front)


def a2t_high_order():
    path = os.path.join(ROOT, "results", "atlas", "automata2t_sweep.json")
    d = json.load(open(path))
    rep = d["representatives"]["a2t_e18bc378b8"]
    auto = C.MealyAutomaton.from_a2t_rep(rep)
    out = []
    # level 2 exact pure python
    lev = 2
    gens = auto.level_gens(lev, unique=True)
    dist, comp = C.ball_distances(gens, 20, cap=5000)
    order2 = len(dist)
    diam2 = max(dist.values())
    Rcrit2 = 3 ** lev
    ball2 = sum(1 for x, dd in dist.items() if dd <= Rcrit2)
    out.append({
        "level": 2, "alphabet": 3, "degree": len(gens[0]),
        "group_order_known_from_ball": order2,
        "ball_complete": comp,
        "diameter": diam2, "critical_radius": Rcrit2,
        "ball_at_critical": ball2,
        "entropy_ln_over_an": math.log(order2) / Rcrit2,
        "critical_log_ball_over_R": math.log(ball2) / Rcrit2,
    })
    # level 3 numpy BFS to diameter
    lev = 3
    gens = auto.level_gens(lev, unique=True)
    rows, seen_in_ball, complete = numpy_ball_levels(gens, 25, cap=750000)
    diam3 = max([0] + [r for r in rows
                       if rows[r] > (rows.get(r - 1, 0) if r > 0 else 0)])
    Rcrit3 = 3 ** lev
    ball3 = rows.get(Rcrit3, max(rows.values()))
    # atlas order for level 3 = 708588
    order3 = 708588
    out.append({
        "level": 3, "alphabet": 3, "degree": len(gens[0]),
        "group_order_known_from_ball": order3,
        "ball_visited_to_diameter": rows,
        "ball_complete_to_order": (max(rows.values()) == order3),
        "diameter": diam3, "critical_radius": Rcrit3,
        "ball_at_critical": ball3,
        "entropy_ln_over_an": math.log(order3) / Rcrit3,
        "critical_log_ball_over_R": math.log(ball3) / Rcrit3,
    })
    # level 4 order entropy (diameter not computed)
    order4 = 7412080755407364
    Rcrit4 = 3 ** 4
    out.append({
        "level": 4, "alphabet": 3,
        "group_order_known_from_atlas": order4,
        "entropy_ln_over_an": math.log(order4) / Rcrit4,
        "diameter": None,
        "critical_radius": Rcrit4,
        "note": "diameter not computed (order 7.4e15); entropy positive",
    })
    return out


def atlas_entropies():
    con = sqlite3.connect("file:%s?mode=ro" % DB, uri=True)
    cur = con.cursor()
    names = ["basilica", "grig012", "gs3", "hanoi3"]
    out = {}
    for name in names:
        row = cur.execute("select id,degree from presentation where name=?",
                          (name,)).fetchone()
        if not row:
            continue
        pid, deg = row
        lv = []
        for n, ot, ob in cur.execute(
                "select n,order_text,order_bits from level where presentation_id=? "
                "order by n", (pid,)):
            try:
                olog = math.log2(int(ot))
                lnord = math.log(int(ot))
            except Exception:
                continue
            a_pow = deg ** n
            lv.append({
                "n": n, "alphabet": deg,
                "group_order_log2": olog,
                "entropy_log2_over_an": olog / a_pow,
                "entropy_ln_over_an": lnord / a_pow,
            })
        out[name] = lv
    return out


def main():
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC7_diameter_entropy",
    }
    small = []
    for name, lev in [("basilica", 3), ("basilica", 4),
                      ("grig012", 3), ("grig012", 4),
                      ("gs3", 2), ("gs3", 3)]:
        small.append(exact_small_group(name, lev))
    result["small_exact_critical"] = small
    result["a2t_e18bc378b8"] = a2t_high_order()
    result["atlas_family_entropy"] = atlas_entropies()
    result["theorem_C7_1"] = (
        "diam(G_n)<=C a^n and log|G_n|>=gamma a^n imply "
        "|B_{a^n}(G_n)|=|G_n|>=exp((gamma/C) a^n), giving C5-2 critical "
        "ball growth with c=gamma/C. Positive entropy is also necessary."
    )
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
