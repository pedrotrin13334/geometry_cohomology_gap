#!/usr/bin/env python3
"""Build the effective complexity-profile cloud outputs.

Reads data/profiles_full.json and writes:
  output/region_boxes.{csv,json}
  output/region_separation.{csv,json}
  output/fibers.{csv,json}
  output/projection_residuals.{csv,json}
  output/generative_parameters.{csv,json}
  data/cloud_summary.json
"""
import csv
import json
import math
import os
import statistics
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FULL = os.path.join(ROOT, "data", "profiles_full.json")
OUT = os.path.join(ROOT, "output")
FIBER_DECIMALS = 6
W2 = 1.0
SCRIPT_VERSION = "complexity-profile-framework-1.0"
LABELS = ["solvable", "simple", "self-similar-branch", "self-similar-nonbranch", "finite-other", "other"]


def compute_boxes(cloud):
    groups = defaultdict(list)
    for r in cloud:
        groups[r["structural_label"]].append(r)
    boxes = []
    for label in LABELS:
        pts = groups.get(label, [])
        if not pts:
            continue
        ks1 = [float(r["k1"]) for r in pts]
        ks2 = [float(r["k2_theta05"]) for r in pts]
        boxes.append({
            "label": label,
            "min_k1": min(ks1),
            "max_k1": max(ks1),
            "min_k2": min(ks2),
            "max_k2": max(ks2),
            "centroid_k1": sum(ks1) / len(ks1),
            "centroid_k2": sum(ks2) / len(ks2),
            "count": len(pts),
        })
    return boxes, groups


def interval_gap(a0, a1, b0, b1):
    if a1 < b0:
        return b0 - a1
    if b1 < a0:
        return a0 - b1
    return 0.0


