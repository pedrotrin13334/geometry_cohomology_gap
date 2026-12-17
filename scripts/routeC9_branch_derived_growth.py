#!/usr/bin/env python3
"""Route C9: branch second-derived growth, level-5 refutation data, and
lamplighter critical-depth obstruction.

Reads the atlas SQLite database read-only for exact level orders,
derived2=|G''|, class counts and centralizer spectra; computes the
critical-depth ratio log2|G''|/a^n and the group/second-derived index.
Also computes exact small level quotient orders of the 2-state binary
lamplighter automaton to document failure of H3/H4 at critical depth.

Writes only output/routeC9_branch_derived_growth.json.
"""
import json
import math
import os
import sqlite3
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC3_nonabelian_scaling as C3

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
OUT = os.path.join(ROOT, "output", "routeC9_branch_derived_growth.json")


def parse_spectrum(s):
    if not s:
        return []
    out = []
    for part in s.split(";"):
        if not part.strip():
            continue
        if ":" not in part:
            continue
        a, b = part.split(":")
        out.append((int(a), int(b)))
    return out


def db_tables():
    con = sqlite3.connect("file:%s?mode=ro" % DB, uri=True)
    cur = con.cursor()
    names = ["basilica", "grig012", "grig01", "grig001", "grig002",
             "gs3", "hanoi3", "a2t_e18bc378b8"]
    out = {}
    for name in names:
        prow = cur.execute(
            "select id,family,degree from presentation where name=?",
            (name,)).fetchone()
        if not prow:
            continue
        pid, fam, deg = prow
        lv = []
        for n, ot, ob, der2, cls, abo, spec, st in cur.execute(
                "select n,order_text,order_bits,derived2,classes,"
                "abelian_order,spectrum,status from level "
                "where presentation_id=? order by n", (pid,)):
            rec = {"n": n, "order_text": ot, "order_bits": ob,
                   "derived2": der2, "classes": cls,
                   "abelian_order": abo, "status": st}
            try:
                order = int(ot)
            except Exception:
                order = None
            if order:
                rec["log2_order"] = math.log2(order)
                rec["a_pow_n"] = deg ** n
                rec["log2_order_over_an"] = math.log2(order) / (deg ** n)
            if der2 not in (None, "", "-"):
                try:
                    d2 = int(der2)
                    rec["derived2"] = d2
                    if order and d2 > 0:
                        rec["log2_derived2"] = math.log2(d2)
                        rec["log2_derived2_over_an"] = (
                            math.log2(d2) / (deg ** n))
                        rec["log2_index_order_over_derived2"] = (
                            math.log2(order) - math.log2(d2))
                except Exception:
                    pass
            sp = parse_spectrum(spec)
            if sp and order:
                min_cen = min(c for c, _ in sp)
                rec["min_centralizer_spectrum"] = min_cen
                rec["max_Q_class_all_Q_from_spectrum"] = order // min_cen
            lv.append(rec)
        out[name] = {"family": fam, "degree": deg, "levels": lv}
    return out


def lamplighter_orders(maxn=8):
    out = []
    for n in range(1, maxn + 1):
        a, b = C3.lamplighter_generators(n)
        G = C3.subgroup_closure([a, b])
        order = len(G)
        Rcrit = 2 ** n
        out.append({
            "n": n, "degree": Rcrit, "order": order,
            "log2_order": math.log2(order),
            "NF_upper_log2_3n": 3 * n,
            "within_NF_bound": order <= 2 ** (3 * n),
            "critical_radius": Rcrit,
            "max_possible_critical_log_rate":
                math.log(order) / Rcrit,
            "order_over_2_pow_n": order / Rcrit,
        })
    return out


def supercritical_exponent_warning():
    rows = []
    for n in (5, 10, 20):
        p = 2
        e = n
        m = n
        r0 = 2
        # (m p^e)^{r0}; log2 = r0*(log2 m + e log2 p)
        log2_bound = r0 * (math.log2(m) + e * math.log2(p))
        rows.append({
            "n": n, "m": m, "p_exponent_e": e, "r0": r0,
            "log2_C8_3_bound": log2_bound,
            "bound_over_n_log2": log2_bound / n,
            "verdict": "exponential in n=Theta(R), not subexponential in R",
        })
    return rows


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC9_branch_derived_growth",
    }
    result["atlas_branch_tables"] = db_tables()
    result["lamplighter_orders"] = lamplighter_orders(8)
    result["supercritical_exponent_warning"] = (
        supercritical_exponent_warning())
    result["seconds"] = round(time.time() - t0, 2)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
