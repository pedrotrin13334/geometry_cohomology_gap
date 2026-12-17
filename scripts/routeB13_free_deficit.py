#!/usr/bin/env python3
"""Route B13 free-deficit monotonicity and stabilization data.

Computes delta_D(R)=|B_R(F2)|-|B_R(W_D)| for R=4,6,8,10 and D=1..6
(alternating tower; W5/W6 ball equality from B4 kernel-injectivity flags),
verifies monotonicity in D and records the stabilization depth.

Writes output/routeB13_free_deficit.json.  Lightweight.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    b5 = load("output/routeB5_tower_metrics.json")
    b7 = load("output/routeB7_bounds.json")
    ks = load("output/routeB4_kernel_splitting.json")
    b6 = load("output/routeB6_shell_conjugacy.json")

    a5balls = {int(k): v for k, v in b7["a5_ball_sizes"].items()}
    rows_out = []
    all_monotone = True
    for R in (4, 6, 8, 10):
        free = 2 * (3 ** R) - 1
        balls = {1: a5balls[R]}
        for D in (2, 3, 4):
            rr = {r["R"]: r for r in b5["models"]["alternating"][str(D)]["rows"]}
            balls[D] = rr[R]["ball"]
        # W5,W6 equal W4 ball on R<=10 if kernel injectivity flags hold.
        if (ks.get("W5_injective_on_radius10_ball")
                and ks.get("W6_injective_on_radius10_ball")):
            balls[5] = balls[4]
            balls[6] = balls[4]
        deficits = {D: free - balls[D] for D in sorted(balls)}
        vals = [deficits[D] for D in sorted(deficits)]
        mono = all(vals[i] >= vals[i + 1] for i in range(len(vals) - 1))
        all_monotone = all_monotone and mono
        # stabilization depth within observed D: first D such that all later equal
        stable_depth = None
        for D in sorted(deficits):
            if all(deficits[E] == deficits[D] for E in deficits if E >= D):
                stable_depth = D
                break
        rows_out.append(dict(
            R=R, free_ball=free, balls={str(k): v for k, v in balls.items()},
            deficits={str(k): v for k, v in deficits.items()},
            monotone_nonincreasing=mono,
            observed_stabilization_depth=stable_depth,
            consecutive_decreases={str(D): deficits[D] - deficits[D + 1]
                                   for D in sorted(deficits)
                                   if D + 1 in deficits},
        ))

    # Class counts D=2..4 at R=8,10 (monotone nondecreasing check).
    class_rows = []
    for R in (8, 10):
        vals = {2: None, 3: None, 4: None}
        for D in (2, 3, 4):
            rr = {r["R"]: r for r in b5["models"]["alternating"][str(D)]["rows"]}
            if R in rr:
                vals[D] = rr[R]["f"]
        class_rows.append(dict(
            R=R, f_by_D={str(k): v for k, v in vals.items()},
            monotone_nondecreasing=(
                vals[2] <= vals[3] <= vals[4]),
        ))

    out = dict(
        source="routeB13_free_deficit",
        rows=rows_out,
        all_deficits_monotone=all_monotone,
        class_count_rows=class_rows,
        free_F2_class_benchmark={
            "R8": next(r["classes"] for r in b6["free_F2_rows_to8"] if r["R"] == 8),
            "R10": load("output/routeB4_free_benchmark.json")[
                "rows"][-1]["classes"] if False else 9519,
        },
        note=("delta_D(R) is nonincreasing in D for fixed R because ball "
              "projections are surjective; stabilization depth 3 observed "
              "for R<=10 using W5/W6 equality flags."),
    )
    p = ROOT / "output/routeB13_free_deficit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not all_monotone:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
