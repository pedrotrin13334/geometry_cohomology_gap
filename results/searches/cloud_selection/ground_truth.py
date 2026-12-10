#!/usr/bin/env python3
"""Static ground truth for the bitwise template at small m.

Evaluates every template point under the current search objective: the
tail relative action, the four-level growth certificate, and the class
economy and centralizer penalties.  Saves the top points with their
parameters, sequences and centralizer data so later searches and seeds
do not recompute them.

Usage:
    python3 -I ground_truth.py [m ...]
"""

import gzip
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import large_search as ls


def decode(val, m):
    bits = [(val >> i) & 1 for i in range(5 * m)]
    a = [[bits[0 * m + j] for j in range(m)],
         [bits[1 * m + j] for j in range(m)]]
    b = [[bits[2 * m + j] for j in range(m)],
         [bits[3 * m + j] for j in range(m)]]
    omask = [bits[4 * m + j] for j in range(m)]
    return dict(a=a, b=b, omask=omask)


def load_ground_truth(m, here=None):
    """Read a saved ground truth, compressed or plain."""
    base = os.path.join(here or HERE, "ground_truth_m%d" % m)
    if os.path.exists(base + ".json.gz"):
        with gzip.open(base + ".json.gz", "rt") as fh:
            return json.load(fh)
    with open(base + ".json") as fh:
        return json.load(fh)


def run(m, top=50, threads=4, nmax=10, cap=20000, kcap=5000):
    out_path = os.path.join(HERE, "ground_truth_m%d.json.gz" % m)
    params = [decode(v, m) for v in range(1 << (5 * m))]
    print("ground truth m=%d points=%d" % (m, len(params)), flush=True)
    scores = ls._score_all(params, m, 2, nmax, cap, kcap, threads)
    ranked = ls._rank_scores(scores)
    passing = [(k, a, p) for k, a, p in ranked if k is not None]
    print("passing=%d best_key=%s"
          % (len(passing),
             None if not passing else round(passing[0][0], 6)), flush=True)
    top_rows = []
    for key, act, p in passing[:top]:
        top_rows.append(dict(
            key=key, ks=act["ks"], orders=act["orders"],
            central=act.get("central"), maxclass=act.get("maxclass"),
            rel_rate=act["rel_rate"], tail_rho=act.get("tail_rho"),
            params=p))
    payload = dict(m=m, nmax=nmax, cap=cap, kcap=kcap,
                   total=len(params), passing=len(passing),
                   best_key=None if not top_rows else top_rows[0]["key"],
                   top=top_rows)
    with gzip.open(out_path, "wt") as fh:
        json.dump(payload, fh, indent=2)
    print("wrote %s" % out_path, flush=True)


def main(argv):
    ms = [int(x) for x in argv[1:]] or [2, 3]
    for m in ms:
        run(m)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
