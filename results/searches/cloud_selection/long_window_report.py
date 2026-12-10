"""Compare the four-level certificate with the long-window certificate.

Objects:
- the economical 1024-state candidate, levels 1 to 19.  The order at
  levels 12 and 13 is not recorded in the saved logs, so windows are
  taken over levels 14 to 19, where every order is known.
- the m=3 ten-level champion, levels 1 to 15 from the C core plus the
  levels parsed from seed_m3_activity logs.
- the ten-level search winners at m=11, 12 and 13, from their JSON.

The short test is the four-level one in sequence_action.  The long
test is long_window_certificate with a wider window.
"""

import json
import re

import automaton_action as aa

CAND_NS = list(range(1, 20))
CAND_KS = [1, 2, 5, 10, 19, 23, 50, 52, 88, 92, 100, 104, 224, 256,
           320, 352, 784, 1040, 1552]
CAND_ORDERS = [1, 2, 8, 16, 64, 128, 512, 1024, 4096, 8192, 16384,
               None, None, 262144, 524288, 1048576, 4194304, 8388608,
               16777216]

SEED_NS = list(range(1, 16))
SEED_KS = [2, 5, 5, 10, 11, 13, 13, 26, 28, 32, 32, 32, 40, 56, 56]
SEED_ORDERS = [2, 8, 8, 16, 32, 64, 64, 128, 256, 512, 512, 512, 1024,
               2048, 2048]


def parse_seed_logs():
    ks, orders = {}, {}
    for path in ("seed_m3_activity.log", "seed_m3_activity2.log",
                 "champion_fast.log", "champion_fast2.log"):
        try:
            text = open(path).read()
        except OSError:
            continue
        for n, o in re.findall(r"^level (\d+) order (\d+)", text, re.M):
            orders[int(n)] = int(o)
        for n, k in re.findall(r"^level (\d+) classes (\d+)", text, re.M):
            ks[int(n)] = int(k)
    ns, kk, oo = [], [], []
    for n in range(1, max(list(ks) + list(orders) + [15]) + 1):
        k = ks.get(n, SEED_KS[n - 1] if n <= len(SEED_KS) else None)
        o = orders.get(n, SEED_ORDERS[n - 1] if n <= len(SEED_ORDERS) else None)
        if k is None or o is None:
            continue
        ns.append(n)
        kk.append(k)
        oo.append(o)
    return ns, kk, oo


def short_certificate(orders):
    o = orders[-4:] if len(orders) >= 4 else orders
    return all(o[i] < o[i + 1] for i in range(len(o) - 1))


def show(label, ns, ks, orders, window):
    if len(orders) < window:
        print("%-34s window %d: not enough levels" % (label, window))
        return
    seg_n, seg_k, seg_o = ns[-window:], ks[-window:], orders[-window:]
    if any(o is None for o in seg_o):
        print("%-34s window %d: order missing in %s"
              % (label, window, list(zip(seg_n, seg_o))))
        return
    cert = aa.long_window_certificate(seg_n, seg_k, seg_o, window=window)
    short = short_certificate(seg_o)
    print("%-30s n=%2d..%-2d orders=%-38s short=%-5s long=%-5s "
          "strict=%d flat=%d tailplateau=%d relslope=% .3f"
          % (label, seg_n[0], seg_n[-1], str(seg_o),
             short, cert["growing"], cert["order_strict_steps"],
             cert["order_flat_steps"], cert["order_tail_plateau"],
             cert["rel_slope"]))


def search_winner(path):
    with open(path) as fh:
        b = json.load(fh)["best"]
    ns = list(range(1, len(b["best_ks"]) + 1))
    return ns, b["best_ks"], b["best_orders"]


def main():
    print("=== candidate, windows ending at level 19")
    for w in (4, 6, 8):
        show("candidate m=10", CAND_NS, CAND_KS, CAND_ORDERS, w)
    ns, ks, orders = parse_seed_logs()
    print("=== m=3 champion, levels 1 to %d" % ns[-1])
    print("seed parsed levels", ns[0], "..", ns[-1],
          "orders", orders)
    for w in (4, 6, 8):
        show("seed m=3", ns, ks, orders, w)
    print("=== ten-level search winners, window 6 and 10")
    for m in (11, 12, 13):
        try:
            ns, ks, orders = search_winner("search_quick_m%d.json" % m)
        except OSError:
            continue
        for w in (6, 10):
            show("search m=%d" % m, ns, ks, orders, w)


if __name__ == "__main__":
    main()
