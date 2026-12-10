"""Cloud-reference action search in the open-chain nested template.

The cloud tower's class numbers at levels 13 to 15, [32, 34, 38], are
the reference.  Machines are scored by the slope of
log(k_n / k_cloud_n) over those levels, the same relative-action
functional used for the natural tower, now in the open-chain template.

The open-chain lift makes a[x][m-1] the coupling from the new top bit
into the old top.  At the champion lift it is zero, so the new column
starts passive, and the search can turn the coupling on.  A factor-2
band around the cloud level values keeps the machine in the cloud's
size class, and the order sequence must be nondecreasing.

Usage: python3 open_chain_cloud_search.py [generations] [samples]
"""

import json
import math
import os
import random
import sys

import numpy as np

import large_search as ls
from open_chain import open_chain_automaton

# Replace the cyclic builder everywhere in large_search.
ls.bitwise_automaton = open_chain_automaton

M = int(os.environ.get("OC_M", "5"))
SEED_FILE = os.environ.get("OC_SEED", "seed_constrained_m4.json")
LEVELS = [13, 14, 15]
KCLOUD = np.array([32.0, 34.0, 38.0])
OCLOUD = np.array([512.0, 1024.0, 2048.0])
BAND = 2.0
BUDGET = 1 << 31


def score(res):
    ns = res["ns"]
    if not ns or ns[-1] < 15:
        return None
    idx = {n: i for i, n in enumerate(ns)}
    if any(n not in idx for n in LEVELS):
        return None
    ks = np.array([float(res["classes"][idx[n]]) for n in LEVELS])
    orders = [res["orders"][idx[n]] for n in LEVELS]
    if np.any(ks <= 0) or any(o <= 0 for o in orders):
        return None
    if orders[-1] < 512:
        return None
    if orders[1] < orders[0] or orders[2] < orders[1]:
        return None
    # The cloud tower doubles at every level.  At least one full
    # doubling over the two steps keeps the machine from matching the
    # reference with a flat finite plateau.
    if orders[2] < 2 * orders[0]:
        return None
    cost = 0.0
    for n, tk, tk_o in zip(LEVELS, KCLOUD, OCLOUD):
        k = res["classes"][idx[n]]
        o = res["orders"][idx[n]]
        if not (tk / BAND <= k <= tk * BAND):
            cost += 10.0 + 2.0 * abs(math.log(k / tk))
        if not (tk_o / BAND <= o <= tk_o * BAND):
            cost += 10.0 + 2.0 * abs(math.log(o / tk_o))
    t = np.log(ks / KCLOUD)
    slope = float(np.polyfit(np.array(LEVELS, float), t, 1)[0])
    return slope + cost


def main():
    generations = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    samples = int(sys.argv[2]) if len(sys.argv) > 2 else 32
    rng = random.Random(0)
    with open(SEED_FILE) as fh:
        seed0 = json.load(fh)["best"]["best_params"]
    seed = ls.embed_params(seed0, M) if M > len(seed0["a"][0]) else seed0
    dist = ls.BitDistribution(M, seed_params=seed, alpha=0.3)
    archive = []
    best = None
    hist = []
    seed_res = ls.evaluate_params([seed], M, 15, threads=0,
                                  cap=100000, kcap=5000, budget=BUDGET)[0]
    seed_cost = score(seed_res)
    if seed_cost is not None:
        best = (seed_cost, seed, seed_res)
        archive.append((seed_cost, seed))
        print("seed cost %.4f ks %s orders %s"
              % (seed_cost, seed_res["classes"], seed_res["orders"]),
              flush=True)
    for gen in range(generations):
        params = [dist.sample(rng, 0.2) for _ in range(samples)]
        res = ls.evaluate_params(params, M, 15, threads=0,
                                 cap=100000, kcap=5000, budget=BUDGET)
        scored = []
        for p, r in zip(params, res):
            c = score(r)
            if c is not None:
                scored.append((c, p, r))
        scored.sort(key=lambda t: t[0])
        if scored:
            if best is None or scored[0][0] < best[0]:
                best = (scored[0][0], scored[0][1], scored[0][2])
            archive.extend((c, p) for c, p, _ in scored)
            archive.sort(key=lambda t: t[0])
            archive = archive[:max(4, int(0.3 * samples))]
            dist.update([p for _, p in archive], smoothing=1.0, blend=0.5)
            hist.append(dict(gen=gen, best=best[0]))
            print("gen %d: best cost %.4f ks %s orders %s"
                  % (gen, best[0], best[2]["classes"], best[2]["orders"]),
                  flush=True)
        else:
            hist.append(dict(gen=gen, best=None))
            print("gen %d: no valid machine" % gen, flush=True)
    if best is not None:
        with open("open_chain_cloud_best.json", "w") as fh:
            json.dump(dict(m=M, levels=LEVELS, k_cloud=KCLOUD.tolist(),
                           best_cost=best[0], best_ks=best[2]["classes"],
                           best_orders=best[2]["orders"], params=best[1],
                           history=hist, seed_file=SEED_FILE), fh, indent=1)
        print("wrote open_chain_cloud_best.json cost %.4f" % best[0])


if __name__ == "__main__":
    main()
