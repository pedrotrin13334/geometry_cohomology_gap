#!/usr/bin/env python3
"""Route C10: entropy-dilution barriers for naive direct-product H2
obstructions.

Quantifies two negative facts:
  (1) Coordinate product of an a1-ary and an a2-ary factor on alphabet
      a=a1*a2 has log|G_n| <= O(a1^n + a2^n), so
      log|G_n|/a^n -> 0: positive critical entropy is lost.
  (2) Interleaving two binary factors on disjoint level subsets of
      positive densities p1,p2<1 gives log|G_n| <= O(exp(C p_max n)),
      so log|G_n|/2^n -> 0 as well.

Writes only output/routeC10_h2_barriers.json.
"""
import json
import math
import os
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC10_h2_barriers.json")


def log_W_upper(a, n):
    """log |W_n(a)| for S_a iterated wreath product."""
    # log|W_n(a)| = ((a^n - 1)/(a - 1)) * log(a!)
    return ((a ** n - 1) // (a - 1)) * math.log(math.factorial(a))


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC10_h2_barriers",
    }
    coord = []
    for n in range(1, 11):
        # product alphabet 2 x 2 = 4; two binary factors at depth n
        # max log|H_n x K_n| <= 2 * log|W_n(2)|
        log_max = 2 * log_W_upper(2, n)
        a_pow = 4 ** n
        coord.append({
            "n": n, "alphabet_a": 4,
            "log_max_product_order": log_max,
            "a_pow_n": a_pow,
            "ratio_log_order_over_an": log_max / a_pow,
        })
    result["coordinate_product_dilution"] = coord
    inter = []
    for n in range(2, 22, 2):
        # two binary factors acting on alternating level subsets each of
        # depth n/2; max log order <= 2 * log|W_{n/2}(2)|
        log_max = 2 * log_W_upper(2, n // 2)
        a_pow = 2 ** n
        inter.append({
            "n": n, "factor_depth": n // 2,
            "log_max_interleaved_order": log_max,
            "a_pow_n": a_pow,
            "ratio_log_order_over_an": log_max / a_pow,
        })
    result["interleaved_level_dilution"] = inter
    result["barrier_statement"] = (
        "Independent coordinate or level-splitting direct products of "
        "finite-state factors dilute critical entropy: log order grows "
        "like max(a_i^n) or exp(C p_max n), strictly slower than "
        "a^n=(prod a_i)^n or a^n. Thus they cannot produce an "
        "exponential-growth positive-entropy H2 counterexample.")
    result["seconds"] = round(time.time() - t0, 3)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
