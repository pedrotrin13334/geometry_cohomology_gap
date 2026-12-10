"""Marked cloud automaton of the extended tower.

Each first cocycle is a node (child cloud, code).  The optimal second
lift gives a deterministic edge to (second cloud, second code).  The
graph is functional, so its cycles and recurrent nodes are the
finite-state signature of the extended cloud.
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
    edges = {}
    for r in rows:
        k1 = (short(r["cloud1"]), r["ROW"])
        k2 = (short(r["cloud2"]), r["CODE2"])
        edges[k1] = k2
    firsts = set(edges)
    nexts = set(edges.values())
    print("first nodes", len(firsts), "distinct next nodes", len(nexts),
          "all nodes", len(firsts | nexts))
    recurrent = firsts & nexts
    print("recurrent nodes (both first and next)", len(recurrent))
    for n in list(recurrent)[:8]:
        print("  recurrent", n[1], n[0][:70])
    seen = set()
    cycles = []
    tails = {}
    for start in edges:
        if start in seen:
            continue
        path = []
        pos = {}
        cur = start
        while cur in edges and cur not in pos and cur not in seen:
            pos[cur] = len(path)
            path.append(cur)
            cur = edges[cur]
        if cur in pos:
            cycles.append(path[pos[cur]:])
        seen.update(path)
    print("cycles", len(cycles), "lengths", [len(c) for c in cycles])
    for c in cycles[:5]:
        print("  cycle length", len(c),
              "codes", [n[1] for n in c][:12])
    with open("marked_cloud_automaton.out", "w") as fh:
        for k1, k2 in edges.items():
            fh.write("%s\t%s\t%s\t%s\n" % (k1[1], k2[1], k1[0], k2[0]))


if __name__ == "__main__":
    main("cloud_automaton_g13.out")
