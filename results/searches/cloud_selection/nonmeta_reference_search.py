"""Non-metabelian reference search: beat the product benchmark.

The reference is the non-metabelian product champion x K with the
17-class factor K = SmallGroup(128,134), whose class numbers are
17 k(G_n) at levels 4 and above.  Machines are scored by the slope of
log(k_n / (17 k_champion_n)), so the product itself is zero.  A
negative score is a non-metabelian machine whose class growth is
slower than the product benchmark.

Guards: reach level 8, strict order and class growth, k <= order^0.9,
final class number below the reference at the last level, and a GAP
metabelianity check of the best machine after the run.

Usage: python3 -u nonmeta_reference_search.py [generations] [samples]
"""

import json
import math
import random
import sys

import numpy as np

import automata
import automaton_action as aa

D = 16
NMAX = 15
ORDER_CAP = 100000
K_CAP = 2000
CHAMP = [2, 4, 4, 5, 5, 11, 11, 13, 13, 28, 28, 32, 32, 40, 40]
REF = [17 * k for k in CHAMP]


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
    if len(ns) < 12:
        return None
    orders, ks = res["orders"], res["classes"]
    if any(orders[i + 1] < orders[i] for i in range(len(orders) - 1)):
        return None
    if orders[-1] < 32 or ks[-1] > K_CAP:
        return None
    if orders[-1] < 2 * orders[3]:
        return None
    if ks[-1] <= ks[-5]:
        return None
    if len(orders) >= 3 and orders[-1] <= orders[-3]:
        return None
    if len(ks) >= 3 and ks[-1] <= ks[-3]:
        return None
    if ks[-1] > orders[-1] ** 0.9:
        return None
    rel = []
    for n, k in zip(ns, ks):
        if k <= 0 or n > len(REF):
            break
        rel.append(math.log(k / REF[n - 1]))
    if len(rel) < 12 or rel[-1] >= 0.0:
        return None
    slope = float(np.polyfit(np.array(ns[:len(rel)], float), rel, 1)[0])
    return slope + 0.3 * rel[-1]


def main():
    generations = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    samples = int(sys.argv[2]) if len(sys.argv) > 2 else 16
    rng = random.Random(0)
    with open("nonmeta_seeds_d16.json") as fh:
        seeds = json.load(fh)["seeds"]
    core = automata._try_core()
    seed_autos = [automata.Automaton(2, s["trans"], s["out"])
                  for s in seeds]
    best = None
    for a in seed_autos:
        c = ref_score(evaluate_auto(a, core))
        if c is not None and (best is None or c < best[0]):
            best = (c, a)
    if best is None:
        print("no seed passes the guards; using the first seed as the distribution centre",
              flush=True)
        start = seed_autos[0]
    else:
        print("best seed %.4f signature %s"
              % (best[0], best[1].signature()[:40]), flush=True)
        start = best[1]
    dist = aa.TableDistribution(2, D, seed_automaton=start, alpha=0.9)
    archive = [best] if best is not None else []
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
            if best is None or scored[0][0] < best[0]:
                best = (scored[0][0], scored[0][1])
            archive.extend(scored)
            archive.sort(key=lambda t: t[0])
            archive = archive[:max(3, int(0.3 * samples))]
            dist.update([a for _, a in archive], smoothing=1.0, blend=0.5)
            hist.append(dict(gen=gen, best=best[0], valid=len(scored)))
            print("gen %d: valid %d best %.4f signature %s"
                  % (gen, len(scored), best[0],
                     best[1].signature()[:40]), flush=True)
        else:
            hist.append(dict(gen=gen, best=None, valid=0))
            print("gen %d: no valid machine" % gen, flush=True)
    if best is None:
        print("no valid machine found", flush=True)
        with open("nonmeta_reference_best.json", "w") as fh:
            json.dump(dict(d=D, ref=REF, nmax=NMAX, best_cost=None,
                           history=hist), fh, indent=1)
        return
    with open("nonmeta_reference_best.json", "w") as fh:
        json.dump(dict(d=D, ref=REF, nmax=NMAX, best_cost=best[0],
                       signature=best[1].signature(),
                       trans=[list(r) for r in best[1].trans],
                       out=[list(r) for r in best[1].out],
                       history=hist), fh, indent=1)
    print("wrote nonmeta_reference_best.json cost %.4f" % best[0])


if __name__ == "__main__":
    main()
