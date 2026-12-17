#!/usr/bin/env python3
"""Route C8: metric growth at critical depth without saturating diameters.

Tests the saturation-avoiding criteria C8-2 on small finite-state level
quotients: critical-radius ball growth, theta-ball radius (fraction of the
group inside radius a^n), and exact diameters.  Also records the
Grigorchuk level-order entropy data used in the ball-domination obstruction
C8-1.

Writes only output/routeC8_metric_growth.json.
"""
import json
import math
import os
import sqlite3
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
OUT = os.path.join(ROOT, "output", "routeC8_metric_growth.json")


def exact_group_metrics(name, lev, cap=6000):
    auto = C.build_named_automaton(name)
    a = auto.A
    gens = auto.level_gens(lev, unique=True)
    G, ok = C.group_closure(gens, cap=cap)
    if not ok:
        return {"name": name, "level": lev, "complete": False}
    dist, comp = C.ball_distances(gens, 60, cap=cap)
    diam = max(dist.values())
    Rcrit = a ** lev
    ball_crit = sum(1 for d in dist.values() if d <= Rcrit)
    # best log-ball/R over R >= 1 (saturation included)
    by_R = {}
    for d in dist.values():
        by_R[d] = by_R.get(d, 0) + 1
    cum = 0
    best_rate = 0.0
    best_R = None
    rows = []
    for R in range(0, max(diam, Rcrit) + 1):
        cum += by_R.get(R, 0)
        rate = (math.log(cum) / R) if R > 0 and cum > 1 else 0.0
        rows.append((R, cum, rate))
        if R >= 1 and rate > best_rate:
            best_rate, best_R = rate, R
    return {
        "name": name, "level": lev, "alphabet": a,
        "complete": bool(comp and len(dist) == len(G)),
        "group_order": len(G), "diameter": diam,
        "critical_radius": Rcrit,
        "ball_at_critical": ball_crit,
        "fraction_at_critical": ball_crit / len(G),
        "log_ball_critical_over_R": math.log(ball_crit) / Rcrit,
        "diam_over_an": diam / Rcrit,
        "full_saturation_at_an": diam <= Rcrit,
        "theta_ball_at_an_ge_half": ball_crit >= 0.5 * len(G),
        "theta_ball_at_an_ge_quarter": ball_crit >= 0.25 * len(G),
        "best_log_ball_over_R": best_rate,
        "best_radius": best_R,
        "rows": rows,
    }


def a2t_level2_metrics(cap=4000):
    path = os.path.join(ROOT, "results", "atlas", "automata2t_sweep.json")
    d = json.load(open(path))
    rep = d["representatives"]["a2t_e18bc378b8"]
    auto = C.MealyAutomaton.from_a2t_rep(rep)
    lev = 2
    a = auto.A
    gens = auto.level_gens(lev, unique=True)
    dist, comp = C.ball_distances(gens, 30, cap=cap)
    order = len(dist)
    diam = max(dist.values())
    Rcrit = a ** lev
    ball_crit = sum(1 for dd in dist.values() if dd <= Rcrit)
    return {
        "name": "a2t_e18bc378b8", "level": lev, "alphabet": a,
        "complete": bool(comp), "group_order": order,
        "diameter": diam, "critical_radius": Rcrit,
        "ball_at_critical": ball_crit,
        "fraction_at_critical": ball_crit / order,
        "log_ball_critical_over_R": math.log(ball_crit) / Rcrit,
        "diam_over_an": diam / Rcrit,
        "full_saturation_at_an": diam <= Rcrit,
        "theta_ball_at_an_ge_half": ball_crit >= 0.5 * order,
        "theta_ball_at_an_ge_quarter": ball_crit >= 0.25 * order,
    }


def atlas_entropy_families():
    con = sqlite3.connect("file:%s?mode=ro" % DB, uri=True)
    cur = con.cursor()
    out = {}
    for name in ["basilica", "grig012", "gs3", "hanoi3"]:
        row = cur.execute(
            "select id,degree from presentation where name=?", (name,)
        ).fetchone()
        if not row:
            continue
        pid, deg = row
        rows = []
        for n, ot in cur.execute(
                "select n,order_text from level where presentation_id=? "
                "order by n", (pid,)):
            try:
                order = int(ot)
            except Exception:
                continue
            rows.append({
                "n": n,
                "a_pow_n": deg ** n,
                "log_order": math.log(order),
                "log_order_over_an": math.log(order) / (deg ** n),
            })
        out[name] = rows
    return out


