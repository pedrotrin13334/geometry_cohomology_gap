#!/usr/bin/env python3
"""Route C6: finite-state structural obstruction to the cyclotomic
transitive-action mechanism (C4-2 / C5-6).

A finite-state automaton with alphabet a has level quotients G_n <= W_n(a);
every element order has prime factors <= a.  If a layer N ~= F_2^r is acted
on transitively on N\\{0} by a quotient of G_n, then 2^r-1 divides the
action image order (hence divides |G_n|), so 2^r-1 must be a-smooth.
By Zsigmondy, for r>a (with the standard r=6 exception) 2^r-1 has a prime
factor >a, so this mechanism can occur only in bounded rank r=r_max(a).

Computes r_max(a) for a=2..10 and the required alphabet for the cyclotomic
orders 2^d-1.

Writes only output/routeC6_cyclotomic_obstruction.json.
"""
import json
import os
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC6_cyclotomic_obstruction.json")


def prime_factors(n):
    fs = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            while n % d == 0:
                n //= d
            fs.append(d)
        d += 1 if d == 2 else 2
    if n > 1:
        fs.append(n)
    return fs


def max_prime_factor(n):
    return max(prime_factors(n))


def main():
    t0 = time.time()
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC6_cyclotomic_obstruction",
    }
    # For each alphabet a, smooth ranks r with all prime factors of 2^r-1 <= a.
    smooth_rows = []
    for a in range(2, 11):
        smooth_rs = []
        for r in range(2, 31):
            m = (1 << r) - 1
            pf = prime_factors(m)
            if max(pf) <= a:
                smooth_rs.append({"r": r, "2^r-1": m, "primes": pf})
        smooth_rows.append({
            "alphabet_a": a,
            "smooth_ranks": smooth_rs,
            "max_smooth_rank": max([x["r"] for x in smooth_rs], default=1),
        })
    result["smooth_ranks_2r_minus_1"] = smooth_rows

    # Required alphabet for cyclotomic m=2^d-1.
    cyclo = []
    for d in range(3, 13):
        m = (1 << d) - 1
        pf = prime_factors(m)
        cyclo.append({
            "d": d, "m=2^d-1": m, "prime_factors": pf,
            "min_alphabet_for_smoothness": max(pf),
        })
    result["cyclotomic_required_alphabet"] = cyclo

    result["zsigmondy_note"] = (
        "For d>=2, d!=6, 2^d-1 has a primitive prime divisor p with "
        "p = 1 mod d (hence p > d for d>1). In a fixed-alphabet finite-state "
        "automaton all prime divisors of |G_n| are <= a, so a 2-group layer "
        "orbit of odd size 2^d-1 can only occur for bounded d (or d=6 with "
        "the 7-smooth exception when a>=7)."
    )
    result["seconds"] = round(time.time() - t0, 2)
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
