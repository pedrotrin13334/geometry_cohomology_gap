#!/usr/bin/env python3
"""Route C13: small-level test of C11-1/C12-2 on Basilica at n=2.

Computes the infinite Basilica ball B_8(G) through the depth-10 quotient
(shortest nonzero level-10 kernel word is 16 > 8 under the C5-5 pattern,
so the ball is separated), the fibres of pi_2:B_8(G)->G_2, the kernel
ball B_8 cap St(2), and the second-moment collision ratio.  This is a
small-n feasibility test, not an asymptotic verification.

Writes only output/routeC13_kernel_test.json.
"""
import json
import math
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_common as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC13_kernel_test.json")


def compose_bytes(p, g):
    return bytes(g[x] for x in p)


def main():
    t0 = time.time()
    depth = 10
    maxR = 8
    cap = 8000
    auto = C.build_named_automaton("basilica")
    gens_t = auto.level_gens(depth, unique=True)
    # use bytes if values <=255 else tuples
    deg = len(gens_t[0])
    use_bytes = deg <= 256
    # deg=1024, use tuples
    gens = [tuple(g) for g in gens_t]
    allg = gens + [C.inv(g) for g in gens]
    e = tuple(range(deg))
    seen = {e: 0}
    frontier = [e]
    ball_sizes = {0: 1}
    capped = False
    for R in range(1, maxR + 1):
        nxt = []
        for x in frontier:
            for g in allg:
                y = C.compose(g, x)
                if y not in seen:
                    seen[y] = R
                    nxt.append(y)
                    if len(seen) >= cap:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        ball_sizes[R] = len(seen)
        if capped or not frontier:
            break
    # depth-2 projection
    def q2(p):
        # top 2 bits of index
        out = []
        for b in range(4):
            x = b << (depth - 2)
            out.append(p[x] >> (depth - 2))
        return tuple(out)
    fibres = {}
    kernel_ball = 0
    e2 = (0, 1, 2, 3)
    for p, d in seen.items():
        q = q2(p)
        fibres[q] = fibres.get(q, 0) + 1
        if q == e2:
            kernel_ball += 1
    size_ball = len(seen)
    col = sum(f * f for f in fibres.values())
    maxfib = max(fibres.values())
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC13_kernel_test",
        "automaton": "basilica", "depth_used": depth,
        "separation_note": (
            "C5-5 pattern shortest level-10 kernel word ~16 > 8=maxR, "
            "so depth-10 quotient separates B_8 (small-level test only)."),
        "max_radius": maxR,
        "ball_sizes": ball_sizes,
        "complete": (not capped),
        "capped": capped,
        "ball_size_Rmax": size_ball,
        "Q_2_order": 8,
        "number_of_depth2_images": len(fibres),
        "kernel_ball_B_maxR_cap_St2": kernel_ball,
        "log_kernel_ball": math.log(kernel_ball) if kernel_ball else None,
        "collision_second_moment": col,
        "collision_over_ball": col / size_ball if size_ball else None,
        "collision_over_ball_sq": col / (size_ball * size_ball)
        if size_ball else None,
        "max_fibre": maxfib,
        "log_col_minus_log_ball": math.log(col / size_ball)
        if size_ball else None,
        "a_pow_n": 4,
        "seconds": round(time.time() - t0, 2),
    }
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
