"""Map the cloud tower back into the automata space by invariants.

The extended cloud's tower gives the target path at levels 13, 14 and
15: (order, classes) = (512, 32), (1024, 34), (2048, 38).  A
cross-entropy search over the m = 5 template minimises the deviation
of a machine's C-core level data from that path, so the cloud tower
itself is the seed/target of the action optimisation.  The search is
broad rather than local: the distribution starts at the champion lift
but samples the whole template.

Usage: python3 tower_mapping_search.py [generations] [samples]
"""

import json
import math
import os
import random
import sys

import large_search as ls

M = int(os.environ.get("MAP_M", "5"))
SEED_FILE = os.environ.get("MAP_SEED", "seed_cloud_m5.json")
TARGET_LEVELS = [13, 14, 15]
TARGET_ORDERS = [512, 1024, 2048]
TARGET_KS = [32, 34, 38]
BUDGET = 1 << 31


def score(res):
    ns = res["ns"]
    if not ns or ns[-1] < TARGET_LEVELS[-1]:
        return None
    idx = {n: i for i, n in enumerate(ns)}
    cost = 0.0
    for n, to, tk in zip(TARGET_LEVELS, TARGET_ORDERS, TARGET_KS):
        if n not in idx:
            return None
        i = idx[n]
        o = res["orders"][i]
        k = res["classes"][i]
        if o <= 0 or k <= 0:
            return None
        cost += (math.log(o / to)) ** 2
        cost += ((k - tk) / tk) ** 2
        if o < 64:
            cost += 10.0
    return cost


def main():
    generations = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    samples = int(sys.argv[2]) if len(sys.argv) > 2 else 24
    rng = random.Random(0)
    with open(SEED_FILE) as fh:
        seed = json.load(fh)["best"]["best_params"]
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
                  % (gen, best[0], best[2]["classes"],
                     best[2]["orders"]), flush=True)
        else:
            hist.append(dict(gen=gen, best=None))
            print("gen %d: no machine reaching level 15" % gen, flush=True)
    if best is not None:
        with open("tower_mapping_best.json", "w") as fh:
            json.dump(dict(m=M, target_levels=TARGET_LEVELS,
                           target_orders=TARGET_ORDERS,
                           target_ks=TARGET_KS, best_cost=best[0],
                           best_ks=best[2]["classes"],
                           best_orders=best[2]["orders"],
                           params=best[1], history=hist), fh, indent=1)
        print("wrote tower_mapping_best.json cost %.4f" % best[0])


if __name__ == "__main__":
    main()
