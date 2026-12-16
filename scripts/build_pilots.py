#!/usr/bin/env python3
"""Generate extrapolation pilots (new automaton groups) and a pilot R(p,d).

Pilot families (all finite-state self-similar data with trivial sections, so
word problem decidable, k3=0):
  * finite simple alternating groups A_n (n>=5), two permutation-generator
    states, degree n, matching the low-k2 / simple stratum;
  * finite groups A_n x C2^k (k=3,4), k states / minimal generator number k,
    degree n+2k, populating low-k2 points at k1>2 in finite-other;
  * cyclic groups C_p, one state, degree p, populating k1=1 / solvable.

Profiles use the v2 definitions.  The pilot realization operator selects the
pilot with matching k1 closest in k2 to a target profile grid.

Outputs:
  output/extrapolation_pilots.{csv,json}
  output/realization_operator_pilot.{csv,json}
  output/region_boxes_extended_v2.{csv,json},
  output/region_separation_extended_v2.{csv,json},
  output/fibers_extended_v2.{csv,json}
  data/pilots_full.json, data/cloud_summary_extended_v2.json
"""
import csv
import json
import math
import os
import subprocess
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")
FIBER_DECIMALS = 6


def perm_from_cycles(n, cycles):
    p = list(range(n))
    for cyc in cycles:
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            p[a] = b
    return p


def alt_gens(m):
    a = perm_from_cycles(m, [[0, 1, 2]])
    if m % 2 == 0:
        long_perm = perm_from_cycles(m, [list(range(m))])
        swap = perm_from_cycles(m, [[0, 1]])
        b = [long_perm[swap[i]] for i in range(m)]
    else:
        b = perm_from_cycles(m, [list(range(m))])
    return a, b


def perm_to_cycles(p):
    n = len(p)
    seen = [False] * n
    parts = []
    for i in range(n):
        if seen[i]:
            continue
        cyc = []
        j = i
        while not seen[j]:
            seen[j] = True
            cyc.append(j + 1)
            j = p[j]
        if len(cyc) > 1:
            parts.append("(" + ",".join(str(x) for x in cyc) + ")")
    return "".join(parts) if parts else "()"


def compose_disjoint(n_first, perm_first, n_total, swaps):
    img = list(range(n_total))
    for i in range(n_first):
        img[i] = perm_first[i]
    for pair in swaps:
        i0 = n_first + 2 * pair
        i1 = i0 + 1
        img[i0], img[i1] = i1, i0
    return img


def log2_factorial(n):
    return math.lgamma(n + 1) / math.log(2.0)


