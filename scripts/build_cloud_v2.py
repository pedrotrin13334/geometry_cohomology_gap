#!/usr/bin/env python3
"""Build v2 cloud outputs, generative seed validation, and projection sensitivity."""
import csv
import json
import math
import os
import statistics
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FULL = os.path.join(ROOT, "data", "profiles_v2_full.json")
OUT = os.path.join(ROOT, "output")
FIBER_DECIMALS = 6
W2 = 1.0
LABELS = ["solvable", "simple", "self-similar-branch", "self-similar-nonbranch", "finite-other", "other"]


def main():
    with open(FULL) as fh:
        records = json.load(fh)["records"]
    cloud = [r for r in records
             if r["datum_kind"] == "finite_state_automaton"
             and r["k1_v2"] is not None and r["k2_v2_theta05"] is not None]
    auto_records = [r for r in records if r["datum_kind"] == "finite_state_automaton"]
    excluded = [r for r in auto_records
                if r["k1_v2"] is None or r["k2_v2_theta05"] is None]
    max_k1 = max(r["k1_v2"] for r in cloud)
    w1 = 1.0 / max_k1

    groups = defaultdict(list)
    for r in cloud:
        groups[r["structural_label"]].append(r)
    boxes = []
    for label in LABELS:
        pts = groups.get(label, [])
        if not pts:
            continue
        ks1 = [float(r["k1_v2"]) for r in pts]
        ks2 = [float(r["k2_v2_theta05"]) for r in pts]
        boxes.append({
            "label": label, "min_k1": min(ks1), "max_k1": max(ks1),
            "min_k2": min(ks2), "max_k2": max(ks2),
            "centroid_k1": sum(ks1) / len(ks1),
            "centroid_k2": sum(ks2) / len(ks2), "count": len(pts),
        })
    absent = [l for l in LABELS if l not in [b["label"] for b in boxes]]
    bcols = ["label", "min_k1", "max_k1", "min_k2", "max_k2", "centroid_k1", "centroid_k2", "count"]
    with open(os.path.join(OUT, "region_boxes_v2.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=bcols); w.writeheader()
        for b in boxes:
            w.writerow({
                "label": b["label"], "min_k1": "%.10g" % b["min_k1"], "max_k1": "%.10g" % b["max_k1"],
                "min_k2": "%.10f" % b["min_k2"], "max_k2": "%.10f" % b["max_k2"],
                "centroid_k1": "%.10f" % b["centroid_k1"], "centroid_k2": "%.10f" % b["centroid_k2"],
                "count": b["count"],
            })
    with open(os.path.join(OUT, "region_boxes_v2.json"), "w") as fh:
        json.dump({"schema": bcols, "records": boxes, "absent_labels": absent}, fh, indent=1)

    def interval_gap(a0, a1, b0, b1):
        if a1 < b0: return b0 - a1
        if b1 < a0: return a0 - b1
        return 0.0

    sep_rows = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            dx = interval_gap(a["min_k1"], a["max_k1"], b["min_k1"], b["max_k1"])
            dy = interval_gap(a["min_k2"], a["max_k2"], b["min_k2"], b["max_k2"])
            d = math.sqrt(dx * dx + dy * dy)
            overlap = (a["min_k1"] <= b["max_k1"] and b["min_k1"] <= a["max_k1"] and
                       a["min_k2"] <= b["max_k2"] and b["min_k2"] <= a["max_k2"])
            sep_rows.append({"label_a": a["label"], "label_b": b["label"],
                             "min_distance": d, "overlap_flag": overlap})
    scols = ["label_a", "label_b", "min_distance", "overlap_flag"]
    with open(os.path.join(OUT, "region_separation_v2.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=scols); w.writeheader()
        for r in sep_rows:
            w.writerow({"label_a": r["label_a"], "label_b": r["label_b"],
                        "min_distance": "%.10f" % r["min_distance"],
                        "overlap_flag": "true" if r["overlap_flag"] else "false"})
    with open(os.path.join(OUT, "region_separation_v2.json"), "w") as fh:
        json.dump({"schema": scols, "records": sep_rows}, fh, indent=1)

    # fibers
    fib_map = defaultdict(list)
    for r in cloud:
        key = (int(r["k1_v2"]), round(float(r["k2_v2_theta05"]), FIBER_DECIMALS))
        fib_map[key].append(r)
    fibers = []
    for (pk1, pk2), members in sorted(fib_map.items()):
        labels = sorted(set(m["structural_label"] for m in members))
        fibers.append({
            "profile_k1": pk1, "profile_k2": pk2, "fiber_size": len(members),
            "group_ids": sorted(m["group_id"] for m in members),
            "mixed_label_flag": len(labels) > 1,
            "structural_labels": labels,
            "names": sorted(m["name"] for m in members),
        })
    fcols = ["profile_k1", "profile_k2", "fiber_size", "group_ids", "mixed_label_flag"]
    with open(os.path.join(OUT, "fibers_v2.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fcols); w.writeheader()
        for f in fibers:
            w.writerow({"profile_k1": f["profile_k1"],
                        "profile_k2": "%.*f" % (FIBER_DECIMALS, f["profile_k2"]),
                        "fiber_size": f["fiber_size"],
                        "group_ids": json.dumps(f["group_ids"]),
                        "mixed_label_flag": "true" if f["mixed_label_flag"] else "false"})
    with open(os.path.join(OUT, "fibers_v2.json"), "w") as fh:
        json.dump({"schema": fcols, "rounding_precision_decimals": FIBER_DECIMALS,
                   "records": fibers}, fh, indent=1)

    # projection residuals primary + sensitivity variants
    def loo_residuals(records_list, xkey, ykey, w1v, w2v):
        out = []
        n = len(records_list)
        for i, r in enumerate(records_list):
            xr = float(r[xkey]); yr = float(r[ykey])
            best = None
            for j, s in enumerate(records_list):
                if i == j:
                    continue
                dx = xr - float(s[xkey]); dy = yr - float(s[ykey])
                d = math.sqrt(w1v * dx * dx + w2v * dy * dy)
                key = (d, s["group_id"])
                if best is None or key < best[0]:
                    best = (key, s["group_id"])
            if best is None:
                out.append({"group_id": r["group_id"], "residual": None, "nearest_neighbor_id": None,
                            "weights_used": "w1=%.12g;w2=%.12g" % (w1v, w2v)})
            else:
                out.append({"group_id": r["group_id"], "residual": best[0][0],
                            "nearest_neighbor_id": best[1],
                            "weights_used": "w1=%.12g;w2=%.12g" % (w1v, w2v)})
        return out

    resid_primary = loo_residuals(cloud, "k1_v2", "k2_v2_theta05", w1, W2)
    rcols = ["group_id", "residual", "nearest_neighbor_id", "weights_used"]
    with open(os.path.join(OUT, "projection_residuals_v2.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=rcols); w.writeheader()
        for r in resid_primary:
            w.writerow({"group_id": r["group_id"],
                        "residual": ("%.10f" % r["residual"]) if r["residual"] is not None else "",
                        "nearest_neighbor_id": r["nearest_neighbor_id"],
                        "weights_used": "w1=%.12g;w2=%.12g" % (w1, W2)})
    vals = sorted(r["residual"] for r in resid_primary if r["residual"] is not None)
    def pct(vs, p):
        if not vs: return None
        idx = min(len(vs) - 1, int(math.ceil(p * len(vs))) - 1)
        return vs[max(0, idx)]
    resid_summary = {
        "n": len(vals), "median": statistics.median(vals), "mean": statistics.mean(vals),
        "min": min(vals), "p95": pct(vals, 0.95), "p99": pct(vals, 0.99), "max": max(vals),
        "zero_fraction": sum(1 for v in vals if v == 0.0) / len(vals) if vals else None,
        "w1": w1, "w2": W2, "max_k1": max_k1,
    }
    with open(os.path.join(OUT, "projection_residuals_v2.json"), "w") as fh:
        json.dump({"schema": rcols,
                   "weights": {"w1": w1, "w2": W2, "max_k1": max_k1},
                   "summary": resid_summary, "records": resid_primary}, fh, indent=1)

    # sensitivity variants
    variants = [
        ("v2_primary_raw_w1_1max", "k1_v2", "k2_v2_theta05", w1, 1.0),
        ("v2_unit_weights", "k1_v2", "k2_v2_theta05", 1.0, 1.0),
        ("v2_k2_only", "k1_v2", "k2_v2_theta05", 0.0, 1.0),
        ("v2_k1_norm_unit", "k1_norm_v2", "k2_v2_theta05", 1.0, 1.0),
    ]
    sens_rows = []
    for name, xk, yk, wa, wb in variants:
        recs = [r for r in cloud if r[xk] is not None]
        res = loo_residuals(recs, xk, yk, wa, wb)
        vs = sorted(r["residual"] for r in res if r["residual"] is not None)
        sens_rows.append({
            "variant": name, "x": xk, "y": yk, "w1": wa, "w2": wb,
            "n": len(vs), "median": statistics.median(vs), "mean": statistics.mean(vs),
            "p95": pct(vs, 0.95), "max": max(vs),
            "zero_fraction": sum(1 for v in vs if v == 0.0) / len(vs),
        })
    scsv = ["variant", "x", "y", "w1", "w2", "n", "median", "mean", "p95", "max", "zero_fraction"]
    with open(os.path.join(OUT, "projection_sensitivity_v2.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=scsv); w.writeheader()
        for r in sens_rows:
            w.writerow({k: ("%.10g" % r[k] if isinstance(r[k], float) else r[k]) for k in scsv})
    with open(os.path.join(OUT, "projection_sensitivity_v2.json"), "w") as fh:
        json.dump({"schema": scsv, "records": sens_rows}, fh, indent=1)

    # generative parameters v2 (measured profile_changes from v2 data)
    by_label = defaultdict(list)
    for r in cloud:
        by_label[r["structural_label"]].append(r)
    all_by_label = defaultdict(list)
    for r in records:
        if r["datum_kind"] == "finite_state_automaton":
            all_by_label[r["structural_label"]].append(r)
    gp_rows = []

    def recursion_variation(pts):
        per_k1 = defaultdict(set)
        for r in pts:
            per_k1[r["k1_v2"]].add(round(r["k2_v2_theta05"], 8))
        return any(len(v) > 1 for v in per_k1.values())

    for label in LABELS:
        pts = by_label.get(label, [])
        recs = all_by_label.get(label, [])
        if not pts and label != "simple":
            continue
        if label == "simple":
            gp_rows.append({"region": "simple", "parameter_name": "group_order_q",
                            "parameter_range": "no simple records in original atlas cloud (count=0); populated by extrapolation pilots (see extrapolation_pilots)",
                            "profile_changes": "true (pilot: varying simple group order changes k2=1.5/log2|S|)"})
            continue
        k1vals = sorted(set(r["k1_v2"] for r in pts))
        gp_rows.append({"region": label, "parameter_name": "state_count",
                        "parameter_range": "observed minimal-reduced state counts %s (min=%d max=%d n=%d)" % (
                            k1vals, min(k1vals), max(k1vals), len(pts)),
                        "profile_changes": "true (k1_v2 is the state count by definition; k1_v2 takes %d distinct observed values)" % len(k1vals)})
        n_params = len(set((r.get("name"), r["group_id"]) for r in pts))
        gp_rows.append({"region": label, "parameter_name": "recursion_type",
                        "parameter_range": "%d distinct presentation/transducer parameterizations in v2 cloud" % n_params,
                        "profile_changes": "true" if recursion_variation(pts) else "unknown"})
        lvls = sorted(set(r["level_n"] for r in pts if r["level_n"] is not None))
        lv_var = False
        for r in recs:
            vals_n = set(round(s["k2_v2_theta05"], 8) for s in r.get("k2_v2_sequence", []) if s.get("k2_v2_theta05") is not None)
            if len(vals_n) > 1:
                lv_var = True
                break
        gp_rows.append({"region": label, "parameter_name": "level_n",
                        "parameter_range": "observed level_n values %s; %s" % (
                            lvls, "measured k2_v2 variation across atlas levels" if lv_var else "k2_v2 constant across measured atlas levels"),
                        "profile_changes": "true" if lv_var else "false (on measured atlas levels)"})
        gp_rows.append({"region": label, "parameter_name": "branch_subgroup_choice",
                        "parameter_range": "not supplied by atlas schema (K MISSING)",
                        "profile_changes": "unknown"})
        if label == "solvable":
            gp_rows.append({"region": label, "parameter_name": "cocycle_extension_choice",
                            "parameter_range": "not represented in atlas datum",
                            "profile_changes": "unknown"})
    gpcols = ["region", "parameter_name", "parameter_range", "profile_changes"]
    with open(os.path.join(OUT, "generative_parameters_v2.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=gpcols); w.writeheader(); w.writerows(gp_rows)
    with open(os.path.join(OUT, "generative_parameters_v2.json"), "w") as fh:
        json.dump({"schema": gpcols, "records": gp_rows}, fh, indent=1)

    mixed = [f for f in fibers if f["mixed_label_flag"]]
    summary = {
        "script_version": "complexity-profile-framework-v2.0",
        "cloud_rows": len(cloud), "automaton_records": len(auto_records),
        "non_automaton_records": len(records) - len(auto_records),
        "excluded_automaton_rows": [{"group_id": r["group_id"], "name": r["name"]} for r in excluded],
        "distinct_profile_points": len(fibers), "fibers_total": len(fibers),
        "mixed_fiber_count": len(mixed),
        "mixed_fibers": [{"profile_k1": f["profile_k1"], "profile_k2": f["profile_k2"],
                          "fiber_size": f["fiber_size"], "structural_labels": f["structural_labels"],
                          "group_ids": f["group_ids"]} for f in mixed],
        "region_boxes": boxes, "absent_labels": absent,
        "region_separation_min_distance": min((r["min_distance"] for r in sep_rows), default=None),
        "region_separation_overlaps": [{"label_a": r["label_a"], "label_b": r["label_b"]}
                                       for r in sep_rows if r["overlap_flag"]],
        "projection_residuals": resid_summary,
        "projection_sensitivity": sens_rows,
        "k2_theta_nondegenerate_rows": sum(
            1 for r in records
            if r["k2_v2_theta0"] is not None and abs(r["k2_v2_theta0"] - r["k2_v2_theta05"]) > 1e-12),
        "fiber_precision_decimals": FIBER_DECIMALS,
    }
    with open(os.path.join(ROOT, "data", "cloud_summary_v2.json"), "w") as fh:
        json.dump(summary, fh, indent=1)
    print("build_cloud_v2: cloud=%d points=%d fibers=%d mixed=%d min_sep=%s residual_med=%s residual_max=%s theta_nondegenerate=%d" % (
        len(cloud), len(fibers), len(fibers), len(mixed),
        summary["region_separation_min_distance"], resid_summary["median"],
        resid_summary["max"], summary["k2_theta_nondegenerate_rows"]))


if __name__ == "__main__":
    main()
