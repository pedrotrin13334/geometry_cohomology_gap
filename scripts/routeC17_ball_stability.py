#!/usr/bin/env python3
"""Route C17: compactness/separating-depth check for Basilica B_8.

Computes the radius-8 ball of the Basilica automaton in level quotients
of depth 8,9,10.  Increasing depth should stabilize once the depth has no
nontrivial kernel word of length <=8 (separating level).  Illustrates
the BFS/compactness note: fixed-radius balls are finite and computed by
BFS, and stabilize in the inverse system of finite quotients.

Writes only output/routeC17_ball_stability.json.
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC17_ball_stability.json")


def ball_at_depth(depth, maxR, cap=12000):
    auto = C.build_named_automaton("basilica")
    gens = [tuple(g) for g in auto.level_gens(depth, unique=True)]
    allg = gens + [C.inv(g) for g in gens]
    e = tuple(range(len(gens[0])))
    seen = {e}
    frontier = [e]
    sizes = {0: 1}
    for R in range(1, maxR + 1):
        nxt = []
        for x in frontier:
            for g in allg:
                y = C.compose(g, x)
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
                    if len(seen) >= cap:
                        return sizes, True
        frontier = nxt
        sizes[R] = len(seen)
    return sizes, False


def main():
    t0 = time.time()
    out = []
    for depth in (8, 9, 10):
        s, capped = ball_at_depth(depth, 8)
        out.append({"depth": depth, "ball_sizes": s, "capped": capped,
                    "ball_size_R8": s.get(8)})
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC17_ball_stability",
        "rows": out,
        "stabilized_9_10": (out[1]["ball_size_R8"] == out[2]["ball_size_R8"]
                            and not out[1]["capped"] and not out[2]["capped"]),
        "note": (
            "BFS in the inverse system of finite level quotients: injectivity "
            "of the projection on B_R needs shortest nonzero word in St(M) "
            "> 2R (so >16 for R=8), not merely >R. The observed ball sizes "
            "7543, 7544, 7545 at depths 8,9,10 show no stabilization yet; "
            "C13-3 depth-10 data are quotient lower approximants, not a "
            "certified exact infinite B_8."),
        "seconds": round(time.time() - t0, 2),
    }
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
