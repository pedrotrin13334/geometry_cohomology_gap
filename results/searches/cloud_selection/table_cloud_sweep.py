"""Exhaustive one-entry sweep of the 16-state table around the champion.

Every single transition change and every single output change of the
champion's 16-state table is evaluated at levels 13, 14 and 15 and
scored by the cloud-relative action.  The evaluation calls the C core
directly: the wrapper automaton_action.evaluate_automata sends order
cap hits to GAP, which made a 496-machine sweep intractable.  A machine
whose level-10 order exceeds the level-15 band upper bound is rejected
without further evaluation, since the level order is nondecreasing.

Usage: python3 -u table_cloud_sweep.py
"""

import json

import automata
import large_search as ls
import table_cloud_search as tcs

LEVELS = [13, 14, 15]
ORDER_CAP = 4096
K_CAP = 200
THREADS = 8


def level_batch(core, autos, n):
    d = autos[0].d
    cap = core.max_order_for(1 << n, threads=THREADS,
                             total_budget=1 << 31,
                             order_cap=ORDER_CAP)
    tables = [(a.trans, a.out) for a in autos]
    return core.evaluate_level_batch(2, d, tables, n, cap, K_CAP,
                                     THREADS, 2)


def main():
    with open("champion_m4.json") as fh:
        params = json.load(fh)["params"]
    base = ls.bitwise_automaton(params, 4)
    d = base.d
    variants = []
    labels = []
    for s in range(d):
        for x in range(base.q):
            for t in range(d):
                if t == base.trans[s][x]:
                    continue
                trans = [list(row) for row in base.trans]
                trans[s][x] = t
                variants.append(automata.Automaton(base.q, trans, base.out))
                labels.append(("trans", s, x, t))
        other = (1, 0) if tuple(base.out[s]) == (0, 1) else (0, 1)
        out = [list(row) for row in base.out]
        out[s] = other
        variants.append(automata.Automaton(base.q, base.trans, out))
        labels.append(("out", s, None, None))
    print("variants %d" % len(variants), flush=True)
    core = automata._try_core()
    r10 = level_batch(core, variants, 10)
    keep = [i for i, r in enumerate(r10)
            if r[2] == 0 and 0 < r[0] <= ORDER_CAP]
    print("survivors at level 10 %d" % len(keep), flush=True)
    alive = list(keep)
    data = {i: dict(ns=[], orders=[], classes=[]) for i in keep}
    for n in LEVELS:
        autos = [variants[i] for i in alive]
        rn = level_batch(core, autos, n)
        nxt = []
        for i, (order, classes, status) in zip(alive, rn):
            if status == 0 and order <= ORDER_CAP and classes <= K_CAP:
                data[i]["ns"].append(n)
                data[i]["orders"].append(order)
                data[i]["classes"].append(classes)
                nxt.append(i)
        alive = nxt
        print("level %d: alive %d" % (n, len(alive)), flush=True)
    scored = []
    for i in alive:
        c = tcs.cloud_score(data[i])
        if c is not None:
            scored.append((c, labels[i], data[i]["classes"],
                           data[i]["orders"]))
    scored.sort(key=lambda x: x[0])
    print("valid variants %d" % len(scored), flush=True)
    for c, lab, ks, orders in scored[:12]:
        print("cost %.4f %s ks13-15 %s orders13-15 %s"
              % (c, lab, ks, orders), flush=True)
    with open("table_cloud_sweep.json", "w") as fh:
        json.dump(dict(n=len(variants), valid=len(scored),
                       best=[dict(cost=c, label=lab, ks=ks, orders=orders)
                             for c, lab, ks, orders in scored[:25]]),
                  fh, indent=1)
    print("wrote table_cloud_sweep.json", flush=True)


if __name__ == "__main__":
    main()
