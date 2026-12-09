#!/usr/bin/env python3
"""r-step growth of the class number along the best tower.

The class number at level s is k_s.  The r-step ratio is k_{s+r}/k_s.
Subexponential growth in the level means k_{s+r}/k_s -> 1 for fixed r
as s grows.  A positive density rho means k_{s+r}/k_s ~ p^{rho r}.
The table reports, for each r, the minimum, geometric mean and maximum
of the implied density log(k_{s+r}/k_s)/(r log p) over the tower.
"""
import csv, math, sys

P = 3

def main(path):
    rows = list(csv.DictReader(open(path)))
    ks = [int(float(r['kP'])) for r in rows]
    orders = [int(r['order']) for r in rows]
    # append the final child
    ks.append(int(float(rows[-1]['kE'])))
    orders.append(int(rows[-1]['orderE']))
    print(f"levels: {len(ks)}  orders: {orders[0]} to {orders[-1]}")
    print(f"{'r':>3} {'pairs':>5} {'min rho':>8} {'mean rho':>9} "
          f"{'max rho':>8} {'min ratio':>10} {'max ratio':>10}")
    for r in range(1, min(12, len(ks))):
        vals = []
        ratios = []
        for s in range(len(ks) - r):
            if orders[s + r] != orders[s] * (P ** r):
                continue
            ratio = ks[s + r] / ks[s]
            ratios.append(ratio)
            vals.append(math.log(ratio) / (r * math.log(P)))
        if not vals:
            continue
        print(f"{r:>3} {len(vals):>5} {min(vals):>8.4f} "
              f"{sum(vals)/len(vals):>9.4f} {max(vals):>8.4f} "
              f"{min(ratios):>10.4f} {max(ratios):>10.4f}")
    # show the two-level block ratios in order
    print("\ntwo-level block ratios k(s+2)/k(s):")
    out = []
    for s in range(len(ks) - 2):
        out.append(f"{ks[s+2]/ks[s]:.3f}")
    print("  " + ", ".join(out))

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "tower_base12_fisher_transport.csv")
