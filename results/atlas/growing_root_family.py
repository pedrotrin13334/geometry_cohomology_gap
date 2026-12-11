#!/usr/bin/env python3
"""The growing-root family on a spherically homogeneous tree.

Level degrees are m_1 = 2 and m_d = k_{d-1}, the class number of the
previous level.  With W_0 trivial and W_d = W_{d-1} wr S_{m_d},

    k_d = p_{k_{d-1}}(m_d),
    |W_d| = |W_{d-1}|^{m_d} m_d!,

where p_c(n) is the number of c-coloured partitions of n.  The script

  * computes p_506(506) exactly (the level-4 class number),
  * computes the saddle-point constant kappa of p_c(c),
  * evaluates the exact levels 1-4 and the asymptotic levels 5-7,
  * writes growing_root_family.json and growing_root_family.tsv.

The saddle point solves sum_{l>=1} l/(e^{lt}-1) = 1 and gives
log p_c(c) = kappa c + o(c), with kappa around 1.674.
"""

import json
import math
import os
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "growing_root_family.json")
TSV = os.path.join(HERE, "growing_root_family.tsv")


def sigma(n):
    total = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            total += d
            if d * d != n:
                total += n // d
        d += 1
    return total


def pcol(c, n):
    """Number of c-coloured partitions of n, exactly."""
    p = [0] * (n + 1)
    p[0] = 1
    sig = [0] + [sigma(k) for k in range(1, n + 1)]
    for m in range(1, n + 1):
        t = 0
        for k in range(1, m + 1):
            t += sig[k] * p[m - k]
        p[m] = c * t // m
    return p[n]


def saddle():
    """Solve sum l/(e^{lt}-1) = 1 and return (t, kappa)."""

    def sums(t):
        a = 0.0
        b = 0.0
        l = 1
        while True:
            lt = l * t
            if lt > 700.0:
                break
            e = math.exp(lt)
            a += l / (e - 1.0)
            b += -math.log(1.0 - math.exp(-lt))
            l += 1
        return a, b

    lo, hi = 0.5, 2.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if sums(mid)[0] > 1.0:
            lo = mid
        else:
            hi = mid
    t = 0.5 * (lo + hi)
    a, b = sums(t)
    return t, b + t


def main():
    t0, kappa = saddle()

    levels = []
    k_prev = 1
    ln_n = 0.0
    for d in range(1, 5):
        m = 2 if d == 1 else k_prev
        c = k_prev
        k = pcol(c, m)
        lnk = math.log(k)
        ln_n = m * ln_n + math.lgamma(m + 1)
        alpha = lnk / ln_n
        levels.append(dict(
            d=d, m=m, c=c, k=str(k), k_digits=len(str(k)),
            lnk=lnk, ln_order=ln_n, alpha=alpha, exact=True,
        ))
        k_prev = k

    # d = 5: m = k_4, c = k_4.  log k_5 = kappa k_4.
    ln_n4 = levels[3]["ln_order"]
    lnk4 = levels[3]["lnk"]
    log10_k4 = lnk4 / math.log(10.0)
    denom5 = ln_n4 + lnk4 - 1.0
    alpha5 = kappa / denom5
    log10_ln_n5 = log10_k4 + math.log10(denom5)
    log10_ln_k5 = math.log10(kappa) + log10_k4
    alpha6 = kappa / math.pow(10.0, log10_ln_n5) if log10_ln_n5 < 300 else None
    log10_alpha6 = math.log10(kappa) - log10_ln_n5
    levels.append(dict(
        d=5, m="k4", c="k4", k="p_{k4}(k4)", k_digits=None,
        lnk=None, ln_order=None, alpha=alpha5, exact=False,
        log10_lnk=log10_ln_k5, log10_ln_order=log10_ln_n5,
    ))
    levels.append(dict(
        d=6, m="k5", c="k5", k="p_{k5}(k5)", k_digits=None,
        lnk=None, ln_order=None, alpha=None, exact=False,
        log10_alpha=log10_alpha6,
        alpha_string="10^%.2f" % log10_alpha6,
    ))
    log10_k5 = log10_ln_k5 - math.log10(math.log(10.0))
    levels.append(dict(
        d=7, m="k6", c="k6", k="p_{k6}(k6)", k_digits=None,
        lnk=None, ln_order=None, alpha=None, exact=False,
        log10_alpha=None,
        alpha_string="10^{-10^%.2f}" % log10_k5,
    ))

    payload = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="growing_root_family",
        description="spherically homogeneous tree with m_1=2, m_d=k_{d-1}",
        saddle_t=t0, kappa=kappa,
        kappa_check_exact_ratio=levels[3]["lnk"] / levels[3]["m"],
        levels=levels,
        notes=[
            "k_d = p_{k_{d-1}}(m_d) and |W_d| = |W_{d-1}|^{m_d} m_d!",
            "alpha_d = log k_d / log |W_d|",
            "levels 1-4 exact, level 4 is p_506(506)",
            "levels 5-7 use log p_c(c) = kappa c + o(c)",
            "for m_d = k_{d-1}, alpha_d ~ kappa/(log|W_{d-1}|+log k_{d-1}-1) -> 0",
        ],
    )
    with open(OUT, "w") as fh:
        json.dump(payload, fh, indent=1)
    with open(TSV, "w") as fh:
        fh.write("d\tm_d\tk_d\talpha_d\tnote\n")
        for r in levels:
            if r["exact"]:
                fh.write("%d\t%s\t%s\t%.6g\texact\n"
                         % (r["d"], r["m"], r["k"], r["alpha"]))
            elif r.get("alpha") is not None:
                fh.write("%d\t%s\t%s\t%.6g\tasymptotic\n"
                         % (r["d"], r["m"], r["k"], r["alpha"]))
            elif r.get("log10_alpha") is not None:
                fh.write("%d\t%s\t%s\t%s\tasymptotic\n"
                         % (r["d"], r["m"], r["k"], r["alpha_string"]))
            else:
                fh.write("%d\t%s\t%s\t%s\tasymptotic\n"
                         % (r["d"], r["m"], r["k"], r["alpha_string"]))

    print("saddle t0 =", t0)
    print("kappa =", kappa)
    print("exact ln p_506(506)/506 =", levels[3]["lnk"] / levels[3]["m"])
    for r in levels:
        if r["exact"]:
            print(r["d"], r["m"], "digits", r["k_digits"],
                  "alpha %.6g" % r["alpha"])
        elif r.get("alpha") is not None:
            print(r["d"], r["m"], "alpha %.6g" % r["alpha"])
        else:
            print(r["d"], r["m"], "alpha", r["alpha_string"])
    print("wrote", OUT, "and", TSV)


if __name__ == "__main__":
    main()
