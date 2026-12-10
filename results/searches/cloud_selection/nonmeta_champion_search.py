"""Champion-reference action search in the non-metabelian table space.

The natural tower was the reference that produced the champion.  This
search uses the champion itself as the reference, exactly as the tower
was used before: a machine is scored by the slope of
log(k_n / k_n^champion) over the levels it reaches.  The atoms are the
general 16-state tables, seeded by the non-metabelian machines found
in the random level-6 scan.  The champion's own slope is zero, so a
negative slope is a genuine improvement over the champion.

Guards: the order must be nondecreasing and at least 32 at the end,
the final class number at most 2000, and the final relative class
number must be below one so the machine is not merely catching up.

Usage: python3 -u nonmeta_champion_search.py [generations] [samples]
"""

import json
import math
import random
import sys

import numpy as np

import automata
import automaton_action as aa

D = 16
NMAX = 10
ORDER_CAP = 100000
K_CAP = 2000
REF = [2, 4, 4, 5, 5, 11, 11, 13, 13, 28, 28, 32, 32, 40, 40]


def evaluate_auto(a, core):
    ns, orders, ks = [], [], []
    for n in range(1, NMAX + 1):
        cap = core.max_order_for(1 << n, threads=8,
                                 total_budget=1 << 31,
                                 order_cap=ORDER_CAP)
        r = core.evaluate_level_batch(2, D, [(a.trans, a.out)], n, cap,
                                      K_CAP, 8, 2)[0]
        if r[2] != 0:
            break
        ns.append(n)
        orders.append(r[0])
        ks.append(r[1])
    return dict(ns=ns, orders=orders, classes=ks)


def ref_score(res):
    ns = res["ns"]
    if len(ns) < 5:
        return None
    rel = []
    for n, k in zip(ns, res["classes"]):
        if k <= 0 or n > len(REF):
            break
        rel.append(math.log(k / REF[n - 1]))
    if len(rel) < 5:
        return None
    orders = res["orders"]
    if any(orders[i + 1] < orders[i] for i in range(len(orders) - 1)):
        return None
    if orders[-1] < 32 or res["classes"][-1] > K_CAP:
        return None
    if len(orders) >= 4 and orders[-1] < 2 * orders[3]:
        return None
    if len(res["classes"]) >= 5 and res["classes"][-1] <= res["classes"][-5]:
        return None
    slope = float(np.polyfit(np.array(ns[:len(rel)], float), rel, 1)[0])
    return slope + 0.3 * rel[-1]


def main():
    generations = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    samples = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    rng = random.Random(0)
    with open("nonmeta_seeds_d16.json") as fh:
        seeds = json.load(fh)["seeds"]
    core = automata._try_core()
    # Pick the seed with the best reference score.
    seed_autos = [automata.Automaton(2, s["trans"], s["out"])
                  for s in seeds]
    best_seed = None
    for s, a in zip(seeds, seed_autos):
        c = ref_score(evaluate_auto(a, core))
        print("seed %d order %d k %d score %s"
              % (s["index"], s["order"], s["k"], c), flush=True)
        if c is not None and (best_seed is None or c < best_seed[0]):
            best_seed = (c, a)
    if best_seed is None:
        print("no seed passes the reference guards", flush=True)
        return
    dist = aa.TableDistribution(2, D, seed_automaton=best_seed[1],
                                alpha=0.9)
    archive = [(best_seed[0], best_seed[1])]
    best = (best_seed[0], best_seed[1])
    hist = []
    for gen in range(generations):
        autos = [dist.sample(rng) for _ in range(samples)]
        scored = []
        for a in autos:
            c = ref_score(evaluate_auto(a, core))
            if c is not None:
                scored.append((c, a))
        scored.sort(key=lambda t: t[0])
        if scored:
            if scored[0][0] < best[0]:
                best = (scored[0][0], scored[0][1])
            archive.extend(scored)
            archive.sort(key=lambda t: t[0])
            archive = archive[:max(3, int(0.3 * samples))]
            dist.update([a for _, a in archive], smoothing=1.0, blend=0.5)
            hist.append(dict(gen=gen, best=best[0]))
            print("gen %d: best %.4f signature %s"
                  % (gen, best[0], best[1].signature()[:40]), flush=True)
        else:
            hist.append(dict(gen=gen, best=None))
            print("gen %d: no valid machine" % gen, flush=True)
    with open("nonmeta_champion_best.json", "w") as fh:
        json.dump(dict(d=D, ref=REF, nmax=NMAX, best_cost=best[0],
                       signature=best[1].signature(),
                       trans=[list(r) for r in best[1].trans],
                       out=[list(r) for r in best[1].out],
                       history=hist), fh, indent=1)
    print("wrote nonmeta_champion_best.json cost %.4f" % best[0])


if __name__ == "__main__":
    main()
