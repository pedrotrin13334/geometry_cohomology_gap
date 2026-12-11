#!/usr/bin/env python3
"""Level-3 contraction test for the corrected tower.

G_3 = G_2 x_{C_2} (A_5 wr C_2), with G_2 of order 28,800 and G_3 of
order 103,680,000.  The tree has vertices

    (i_3, j_3, i_2, j_2, i_1, k_1),

400 points at m_t = 5.  The four fixed generators are A,B,C,D.

The script BFS the level-3 word ball up to a cap, computes the two root
sections of each element, and measures their word length in the section
group (at most about 28,800 elements).

Outputs: grigorchuk_contraction_test3.json and .tsv.
"""

import array
import json
import os
import sys
import time
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "grigorchuk_contraction_test3.json")
TSV = os.path.join(HERE, "grigorchuk_contraction_test3.tsv")

D = 3
M = 5
RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
CAP = int(sys.argv[2]) if len(sys.argv) > 2 else 300000
BALL_ONLY = len(sys.argv) > 3 and sys.argv[3] == 'ballonly'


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


def pack(p):
    return array.array('H', p).tobytes()


def unpack(b):
    return list(array.array('H', b))


def bfd(gens, cap=10 ** 7, max_radius=None):
    ident = pack(list(range(len(gens[0]))))
    dist = {ident: 0}
    front = {ident}
    r = 0
    while front:
        r += 1
        if max_radius is not None and r > max_radius:
            break
        nxt = set()
        for p in front:
            pl = unpack(p)
            for g in gens:
                q = compose(g, pl)
                key = pack(q)
                if key not in dist:
                    dist[key] = r
                    nxt.add(key)
                    if len(dist) > cap:
                        return dist
        front = nxt
    return dist


def main():
    t0 = time.time()
    a = [None] * (D + 1)
    b = [None] * (D + 1)
    ai = [None] * (D + 1)
    bi = [None] * (D + 1)
    for t in range(2, D + 1):
        a[t] = cycle_perm(M, [0, 1, 2])
        b[t] = cycle_perm(M, list(range(M)))
        ai[t] = invert(a[t])
        bi[t] = invert(b[t])

    def apply(stage, v, gen):
        if stage == 1:
            i, k = v[0], v[1]
            return {'A': (1 - i, k), 'a': (1 - i, k),
                    'B': (i, 1 - k), 'b': (i, 1 - k),
                    'C': (1 - i, 1 - k if i == 0 else k),
                    'c': (1 - i, 1 - k if i == 1 else k),
                    'D': (i, k if i == 0 else 1 - k),
                    'd': (i, k if i == 0 else 1 - k)}[gen]
        i, j = v[0], v[1]
        rest = v[2:]
        if gen in ('A', 'a', 'C', 'c'):
            ni = 1 - i
        else:
            ni = i
        if gen in ('A', 'a', 'C', 'c'):
            nj = (a[stage][j] if gen in ('A', 'C') else ai[stage][j]) \
                if i == 0 else j
        else:
            nj = b[stage][j] if gen in ('B', 'D') else bi[stage][j]
        return (ni, nj) + apply(stage - 1, rest, gen)

    verts = []
    for i3 in range(2):
        for j3 in range(M):
            for i2 in range(2):
                for j2 in range(M):
                    for i1 in range(2):
                        for k in range(2):
                            verts.append((i3, j3, i2, j2, i1, k))
    index = {v: i for i, v in enumerate(verts)}
    print("vertices", len(verts), flush=True)

    gens = []
    for g in ('A', 'B', 'C', 'D', 'a', 'b', 'c', 'd'):
        gens.append([index[apply(D, v, g)] for v in verts])

    dist = bfd(gens, cap=CAP)
    print("ball states", len(dist), flush=True)

    if BALL_ONLY:
        balls = []
        for r in range(0, RMAX + 1):
            balls.append(sum(1 for d in dist.values() if d <= r))
        print("balls", balls, flush=True)
        data = dict(
            generated=datetime.now(timezone.utc).isoformat(),
            source="grigorchuk_contraction_test3_ballonly",
            level=3, m=M, Rmax=RMAX, cap=CAP,
            vertices=len(verts), ball_states=len(dist), balls=balls,
            wall_s=time.time() - t0,
            note="level-3 word ball only; section group not computed",
        )
        with open(os.path.join(HERE, "grigorchuk_contraction_test3_ball.json"),
                  "w") as fh:
            json.dump(data, fh, indent=1)
        print("wall %.2f s" % (time.time() - t0))
        return

    def section(g, top):
        sec = [0] * (M * 2 * M * 2 * 2)
        for v in verts:
            if v[0] != top:
                continue
            img = verts[g[index[v]]]
            j3, i2, j2, i1, k = img[1], img[2], img[3], img[4], img[5]
            src = ((((v[1] * 2 + v[2]) * M + v[3]) * 2 + v[4]) * 2 + v[5])
            dst = ((((j3 * 2 + i2) * M + j2) * 2 + i1) * 2 + k)
            sec[src] = dst
        return sec

    sec_gens = []
    for g in gens:
        for top in (0, 1):
            sec_gens.append(section(g, top))
    sec_dist = bfd(sec_gens, max_radius=RMAX)
    print("section ball", len(sec_dist), flush=True)

    rows = []
    for r in range(1, RMAX + 1):
        maxlen = 0
        count = 0
        for key, d in dist.items():
            if d != r:
                continue
            count += 1
            g = list(key)
            for top in (0, 1):
                s = pack(section(g, top))
                ell = sec_dist.get(s)
                if ell is None:
                    ell = RMAX + 1
                maxlen = max(maxlen, ell)
        rows.append(dict(R=r, elements=count, max_section=maxlen))
        print("R", r, "elements", count, "max_section", maxlen, flush=True)
        if count == 0 and r > 3:
            break

    data = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="grigorchuk_contraction_test3",
        level=3, m=M, Rmax=RMAX, cap=CAP,
        ball_states=len(dist), section_group=len(sec_dist),
        rows=rows, wall_s=time.time() - t0,
        note="root-section lengths at level 3",
    )
    with open(OUT, "w") as fh:
        json.dump(data, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("R\telements\tmax_section\n")
        for row in rows:
            fh.write("%d\t%d\t%d\n"
                     % (row["R"], row["elements"], row["max_section"]))
    print("wall %.2f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
