#!/usr/bin/env python3
"""Compute v2 complexity profiles.

v2 changes (per user-approved suggestions, reported as a versioned revision):
  * k1_v2 = nontrivial states of the minimal reduced Mealy automaton
    (data/minimal_automata.json; trivial identity state removed).
  * k2_v2 uses a prime-dependent factor description length for cyclic
    prime factors: l(C_p) = log2 p (bits needed to name the exponent).
    For any solvable quotient with a normal maximal chain of cyclic prime
    factors, sum_i l(C_p_i) = log2|G_n|, so
      k2_v2^theta = (1-theta)*(Omega/log2|G_n|) + theta,
    which is non-degenerate in theta on mixed-prime quotients and stays
    in [0,1].  For a non-cyclic factor Q (finite simple etc.) l(Q) is
    taken as d(Q) = minimal number of generators (same as v1 factor rule).
  * k3 unchanged (GNS: 0 on automaton class; unknown on flagged
    presentation-only records).
Writes data/profiles_v2_full.json, output/profiles_v2_3axis.{csv,json},
output/profiles_v2_2axis.{csv,json}.
"""
import csv
import json
import math
import os
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FULL_V1 = os.path.join(ROOT, "data", "profiles_full.json")
MIN_AUTO = os.path.join(ROOT, "data", "minimal_automata.json")
OUT_FULL = os.path.join(ROOT, "data", "profiles_v2_full.json")
OUT = os.path.join(ROOT, "output")
SCRIPT_VERSION = "complexity-profile-framework-v2.0"

COLS3 = [
    "group_id", "name", "order_or_growth", "k1_v2", "k1_norm_v2",
    "k2_v2_theta0", "k2_v2_theta05", "k2_v2_theta1", "k3_level", "k3",
    "branch_depth", "extension_index", "regular_branch", "contracting",
    "self_replicating", "structural_label", "level_n", "notes_v2",
]
COLS2 = ["group_id", "k1_v2", "k2_v2_theta05", "structural_label"]


def fmt(v, nd=10):
    if v is None:
        return ""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, float):
        return ("%." + str(nd) + "f") % v
    return v


