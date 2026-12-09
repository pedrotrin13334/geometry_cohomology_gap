#!/usr/bin/env python3
"""Growth of the Nottingham class numbers and abundance.

The class number formula for |G| = 3^n is

    K(n) = 8*floor(n/2) + 3^(n mod 2) + 16 a(n),

where a(n) is the abundance.  A polynomial abundance gives subexponential
class growth, because K ~ 16 a(n) and rho = log K/(n log 3) -> 0 when
a grows polynomially.  An exponential abundance keeps rho positive.

The script prints the table, the density, and polynomial, power-law and
exponential fits with predictions for the next order exponents.
"""
import csv, math
import numpy as np

def load(path):
    rows = []
    for r in csv.DictReader(open(path)):
        try:
            n = int(r["orderExponent"]); k = int(r["classes"]); a = int(r["abundance"])
        except (KeyError, ValueError):
            continue
        rows.append((n, k, a))
    return sorted(rows)

def main(path="abundance.csv"):
    rows = load(path)
    print(f"{'n':>3} {'K':>8} {'abundance':>10} {'rho':>7} {'K/n^3':>9} {'a/n^3':>9}")
    for n, k, a in rows:
        rho = math.log(k) / (n * math.log(3.0))
        print(f"{n:>3} {k:>8} {a:>10} {rho:>7.4f} {k/n**3:>9.4f} {a/n**3:>9.5f}")
    # fits on the abundance, using n >= 5 where a > 0
    ns = np.array([n for n, k, a in rows if n >= 5], float)
    av = np.array([a for n, k, a in rows if n >= 5], float)
    print("\nmodels for the abundance a(n), fit on n >= 5:")
    preds = {}
    for deg in [1, 2, 3]:
        c = np.polyfit(ns, av, deg)
        fit = np.polyval(c, ns)
        r2 = 1 - ((av - fit) ** 2).sum() / ((av - av.mean()) ** 2).sum()
        p = np.polyval(c, [17, 18, 19])
        preds[f"poly{deg}"] = p
        print(f"  polynomial degree {deg}: R2 {r2:.5f}  "
              f"a(17..19) = {p[0]:.1f}, {p[1]:.1f}, {p[2]:.1f}")
    # power law a = c n^d
    if (av > 0).all():
        c = np.polyfit(np.log(ns), np.log(av), 1)
        fit = np.exp(np.polyval(c, np.log(ns)))
        r2 = 1 - ((av - fit) ** 2).sum() / ((av - av.mean()) ** 2).sum()
        p = np.exp(np.polyval(c, np.log([17, 18, 19])))
        preds["power"] = p
        print(f"  power law a ~ n^{c[0]:.3f} * e^{c[1]:.3f}: R2 {r2:.5f}  "
              f"a(17..19) = {p[0]:.1f}, {p[1]:.1f}, {p[2]:.1f}")
        # exponential a = A e^{lambda n}
        c2 = np.polyfit(ns, np.log(av), 1)
        fit2 = np.exp(np.polyval(c2, ns))
        r22 = 1 - ((av - fit2) ** 2).sum() / ((av - av.mean()) ** 2).sum()
        p2 = np.exp(np.polyval(c2, [17, 18, 19]))
        preds["exponential"] = p2
        print(f"  exponential a ~ e^{{{c2[0]:.4f} n + {c2[1]:.4f}}}: R2 {r22:.5f}  "
              f"a(17..19) = {p2[0]:.1f}, {p2[1]:.1f}, {p2[2]:.1f}")
        print(f"  exponential abundance would give density limit "
              f"{c2[0]/math.log(3):.4f}")
    print("\nlast density points: " +
          ", ".join(f"{math.log(k)/(n*math.log(3.0)):.4f}"
                    for n, k, a in rows[-6:]))

if __name__ == "__main__":
    import sys
    main(sys.argv[1] if len(sys.argv) > 1 else "abundance.csv")
