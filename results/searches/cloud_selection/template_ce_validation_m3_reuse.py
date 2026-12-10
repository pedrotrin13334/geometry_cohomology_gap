#!/usr/bin/env python3
"""Cross-entropy check at m=3 against the saved ground truth.

The exhaustive pass is not recomputed.  The script loads
ground_truth_m3.json and compares the cross-entropy with and without
the uniform mixture at the same budget, so the duplicate enumeration is
removed from the workflow.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import ground_truth as gtm
import large_search as ls


def main():
    try:
        gt = gtm.load_ground_truth(3)
    except OSError:
        print("missing ground_truth_m3.json.gz or .json, run "
              "ground_truth.py 3 first")
        return 1
    top = gt["top"][0]
    print("ground truth best key %.6f k=%s"
          % (gt["best_key"], top["ks"]), flush=True)
    for mix in (0.0, 0.2):
        print("\nCE uniform_mix=%.1f" % mix, flush=True)
        best, hist = ls.search(3, 2, 10, samples=32, generations=20,
                               threads=6, cap=20000, kcap=5000, seed=0,
                               uniform_mix=mix, verbose=False)
        if best is None:
            print("CE mix=%.1f found nothing" % mix, flush=True)
        else:
            print("CE mix=%.1f best_key=%.6f k=%s found_ground_truth=%s"
                  % (mix, best[0], best[1]["ks"],
                     best[0] <= gt["best_key"] + 1e-6), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
