"""Record and analyse the first evolutionary champion (m=4).

The point is the projected winner from seed_constrained_m4.json.  The
script writes champion_m4.json with the parameter point, the full
16-state table, the affine description and the exact level data, and
prints the state graph and wreath recursion.  The data are compared
with the m=3 champion in the logbook.
"""

import json

import large_search as ls

OUT = "champion_m4.json"
SOURCE = "seed_constrained_m4.json"

ORDERS = [2, 4, 4, 8, 8, 32, 32, 64, 64, 256, 256, 512, 512, 1024,
          1024, 2048, 2048, 8192, 8192, 16384, 16384, 32768, 32768,
          65536, 65536]
KS = [2, 4, 4, 5, 5, 11, 11, 13, 13, 28, 28, 32, 32, 40, 40, 56, 56,
      128, 128, 160, 160, 224, 224, 352, 352]


def bits(s, m=4):
    return [(s >> j) & 1 for j in range(m)]


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def group_closure(gens):
    ident = tuple(range(len(gens[0])))
    seen = {ident}
    frontier = [ident]
    while frontier:
        a = frontier.pop()
        for g in gens:
            b = compose(a, g)
            if b not in seen:
                seen.add(b)
                frontier.append(b)
    return seen


def affine_form(aut, x, m=4):
    p = [aut.trans[s][x] for s in range(aut.d)]
    t = p[0]
    cols = [p[1 << j] ^ t for j in range(m)]
    L = [[(cols[j] >> i) & 1 for j in range(m)] for i in range(m)]
    ok = True
    for s in range(aut.d):
        v = bits(s, m)
        out = t
        for i in range(m):
            out ^= sum(L[i][j] * v[j] for j in range(m)) % 2 << i
        if out != p[s]:
            ok = False
    return L, t, ok, p


def main():
    with open(SOURCE) as fh:
        params = json.load(fh)["best"]["best_params"]
    aut = ls.bitwise_automaton(params, 4)
    print("params", params)
    print(" s | t0 t1 | out")
    for s in range(aut.d):
        print("%2d | %2d %2d | %s" % (s, aut.trans[s][0], aut.trans[s][1],
                                      aut.out[s]))
    p0 = [aut.trans[s][0] for s in range(aut.d)]
    p1 = [aut.trans[s][1] for s in range(aut.d)]
    G = group_closure([tuple(p0), tuple(p1)])
    L0, t0, ok0, _ = affine_form(aut, 0)
    L1, t1, ok1, _ = affine_form(aut, 1)
    print("state permutation group order", len(G))
    print("affine x=0 L", L0, "t", t0, "affine", ok0)
    print("affine x=1 L", L1, "t", t1, "affine", ok1)
    print("output omask bits", [i for i in range(4)
                                if params["omask"][i]])
    reach = {0, 1}
    frontier = [0, 1]
    while frontier:
        s = frontier.pop()
        for x in (0, 1):
            u = aut.trans[s][x]
            if u not in reach:
                reach.add(u)
                frontier.append(u)
    print("reachable from generators", sorted(reach))
    ns = list(range(1, 26))
    record = {
        "name": "first evolutionary champion, projected m=4 winner",
        "source": SOURCE,
        "params": params,
        "rule": "s_j' = s_j XOR (a[x][j] AND s_{j+1 mod 4}) XOR b[x][j]; "
                "output swap iff parity(s AND omask) is one",
        "omask_bits": [i for i in range(4) if params["omask"][i]],
        "trans": [list(row) for row in aut.trans],
        "out_swap": [tuple(row) == (1, 0) for row in aut.out],
        "generator_states": [0, 1],
        "state_perm_group_order": len(G),
        "affine": {"x0": {"L": L0, "t": t0}, "x1": {"L": L1, "t": t1}},
        "levels": {"ns": ns, "orders": ORDERS, "classes": KS},
    }
    with open(OUT, "w") as fh:
        json.dump(record, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
