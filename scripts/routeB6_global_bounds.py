#!/usr/bin/env python3
"""Route B6 structural bounds on moving global lift maxima M.

Uses exact B5 composite point fibers and B4 quotient ball-class fibers to
check the new bound
    M_{D,j} <= max_bottom_class_ball_mass <= N_glob * F_{W_j}^{max}(B_R),
where F_{W_j}^{max} is the maximum conjugacy-class fiber in the quotient
ball at the same radius.  Also records moving-level M growth and verifies
the conditional package:
    (free-conjugacy/free-product bottom => F_Q^max = poly(R))
    + N_glob = e^{o(R)}  =>  M = e^{o(R)}.

Writes output/routeB6_global_bounds.json.  No shared docs edited.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def a5_class_sizes():
    # A_5 conjugacy classes in S_5 cycle-type terms:
    # 1^5:1; 2^2 1:15; 3 1^2:20; 5:12; (5 split):12.
    return [1, 15, 20, 12, 12]


def main():
    b5 = load("output/routeB5_tower_metrics.json")
    b4 = {
        "alternating": load("output/routeB4_tower_structure.json"),
        "fixed5": load("output/routeB4_fixed_degree_tower.json"),
    }
    a5max = max(a5_class_sizes())

    rows_out = []
    checks = []
    for model in ("alternating", "fixed5"):
        for D in (2, 3, 4):
            rec = b5["models"][model][str(D)]
            byR5 = {r["R"]: r for r in rec["rows"]}
            for R in (4, 6, 8, 10):
                if R not in byR5:
                    continue
                row = byR5[R]
                for j in range(1, D):
                    lev = row["levels"][str(j)]
                    if j == 1:
                        q_max_fiber = a5max
                        q_source = "A5 full class max (W1 ball saturates; 20)"
                    else:
                        b4rows = {r["R"]: r for r in b4[model]["depths"][str(j)]["rows"]}
                        if R not in b4rows:
                            continue
                        q_max_fiber = b4rows[R]["max_ball_fiber"]
                        q_source = f"B4 depth {j} max_ball_fiber at R={R}"
                    Nglob = lev["N_point_composite"]
                    class_mass = lev["max_class_ball_mass"]
                    M = lev["M_global"]
                    product_bound = Nglob * q_max_fiber
                    ok = (M <= class_mass <= product_bound)
                    if not ok:
                        raise SystemExit("bound failed")
                    rows_out.append(dict(
                        model=model, D=D, R=R, quotient_level=j,
                        N_glob=Nglob,
                        quotient_max_class_fiber=q_max_fiber,
                        quotient_fiber_source=q_source,
                        N_times_quotient_fiber=product_bound,
                        exact_max_class_ball_mass=class_mass,
                        M_global=M,
                        average_top_per_quotient_class=lev["avg_top_classes_per_qclass"],
                        checks=dict(M_le_class_mass=(M <= class_mass),
                                    class_mass_le_bound=(class_mass <= product_bound)),
                    ))
                    checks.append(ok)

    # Moving-level global M to W_1 and average ratio.
    moving = []
    for model in ("alternating", "fixed5"):
        for D in (2, 3, 4):
            rec = b5["models"][model][str(D)]
            byR = {r["R"]: r for r in rec["rows"]}
            for R in (4, 6, 8, 10):
                if R not in byR:
                    continue
                lev = byR[R]["levels"]["1"]
                moving.append(dict(
                    model=model, D=D, R=R,
                    M_to_W1=lev["M_global"],
                    avg_to_W1=lev["avg_top_classes_per_qclass"],
                    N_glob_to_W1=lev["N_point_composite"],
                    class_mass_to_W1=lev["max_class_ball_mass"],
                    f_top=byR[R]["f"],
                ))

    # Conditional package sanity: degree of fiber bound is 3 under free-conjugacy
    # control (RB27/RB31 O(R^3)); list the ratio maxQ_fiber / R^3 for entries.
    poly_ratios = []
    for row in rows_out:
        if row["R"] > 0:
            poly_ratios.append(dict(
                model=row["model"], D=row["D"], R=row["R"], j=row["quotient_level"],
                maxQ_fiber=row["quotient_max_class_fiber"],
                maxQ_over_R3=row["quotient_max_class_fiber"] / (row["R"] ** 3),
            ))

    out = dict(
        source="routeB6_global_bounds",
        a5_class_sizes=a5_class_sizes(),
        bound_rows=rows_out,
        all_bound_checks_pass=all(checks),
        moving_M_to_W1=moving,
        polynomial_scale_diagnostics=poly_ratios,
        audit_note=(
            "Bound M<=max class ball mass<=N_glob*max quotient ball class fiber "
            "is proved in RB29/RB36.  Exact class mass and M are from B5; "
            "quotient class fibers are from B4 or A5 class sizes."
        ),
    )
    p = ROOT / "output/routeB6_global_bounds.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", p)
    print("all_bound_checks_pass", out["all_bound_checks_pass"])
    for row in rows_out:
        if row["R"] == 10:
            print(row)


if __name__ == "__main__":
    main()
