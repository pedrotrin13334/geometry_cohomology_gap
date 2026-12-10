"""Product-space search: beat the product benchmark in the 4-ary tree.

The seed is the verified product automaton of the champion with W3 on
the product of two binary trees (the 4-ary tree), 136 states.  The
reference is the class sequence of the product with the 17-class
factor K = SmallGroup(128,134):

    k_ref(n) = 17 * k_champion(n).

The product with W3 has class numbers 20 k_champion(n), so its own
relative action is log(20/17) > 0.  The atoms are general 136-state
tables over the 4-letter alphabet, sampled around the product.  A
machine scores negatively when its class number falls below
17 k_champion(n), which no finite factor of order 128 achieves.

Evaluation uses the C core with ngens=9: the nine generating states
(two champion generators and the seven W3 rooted swaps) are relabelled
to the first nine states.

Usage: python3 -u product_space_search.py [generations] [samples]
"""

import json
import math
import random
import sys

import numpy as np

import automata
import automaton_action as aa

D = 136
Q = 4
NGENS = 9
LEVELS = [4, 5, 6, 7]
CHAMP = [2, 4, 4, 5, 5, 11, 11, 13, 13, 28, 28, 32, 32, 40, 40]
REF = [17 * k for k in CHAMP]


def product_table():
    with open("champion_m4.json") as fh:
        d = json.load(fh)
    transA = d["trans"] + [[16, 16]]
    outA = [[1, 0] if s else [0, 1] for s in d["out_swap"]] + [[0, 1]]
    transB = [[0, 0], [0, 0], [1, 0], [0, 1], [2, 0], [3, 0], [0, 2], [0, 3]]
    outB = [[0, 1], [1, 0]] + [[0, 1]] * 6
    NA, NB = 17, 8
    trans, out = [], []
    for a in range(NA):
        for b in range(NB):
            row = []
            for x in range(2):
                for y in range(2):
                    row.append(transA[a][x] * NB + transB[b][y])
            trans.append(row)
            orow = []
            for x in range(2):
                for y in range(2):
                    orow.append(2 * outA[a][x] + outB[b][y])
            out.append(orow)
    # relabel so the nine generators come first
    gens = [0, 8] + [16 * NB + j for j in range(1, 8)]
    order = gens + [i for i in range(NA * NB) if i not in set(gens)]
    pos = {old: new for new, old in enumerate(order)}
    trans2 = [[pos[t] for t in trans[old]] for old in order]
    out2 = [out[old] for old in order]
    return automata.Automaton(Q, trans2, out2)


def evaluate(a, core):
    ns, orders, ks = [], [], []
    for n in LEVELS:
        cap = core.max_order_for(Q ** n, threads=8,
                                 total_budget=1 << 31,
                                 order_cap=100000)
        r = core.evaluate_level_batch(Q, D, [(a.trans, a.out)], n, cap,
                                      2000, 8, NGENS)[0]
        if r[2] != 0:
            break
        ns.append(n)
        orders.append(r[0])
        ks.append(r[1])
    return dict(ns=ns, orders=orders, classes=ks)


def score(res):
    ns = res["ns"]
    if len(ns) < 4:
        return None
    orders, ks = res["orders"], res["classes"]
    if any(orders[i + 1] < orders[i] for i in range(len(orders) - 1)):
        return None
    if orders[-1] < 32 or ks[-1] > 2000:
        return None
    if len(orders) >= 3 and orders[-1] <= orders[-3]:
        return None
    if len(ks) >= 3 and ks[-1] <= ks[-3]:
        return None
    rel = [math.log(k / REF[n - 1]) for n, k in zip(ns, ks)]
    if rel[-1] >= 0.0:
        return None
    slope = float(np.polyfit(np.array(ns, float), rel, 1)[0])
    return slope + 0.3 * rel[-1]


def main():
    generations = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    samples = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    rng = random.Random(0)
    seed = product_table()
    core = automata._try_core()
    seed_res = evaluate(seed, core)
    print("seed ns %s orders %s classes %s"
          % (seed_res["ns"], seed_res["orders"], seed_res["classes"]),
          flush=True)
    dist = aa.TableDistribution(Q, D, seed_automaton=seed, alpha=0.99)
    best = None
    archive = []
    hist = []
    for gen in range(generations):
        autos = [dist.sample(rng) for _ in range(samples)]
        scored = []
        for a in autos:
            c = score(evaluate(a, core))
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
            print("gen %d: valid %d best %.4f" % (gen, len(scored), best[0]),
                  flush=True)
        else:
            hist.append(dict(gen=gen, best=None, valid=0))
            print("gen %d: no valid machine" % gen, flush=True)
    if best is None:
        print("no machine below the product benchmark", flush=True)
        with open("product_space_best.json", "w") as fh:
            json.dump(dict(d=D, q=Q, ref=REF, best_cost=None,
                           history=hist), fh, indent=1)
        return
    with open("product_space_best.json", "w") as fh:
        json.dump(dict(d=D, q=Q, ref=REF, best_cost=best[0],
                       signature=best[1].signature(),
                       trans=[list(r) for r in best[1].trans],
                       out=[list(r) for r in best[1].out],
                       history=hist), fh, indent=1)
    print("wrote product_space_best.json cost %.4f" % best[0])


if __name__ == "__main__":
    main()
