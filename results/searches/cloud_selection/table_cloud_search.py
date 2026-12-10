"""Cloud-reference action search over the full 16-state automaton space.

The bitwise template was a 5m-bit slice of the self-similar automata
with d = 2^m states.  This search drops the template: the atoms are
arbitrary 16-state automata over two letters, and the distribution is
the table cross-entropy of automaton_action.TableDistribution.  The
seed is the champion's own 16-state table, whose level-13 quotient
G13 is the base of the cloud tower.

The score is the cloud-relative action: the slope of
log(k_n / k_cloud_n) over levels 13, 14, 15, with a factor-2 band
around the cloud level values.  The order must be nondecreasing and
must at least double over the two steps, which rejects the finite
order-1024 plateau that the open-chain search found.

Usage: python3 table_cloud_search.py [generations] [samples]
"""

import json
import math
import os
import random
import sys

import numpy as np

import automaton_action as aa
import large_search as ls

D = int(os.environ.get("TABLE_D", "16"))
LEVELS = [13, 14, 15]
KCLOUD = np.array([32.0, 34.0, 38.0])
OCLOUD = np.array([512.0, 1024.0, 2048.0])
BAND = 2.0


def cloud_score(res):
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
    if orders[1] < orders[0] or orders[2] < orders[1]:
        return None
    if orders[2] < 2 * orders[0]:
        return None
    cost = 0.0
    for n, tk, to in zip(LEVELS, KCLOUD, OCLOUD):
        k = res["classes"][idx[n]]
        o = res["orders"][idx[n]]
        if not (tk / BAND <= k <= tk * BAND):
            cost += 10.0 + 2.0 * abs(math.log(k / tk))
        if not (to / BAND <= o <= to * BAND):
            cost += 10.0 + 2.0 * abs(math.log(o / to))
    t = np.log(ks / KCLOUD)
    slope = float(np.polyfit(np.array(LEVELS, float), t, 1)[0])
    return slope + cost


def main():
    generations = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    samples = int(sys.argv[2]) if len(sys.argv) > 2 else 32
    rng = random.Random(0)
    with open("champion_m4.json") as fh:
        champ_params = json.load(fh)["params"]
    seed_a = ls.bitwise_automaton(champ_params, 4)
    dist = aa.TableDistribution(2, D, seed_automaton=seed_a, alpha=0.3)
    archive = []
    best = None
    hist = []
    seed_res = aa.evaluate_automata([seed_a], 15, use_c=True, ngens=2,
                                    order_cap=100000, budget=1 << 31)[0]
    seed_cost = cloud_score(seed_res)
    if seed_cost is not None:
        best = (seed_cost, seed_a, seed_res)
        archive.append((seed_cost, seed_a))
        print("seed cost %.4f ks %s orders %s"
              % (seed_cost, seed_res["classes"], seed_res["orders"]),
              flush=True)
    else:
        print("seed rejected", flush=True)
    for gen in range(generations):
        autos = [dist.sample(rng) for _ in range(samples)]
        # Cheap screen to level 10.  Random table mutations blow up at
        # level 15, so only machines that stay small at level 10 are
        # extended to the cloud levels.
        pre = aa.evaluate_automata(autos, 10, use_c=True, ngens=2,
                                   order_cap=5000, kcap=500,
                                   sizecap=5000, budget=1 << 31)
        keep = [a for a, r in zip(autos, pre)
                if r["ns"] and r["ns"][-1] == 10 and r["orders"][-1] <= 5000]
        if keep:
            res = aa.evaluate_automata(keep, 15, use_c=True, ngens=2,
                                       order_cap=20000, budget=1 << 31)
        else:
            res = []
        scored = []
        for a, r in zip(keep, res):
            c = cloud_score(r)
            if c is not None:
                scored.append((c, a, r))
        scored.sort(key=lambda t: t[0])
        if scored:
            if best is None or scored[0][0] < best[0]:
                best = (scored[0][0], scored[0][1], scored[0][2])
            archive.extend((c, a) for c, a, _ in scored)
            archive.sort(key=lambda t: t[0])
            archive = archive[:max(4, int(0.3 * samples))]
            dist.update([a for _, a in archive], smoothing=1.0, blend=0.5)
            hist.append(dict(gen=gen, best=best[0]))
            print("gen %d: best cost %.4f ks %s orders %s"
                  % (gen, best[0], best[2]["classes"], best[2]["orders"]),
                  flush=True)
        else:
            hist.append(dict(gen=gen, best=None))
            print("gen %d: no valid machine" % gen, flush=True)
    if best is not None:
        with open("table_cloud_best.json", "w") as fh:
            json.dump(dict(d=D, levels=LEVELS, k_cloud=KCLOUD.tolist(),
                           best_cost=best[0], best_ks=best[2]["classes"],
                           best_orders=best[2]["orders"],
                           signature=best[1].signature(),
                           trans=[list(r) for r in best[1].trans],
                           out=[list(r) for r in best[1].out],
                           history=hist), fh, indent=1)
        print("wrote table_cloud_best.json cost %.4f" % best[0])


if __name__ == "__main__":
    main()
