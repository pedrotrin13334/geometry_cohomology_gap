#!/usr/bin/env python3
"""Direct word-growth bound for the contracting alternating-top family.

The free model is F = C_3 * Z, because x has order 3 and y has
infinite order in the inverse limit.  A normal form alternates
x-syllables (x or x^2) and y-syllables (y^k with k nonzero).

The level-2 group is G_2 = A_5 wr A_7, acting on 7 blocks of 5 points.
The generators are

    x_2 = (x_1, 1, ..., 1) alpha_2,
    y_2 = (1, y_1, 1, ..., 1) beta_2,

with x_1 = (1,2,3), y_1 = (1,...,5), alpha_2 = (1,2,3),
beta_2 = (1,...,7).

A state is (last syllable type, permutation).  The BFS keeps the
shortest length for each state, expands x-syllables by y^k and
y-syllables by x or x^2, and counts distinct permutations.  If the
count equals the free normal-form count, the level-2 group separates
the whole free ball.

Outputs: contracting_top_ball.json and .tsv.
"""

import json
import os
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "contracting_top_ball.json")
TSV = os.path.join(HERE, "contracting_top_ball.tsv")

N = int(sys.argv[1]) if len(sys.argv) > 1 else 15


def cycle_perm(n, cyc):
    p = list(range(n))
    for a, b in zip(cyc, cyc[1:] + cyc[:1]):
        p[a] = b
    return p


def invert(p):
    q = [0] * len(p)
    for i, v in enumerate(p):
        q[v] = i
    return q


def compose(p, q):
    return [p[q[i]] for i in range(len(p))]


def free_counts(N):
    """Number of normal forms of C_3 * Z of length at most n."""
    A = [0] * (N + 1)
    B = [0] * (N + 1)
    A[1] += 1
    A[2] += 1
    for n in range(1, N + 1):
        B[n] += 2
    for n in range(1, N + 1):
        for k in range(1, N - n + 1):
            B[n + k] += 2 * A[n]
        if n + 1 <= N:
            A[n + 1] += B[n]
        if n + 2 <= N:
            A[n + 2] += B[n]
    cum = [0] * (N + 1)
    total = 1
    for n in range(1, N + 1):
        total += A[n] + B[n]
        cum[n] = total
    return cum


def main():
    t0 = time.time()

    # Stage 2: A_5 wr A_7.
    x1 = cycle_perm(5, [0, 1, 2])
    y1 = cycle_perm(5, list(range(5)))
    a2 = cycle_perm(7, [0, 1, 2])
    b2 = cycle_perm(7, list(range(7)))

    def wreath(m, top, base, branch):
        p = [0] * (m * len(base))
        for i in range(m):
            for j in range(len(base)):
                p[i * len(base) + j] = top[i] * len(base) + \
                    (base[j] if i == branch else j)
        return p

    x = wreath(7, a2, x1, 0)
    y = wreath(7, b2, y1, 1)
    x2 = compose(x, x)
    xi = invert(x)
    yi = invert(y)

    ypow = {0: list(range(len(y)))}
    for k in range(1, N + 1):
        ypow[k] = compose(y, ypow[k - 1])
        ypow[-k] = compose(yi, ypow[-k + 1])

    # BFS states: (last_type, perm_bytes) -> shortest length.
    # last_type 0 = x-syllable, 1 = y-syllable.
    best = {}
    seen_perms = set()
    levels = {n: [] for n in range(1, N + 1)}

    def add(n, typ, perm):
        key = (typ, bytes(perm))
        if key in best and best[key] <= n:
            return
        best[key] = n
        levels.setdefault(n, []).append((typ, perm))
        seen_perms.add(bytes(perm))

    # One-syllable forms.
    add(1, 0, x)
    add(2, 0, x2)
    for n in range(1, N + 1):
        add(n, 1, ypow[n])
        add(n, 1, ypow[-n])

    for n in range(1, N + 1):
        for typ, perm in levels.get(n, []):
            if typ == 0:
                for k in range(1, N - n + 1):
                    add(n + k, 1, compose(ypow[k], perm))
                    add(n + k, 1, compose(ypow[-k], perm))
            else:
                if n + 1 <= N:
                    add(n + 1, 0, compose(x, perm))
                if n + 2 <= N:
                    add(n + 2, 0, compose(x2, perm))
        levels.pop(n, None)

    fc = free_counts(N)
    rows = []
    # Reconstruct cumulative distinct counts by state length.
    # seen_perms is global, so recompute per length from best.
    for n in range(1, N + 1):
        rows.append(dict(length=n, free_ball=fc[n],
                         states=sum(1 for (t, p), l in best.items() if l <= n)))

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="contracting_top_ball",
        N=N, free_ball=fc[N], distinct_perms=len(seen_perms),
        states=len(best), rows=rows, wall_s=time.time() - t0,
        note="level-2 group G_2=A5 wr A7 against the free model C_3*Z",
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("length\tfree_ball\tstates\n")
        for r in rows:
            fh.write("%d\t%d\t%d\n"
                     % (r["length"], r["free_ball"], r["states"]))
    print("N", N, "free ball", fc[N], "distinct perms", len(seen_perms),
          "states", len(best), "wall %.2f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
