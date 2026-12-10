"""Map the cloud tower's growth rates, not its exact level data.

The cloud tower gives (order, classes) = (512, 32), (1024, 34),
(2048, 38) at levels 13, 14 and 15.  Its two rates are the order
exponent 1.0 per level (a doubling at every step) and the class rate
(log 38 - log 32) / 2.  The exact-count mapping search demanded the
intermediate class numbers as well, which is not rate-invariant: the
level data may be changed by bounded factors and bounded shifts
without changing either rate.  This search scores the two rates, with
a band of factor 2 around each target level value so the machine stays
in the cloud's coarse growth class.  The band is what keeps the path
from being changed so much that the rates are matched by a different
growth profile.

Usage: python3 tower_mapping_rate_search.py [generations] [samples]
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
# Rates of the cloud tower over levels 13 to 15.
EK_TARGET = (math.log(38.0) - math.log(32.0)) / 2.0
EO_TARGET = 1.0
BAND = 2.0
BUDGET = 1 << 31


def score(res):
    ns = res["ns"]
    if not ns or ns[-1] < TARGET_LEVELS[-1]:
        return None
    idx = {n: i for i, n in enumerate(ns)}
    for n in TARGET_LEVELS:
        if n not in idx:
            return None
    o13 = res["orders"][idx[13]]
    o15 = res["orders"][idx[15]]
    k13 = res["classes"][idx[13]]
    k15 = res["classes"][idx[15]]
    if o13 <= 0 or o15 <= 0 or k13 <= 0 or k15 <= 0:
        return None
    e_k = (math.log(k15) - math.log(k13)) / 2.0
    e_o = (math.log(o15, 2) - math.log(o13, 2)) / 2.0
    cost = ((e_k - EK_TARGET) / EK_TARGET) ** 2
    cost += ((e_o - EO_TARGET) / EO_TARGET) ** 2
    if o15 < 64:
        cost += 10.0
    for n, tk, to in zip(TARGET_LEVELS, TARGET_KS, TARGET_ORDERS):
        k = res["classes"][idx[n]]
        o = res["orders"][idx[n]]
        if not (tk / BAND <= k <= tk * BAND):
            cost += 10.0 + 2.0 * abs(math.log(k / tk))
        if not (to / BAND <= o <= to * BAND):
            cost += 10.0 + 2.0 * abs(math.log(o / to))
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
        with open("tower_mapping_rate_best.json", "w") as fh:
            json.dump(dict(m=M, target_levels=TARGET_LEVELS,
                           target_orders=TARGET_ORDERS,
                           target_ks=TARGET_KS, ek_target=EK_TARGET,
                           eo_target=EO_TARGET, band=BAND,
                           best_cost=best[0], best_ks=best[2]["classes"],
                           best_orders=best[2]["orders"], params=best[1],
                           history=hist), fh, indent=1)
        print("wrote tower_mapping_rate_best.json cost %.4f" % best[0])


if __name__ == "__main__":
    main()
