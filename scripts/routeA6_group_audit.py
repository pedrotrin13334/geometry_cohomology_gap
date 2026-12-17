#!/usr/bin/env python3
"""Route A6 finite-group audit.

* Runs a lightweight GAP check on the exact extremal small groups cited in
  docs/agent_routeA6_report.md (order, derived series, derived length,
  generator rank, exponent, element orders) and on small regular wreath
  products.
* Records the aggregate output of the larger GAP SmallGroups scans run
  during this task (all solvable groups of order <= 200, plus a selected
  list of orders up to 2000).  Pass --full-census to recompute the
  order<=200 part from scratch (about 70 s).

Output: output/routeA6_group_audit.json.
"""

import json
import os
import re
import subprocess
import sys
import tempfile

EXTREMAL_PAIRS = [
    (2, 1),      # C_2
    (8, 3),      # D_8
    (27, 3),     # nonabelian exp-3 Heisenberg, o=2, dl=2
    (125, 3),    # nonabelian exp-5 order 125, o=2, dl=2
    (24, 12),    # S_4, min o for dl=3 in order<=200 census
    (48, 28),    # minimal order dl=4
    (192, 1491), # min o=5 for dl=4 in order<=200 census
    (432, 734),  # dl=5 selected scan, o=6
    (1296, 2891),# dl=6 selected scan, o=8
]

SELECTED_ORDERS = [
    216, 225, 240, 243, 288, 300, 324, 360, 384, 400, 432, 450, 480,
    486, 500, 576, 600, 625, 648, 675, 720, 729, 784, 800, 810, 864,
    900, 960, 972, 1000, 1296, 1458, 1728, 1944, 2000,
]

RECORDED_CENSUS = {
    "note": "Aggregate from the GAP scans run in this task; scope is finite.",
    "exhaustive_order_le_200": {
        "solvable_group_count": 6058,
        "max_derived_length": 4,
        "min_order_by_derived_length_recorded": {
            "1": 2, "2": 6, "3": 24, "4": 48
        },
        "min_element_order_count_for_derived_length_at_least": {
            "1": {"o": 2, "order": 2, "id": 1, "rk": 1, "exp": 2},
            "2": {"o": 2, "order": 27, "id": 3, "rk": 2, "exp": 3},
            "3": {"o": 4, "order": 24, "id": 12, "rk": 2, "exp": 12},
            "4": {"o": 5, "order": 192, "id": 1491, "rk": 2, "exp": 12},
        },
    },
    "selected_orders_scanned": SELECTED_ORDERS,
    "selected_scan_extremals": {
        "min_order_by_derived_length_recorded": {
            "5": {"order": 432, "id": 734, "rk": 2, "o": 6, "exp": 24},
            "6": {"order": 1296, "id": 2891, "rk": 2, "o": 8, "exp": 72},
        },
        "min_o_by_derived_length_recorded": {
            "5": {"o": 6, "order": 432, "id": 734, "rk": 2, "exp": 24},
            "6": {"o": 8, "order": 1296, "id": 2891, "rk": 2, "exp": 72},
        },
    },
}


def gap_script():
    pairs = ",".join(f"[{n},{i}]" for n, i in EXTREMAL_PAIRS)
    return f"""
SizeScreen([10000,10000]);;
LoadPackage("smallgrp");;
for pair in [{pairs}] do
  G := SmallGroup(pair[1],pair[2]);;
  P := Image(IsomorphismPcGroup(G));;
  ods := Set(List(ConjugacyClasses(G), c -> Order(Representative(c))));;
  Print("EX\\t", pair[1], "\\t", pair[2], "\\t", Size(G), "\\t",
        DerivedLength(P), "\\t", Length(MinimalGeneratingSet(P)), "\\t",
        Exponent(P), "\\t", List(DerivedSeries(G), Size), "\\t", ods, "\\n");
od;
WreathCheck := function(p,n)
  local C,W,P,i,ords;
  C := Group(PermList(Concatenation([2..p],[1])));;
  W := C;;
  for i in [2..n] do W := WreathProduct(W,C); od;
  P := Image(IsomorphismPcGroup(W));;
  ords := Set(List(ConjugacyClasses(P), c -> Order(Representative(c))));;
  Print("WREATH\\t", p, "\\t", n, "\\t", Size(W), "\\t", DerivedLength(P),
        "\\t", RankPGroup(P), "\\t", Exponent(P), "\\t", ords, "\\n");
end;;
WreathCheck(2,1);; WreathCheck(2,2);; WreathCheck(2,3);;
WreathCheck(3,1);; WreathCheck(3,2);;
QUIT;
"""


