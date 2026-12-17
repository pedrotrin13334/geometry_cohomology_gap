#!/usr/bin/env python3
"""Route C18: continue Basilica B_8 depth-stability check to depth 11.

Uses compact 2-byte packed permutations (array('H')) to extend the
C17 depth 8/9/10 measurement (7543,7544,7545) to depth 11.  First
radius-8 ball in level quotient G_{11}; if it remains unstabilized,
the exact infinite ball B_8 is strictly larger than all computed
quotients and C13-3 remains only a quotient lower approximant.

Writes only output/routeC18_ball_depth11.json.
"""
import array
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC18_ball_depth11.json")


def to_packed(perm):
    a = array.array('H', perm)
    return a.tobytes()


def compose_packed(gb, xb, deg):
    g = memoryview(gb).cast('H')
    x = memoryview(xb).cast('H')
    out = array.array('H', [0]) * deg
    # fill via python loop
    for i in range(deg):
        out[i] = g[x[i]]
    return out.tobytes()


def main():
    t0 = time.time()
    depth = 11
    maxR = 8
    cap = 12000
    auto = C.build_named_automaton("basilica")
    gens_t = auto.level_gens(depth, unique=True)
    deg = len(gens_t[0])
    gens = [to_packed(g) for g in gens_t]
    invs_t = [C.inv(g) for g in gens_t]
    allg = gens + [to_packed(g) for g in invs_t]
    eperm = tuple(range(deg))
    e = to_packed(eperm)
    seen = {e}
    frontier = [e]
    sizes = {0: 1}
    capped = False
    for R in range(1, maxR + 1):
        nxt = []
        for x in frontier:
            for g in allg:
                y = compose_packed(g, x, deg)
                if y not in seen:
                    seen.add(y)
                    nxt.append(y)
                    if len(seen) >= cap:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        sizes[R] = len(seen)
        if capped or not frontier:
            break
        # stop early if memory/time large? report capped
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC18_ball_depth11",
        "automaton": "basilica", "depth": depth, "max_radius": maxR,
        "degree": deg, "ball_sizes": sizes,
        "ball_size_R8": sizes.get(8),
        "capped": capped,
        "previous_depths": {8: 7543, 9: 7544, 10: 7545},
        "seconds": round(time.time() - t0, 2),
    }
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