def main():
    with open(os.path.join(DATA, "profiles_v2_full.json")) as fh:
        v2 = json.load(fh)["records"]
    seed_cloud = [r for r in v2 if r["datum_kind"] == "finite_state_automaton"
                  and r["k1_v2"] is not None and r["k2_v2_theta05"] is not None]
    seed_points = set((int(r["k1_v2"]), round(float(r["k2_v2_theta05"]), FIBER_DECIMALS))
                      for r in seed_cloud)

    pilots = []
    # ---- simple alternating groups A_n, n = 5..30 ----
    for n in [5, 6, 7, 8, 9, 10, 12, 14, 16, 18, 20, 25, 30]:
        a, b = alt_gens(n)
        L = log2_factorial(n) - 1.0
        k2_0 = 1.0 / L
        k2_05 = 1.5 / L
        k2_1 = 2.0 / L
        order_text = str(math.factorial(n) // 2)
        pilots.append({
            "name": "pilot_A%d" % n,
            "family": "simple_alternating_trivial_sections",
            "construction": "A_%d as trivial-section Mealy automaton: 2 generator states with root permutation generators a,b of A_%d and identity sections" % (n, n),
            "degree": n,
            "states_k1_v2": 2,
            "root_permutations": [perm_to_cycles(a), perm_to_cycles(b)],
            "sections": "identity word for every letter of every generator state",
            "order_text": order_text,
            "group_order_log2": L,
            "normal_chain_factors": ["A_%d" % n],
            "factor_lengths": [2.0],
            "k1_v2": 2,
            "k1_norm_v2": 2.0 / L,
            "k2_v2_theta0": k2_0,
            "k2_v2_theta05": k2_05,
            "k2_v2_theta1": k2_1,
            "k3_level": 0,
            "k3": 0.0,
            "structural_label": "simple",
            "level_n": 4,
            "notes": "finite simple A_%d; trivial sections => level quotient is isomorphic to A_%d at every level; normal maximal chain A_%d > 1; factor length l(A_%d)=d(A_%d)=2" % (n, n, n, n, n),
        })

    # ---- A_n x C_2^k, k=3,4 ----
    for k in [3, 4]:
        for n in [5, 6, 8, 10, 12, 16, 20, 25, 30]:
            a, b = alt_gens(n)
            gens = []
            for s in range(k):
                if s == 0:
                    pf = a
                elif s == 1:
                    pf = b
                else:
                    pf = list(range(n))
                swaps = [s]  # C2^k basis vector e_{s+1}
                gens.append(compose_disjoint(n, pf, n + 2 * k, swaps))
            L = log2_factorial(n) - 1.0 + k
            k2_0 = (k + 1.0) / L
            k2_05 = (k + 1.5) / L
            k2_1 = (k + 2.0) / L
            order_text = str((math.factorial(n) // 2) * (2 ** k))
            pilots.append({
                "name": "pilot_A%d_x_C2^%d" % (n, k),
                "family": "finite_direct_product_trivial_sections",
                "construction": "A_%d x C_2^%d as trivial-section Mealy automaton: %d generator states on disjoint union of %d-point A_%d action and 2*%d points carrying the %d disjoint transpositions" % (n, k, k, n, n, k, k),
                "degree": n + 2 * k,
                "states_k1_v2": k,
                "root_permutations": [perm_to_cycles(p) for p in gens],
                "sections": "identity word for every letter of every generator state",
                "order_text": order_text,
                "group_order_log2": L,
                "normal_chain_factors": ["C_2"] * k + ["A_%d" % n],
                "factor_lengths": [1.0] * k + [2.0],
                "k1_v2": k,
                "k1_norm_v2": k / L,
                "k2_v2_theta0": k2_0,
                "k2_v2_theta05": k2_05,
                "k2_v2_theta1": k2_1,
                "k3_level": 0,
                "k3": 0.0,
                "structural_label": "finite-other",
                "level_n": 4,
                "notes": "finite non-solvable non-simple group; minimal generator number d(G)=%d; normal maximal chain factors C_2^%d and A_%d; l(C_2)=1, l(A_%d)=2" % (k, k, n, n),
            })

    # ---- cyclic C_p, one state ----
    for p in [5, 7, 11, 17, 31, 101, 1009, 10007]:
        cyc = list(range(p))
        perm = {i: (i + 1) % p for i in range(p)}
        L = math.log2(p)
        k2_0 = 1.0 / L
        k2_05 = 0.5 + 0.5 / L
        k2_1 = 1.0
        pilots.append({
            "name": "pilot_C%d" % p,
            "family": "cyclic_trivial_sections",
            "construction": "C_%d as 1-state trivial-section Mealy automaton: root permutation a %d-cycle on %d letters" % (p, p, p),
            "degree": p,
            "states_k1_v2": 1,
            "root_permutations": ["(" + ",".join(str(x) for x in range(1, p + 1)) + ")"],
            "sections": "identity word",
            "order_text": str(p),
            "group_order_log2": L,
            "normal_chain_factors": ["C_%d" % p],
            "factor_lengths": [L],
            "k1_v2": 1,
            "k1_norm_v2": 1.0 / L,
            "k2_v2_theta0": k2_0,
            "k2_v2_theta05": k2_05,
            "k2_v2_theta1": k2_1,
            "k3_level": 0,
            "k3": 0.0,
            "structural_label": "solvable",
            "level_n": 4,
            "notes": "finite abelian/cyclic solvable; normal chain C_p > 1; factor length l(C_p)=log2 p; k1_v2=1",
        })

    for i, p in enumerate(pilots, 1):
        p["pilot_id"] = "P%03d" % i
        pt = (int(p["k1_v2"]), round(float(p["k2_v2_theta05"]), FIBER_DECIMALS))
        p["profile_point_v2"] = list(pt)
        p["in_seed_set"] = pt in seed_points
        p["seed_match_count"] = sum(
            1 for r in seed_cloud if int(r["k1_v2"]) == pt[0] and
            round(float(r["k2_v2_theta05"]), FIBER_DECIMALS) == pt[1])

    # GAP verification of generated permutation group orders and minimal generators
    # (bounded to groups up to degree 20 for speed; large factorial orders are
    # the standard mathematical orders A_n = n!/2 and product formula).
    verify_lines = [
        'LoadPackage("fr");;',
        'LoadPackage("geometry_cohomology_gap");;',
        'out := OutputTextFile("%s", false);;' % os.path.join(DATA, "pilot_generator_verification.tsv"),
        'Check := function(name, gens, expected_order, expected_k1)',
        '  local G, ok, d;',
        '  G := Group(gens);',
        '  d := Length(MinimalGeneratingSet(G));',
        '  WriteAll(out, Concatenation(name, "\\t", String(Size(G)), "\\t", String(expected_order),',
        '    "\\t", String(d), "\\t", String(expected_k1), "\\n"));',
        'end;;',
    ]
    verify_targets = []
    for p in pilots:
        if p["degree"] > 20:
            continue
        # embed cycle strings as GAP perms; compose disjoint perms already in cycle notation
        perms = p["root_permutations"]
        gap_perms = "[" + ",".join(perms) + "]"
        verify_lines.append('Check("%s", %s, %s, %d);;' % (
            p["name"], gap_perms, p["order_text"], p["states_k1_v2"]))
        verify_targets.append(p["name"])
    verify_lines.append('CloseStream(out);')
    verify_lines.append('QUIT;')
    vscript = os.path.join(DATA, "generated_pilot_verify.g")
    with open(vscript, "w") as fh:
        fh.write("\n".join(verify_lines))
    try:
        vproc = subprocess.run(["gap", "-q", "-b", vscript], capture_output=True, text=True, timeout=180)
        vexit = vproc.returncode
    except Exception as e:
        vexit = "error:%s" % e
    vrows = []
    vpath = os.path.join(DATA, "pilot_generator_verification.tsv")
    if os.path.exists(vpath):
        with open(vpath) as fh:
            for line in fh:
                parts = line.rstrip("\n").split("\t")
                if len(parts) == 5:
                    vrows.append({"name": parts[0], "size_gap": parts[1],
                                  "size_expected": parts[2], "mingen_gap": int(parts[3]),
                                  "k1_expected": int(parts[4]),
                                  "order_ok": parts[1] == parts[2],
                                  "mingen_ok": int(parts[3]) == int(parts[4])})
    with open(os.path.join(DATA, "pilot_generator_verification.json"), "w") as fh:
        json.dump({"gap_exit": vexit, "checked_degree_le_20": verify_targets, "rows": vrows}, fh, indent=1)

    # write pilots
    pcols = ["pilot_id", "name", "family", "construction", "degree", "states_k1_v2",
             "order_text", "group_order_log2", "k1_v2", "k1_norm_v2",
             "k2_v2_theta0", "k2_v2_theta05", "k2_v2_theta1",
             "k3_level", "k3", "structural_label", "level_n", "in_seed_set", "notes"]
    with open(os.path.join(OUT, "extrapolation_pilots.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=pcols, extrasaction="ignore")
        w.writeheader()
        for p in pilots:
            w.writerow(p)
    with open(os.path.join(OUT, "extrapolation_pilots.json"), "w") as fh:
        json.dump({
            "schema": pcols,
            "note": "newly generated extrapolation pilot groups (not original atlas records); trivial-section finite-state automata; no changes to existing atlas records",
            "records": pilots,
        }, fh, indent=1)
    with open(os.path.join(DATA, "pilots_full.json"), "w") as fh:
        json.dump({"records": pilots}, fh, indent=1)

    # ---- pilot realization operator R(p,d) ----
    targets = []
    for k23 in [0.02, 0.03, 0.05, 0.08, 0.12, 0.18, 0.25]:
        targets.append((2, k23))
    for k23 in [0.05, 0.10, 0.15, 0.20, 0.30, 0.40]:
        targets.append((3, k23))
    for k23 in [0.05, 0.10, 0.20, 0.30, 0.40, 0.50]:
        targets.append((4, k23))
    for k23 in [0.55, 0.60, 0.65, 0.70]:
        targets.append((1, k23))
    rp_rows = []
    for (tk1, tk2) in targets:
        cands = [p for p in pilots if int(p["k1_v2"]) == tk1]
        if not cands:
            continue
        best = min(cands, key=lambda p: (abs(float(p["k2_v2_theta05"]) - tk2), p["name"]))
        resid = abs(float(best["k2_v2_theta05"]) - tk2)
        rp_rows.append({
            "target_k1": tk1, "target_k2_theta05": tk2,
            "chosen_pilot_id": best["pilot_id"], "chosen_group": best["name"],
            "datum_construction": best["construction"],
            "datum_degree": best["degree"], "datum_states": best["states_k1_v2"],
            "actual_k1": best["k1_v2"], "actual_k2_theta05": best["k2_v2_theta05"],
            "abs_k2_residual": resid,
            "profile_preserved_tol_0.01": resid <= 0.01,
            "in_seed_set": best["in_seed_set"],
            "defined_on_region_grid": True,
            "image_outside_seed": not best["in_seed_set"],
        })
    rpcols = ["target_k1", "target_k2_theta05", "chosen_pilot_id", "chosen_group",
              "datum_construction", "datum_degree", "datum_states",
              "actual_k1", "actual_k2_theta05", "abs_k2_residual",
              "profile_preserved_tol_0.01", "in_seed_set",
              "defined_on_region_grid", "image_outside_seed"]
    with open(os.path.join(OUT, "realization_operator_pilot.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=rpcols); w.writeheader(); w.writerows(rp_rows)
    with open(os.path.join(OUT, "realization_operator_pilot.json"), "w") as fh:
        json.dump({
            "schema": rpcols,
            "note": "pilot realization operator R(p,d) over finite trivial-section automata; selects pilot with matching k1 closest k2 to target; not the full operator",
            "records": rp_rows,
            "summary": {
                "targets": len(rp_rows),
                "profile_preserved_within_0.01": sum(1 for r in rp_rows if r["profile_preserved_tol_0.01"]),
                "outside_seed_set": sum(1 for r in rp_rows if r["image_outside_seed"]),
                "median_abs_residual": sorted(r["abs_k2_residual"] for r in rp_rows)[len(rp_rows) // 2] if rp_rows else None,
            },
        }, fh, indent=1)

    # ---- extended cloud with pilots ----
    ext_cloud = []
    for r in seed_cloud:
        ext_cloud.append({
            "group_id": str(r["group_id"]), "name": r["name"],
            "k1_v2": int(r["k1_v2"]),
            "k2_v2_theta05": float(r["k2_v2_theta05"]),
            "structural_label": r["structural_label"],
            "source": "atlas",
        })
    for p in pilots:
        ext_cloud.append({
            "group_id": p["pilot_id"], "name": p["name"],
            "k1_v2": int(p["k1_v2"]),
            "k2_v2_theta05": float(p["k2_v2_theta05"]),
            "structural_label": p["structural_label"],
            "source": "pilot",
        })
    LABELS = ["solvable", "simple", "self-similar-branch", "self-similar-nonbranch", "finite-other", "other"]
    by_label = defaultdict(list)
    for r in ext_cloud:
        by_label[r["structural_label"]].append(r)
    boxes = []
    for label in LABELS:
        pts = by_label.get(label, [])
        if not pts:
            continue
        ks1 = [float(r["k1_v2"]) for r in pts]
        ks2 = [float(r["k2_v2_theta05"]) for r in pts]
        boxes.append({"label": label, "min_k1": min(ks1), "max_k1": max(ks1),
                      "min_k2": min(ks2), "max_k2": max(ks2),
                      "centroid_k1": sum(ks1) / len(ks1), "centroid_k2": sum(ks2) / len(ks2),
                      "count": len(pts)})
    bcols = ["label", "min_k1", "max_k1", "min_k2", "max_k2", "centroid_k1", "centroid_k2", "count"]
    with open(os.path.join(OUT, "region_boxes_extended_v2.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=bcols); w.writeheader()
        for b in boxes:
            w.writerow({"label": b["label"], "min_k1": "%.10g" % b["min_k1"],
                        "max_k1": "%.10g" % b["max_k1"], "min_k2": "%.10f" % b["min_k2"],
                        "max_k2": "%.10f" % b["max_k2"],
                        "centroid_k1": "%.10f" % b["centroid_k1"],
                        "centroid_k2": "%.10f" % b["centroid_k2"], "count": b["count"]})
    with open(os.path.join(OUT, "region_boxes_extended_v2.json"), "w") as fh:
        json.dump({"schema": bcols, "records": boxes}, fh, indent=1)

    def igap(a0, a1, b0, b1):
        if a1 < b0: return b0 - a1
        if b1 < a0: return a0 - b1
        return 0.0
    sep = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            dx = igap(a["min_k1"], a["max_k1"], b["min_k1"], b["max_k1"])
            dy = igap(a["min_k2"], a["max_k2"], b["min_k2"], b["max_k2"])
            ov = (a["min_k1"] <= b["max_k1"] and b["min_k1"] <= a["max_k1"] and
                  a["min_k2"] <= b["max_k2"] and b["min_k2"] <= a["max_k2"])
            sep.append({"label_a": a["label"], "label_b": b["label"],
                        "min_distance": math.sqrt(dx * dx + dy * dy), "overlap_flag": ov})
    scols = ["label_a", "label_b", "min_distance", "overlap_flag"]
    with open(os.path.join(OUT, "region_separation_extended_v2.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=scols); w.writeheader()
        for r in sep:
            w.writerow({"label_a": r["label_a"], "label_b": r["label_b"],
                        "min_distance": "%.10f" % r["min_distance"],
                        "overlap_flag": "true" if r["overlap_flag"] else "false"})
    with open(os.path.join(OUT, "region_separation_extended_v2.json"), "w") as fh:
        json.dump({"schema": scols, "records": sep}, fh, indent=1)

    fib_map = defaultdict(list)
    for r in ext_cloud:
        key = (r["k1_v2"], round(r["k2_v2_theta05"], FIBER_DECIMALS))
        fib_map[key].append(r)
    fibers_ext = []
    for (pk1, pk2), members in sorted(fib_map.items()):
        labels = sorted(set(m["structural_label"] for m in members))
        fibers_ext.append({"profile_k1": pk1, "profile_k2": pk2,
                           "fiber_size": len(members),
                           "group_ids": sorted(m["group_id"] for m in members),
                           "mixed_label_flag": len(labels) > 1,
                           "structural_labels": labels})
    fcols = ["profile_k1", "profile_k2", "fiber_size", "group_ids", "mixed_label_flag"]
    with open(os.path.join(OUT, "fibers_extended_v2.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fcols); w.writeheader()
        for f in fibers_ext:
            w.writerow({"profile_k1": f["profile_k1"],
                        "profile_k2": "%.*f" % (FIBER_DECIMALS, f["profile_k2"]),
                        "fiber_size": f["fiber_size"],
                        "group_ids": json.dumps(f["group_ids"]),
                        "mixed_label_flag": "true" if f["mixed_label_flag"] else "false"})
    with open(os.path.join(OUT, "fibers_extended_v2.json"), "w") as fh:
        json.dump({"schema": fcols, "rounding_precision_decimals": FIBER_DECIMALS,
                   "records": fibers_ext}, fh, indent=1)

    mixed_ext = [f for f in fibers_ext if f["mixed_label_flag"]]
    summary = {
        "pilot_count": len(pilots),
        "pilots_in_seed_set": sum(1 for p in pilots if p["in_seed_set"]),
        "pilot_structural_counts": {l: sum(1 for p in pilots if p["structural_label"] == l) for l in LABELS},
        "pilot_k1_values": sorted(set(int(p["k1_v2"]) for p in pilots)),
        "pilot_k2_theta05_min": min(float(p["k2_v2_theta05"]) for p in pilots),
        "pilot_k2_theta05_max": max(float(p["k2_v2_theta05"]) for p in pilots),
        "extended_cloud_rows": len(ext_cloud),
        "extended_distinct_points": len(fibers_ext),
        "extended_mixed_fibers": len(mixed_ext),
        "extended_mixed_fiber_list": [{"profile_k1": f["profile_k1"], "profile_k2": f["profile_k2"],
                                       "fiber_size": f["fiber_size"],
                                       "structural_labels": f["structural_labels"]} for f in mixed_ext],
        "extended_region_boxes": boxes,
        "extended_region_overlaps": [r for r in sep if r["overlap_flag"]],
        "extended_min_box_distance": min((r["min_distance"] for r in sep), default=None),
        "realization_pilot_summary": {
            "targets": len(rp_rows),
            "profile_preserved_within_0.01": sum(1 for r in rp_rows if r["profile_preserved_tol_0.01"]),
            "outside_seed_set": sum(1 for r in rp_rows if r["image_outside_seed"]),
            "median_abs_residual": sorted(r["abs_k2_residual"] for r in rp_rows)[len(rp_rows) // 2] if rp_rows else None,
        },
        "gap_verification": {"checked": len(vrows),
                             "order_ok": sum(1 for r in vrows if r["order_ok"]),
                             "mingen_ok": sum(1 for r in vrows if r["mingen_ok"])},
    }
    with open(os.path.join(DATA, "cloud_summary_extended_v2.json"), "w") as fh:
        json.dump(summary, fh, indent=1)

    print("build_pilots: pilots=%d (in_seed=%d) k1=%s k2_v2=[%.4f,%.4f]; extended rows=%d points=%d mixed=%d; R pilot %d/%d within0.01, %d outside seed; GAP verify order_ok=%d/%d mingen_ok=%d/%d" % (
        len(pilots), summary["pilots_in_seed_set"], summary["pilot_k1_values"],
        summary["pilot_k2_theta05_min"], summary["pilot_k2_theta05_max"],
        len(ext_cloud), len(fibers_ext), len(mixed_ext),
        summary["realization_pilot_summary"]["profile_preserved_within_0.01"],
        summary["realization_pilot_summary"]["targets"],
        summary["realization_pilot_summary"]["outside_seed_set"],
        summary["gap_verification"]["order_ok"], summary["gap_verification"]["checked"],
        summary["gap_verification"]["mingen_ok"], summary["gap_verification"]["checked"]))


if __name__ == "__main__":
    main()
