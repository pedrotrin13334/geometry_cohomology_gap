"""Cloud-reference action search in the affine F_2^m template.

The atoms are the affine automata of affine_template.py: f_x(s) =
L_x s + t_x with an arbitrary binary matrix, and an output swap given
by parity(s AND ell) XOR c.  The cyclic bitwise champion is the
special case L_x = I + A_x, so the champion is the seed.

The score is the cloud-relative action over levels 13 to 15.  The
evaluation calls the C core directly.  A level-10 screen with the
level-15 band upper bound rejects blow-ups before the three cloud
levels are computed.

Usage: python3 -u affine_cloud_search.py [generations] [samples]
"""

import json
import math
import os
import random
import sys

import numpy as np

import affine_template as at
import automata
import table_cloud_search as tcs

M = int(os.environ.get("AFF_M", "4"))
ORDER_CAP = 4096
K_CAP = 200
THREADS = 8
EPS = 0.1


def nbits(m):
    return 2 * (m * m + m) + m + 1


def flatten(params, m):
    bits = []
    for x in range(2):
        for row in params["L"][x]:
            bits.extend(bit & 1 for bit in row)
        bits.extend(bit & 1 for bit in params["t"][x])
    bits.extend(bit & 1 for bit in params["ell"])
    bits.append(params["c"] & 1)
    return bits


def unflatten(bits, m):
    pos = 0
    L = []
    t = []
    for x in range(2):
        rows = []
        for j in range(m):
            rows.append(list(bits[pos:pos + m]))
            pos += m
        L.append(rows)
        t.append(list(bits[pos:pos + m]))
        pos += m
    ell = list(bits[pos:pos + m])
    pos += m
    c = bits[pos]
    return dict(L=L, t=t, ell=ell, c=c)


class BitDist:
    def __init__(self, nb, seed_bits, alpha=0.9):
        self.p = []
        for i in range(nb):
            p = (1 - alpha) * 0.5 + alpha * seed_bits[i]
            self.p.append(min(1 - EPS, max(EPS, p)))

    def sample(self, rng, uniform_mix=0.0):
        if uniform_mix > 0.0 and rng.random() < uniform_mix:
            return [rng.randint(0, 1) for _ in self.p]
        return [1 if rng.random() < p else 0 for p in self.p]

    def update(self, elites, smoothing=1.0, blend=0.5):
        n = len(elites)
        if n == 0:
            return
        for j in range(len(self.p)):
            cnt = sum(e[j] for e in elites)
            new = (cnt + smoothing) / (n + 2 * smoothing)
            p = (1 - blend) * self.p[j] + blend * new
            self.p[j] = min(1 - EPS, max(EPS, p))


def level_batch(core, autos, n):
    d = autos[0].d
    cap = core.max_order_for(1 << n, threads=THREADS,
                             total_budget=1 << 31,
                             order_cap=ORDER_CAP)
    tables = [(a.trans, a.out) for a in autos]
    return core.evaluate_level_batch(2, d, tables, n, cap, K_CAP,
                                     THREADS, 2)


def evaluate_bits(bits_list, m, core):
    autos = [at.affine_automaton(unflatten(b, m), m) for b in bits_list]
    r10 = level_batch(core, autos, 10)
    keep = [i for i, r in enumerate(r10)
            if r[2] == 0 and 0 < r[0] <= ORDER_CAP]
    data = {i: dict(ns=[], orders=[], classes=[]) for i in keep}
    alive = list(keep)
    for n in [13, 14, 15]:
        if not alive:
            break
        rn = level_batch(core, [autos[i] for i in alive], n)
        nxt = []
        for i, (order, classes, status) in zip(alive, rn):
            if status == 0 and order <= ORDER_CAP and classes <= K_CAP:
                data[i]["ns"].append(n)
                data[i]["orders"].append(order)
                data[i]["classes"].append(classes)
                nxt.append(i)
        alive = nxt
    return autos, data


def main():
    generations = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    samples = int(sys.argv[2]) if len(sys.argv) > 2 else 32
    rng = random.Random(0)
    with open("champion_m4.json") as fh:
        champ = json.load(fh)["params"]
    seed_params = at.champion_params(champ, M)
    seed_bits = flatten(seed_params, M)
    dist = BitDist(nbits(M), seed_bits)
    core = automata._try_core()
    archive = []
    best = None
    hist = []
    autos, data = evaluate_bits([seed_bits], M, core)
    if 0 in data:
        c = tcs.cloud_score(data[0])
        if c is not None:
            best = (c, seed_bits, data[0])
            archive.append((c, seed_bits))
            print("seed cost %.4f ks %s orders %s"
                  % (c, data[0]["classes"], data[0]["orders"]), flush=True)
        else:
            print("seed rejected by score", flush=True)
    else:
        print("seed rejected by screen", flush=True)
    for gen in range(generations):
        bits_list = [dist.sample(rng, 0.05) for _ in range(samples)]
        autos, data = evaluate_bits(bits_list, M, core)
        scored = []
        for i, b in enumerate(bits_list):
            if i not in data:
                continue
            c = tcs.cloud_score(data[i])
            if c is not None:
                scored.append((c, b, data[i]))
        scored.sort(key=lambda t: t[0])
        if scored:
            if best is None or scored[0][0] < best[0]:
                best = (scored[0][0], scored[0][1], scored[0][2])
            archive.extend((c, b) for c, b, _ in scored)
            archive.sort(key=lambda t: t[0])
            archive = archive[:max(4, int(0.3 * samples))]
            dist.update([b for _, b in archive], smoothing=1.0, blend=0.5)
            hist.append(dict(gen=gen, best=best[0]))
            print("gen %d: best cost %.4f ks %s orders %s"
                  % (gen, best[0], best[2]["classes"], best[2]["orders"]),
                  flush=True)
        else:
            hist.append(dict(gen=gen, best=None))
            print("gen %d: no valid machine" % gen, flush=True)
    if best is not None:
        with open("affine_cloud_best.json", "w") as fh:
            json.dump(dict(m=M, nbits=nbits(M), best_cost=best[0],
                           best_ks=best[2]["classes"],
                           best_orders=best[2]["orders"],
                           bits=best[1],
                           params=unflatten(best[1], M),
                           signature=at.affine_automaton(
                               unflatten(best[1], M), M).signature(),
                           history=hist), fh, indent=1)
        print("wrote affine_cloud_best.json cost %.4f" % best[0])


if __name__ == "__main__":
    main()