def main():
    with open(FULL_V1) as fh:
        v1 = json.load(fh)["records"]
    with open(MIN_AUTO) as fh:
        minrec = json.load(fh)["records"]

    out_records = []
    row3 = []
    row2 = []
    for r in v1:
        pid = r["group_id"]
        is_auto = r["datum_kind"] == "finite_state_automaton"
        notes = []
        if is_auto:
            ma = minrec.get(str(pid))
            if ma is None:
                raise RuntimeError("missing minimal automaton data for %d" % pid)
            k1 = ma["nontrivial_states"]
            k1_norm = r["k1_norm"]  # will recompute below with order at level_n
            notes.append("k1_v2=%d [minimal reduced Mealy automaton: %s]" % (k1, ma["method"]))
            # v2 k2 sequence across levels
            seq = []
            numeric = []
            for s in r["k2_sequence"]:
                if s.get("k2_theta05") is None or not s.get("factors"):
                    seq.append({"n": s["n"], "order": s["order"], "status": s["status"],
                                "k2_v2_theta0": None, "k2_v2_theta05": None, "k2_v2_theta1": None,
                                "note": "AMBIGUOUS: trivial order 1, normalization undefined"})
                    continue
                fac = s["factors"]
                omega = sum(int(v) for v in fac.values())
                lg = float(s["log2_order"])
                rratio = omega / lg
                k0 = rratio
                k05 = 0.5 * (1.0 + rratio)
                k1t = 1.0
                seq.append({
                    "n": s["n"], "order": s["order"], "status": s["status"],
                    "omega": omega, "log2_order": lg, "r_ratio": rratio,
                    "k2_v2_theta0": k0, "k2_v2_theta05": k05, "k2_v2_theta1": k1t,
                    "method": "solvable quotient; normal maximal chain cyclic-prime factors; l(C_p)=log2 p -> (1-theta)*r + theta",
                })
                numeric.append((s["n"], s["order"], k0, k05, k1t, s["status"], fac))
            if numeric:
                level_n = numeric[-1][0]
                order_n = int(numeric[-1][1])
                k20, k205, k21 = numeric[-1][2], numeric[-1][3], numeric[-1][4]
                # recompute k1_norm_v2 precisely from order at level_n
                try:
                    lg = math.log2(order_n)
                    k1_norm = k1 / lg if lg > 0 else None
                except OverflowError:
                    k1_norm = None
                notes.append("level_n=%d status=%s; k2_v2 method: %s; k2_v2_seq=%s" % (
                    level_n, numeric[-1][5], numeric[-1][6] and "solvable normal chain, l(C_p)=log2 p",
                    ";".join("n%d:%s" % (s["n"], ("%.6f" % s["k2_v2_theta05"]) if s["k2_v2_theta05"] is not None else "AMBIGUOUS") for s in seq)))
                theta_note = ("v2 k2_theta endpoints differ when r<1 (mixed primes); theta=1 is 1 for all solvable quotients"
                              if abs(k20 - 1.0) > 1e-12 else
                              "pure p-group quotient: r=1 -> k2_v2=1 for all theta (inherent degeneracy of pure p-groups)")
                notes.append(theta_note)
            else:
                level_n = max((s["n"] for s in seq), default=None)
                k20 = k205 = k21 = None
                k1_norm = None
                notes.append("AMBIGUOUS: trivial quotient order 1 at all atlas levels; k2_v2 normalization 0/0 undefined; k1_norm undefined")
            k3_level = r["k3_level"]
            k3 = r["k3"]
        else:
            ma = None
            k1 = None
            k1_norm = None
            k20 = k205 = k21 = None
            level_n = None
            seq = []
            k3_level = r["k3_level"]
            k3 = r["k3"]
            notes.append("non-automaton presentation-only tower: flagged; excluded from v2 cloud; k1_v2/k2_v2 not computed")
        rec = {
            "group_id": pid, "name": r["name"], "family": r["family"],
            "order_or_growth": r["order_or_growth"], "datum_kind": r["datum_kind"],
            "k1_v2": k1, "k1_norm_v2": k1_norm,
            "k2_v2_theta0": k20, "k2_v2_theta05": k205, "k2_v2_theta1": k21,
            "k3_level": k3_level, "k3": k3,
            "branch_depth": r["branch_depth"], "extension_index": r["extension_index"],
            "regular_branch": r["regular_branch"], "contracting": r["contracting"],
            "self_replicating": r["self_replicating"],
            "structural_label": r["structural_label"], "level_n": level_n,
            "notes_v2": "; ".join(notes),
            "k2_v2_sequence": seq,
            "minimal_automaton": ma,
        }
        out_records.append(rec)
        row3.append({
            "group_id": pid, "name": r["name"], "order_or_growth": r["order_or_growth"],
            "k1_v2": fmt(k1), "k1_norm_v2": fmt(k1_norm),
            "k2_v2_theta0": fmt(k20), "k2_v2_theta05": fmt(k205), "k2_v2_theta1": fmt(k21),
            "k3_level": fmt(k3_level), "k3": fmt(k3),
            "branch_depth": fmt(r["branch_depth"]),
            "extension_index": fmt(r["extension_index"]),
            "regular_branch": fmt(r["regular_branch"]),
            "contracting": fmt(r["contracting"]),
            "self_replicating": fmt(r["self_replicating"]),
            "structural_label": r["structural_label"],
            "level_n": fmt(level_n),
            "notes_v2": "; ".join(notes),
        })
        if is_auto and k205 is not None and k1 is not None:
            row2.append({
                "group_id": pid, "k1_v2": k1,
                "k2_v2_theta05": fmt(k205),
                "structural_label": r["structural_label"],
            })

    with open(OUT_FULL, "w") as fh:
        json.dump({"script_version": SCRIPT_VERSION, "definition": __doc__.strip(),
                   "records": out_records}, fh, indent=1)
    with open(os.path.join(OUT, "profiles_v2_3axis.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS3)
        w.writeheader(); w.writerows(row3)
    with open(os.path.join(OUT, "profiles_v2_3axis.json"), "w") as fh:
        json.dump({"schema": COLS3, "records": row3}, fh, indent=1)
    with open(os.path.join(OUT, "profiles_v2_2axis.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS2)
        w.writeheader(); w.writerows(row2)
    with open(os.path.join(OUT, "profiles_v2_2axis.json"), "w") as fh:
        json.dump({"schema": COLS2, "records": row2}, fh, indent=1)
    print("compute_profiles_v2: %d records; %d v2 cloud rows" % (len(out_records), len(row2)))


if __name__ == "__main__":
    main()
