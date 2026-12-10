"""Exhaustive search of the 8-state template for the cloud tower path.

The m=4 champion's level tower is the tower of an effective 8-state
machine: its reachable states repeat bits 2 and 3, a[x][2] = 0, and
the bits above the third are passive decorations.  The cloud tower was
built on that machine's level-13 group G13, so if the cloud path is
realisable at all inside this effective core, it must be realisable by
one of the 2^15 = 32768 m=3 template machines.  This script evaluates
all of them to level 15 and records the best matches to the cloud
levels (512, 32), (1024, 34), (2048, 38), both exactly and by the
rate-invariant score.  The cross-entropy searches were local and
stalled at the champion, so this is the decisive test of the effective
core family.

Usage: python3 -I exhaustive_m3_cloud_match.py [chunk]
"""

import json
import math
import sys
import time

import large_search as ls

TARGET_LEVELS = [13, 14, 15]
TARGET_ORDERS = [512, 1024, 2048]
TARGET_KS = [32, 34, 38]
EK_TARGET = (math.log(38.0) - math.log(32.0)) / 2.0
EO_TARGET = 1.0
BAND = 2.0
CHUNK = int(sys.argv[1]) if len(sys.argv) > 1 else 256

TOP = 25


def params_of(v):
    bits = [(v >> i) & 1 for i in range(15)]
    return dict(a=[bits[0:3], bits[3:6]],
                b=[bits[6:9], bits[9:12]],
                omask=bits[12:15])


def level_cost(res):
    ns = res["ns"]
    if not ns or ns[-1] < 15:
        return None
    idx = {n: i for i, n in enumerate(ns)}
    if any(n not in idx for n in TARGET_LEVELS):
        return None
    cost = 0.0
    for n, to, tk in zip(TARGET_LEVELS, TARGET_ORDERS, TARGET_KS):
        o = res["orders"][idx[n]]
        k = res["classes"][idx[n]]
        if o <= 0 or k <= 0:
            return None
        cost += (math.log(o / to)) ** 2
        cost += ((k - tk) / tk) ** 2
        if o < 64:
            cost += 10.0
    return cost


def rate_cost(res):
    ns = res["ns"]
    if not ns or ns[-1] < 15:
        return None
    idx = {n: i for i, n in enumerate(ns)}
    if any(n not in idx for n in TARGET_LEVELS):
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
    for n, tk, to in zip(TARGET_LEVELS, TARGET_KS, TARGET_ORDERS):
        k = res["classes"][idx[n]]
        o = res["orders"][idx[n]]
        if not (tk / BAND <= k <= tk * BAND):
            cost += 10.0 + 2.0 * abs(math.log(k / tk))
        if not (to / BAND <= o <= to * BAND):
            cost += 10.0 + 2.0 * abs(math.log(o / to))
    return cost


def main():
    total = 1 << 15
    best_level = []
    best_rate = []
    stats = dict(reach15=0, nontrivial=0, best_level=None, best_rate=None)
    t0 = time.time()
    for start in range(0, total, CHUNK):
        vals = list(range(start, min(start + CHUNK, total)))
        params = [params_of(v) for v in vals]
        res = ls.evaluate_params(params, 3, 15, threads=0,
                                 cap=100000, kcap=5000, budget=1 << 30)
        for v, p, r in zip(vals, params, res):
            if not r["ns"] or r["ns"][-1] < 15:
                continue
            stats["reach15"] += 1
            if r["orders"][-1] >= 64:
                stats["nontrivial"] += 1
            lc = level_cost(r)
            rc = rate_cost(r)
            rec = dict(v=v, params=p, classes=r["classes"],
                       orders=r["orders"], level_cost=lc, rate_cost=rc)
            if lc is not None:
                best_level.append(rec)
                best_level.sort(key=lambda x: x["level_cost"])
                best_level = best_level[:TOP]
                if stats["best_level"] is None or lc < stats["best_level"]:
                    stats["best_level"] = lc
            if rc is not None:
                best_rate.append(rec)
                best_rate.sort(key=lambda x: x["rate_cost"])
                best_rate = best_rate[:TOP]
                if stats["best_rate"] is None or rc < stats["best_rate"]:
                    stats["best_rate"] = rc
        if (start // CHUNK) % 8 == 0 or start + CHUNK >= total:
            elapsed = time.time() - t0
            print("v %d..%d  reach15 %d  nontrivial %d  "
                  "best_level %s  best_rate %s  %.0f s"
                  % (start, start + len(vals) - 1, stats["reach15"],
                     stats["nontrivial"], stats["best_level"],
                     stats["best_rate"], elapsed), flush=True)
            # stop early on an exact hit
            if stats["best_level"] is not None and stats["best_level"] < 1e-9:
                print("EXACT MATCH at v=%d" % best_level[0]["v"], flush=True)
                break
        if stats["best_level"] is not None and stats["best_level"] < 1e-9:
            break
    with open("exhaustive_m3_cloud_match.json", "w") as fh:
        json.dump(dict(chunk=CHUNK, stats=stats,
                       best_level=best_level, best_rate=best_rate), fh,
                  indent=1)
    print("wrote exhaustive_m3_cloud_match.json", flush=True)


if __name__ == "__main__":
    main()
