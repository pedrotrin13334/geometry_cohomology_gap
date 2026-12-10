"""Cloud automaton of the extended tower at G13.

Groups the per-cocycle two-level profiles by child cloud.  Each child
cloud is a state, and the optimal second lift gives its outgoing
transitions.  Unlike the early Nottingham script, a state may have
more than one outgoing cloud, so the table lists the distinct next
clouds with their fibre counts.
"""

import collections
import re


def parse(path):
    rows = []
    for line in open(path, errors="replace"):
        if not line.startswith("ROW "):
            continue
        head, rest = line.split(" CLOUD ", 1)
        c1s, c2s = rest.split(" CLOUD2 ", 1)
        d = {}
        for m in re.finditer(r"([A-Z0-9]+) (-?\d+)", head):
            d[m.group(1)] = int(m.group(2))
        d["cloud1"] = c1s.strip()
        d["cloud2"] = c2s.strip()
        rows.append(d)
    return rows


def short(s):
    return re.sub(r"\s+", "", s)


def main(path):
    rows = parse(path)
    states = collections.OrderedDict()
    for r in rows:
        states.setdefault(r["cloud1"], []).append(r)
    print("cocycles", len(rows), "states", len(states))
    for i, (key, rs) in enumerate(states.items(), 1):
        s0 = sorted({r["S0"] for r in rs})
        s1 = sorted({r["S1"] for r in rs})
        nxt = collections.Counter(r["cloud2"] for r in rs)
        print("\nstate %d fibre %d S0 %s S1 %s"
              % (i, len(rs), s0, s1))
        print("  cloud  ", short(key))
        for cl, n in nxt.items():
            print("  -> %d x %s" % (n, short(cl)))


if __name__ == "__main__":
    main("cloud_automaton_g13.out")