def scan_small_a2t(cap=3000, max_level=3):
    """Scan the 34 atlas automata2t representatives at small levels.

    Light exact BFS only; skips groups exceeding cap.  Records cases where
    critical-radius ball has positive logarithmic rate while the ball is
    not the whole group, illustrating saturation avoidance.
    """
    path = os.path.join(ROOT, "results", "atlas", "automata2t_sweep.json")
    d = json.load(open(path))
    out = []
    for name, rep in sorted(d["representatives"].items()):
        auto = C.MealyAutomaton.from_a2t_rep(rep)
        for lev in range(1, max_level + 1):
            gens = auto.level_gens(lev, unique=True)
            deg = len(gens[0])
            if deg > 81:
                continue
            G, ok = C.group_closure(gens, cap=cap)
            if not ok or len(G) > cap:
                continue
            dist, comp = C.ball_distances(gens, 60, cap=cap)
            if not comp:
                continue
            order = len(G)
            diam = max(dist.values())
            Rcrit = auto.A ** lev
            ball = sum(1 for x in dist.values() if x <= Rcrit)
            if ball < order:
                out.append({
                    "name": name, "level": lev, "alphabet": auto.A,
                    "group_order": order, "diameter": diam,
                    "critical_radius": Rcrit,
                    "ball_at_critical": ball,
                    "fraction_at_critical": ball / order,
                    "log_ball_critical_over_R": math.log(ball) / Rcrit,
                    "diam_over_an": diam / Rcrit,
                    "theta_half": ball >= 0.5 * order,
                })
    # keep representative subset sorted by fraction at critical
    out.sort(key=lambda r: r["fraction_at_critical"])
    return out


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC8_metric_growth",
    }
    named = []
    for name, lev in [("basilica", 3), ("basilica", 4),
                      ("grig012", 3), ("grig012", 4),
                      ("gs3", 2), ("gs3", 3)]:
        rec = exact_group_metrics(name, lev)
        # drop long rows in summary output but keep key curve points
        if "rows" in rec:
            keep = {0, 1, rec["critical_radius"], rec["diameter"]}
            rec["rows_selected"] = [
                [r, c, round(rt, 4)] for (r, c, rt) in rec["rows"]
                if r in keep or (r > 0 and r % 4 == 0)
            ]
            del rec["rows"]
        named.append(rec)
    result["named_exact"] = named
    result["a2t_e18bc378b8_level2"] = a2t_level2_metrics()
    result["atlas_entropy"] = atlas_entropy_families()
    result["a2t_scan_small"] = scan_small_a2t(cap=3000, max_level=3)
    result["criteria"] = {
        "H1_diameter_plus_entropy": (
            "diam(G_n)<=C a^n and log|G_n|>=gamma a^n imply "
            "|B_{a^n}(G_n)|=|G_n|>=exp((gamma/C)a^n) (C7-1)."),
        "H2_theta_ball_plus_entropy": (
            "|B_{C a^n}(G_n)|>=theta |G_n| for fixed theta>0 and "
            "log|G_n|>=gamma a^n imply exp critical ball growth with "
            "rate gamma/(2C) eventually; H1 is theta=1."),
        "H3_critical_ball_growth": (
            "Along geometric R_j with a^{n_j}<=C R_j and bounded level "
            "gaps: log|B_{R_j}(G_{n_j})|>=gamma R_j. This is C5-2(4); "
            "it does not require saturation."),
        "H4_layer_mass": (
            "Along geometric R_j with a^{n_j}<=C R_j: "
            "log|B_{R_j}(G_{n_j}) cap N_j|>=gamma R_j for some "
            "N_j normal in G_{n_j}; implies H3."),
        "implication": "H1 => H2 => H3 (under bounded level gaps); H4 => H3.",
    }
    result["seconds"] = round(time.time() - t0, 2)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
