#!/usr/bin/env python3
"""Route C5 finite-group class-growth obstruction.

For Q_d = F_{2^d} : C_{2^d-1} (the C4 metabelian exponential-fusion
example), computes exact balls up to R=10 and the number of actual
Q_d-conjugacy classes met by the ball.  For j != 0 every coset
(s^j N) is a single Q_d-class; the N coset has two classes {0},N\0.
Hence E_cl^{Q_d}(B_R) <= 2R+3 while |L_R| and |B_R| are exponential.

Writes only output/routeC5_finite_class_obstruction.json.
"""
import json
import math
import os
import sys
import time
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import routeC4_fusion_defect as FD

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC5_finite_class_obstruction.json")


def analyze(d, Rmax=10):
    f = FD.PRIMITIVE_POLYS[d]
    m = (1 << d) - 1
    pows = [1] * m
    for j in range(1, m):
        pows[j] = FD.gf_mul(pows[j - 1], 2, d, f)
    mask = (1 << d) - 1

    def act(j, v):
        return FD.gf_mul(v, pows[j % m], d, f)

    def mul_elem(x, y):
        jx, vx = x >> d, x & mask
        jy, vy = y >> d, y & mask
        return (((jx + jy) % m) << d) | (vx ^ act(jx, vy))

    def inv_elem(x):
        j, v = x >> d, x & mask
        jj = (-j) % m
        return (jj << d) | act(jj, v)

    e = 0
    gens = [1 << d, 1]
    sym = gens + [inv_elem(g) for g in gens]
    dist = {e: 0}
    q = deque([e])
    while q:
        x = q.popleft()
        dx = dist[x]
        if dx >= Rmax:
            continue
        for g in sym:
            y = mul_elem(g, x)
            if y not in dist:
                dist[y] = dx + 1
                q.append(y)
    Rmax2 = max(dist.values())

    def class_id(x):
        j, v = x >> d, x & mask
        if j != 0:
            return ("coset", j)          # whole nonzero coset one Q-class
        if v == 0:
            return ("N", 0)
        return ("N", 1)                  # N\{0} one orbit under H

    rows = []
    for R in range(Rmax2 + 1):
        ball = [x for x, dd in dist.items() if dd <= R]
        L = [x for x in ball if (x >> d) == 0]
        classes = {class_id(x) for x in ball}
        proj_exponents = {(x >> d) for x in ball}
        rows.append({
            "R": R,
            "ball_size": len(ball),
            "layer_mass": len(L),
            "quotient_cosets_met": len(proj_exponents),
            "exact_classes_met": len(classes),
            "bound_2R_plus_3": 2 * R + 3,
            "log_ball_over_R": (math.log(len(ball)) / R) if R and len(ball) else None,
            "log_classes_over_R": (math.log(len(classes)) / R) if R and len(classes) else None,
        })
    return {
        "d": d, "m": m, "group_order": (1 << d) * m,
        "rows": rows,
        "asymptotic_statement": {
            "R_d": 4 * (d - 1),
            "ball_lower_bound": 1 << max(0, d - 2),
            "class_upper_bound_for_m_gt_2R": "2R+3",
            "note": "proved class bound applies when m=2^d-1 > 2R+1",
        },
    }


def main():
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC5_finite_class_obstruction",
    }
    out = []
    for d in [4, 5, 6, 7, 8]:
        Rm = 10 if d <= 7 else 8
        out.append(analyze(d, Rmax=Rm))
    result["cyclotomic_ball_classes"] = out
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
