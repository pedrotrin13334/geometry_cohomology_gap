#!/usr/bin/env python3
"""Audit Route B29 outputs against prior exact checks and structural rules."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT / "output" / name).read_text())


def main():
    b28 = load("routeB28_audit.json")
    b29 = load("routeB29_sections_and_classes.json")
    b21 = load("routeB21_K2_ball.json")
    b22 = load("routeB22_K3_ball.json")

    k2 = b29["K2_alpha"]
    k3 = b29["K3_alpha"]
    lamps = b29["lamplighter_full"]

    # 1. exact ball counts agree with earlier B21/B22 computations
    k2_prefix_ok = all(
        k2["alpha_ball_cumulative"][str(R)] ==
        b21["K2alpha_ball_counts"][str(R)]
        for R in range(0, 13)
    )
    k3_prefix_ok = all(
        k3["alpha_ball_cumulative"][str(R)] ==
        b22["K3alpha_ball_counts"][str(R)]
        for R in range(0, 11)
    )

    # 2. support-size bound support_size <= word length for all listed elements
    support_bound_ok = True
    base_details = {"K2": [], "K3": []}
    for key, dat in (("K2", k2), ("K3", k3)):
        for Rstr, items in dat["nonzero_alpha_by_exact_radius"].items():
            R = int(Rstr)
            for it in items:
                if it["support_size"] > R:
                    support_bound_ok = False
                if any(c["is_base_cycle"] for c in it["support_cycles"]):
                    base_details[key].append(dict(
                        radius=R,
                        support_size=it["support_size"],
                        cycles=[c["cycle_length"]
                                for c in it["support_cycles"]],
                    ))

    # 3. exact classifications found in B29
    k2_base_ok = (len(base_details["K2"]) == 2
                  and all(x["radius"] == 3
                          and x["cycles"] == [3]
                          for x in base_details["K2"]))
    k2_nonbase_ok = (
        k2["nonzero_count"] == 6
        and sum(len(v) for r, v in
                k2["nonzero_alpha_by_exact_radius"].items()
                if int(r) >= 10) == 4
    )
    k3_base_ok = (len(base_details["K3"]) == 2
                  and all(x["radius"] == 9
                          and x["cycles"] == [9]
                          for x in base_details["K3"]))
    k3_nonbase_ok = (
        k3["nonzero_count"] == 10
        and k3["alpha_new_by_radius"]["12"] == 8
        and all(
            len(it["support_cycles"]) == 1
            and it["support_cycles"][0]["cycle_length"] == 1
            for it in k3["nonzero_alpha_by_exact_radius"]["12"]
        )
    )

    # 4. lamplighter orders and class-count monotonicity/comparison
    expected_orders = {5: 256, 6: 512, 7: 1024, 8: 2048,
                       9: 8192, 10: 16384}
    orders_ok = all(
        lamps[str(n)]["order"] == expected_orders[n]
        for n in expected_orders
    )
    class_monotone_r_ok = True
    class_monotone_n_ok = True
    for n in range(5, 11):
        seq = [lamps[str(n)]["f_ball_r"][str(R)]
               for R in range(0, 17)]
        if any(seq[i] > seq[i + 1] for i in range(16)):
            class_monotone_r_ok = False
    for R in range(0, 17):
        seq = [lamps[str(n)]["f_ball_r"][str(R)]
               for n in range(5, 11)]
        if any(seq[i] > seq[i + 1] for i in range(5)):
            class_monotone_n_ok = False

    depth = b29["lamplighter_class_depth_window"]
    depth_ok = (
        depth["11"]["values_n5_to_n10"][-2:] == [93, 93]
        and depth["12"]["values_n5_to_n10"][-2:] == [106, 108]
        and depth["14"]["values_n5_to_n10"][-2:] == [120, 131]
        and depth["16"]["values_n5_to_n10"][-2:] == [128, 160]
        and depth["12"]["window_stable"] is False
    )

    checks = dict(
        B28_audit_ok=bool(b28.get("all_checks_ok")),
        K2_counts_match_B21=k2_prefix_ok,
        K3_counts_match_B22_through_R10=k3_prefix_ok,
        support_size_le_length=support_bound_ok,
        K2_base_support_exact=k2_base_ok,
        K2_nonbase_count=bool(k2_nonbase_ok),
        K3_base_support_exact=k3_base_ok,
        K3_fixed_support_at_R12=bool(k3_nonbase_ok),
        lamplighter_orders=bool(orders_ok),
        lamplighter_class_monotone_R=class_monotone_r_ok,
        lamplighter_class_monotone_n=class_monotone_n_ok,
        lamplighter_depth_pattern=depth_ok,
    )
    out = dict(
        source="routeB29_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        K2_base_details=base_details["K2"],
        K3_base_details=base_details["K3"],
    )
    p = ROOT / "output/routeB29_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
