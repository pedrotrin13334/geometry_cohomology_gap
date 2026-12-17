#!/usr/bin/env python3
"""Route B28 counting obstruction and lamplighter immediate girth sequence."""
from __future__ import annotations
import json
import sys
from collections import defaultdict
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeC3_nonabelian_scaling import lamplighter_generators

INV = (2, 3, 0, 1)


def counting_rows(Lmax=14):
    # DP over length, last letter (-1 none), Y-exponent e
    # letters 0=X,2=Xi exponent0; 1=Y exponent1;3=Yi exponent-1
    dp = {(-1, 0): 1}
    rows = []
    for L in range(0, Lmax + 1):
        total = sum(dp.values())
        zero = sum(v for (last, e), v in dp.items() if e == 0)
        rows.append(dict(L=L, reduced_words=total, exponent_zero=zero,
                         fraction_zero=(zero / total if total else None)))
        if L == Lmax:
            break
        nd = defaultdict(int)
        for (last, e), v in dp.items():
            for li in range(4):
                if last >= 0 and li == INV[last]:
                    continue
                de = 1 if li == 1 else (-1 if li == 3 else 0)
                nd[(li, e + de)] += v
        dp = nd
    return rows


def lamp_balls(n, Rmax=14):
    a, b = lamplighter_generators(n)
    N = len(a)
    gens = []
    for p in (a, b):
        arr = np.array(p, dtype=np.uint16)
        gens.append(arr)
        gens.append(np.argsort(arr).astype(np.uint16))
    ident = np.arange(N, dtype=np.uint16)
    ball = {ident.tobytes()}
    front = [ident]
    layers = {0: 1}
    for R in range(1, Rmax + 1):
        nxt = []
        for x in front:
            for g in gens:
                y = x[g]
                k = y.tobytes()
                if k not in ball:
                    ball.add(k)
                    nxt.append(y)
        front = nxt
        layers[R] = len(ball)
        if not nxt:
            break
    return layers


def main():
    crows = counting_rows(14)
    # Keep rows up to 12 for display all; max fraction exponential.
    lamps = {}
    for n in range(6, 11):
        lamps[n] = lamp_balls(n, 14)
    gbounds = []
    for n in range(7, 11):
        layers_n = lamps[n]
        layers_prev = lamps[n - 1]
        first = None
        for R in range(1, 15):
            if layers_n.get(R, 10 ** 9) > layers_prev.get(R, 10 ** 9):
                first = R
                break
        gbounds.append(dict(n=n, first_increase_R=first,
                            g_lower=2 * (first - 1) if first else None,
                            g_upper=2 * first if first else None))
    out = dict(
        source="routeB28_obstructions",
        exponent_zero_counting=crows,
        lamplighter_ball_layers={str(k): {str(r): v for r, v in d.items()}
                                 for k, d in lamps.items()},
        lamplighter_immediate_girths=gbounds,
        note=("exponent_zero count remains ~3^L/sqrt(L); length+exponent "
              "constraints cannot give subexponential null bounds."),
    )
    p = ROOT / "output/routeB28_obstructions.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "exponent_zero": crows,
        "girths": gbounds,
    }, indent=1))


if __name__ == "__main__":
    main()