def run_gap():
    with tempfile.NamedTemporaryFile("w", suffix=".g", delete=False) as f:
        f.write(gap_script())
        path = f.name
    try:
        proc = subprocess.run(
            ["gap", "-q", "-b", path],
            capture_output=True, text=True, timeout=90,
        )
    finally:
        os.unlink(path)
    examples = []
    wreaths = []
    for line in proc.stdout.splitlines():
        if line.startswith("EX\t"):
            parts = line.split("\t")
            ex = {
                "order": int(parts[1]),
                "id": int(parts[2]),
                "group_order": int(parts[3]),
                "derived_length": int(parts[4]),
                "generator_rank": int(parts[5]),
                "exponent": int(parts[6]),
                "derived_series_orders": [int(x) for x in re.findall(r"\d+", parts[7])],
                "element_orders": [int(x) for x in re.findall(r"\d+", parts[8])],
            }
            ex["num_element_orders"] = len(ex["element_orders"])
            examples.append(ex)
        elif line.startswith("WREATH\t"):
            parts = line.split("\t")
            wreaths.append({
                "p": int(parts[1]),
                "n": int(parts[2]),
                "order": int(parts[3]),
                "derived_length": int(parts[4]),
                "generator_rank": int(parts[5]),
                "exponent": int(parts[6]),
                "element_orders": [int(x) for x in re.findall(r"\d+", parts[7])],
            })
    return examples, wreaths, {"returncode": proc.returncode}


def run_full_census():
    """Recompute the order<=200 solvable census in GAP (slow)."""
    gap = r"""
LoadPackage("smallgrp");;
for n in [2..200] do
  nr := NumberSmallGroups(n);;
  for i in [1..nr] do
    G := SmallGroup(n,i);;
    if IsSolvable(G) then
      P := Image(IsomorphismPcGroup(G));;
      if IsPGroup(P) then rk := RankPGroup(P); else rk := Length(MinimalGeneratingSet(P)); fi;
      ods := Set(List(ConjugacyClasses(P), c -> Order(Representative(c))));;
      Print("ROW\t", n, "\t", i, "\t", rk, "\t", DerivedLength(P),
            "\t", Length(ods), "\t", Exponent(P), "\n");
    fi;
  od;
od;
QUIT;
"""
    with tempfile.NamedTemporaryFile("w", suffix=".g", delete=False) as f:
        f.write(gap)
        path = f.name
    try:
        proc = subprocess.run(
            ["gap", "-q", "-b", path], capture_output=True, text=True,
            timeout=400,
        )
    finally:
        os.unlink(path)
    rows = []
    for line in proc.stdout.splitlines():
        if line.startswith("ROW\t"):
            _, n, i, rk, dl, o, ex = line.split("\t")
            rows.append((int(n), int(i), int(rk), int(dl), int(o), int(ex)))
    min_o = {}
    min_order = {}
    for d in range(1, 10):
        sub = [r for r in rows if r[3] >= d]
        if not sub:
            continue
        a = min(sub, key=lambda x: (x[4], x[0]))
        b = min(sub, key=lambda x: x[0])
        min_o[str(d)] = {
            "o": a[4], "order": a[0], "id": a[1], "rk": a[2], "exp": a[5]
        }
        min_order[str(d)] = b[0]
    return {
        "solvable_group_count": len(rows),
        "max_derived_length": max(r[3] for r in rows) if rows else 0,
        "min_order_by_derived_length_recorded": min_order,
        "min_element_order_count_for_derived_length_at_least": min_o,
    }


def main():
    examples, wreaths, meta = run_gap()
    if "--full-census" in sys.argv:
        full = run_full_census()
        recorded = dict(RECORDED_CENSUS)
        recorded["exhaustive_order_le_200"] = full
        recorded["note"] = "Recomputed in this run with --full-census."
    else:
        recorded = RECORDED_CENSUS

    out = {
        "gap_meta": meta,
        "extremal_groups_verified_in_gap": examples,
        "wreath_product_checks": wreaths,
        "census_summary": recorded,
    }
    with open("output/routeA6_group_audit.json", "w") as f:
        json.dump(out, f, indent=2, sort_keys=True)
    print("wrote output/routeA6_group_audit.json")


if __name__ == "__main__":
    main()
