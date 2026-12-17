#!/usr/bin/env python3
"""Route C4 atlas/chief-layer audit.

Read-only queries on results/atlas/atlas.sqlite plus the small-group exact
outputs from routeC4_fusion_defect.json, testing whether exponential word
growth forces nonabelian chief-layer/collision exponential terms in the
atlas data.

Writes only output/routeC4_atlas_chief_audit.json.
"""
import json
import math
import os
import sqlite3
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
OUT = os.path.join(ROOT, "output", "routeC4_atlas_chief_audit.json")
FUSION_OUT = os.path.join(ROOT, "output", "routeC4_fusion_defect.json")


def median(xs):
    xs = sorted(xs)
    if not xs:
        return None
    n = len(xs)
    return xs[n // 2] if n % 2 else 0.5 * (xs[n // 2 - 1] + xs[n // 2])


def main():
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC4_atlas_chief_audit",
    }
    con = sqlite3.connect("file:%s?mode=ro" % DB, uri=True)
    cur = con.cursor()

    # 1. Growth table summary by metabelian flag.
    rows = cur.execute(
        "select p.name,p.family,p.source,g.metabelian,g.finite,"
        "g.heuristic_label,g.order_rate,g.class_rate,g.class_rate_prev,"
        "g.abelian_rate,g.derived_order,g.orbit_ratio,g.alpha_g "
        "from growth g join presentation p on p.id=g.presentation_id"
    ).fetchall()
    growth_summary = {}
    exp_rows = []
    for (name, fam, src, meta, finite, label, orate, crate, cprev,
         abrate, dord, orbit, ag) in rows:
        key = str(meta)
        d = growth_summary.setdefault(key, {
            "count": 0, "exponential": 0, "finite": 0,
            "order_rates": [], "class_rates": [], "ratios": []})
        d["count"] += 1
        if label == "exponential":
            d["exponential"] += 1
            if orate is not None and crate is not None:
                d["order_rates"].append(orate)
                d["class_rates"].append(crate)
                if orate > 0:
                    d["ratios"].append(crate / orate)
                exp_rows.append({
                    "name": name, "family": fam, "source": src,
                    "metabelian": meta, "order_rate": orate,
                    "class_rate": crate, "ratio": crate / orate if orate else None,
                    "orbit_ratio": orbit, "derived_order": dord,
                })
        elif label == "finite":
            d["finite"] += 1
    for k, d in growth_summary.items():
        d["median_order_rate"] = median(d.pop("order_rates"))
        d["median_class_rate"] = median(d.pop("class_rates"))
        d["median_class_over_order"] = median(d.pop("ratios"))
    result["growth_by_metabelian"] = growth_summary
    # metabelian exponential cases with strongest class/order suppression
    met_supp = [x for x in exp_rows if x["metabelian"] == 1
                and x["ratio"] is not None]
    met_supp.sort(key=lambda z: z["ratio"])
    result["metabelian_exponential_low_class_ratio"] = met_supp[:15]
    result["counts_exponential"] = {
        "total": len(exp_rows),
        "metabelian": sum(1 for x in exp_rows if x["metabelian"] == 1),
        "nonmetabelian": sum(1 for x in exp_rows if x["metabelian"] == 0),
    }

    # 2. Derived2 at levels.
    lrows = cur.execute(
        "select p.name,p.family,p.source,l.n,l.order_text,l.order_bits,"
        "l.classes,l.abelian_order,l.derived2,l.center,l.status "
        "from level l join presentation p on p.id=l.presentation_id"
    ).fetchall()
    deriv_summary = {
        "total_level_rows": len(lrows),
        "derived2_null": 0,
        "derived2_eq_1": 0,
        "derived2_gt_1": 0,
        "by_family": {},
    }
    per_pres = {}
    for (name, fam, src, n, order_text, obits, classes, abord,
         d2, center, status) in lrows:
        rec = per_pres.setdefault(name, {"family": fam, "levels": [],
                                         "any_gt1": False, "all_le1": True})
        if d2 is None:
            deriv_summary["derived2_null"] += 1
            tag = "null"
        elif d2 == 1:
            deriv_summary["derived2_eq_1"] += 1
            tag = "eq1"
            rec["levels"].append((n, d2))
        else:
            deriv_summary["derived2_gt_1"] += 1
            tag = "gt1"
            rec["any_gt1"] = True
            rec["all_le1"] = False
            rec["levels"].append((n, d2))
        fam_d = deriv_summary["by_family"].setdefault(
            fam, {"null": 0, "eq1": 0, "gt1": 0})
        fam_d[tag] += 1
    deriv_summary["presentations_with_any_derived2_gt1"] = sum(
        1 for v in per_pres.values() if v["any_gt1"])
    deriv_summary["presentations_all_recorded_derived2_le1"] = sum(
        1 for v in per_pres.values() if v["all_le1"])
    result["level_derived2_summary"] = deriv_summary

    # 2b. Named family level tables.
    selected = ["grig012", "basilica", "gs3", "hanoi3",
                "a2t_ef03468c01", "a2t_79bbe62a34"]
    named = {}
    for name in selected:
        row = cur.execute("select id,family,degree from presentation where name=?",
                          (name,)).fetchone()
        if row is None:
            continue
        pid, fam, deg = row
        lv = []
        for (n, ot, ob, cl, ab, abo, d2, cen, spec) in cur.execute(
                "select n,order_text,order_bits,classes,abelian,abelian_order,"
                "derived2,center,spectrum from level where presentation_id=? "
                "order by n", (pid,)):
            try:
                olog = math.log2(int(ot))
            except Exception:
                olog = ob
            try:
                abint = 1
                if abo and abo not in ("-", "1"):
                    for part in abo.split(","):
                        if part.strip():
                            abint *= int(part.strip())
                ablog = math.log2(abint)
            except Exception:
                ablog = None
            lv.append({
                "n": n, "order_log2": olog,
                "abelian_log2": ablog,
                "derived_log2": (olog - ablog
                                 if olog is not None and ablog is not None
                                 else None),
                "classes": cl if cl and cl > 0 else None,
                "derived2": d2,
                "center": cen,
            })
        named[name] = {"family": fam, "degree": deg, "levels": lv}
    result["named_family_levels"] = named

    # 3. Ball census scaling for named/structured sources.
    ball_rows = cur.execute(
        "select source,model,R,ball,invariant,count from ball_census "
        "order by source,model,invariant,R"
    ).fetchall()
    groups = {}
    for src, model, R, ball, inv, cnt in ball_rows:
        key = (src, model, inv)
        groups.setdefault(key, []).append((int(R), int(cnt), int(ball)))
    ball_summary = []
    for (src, model, inv), rs in groups.items():
        if len(rs) < 3:
            continue
        rs.sort()
        pts = [(r, c) for r, c, b in rs if c and c > 0]
        if len(pts) < 3:
            continue
        last_rates = [math.log(c) / r for r, c in pts if r > 0]
        local = None
        if pts[-1][0] > pts[-2][0]:
            local = ((math.log(pts[-1][1]) - math.log(pts[-2][1])) /
                     (pts[-1][0] - pts[-2][0]))
        ball_summary.append({
            "source": src, "model": model, "invariant": inv,
            "R_min": pts[0][0], "R_max": pts[-1][0],
            "count_at_Rmax": pts[-1][1],
            "log_count_over_R_at_Rmax": last_rates[-1],
            "local_log_slope_last": local,
        })
    ball_summary.sort(key=lambda z: -z["log_count_over_R_at_Rmax"])
    result["ball_census_scaling"] = ball_summary[:25]

    # 4. Small regular-branch collision/class-budget diagnostics.
    if os.path.exists(FUSION_OUT):
        fd = json.load(open(FUSION_OUT))
        coll = []
        for e in fd.get("regular_branch_levels", []):
            if "collision_rows" in e:
                crows = []
                for r in e["collision_rows"]:
                    crows.append({
                        "R": r["R"], "ball": r["ball"],
                        "exact_classes_met": r["exact_classes_met"],
                        "collision_sum": r["collision_sum"],
                        "collision_over_ball": r["collision_over_ball"],
                        "max_class_fiber": r["max_class_fiber"],
                    })
                coll.append({
                    "name": e["name"], "level": e["level"],
                    "group_order": e.get("group_order"),
                    "N_order": e.get("N_order"),
                    "N_abelian": e.get("N_abelian"),
                    "collision_rows": crows,
                })
        result["small_group_collision_diagnostics"] = coll
        # a2t summary of nonabelian N cases
        a2t = fd.get("a2t_scan", {}).get("cases", [])
        nonab = [x for x in a2t if x.get("N_abelian") is False]
        result["a2t_nonabelian_layer_cases"] = {
            "count": len(nonab),
            "max_F": max([max(r["F_N"] for r in x["rows"]
                              if r["F_N"] is not None)
                          for x in nonab], default=None),
            "examples": [{"name": x["name"], "level": x["level"],
                          "group_order": x["group_order"],
                          "N_order": x["N_order"]}
                         for x in nonab[:10]],
        }

    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