def main():
    with open(FULL) as fh:
        data = json.load(fh)
    records = data["records"]
    cloud = [r for r in records
             if r["datum_kind"] == "finite_state_automaton"
             and r["k1"] is not None and r["k2_theta05"] is not None]
    automaton_records = [r for r in records if r["datum_kind"] == "finite_state_automaton"]
    excluded_automaton = [r for r in automaton_records
                          if r["k1"] is None or r["k2_theta05"] is None]
    max_k1 = max(r["k1"] for r in cloud)
    w1 = 1.0 / max_k1

    boxes, groups = compute_boxes(cloud)
    box_by_label = {b["label"]: b for b in boxes}
    present_labels = [b["label"] for b in boxes]
    absent_labels = [l for l in LABELS if l not in present_labels]

    # region boxes csv/json
    bcols = ["label", "min_k1", "max_k1", "min_k2", "max_k2", "centroid_k1", "centroid_k2", "count"]
    with open(os.path.join(OUT, "region_boxes.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=bcols)
        w.writeheader()
        for b in boxes:
            w.writerow({
                "label": b["label"], "min_k1": "%.10g" % b["min_k1"], "max_k1": "%.10g" % b["max_k1"],
                "min_k2": "%.10f" % b["min_k2"], "max_k2": "%.10f" % b["max_k2"],
                "centroid_k1": "%.10f" % b["centroid_k1"], "centroid_k2": "%.10f" % b["centroid_k2"],
                "count": b["count"],
            })
    with open(os.path.join(OUT, "region_boxes.json"), "w") as fh:
        json.dump({"schema": bcols, "records": boxes, "absent_labels": absent_labels}, fh, indent=1)

    # region separation
    sep_rows = []
    overlap_groups = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a = boxes[i]; b = boxes[j]
            dx = interval_gap(a["min_k1"], a["max_k1"], b["min_k1"], b["max_k1"])
            dy = interval_gap(a["min_k2"], a["max_k2"], b["min_k2"], b["max_k2"])
            d = math.sqrt(dx * dx + dy * dy)
            dw = math.sqrt(w1 * dx * dx + W2 * dy * dy)
            overlap = (a["min_k1"] <= b["max_k1"] and b["min_k1"] <= a["max_k1"] and
                       a["min_k2"] <= b["max_k2"] and b["min_k2"] <= a["max_k2"])
            sep_rows.append({
                "label_a": a["label"], "label_b": b["label"],
                "min_distance": d, "overlap_flag": overlap,
                "weighted_min_distance": dw,
            })
            if overlap:
                # groups from each label whose point also lies in the other label's box
                ib1 = (max(a["min_k1"], b["min_k1"]), min(a["max_k1"], b["max_k1"]))
                ib2 = (max(a["min_k2"], b["min_k2"]), min(a["max_k2"], b["max_k2"]))
                coll = []
                for r in cloud:
                    if (ib1[0] <= r["k1"] <= ib1[1] and ib2[0] <= r["k2_theta05"] <= ib2[1]):
                        coll.append({"group_id": r["group_id"], "name": r["name"],
                                     "structural_label": r["structural_label"],
                                     "k1": r["k1"], "k2_theta05": r["k2_theta05"]})
                overlap_groups.append({
                    "label_a": a["label"], "label_b": b["label"],
                    "intersection_k1": list(ib1), "intersection_k2": list(ib2),
                    "groups_in_intersection": coll,
                })
    scols = ["label_a", "label_b", "min_distance", "overlap_flag"]
    with open(os.path.join(OUT, "region_separation.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=scols)
        w.writeheader()
        for r in sep_rows:
            w.writerow({
                "label_a": r["label_a"], "label_b": r["label_b"],
                "min_distance": "%.10f" % r["min_distance"],
                "overlap_flag": "true" if r["overlap_flag"] else "false",
            })
    with open(os.path.join(OUT, "region_separation.json"), "w") as fh:
        json.dump({
            "schema": scols,
            "metric": "Euclidean distance between axis-aligned bounding boxes in raw (k1, k2_theta05) coordinates; weighted_min_distance adds d_w with w1=1/max_k1, w2=1 for reference",
            "records": sep_rows,
            "overlaps": overlap_groups,
        }, fh, indent=1)

    # fibers
    fib_map = defaultdict(list)
    for r in cloud:
        key = (int(r["k1"]), round(float(r["k2_theta05"]), FIBER_DECIMALS))
        fib_map[key].append(r)
    fibers = []
    for (pk1, pk2), members in sorted(fib_map.items()):
        labels = sorted(set(m["structural_label"] for m in members))
        mixed = len(labels) > 1
        fibers.append({
            "profile_k1": pk1,
            "profile_k2": pk2,
            "fiber_size": len(members),
            "group_ids": sorted(m["group_id"] for m in members),
            "mixed_label_flag": mixed,
            "structural_labels": labels,
            "names": sorted(m["name"] for m in members),
        })
    fcols = ["profile_k1", "profile_k2", "fiber_size", "group_ids", "mixed_label_flag"]
    with open(os.path.join(OUT, "fibers.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fcols)
        w.writeheader()
        for f in fibers:
            w.writerow({
                "profile_k1": f["profile_k1"],
                "profile_k2": "%.*f" % (FIBER_DECIMALS, f["profile_k2"]),
                "fiber_size": f["fiber_size"],
                "group_ids": json.dumps(f["group_ids"]),
                "mixed_label_flag": "true" if f["mixed_label_flag"] else "false",
            })
    with open(os.path.join(OUT, "fibers.json"), "w") as fh:
        json.dump({
            "schema": fcols,
            "rounding_precision_decimals": FIBER_DECIMALS,
            "records": fibers,
        }, fh, indent=1)

    # projection residuals (leave-one-out nearest neighbour under d_w)
    resid = []
    n = len(cloud)
    for i, r in enumerate(cloud):
        best = None
        for j, s in enumerate(cloud):
            if i == j:
                continue
            d = math.sqrt(w1 * (r["k1"] - s["k1"]) ** 2 +
                          W2 * (r["k2_theta05"] - s["k2_theta05"]) ** 2)
            key = (d, s["group_id"])
            if best is None or key < best[0]:
                best = (key, s["group_id"])
        if best is not None:
            dval, nid = best[0][0], best[1]
        else:
            dval, nid = None, None
        resid.append({
            "group_id": r["group_id"],
            "residual": dval,
            "nearest_neighbor_id": nid,
            "weights_used": "w1=%.12g;w2=%.12g" % (w1, W2),
        })
    rcols = ["group_id", "residual", "nearest_neighbor_id", "weights_used"]
    with open(os.path.join(OUT, "projection_residuals.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=rcols)
        w.writeheader()
        for r in resid:
            w.writerow({
                "group_id": r["group_id"],
                "residual": "%.10f" % r["residual"],
                "nearest_neighbor_id": r["nearest_neighbor_id"],
                "weights_used": r["weights_used"],
            })
    vals = [r["residual"] for r in resid if r["residual"] is not None]
    resid_summary = {
        "n": len(vals),
        "median": statistics.median(vals) if vals else None,
        "mean": statistics.mean(vals) if vals else None,
        "max": max(vals) if vals else None,
        "min": min(vals) if vals else None,
        "w1": w1,
        "w2": W2,
        "max_k1": max_k1,
    }
    with open(os.path.join(OUT, "projection_residuals.json"), "w") as fh:
        json.dump({
            "schema": rcols,
            "weights": {"w1": w1, "w2": W2, "max_k1": max_k1,
                        "definition": "d_w((a,b),(a',b')) = sqrt(w1*(a-a')^2 + w2*(b-b')^2)"},
            "summary": resid_summary,
            "records": resid,
        }, fh, indent=1)

    # generative parameter seed table
    by_label_ids = defaultdict(list)
    for r in cloud:
        by_label_ids[r["structural_label"]].append(r)
    all_by_label = defaultdict(list)
    for r in records:
        all_by_label[r["structural_label"]].append(r)
    gp_rows = []

    def recursion_variation(pts):
        per_k1 = defaultdict(set)
        for r in pts:
            per_k1[r["k1"]].add(round(r["k2_theta05"], 8))
        return any(len(v) > 1 for v in per_k1.values()) or len(set(r["k1"] for r in pts)) > 1

    def level_variation(recs):
        varying = False
        checked = False
        for rec in recs:
            vals = set()
            for s in rec.get("k2_sequence", []):
                if s.get("k2_theta05") is not None:
                    vals.add(round(s["k2_theta05"], 8))
            if vals:
                checked = True
                if len(vals) > 1:
                    varying = True
        return varying, checked

    for label in LABELS:
        pts = by_label_ids.get(label, [])
        allrecs = all_by_label.get(label, [])
        if not pts and label != "simple":
            continue
        if label == "simple":
            gp_rows.append({"region": "simple", "parameter_name": "field_size_q",
                            "parameter_range": "no simple/Lie-type records in the atlas cloud (count=0); not available",
                            "profile_changes": "unknown"})
            continue
        k1vals = sorted(set(r["k1"] for r in pts))
        gp_rows.append({
            "region": label,
            "parameter_name": "state_count",
            "parameter_range": "observed k1 in {0}: {1}".format(k1vals, "min=%d,max=%d,count=%d" % (min(k1vals), max(k1vals), len(pts))),
            "profile_changes": "true",
        })
        # recursion type
        n_rec_types = len(set((r.get("family"), r.get("params")) for r in pts))
        gp_rows.append({
            "region": label,
            "parameter_name": "recursion_type",
            "parameter_range": "%d distinct presentation/transducer parameterizations in atlas cloud (Mealy transition/output tables; finite-state)" % n_rec_types,
            "profile_changes": "true" if recursion_variation(pts) else "unknown",
        })
        # level n
        lvls = sorted(set(r["level_n"] for r in pts if r["level_n"] is not None))
        lv_var, checked = level_variation(allrecs)
        gp_rows.append({
            "region": label,
            "parameter_name": "level_n",
            "parameter_range": "observed level_n values %s; %s" % (
                lvls, ("level-sequence variation observed" if lv_var else
                       ("observed constant k2 across atlas levels" if checked else "no numeric k2 levels"))),
            "profile_changes": "true" if lv_var else ("false" if checked else "unknown"),
        })
        gp_rows.append({
            "region": label,
            "parameter_name": "branch_subgroup_choice",
            "parameter_range": "not supplied by atlas schema (K MISSING; branch_depth/extension_index null)",
            "profile_changes": "unknown",
        })
        if label == "solvable":
            gp_rows.append({
                "region": label,
                "parameter_name": "cocycle_extension_choice",
                "parameter_range": "not represented in the atlas datum (no cocycle/extension parameter stored)",
                "profile_changes": "unknown",
            })

    gpcols = ["region", "parameter_name", "parameter_range", "profile_changes"]
    with open(os.path.join(OUT, "generative_parameters.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=gpcols)
        w.writeheader()
        w.writerows(gp_rows)
    with open(os.path.join(OUT, "generative_parameters.json"), "w") as fh:
        json.dump({"schema": gpcols, "records": gp_rows,
                   "note": "seed table only; no new groups generated in this task"}, fh, indent=1)

    mixed_fibers = [f for f in fibers if f["mixed_label_flag"]]
    summary = {
        "cloud_rows": len(cloud),
        "automaton_records": len(automaton_records),
        "non_automaton_records": len(records) - len(automaton_records),
        "excluded_automaton_rows": [
            {"group_id": r["group_id"], "name": r["name"],
             "reason": "AMBIGUOUS: trivial quotient order 1 at all atlas levels; k2 normalization undefined" if r["k2_theta05"] is None else "missing k1"}
            for r in excluded_automaton
        ],
        "distinct_profile_points": len(fibers),
        "fibers_total": len(fibers),
        "mixed_fiber_count": len(mixed_fibers),
        "mixed_fibers": [
            {"profile_k1": f["profile_k1"], "profile_k2": f["profile_k2"],
             "fiber_size": f["fiber_size"], "structural_labels": f["structural_labels"],
             "group_ids": f["group_ids"]}
            for f in mixed_fibers
        ],
        "region_boxes": boxes,
        "absent_labels": absent_labels,
        "region_separation_min_distance": min((r["min_distance"] for r in sep_rows), default=None),
        "region_separation_overlaps": [
            {"label_a": r["label_a"], "label_b": r["label_b"],
             "min_distance": r["min_distance"]} for r in sep_rows if r["overlap_flag"]],
        "region_overlaps_detail": overlap_groups,
        "projection_residuals": resid_summary,
        "fiber_precision_decimals": FIBER_DECIMALS,
        "generative_parameters_rows": len(gp_rows),
    }
    with open(os.path.join(ROOT, "data", "cloud_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1)
    print("build_cloud: cloud=%d distinct_points=%d fibers=%d mixed=%d min_sep=%s residual_median=%s residual_max=%s" % (
        len(cloud), len(fibers), len(fibers), len(mixed_fibers),
        summary["region_separation_min_distance"],
        resid_summary["median"], resid_summary["max"]))


if __name__ == "__main__":
    main()
