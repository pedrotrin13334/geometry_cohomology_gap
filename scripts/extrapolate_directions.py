#!/usr/bin/env python3
"""Direction extrapolation experiments in the v2 effective profile space.

Two chart directions are tested:
  A. simple-alternating chart, k1=2 fixed, k2^1/2=1.5/log2(n!/2):
     p1 = A_8, p2 = A_10, target p3 = p2 + (p2-p1);
     realize p3 with the datum family A_n (new state/degree choices allowed).
  B. finite-other direct-product chart A_n x C2^k at n=12:
     p1 = (k=3, n=12), p2 = (k=4, n=12), target p3 = p2 + (p2-p1) (k1=5);
     realize p3 with datum family A_n x C2^5 (new k=5 family).

The realization operator R(p,d) picks the datum parameters (n, k) in the
requested family minimizing |k2 - p.k2|, constructs the explicit
trivial-section Mealy automaton datum, verifies profile preservation, and
checks non-seed / non-pilot image.  New groups are fed to the atlas in new
additions-only tables by scripts/writeback_extrapolation.py.
"""
import csv
import json
import math
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from build_pilots import alt_gens, perm_to_cycles, compose_disjoint, log2_factorial

OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")
FIBER_DECIMALS = 6


def datum_simple(n):
    a, b = alt_gens(n)
    L = log2_factorial(n) - 1.0
    return {
        "family": "simple_alternating_trivial_sections",
        "name": "extrap_A%d" % n,
        "params": {"n": n},
        "degree": n,
        "states": 2,
        "k1_v2": 2,
        "order_text": str(math.factorial(n) // 2),
        "group_order_log2": L,
        "root_permutations": [perm_to_cycles(a), perm_to_cycles(b)],
        "sections": "identity word for every generator state",
        "k2_v2_theta0": 1.0 / L,
        "k2_v2_theta05": 1.5 / L,
        "k2_v2_theta1": 2.0 / L,
        "structural_label": "simple",
        "notes": "A_%d trivial-section automaton, 2 generator states, degree %d" % (n, n),
    }


def datum_product(n, k):
    a, b = alt_gens(n)
    gens = []
    for s in range(k):
        if s == 0:
            pf = a
        elif s == 1:
            pf = b
        else:
            pf = list(range(n))
        gens.append(compose_disjoint(n, pf, n + 2 * k, [s]))
    L = log2_factorial(n) - 1.0 + k
    return {
        "family": "finite_direct_product_trivial_sections",
        "name": "extrap_A%d_x_C2^%d" % (n, k),
        "params": {"n": n, "k": k},
        "degree": n + 2 * k,
        "states": k,
        "k1_v2": k,
        "order_text": str((math.factorial(n) // 2) * (2 ** k)),
        "group_order_log2": L,
        "root_permutations": [perm_to_cycles(p) for p in gens],
        "sections": "identity word for every generator state",
        "k2_v2_theta0": (k + 1.0) / L,
        "k2_v2_theta05": (k + 1.5) / L,
        "k2_v2_theta1": (k + 2.0) / L,
        "structural_label": "finite-other",
        "notes": "A_%d x C_2^%d trivial-section automaton, %d generator states, degree %d" % (n, k, k, n + 2 * k),
    }


def realize(target, chart, family, n_range=range(5, 121)):
    """R(p,d): pick datum in the requested chart family minimizing k2 residual."""
    tk1, tk2 = target
    cands = []
    if chart == "simple_A":
        for n in n_range:
            d = datum_simple(n)
            cands.append(d)
    elif chart == "product_AxC2":
        k = int(round(tk1))
        if abs(tk1 - k) > 1e-9 or k < 2:
            raise ValueError("product chart requires integer target k1 >= 2")
        for n in n_range:
            cands.append(datum_product(n, k))
    elif chart == "cyclic":
        pass
    else:
        raise ValueError("unknown chart %s" % chart)
    best = min(cands, key=lambda d: (abs(d["k1_v2"] - tk1) + abs(d["k2_v2_theta05"] - tk2),
                                     abs(d["k2_v2_theta05"] - tk2), d["params"].get("n", 0)))
    resid = abs(float(best["k2_v2_theta05"]) - float(tk2)) + abs(float(best["k1_v2"]) - float(tk1))
    return best, resid


def main():
    with open(os.path.join(DATA, "profiles_v2_full.json")) as fh:
        v2 = json.load(fh)["records"]
    seed_pts = set((int(r["k1_v2"]), round(float(r["k2_v2_theta05"]), FIBER_DECIMALS))
                   for r in v2 if r["datum_kind"] == "finite_state_automaton"
                   and r["k1_v2"] is not None and r["k2_v2_theta05"] is not None)
    with open(os.path.join(OUT, "extrapolation_pilots.json")) as fh:
        pilots = json.load(fh)["records"]
    pilot_pts = set((int(p["k1_v2"]), round(float(p["k2_v2_theta05"]), FIBER_DECIMALS)) for p in pilots)
    pilot_names = set(p["name"] for p in pilots)

    experiments = []
    new_groups = []

    # ---- Experiment A: simple A_n chart ----
    p1_d = datum_simple(8)
    p2_d = datum_simple(10)
    p1 = (p1_d["k1_v2"], p1_d["k2_v2_theta05"])
    p2 = (p2_d["k1_v2"], p2_d["k2_v2_theta05"])
    direction = (p2[0] - p1[0], p2[1] - p1[1])
    target = (p2[0] + direction[0], p2[1] + direction[1])
    real_d, resid = realize(target, "simple_A", "A_n")
    pt = (int(real_d["k1_v2"]), round(float(real_d["k2_v2_theta05"]), FIBER_DECIMALS))
    in_seed = pt in seed_pts
    in_pilot = pt in pilot_pts
    exp = {
        "experiment_id": "EXP_SIMPLE_A",
        "chart": "simple_A (A_n trivial-section automata)",
        "p1_name": p1_d["name"], "p1_k1": p1[0], "p1_k2": p1[1],
        "p2_name": p2_d["name"], "p2_k1": p2[0], "p2_k2": p2[1],
        "direction_dk1": direction[0], "direction_dk2": direction[1],
        "target_k1": target[0], "target_k2": target[1],
        "datum_chart_family": real_d["family"],
        "datum_params": json.dumps(real_d["params"]),
        "realized_name": real_d["name"],
        "realized_degree": real_d["degree"], "realized_states": real_d["states"],
        "realized_order_text": real_d["order_text"],
        "realized_k1": real_d["k1_v2"],
        "realized_k2_theta0": real_d["k2_v2_theta0"],
        "realized_k2_theta05": real_d["k2_v2_theta05"],
        "realized_k2_theta1": real_d["k2_v2_theta1"],
        "k2_residual": abs(real_d["k2_v2_theta05"] - target[1]),
        "profile_preserved_tol_0.01": abs(real_d["k2_v2_theta05"] - target[1]) <= 0.01,
        "in_atlas_seed_set": in_seed, "in_pilot_set": in_pilot,
        "image_outside_seed_and_pilots": (not in_seed) and (not in_pilot),
        "defined_on_chart_region": True,
        "notes": "Linear extrapolation p3 = p2 + (p2-p1) along the simple chart; realized by smallest |k2-target| A_n datum in n=5..120.",
    }
    experiments.append(exp)
    new_groups.append(dict(real_d, experiment_id="EXP_SIMPLE_A", target_k1=target[0],
                           target_k2=target[1], residual=exp["k2_residual"],
                           in_atlas_seed_set=in_seed, in_pilot_set=in_pilot))

    # ---- Experiment B: product A_n x C2^k chart, n=12 ----
    p1_d = datum_product(12, 3)
    p2_d = datum_product(12, 4)
    p1 = (p1_d["k1_v2"], p1_d["k2_v2_theta05"])
    p2 = (p2_d["k1_v2"], p2_d["k2_v2_theta05"])
    direction = (p2[0] - p1[0], p2[1] - p1[1])
    target = (p2[0] + direction[0], p2[1] + direction[1])
    real_d, resid = realize(target, "product_AxC2", "A_n x C2^k")
    pt = (int(real_d["k1_v2"]), round(float(real_d["k2_v2_theta05"]), FIBER_DECIMALS))
    in_seed = pt in seed_pts
    in_pilot = pt in pilot_pts
    expB = {
        "experiment_id": "EXP_PRODUCT_AxC2",
        "chart": "product_AxC2 (A_n x C2^k trivial-section automata at fixed n, varying k)",
        "p1_name": p1_d["name"], "p1_k1": p1[0], "p1_k2": p1[1],
        "p2_name": p2_d["name"], "p2_k1": p2[0], "p2_k2": p2[1],
        "direction_dk1": direction[0], "direction_dk2": direction[1],
        "target_k1": target[0], "target_k2": target[1],
        "datum_chart_family": real_d["family"],
        "datum_params": json.dumps(real_d["params"]),
        "realized_name": real_d["name"],
        "realized_degree": real_d["degree"], "realized_states": real_d["states"],
        "realized_order_text": real_d["order_text"],
        "realized_k1": real_d["k1_v2"],
        "realized_k2_theta0": real_d["k2_v2_theta0"],
        "realized_k2_theta05": real_d["k2_v2_theta05"],
        "realized_k2_theta1": real_d["k2_v2_theta1"],
        "k2_residual": abs(real_d["k2_v2_theta05"] - target[1]),
        "profile_preserved_tol_0.01": abs(real_d["k2_v2_theta05"] - target[1]) <= 0.01,
        "in_atlas_seed_set": in_seed, "in_pilot_set": in_pilot,
        "image_outside_seed_and_pilots": (not in_seed) and (not in_pilot),
        "defined_on_chart_region": True,
        "notes": "Linear extrapolation p3 = p2 + (p2-p1) from k=3,4 at n=12 to k1=5; realized by A_n x C2^5 datum in n=5..120 (selected n should be 12).",
    }
    experiments.append(expB)
    new_groups.append(dict(real_d, experiment_id="EXP_PRODUCT_AxC2", target_k1=target[0],
                           target_k2=target[1], residual=expB["k2_residual"],
                           in_atlas_seed_set=in_seed, in_pilot_set=in_pilot))

    # ---- GAP verification of new realized groups ----
    vlines = [
        'LoadPackage("fr");;',
        'out := OutputTextFile("%s", false);;' % os.path.join(DATA, "direction_groups_verification.tsv"),
        'Check := function(name, gens, expected_order, expected_k1)',
        '  local G;',
        '  G := Group(gens);',
        '  WriteAll(out, Concatenation(name, "\\t", String(Size(G)), "\\t", String(expected_order),',
        '    "\\t", String(Length(MinimalGeneratingSet(G))), "\\t", String(expected_k1), "\\n"));',
        'end;;',
    ]
    for g in new_groups:
        gap_perms = "[" + ",".join(g["root_permutations"]) + "]"
        vlines.append('Check("%s", %s, %s, %d);;' % (
            g["name"], gap_perms, g["order_text"], g["states"]))
    vlines += ['CloseStream(out);', 'QUIT;']
    vscript = os.path.join(DATA, "generated_direction_verify.g")
    with open(vscript, "w") as fh:
        fh.write("\n".join(vlines))
    try:
        vproc = subprocess.run(["gap", "-q", "-b", vscript], capture_output=True, text=True, timeout=120)
        vexit = vproc.returncode
        vstderr = vproc.stderr[-1000:]
    except Exception as e:
        vexit = "error:%s" % e
        vstderr = str(e)
    vrows = []
    vpath = os.path.join(DATA, "direction_groups_verification.tsv")
    if os.path.exists(vpath):
        with open(vpath) as fh:
            for line in fh:
                parts = line.rstrip("\n").split("\t")
                if len(parts) == 5:
                    vrows.append({
                        "name": parts[0], "size_gap": parts[1], "size_expected": parts[2],
                        "mingen_gap": int(parts[3]), "k1_expected": int(parts[4]),
                        "order_ok": parts[1] == parts[2],
                        "mingen_ok": int(parts[3]) == int(parts[4]),
                    })
    ver_by_name = {r["name"]: r for r in vrows}
    for e in experiments:
        vr = ver_by_name.get(e["realized_name"])
        e["gap_order_verified"] = bool(vr and vr["order_ok"]) if vr else None
        e["gap_mingen_verified"] = bool(vr and vr["mingen_ok"]) if vr else None
    with open(os.path.join(DATA, "extrapolation_direction_verification.json"), "w") as fh:
        json.dump({"gap_exit": vexit, "gap_stderr_tail": vstderr, "rows": vrows}, fh, indent=1)

    # output CSV/JSON + full group data
    dcols = [
        "experiment_id", "chart", "p1_name", "p1_k1", "p1_k2",
        "p2_name", "p2_k1", "p2_k2", "direction_dk1", "direction_dk2",
        "target_k1", "target_k2", "datum_chart_family", "datum_params",
        "realized_name", "realized_degree", "realized_states", "realized_order_text",
        "realized_k1", "realized_k2_theta0", "realized_k2_theta05", "realized_k2_theta1",
        "k2_residual", "profile_preserved_tol_0.01", "in_atlas_seed_set",
        "in_pilot_set", "image_outside_seed_and_pilots", "defined_on_chart_region",
        "gap_order_verified", "gap_mingen_verified", "notes",
    ]
    with open(os.path.join(OUT, "extrapolation_directions.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=dcols, extrasaction="ignore")
        w.writeheader()
        w.writerows(experiments)
    with open(os.path.join(OUT, "extrapolation_directions.json"), "w") as fh:
        json.dump({"schema": dcols, "records": experiments,
                   "operator": "R(p,d) selects datum parameters in a requested parametric family minimizing profile residual; new groups constructed explicitly",
                   "language": "effective complexity-profile space / stratified cloud; realization not unique recovery"},
                  fh, indent=1)
    with open(os.path.join(OUT, "extrapolation_direction_groups.json"), "w") as fh:
        json.dump({"note": "newly realized automata for the extrapolated profiles; not original atlas records",
                   "records": new_groups}, fh, indent=1)
    with open(os.path.join(DATA, "extrapolation_directions_full.json"), "w") as fh:
        json.dump({"experiments": experiments, "groups": new_groups, "verification": vrows}, fh, indent=1)
    for e in experiments:
        print("extrapolate_directions: %s p1=(%s,%.6f) p2=(%s,%.6f) -> target=(%s,%.6f) realized=%s profile=(%s,%.6f) residual=%.6f preserved=%s outside_seed_pilot=%s gap_verify=%s/%s" % (
            e["experiment_id"], e["p1_k1"], e["p1_k2"], e["p2_k1"], e["p2_k2"],
            e["target_k1"], e["target_k2"], e["realized_name"], e["realized_k1"],
            e["realized_k2_theta05"], e["k2_residual"], e["profile_preserved_tol_0.01"],
            e["image_outside_seed_and_pilots"], e["gap_order_verified"], e["gap_mingen_verified"]))


if __name__ == "__main__":
    main()
