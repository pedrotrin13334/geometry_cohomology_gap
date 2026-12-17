#!/usr/bin/env python3
"""Route C23: Chernoff rate tables for A4/A5 leaf bases and weighted-excess
thresholds, plus Markov-average criterion constants.

Reads only output/routeC22_ball_access.json (A4/A5 exact histograms) and
writes output/routeC23_rate.json.  Light.
"""
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IN22 = os.path.join(ROOT, "output", "routeC22_ball_access.json")
OUT = os.path.join(ROOT, "output", "routeC23_rate.json")


def chernoff_rate(hist, a):
    tot = sum(hist.values())
    best = 0.0
    best_t = 0.0
    # grid 0.001; each grid value is a rigorous upper bound on lower tail
    for it in range(1, 40000):
        t = it * 0.001
        m = sum(math.exp(-t * d) * c for d, c in hist.items()) / tot
        val = -t * a - math.log(m)
        if val > best:
            best = val
            best_t = t
    return best, best_t


def main():
    r22 = json.load(open(IN22))
    h4 = {int(k): v for k, v in r22["A4_distance_counts"].items()}
    h5 = {int(k): v for k, v in r22["A5_distance_histogram"].items()}

    tables = {}
    for name, hist, scale in [("A4", h4, 16), ("A5", h5, 32)]:
        allow_nats_per_leaf = scale * math.log(2.0) / 12.0  # R/12 bits
        rows = []
        for a in range(0, scale + 1):
            rate, tstar = chernoff_rate(hist, a)
            bits_per_R = rate / (scale * math.log(2.0))
            rows.append({
                "leaf_average_threshold": a,
                "chernoff_rate_nats_per_leaf": round(rate, 5),
                "best_t": round(tstar, 3),
                "bits_loss_per_R": round(bits_per_R, 6),
                "beats_1_over_12": bits_per_R < 1.0 / 12.0,
            })
        tables[name] = {
            "scale": scale,
            "allowance_nats_per_leaf": round(allow_nats_per_leaf, 6),
            "allowance_bits_per_R": round(1.0 / 12.0, 6),
            "rows": rows,
        }

    # Determine safe S thresholds on the grid: threshold=scale*(1-S).
    safe_S = {}
    for name, scale in [("A4", 16), ("A5", 32)]:
        rows = tables[name]["rows"]
        good = [r for r in rows if r["beats_1_over_12"]]
        min_good_a = min(r["leaf_average_threshold"] for r in good)
        # Since rate decreases with a, any a >= min_good_a beats.
        max_S = 1.0 - min_good_a / scale
        safe_S[name] = {
            "minimum_safe_leaf_threshold_on_integer_grid": min_good_a,
            "max_weighted_S": round(max_S, 4),
            "note": "S = sum_{k>b} E_k / 2^k for uniform excess bound, "
                    "or sum e_k/2^k for average excess in Markov criterion",
        }

    # Base means and Markov constant-fraction no-overhead constants
    mean4 = sum(d * c for d, c in h4.items()) / sum(h4.values())
    mean5 = sum(d * c for d, c in h5.items()) / sum(h5.values())
    markov = {
        "A4_mean_distance": mean4,
        "A4_mean_ratio_to_R": mean4 / 16.0,
        "A4_markov_allowed_S_avg": 1.0 - mean4 / 16.0,
        "A5_mean_distance": mean5,
        "A5_mean_ratio_to_R": mean5 / 32.0,
        "A5_markov_allowed_S_avg": 1.0 - mean5 / 32.0,
        "explanation": "If a lifting map has average excess e_k over uniform "
                       "A_{k-1}^2 and Z = sum e_k/2^k is below the allowed "
                       "value, the constructed uniform-A_n length has mean<R; "
                       "Markov gives a constant fraction in B_R.",
    }

    res = {
        "source": "routeC23_rate",
        "tables": tables,
        "safe_S_thresholds": safe_S,
        "markov_average_criterion": markov,
    }
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
