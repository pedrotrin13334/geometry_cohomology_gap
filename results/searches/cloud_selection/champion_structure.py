"""Record and analyse the m=3 champion automaton.

The champion is top[0] of the exhaustive m=3 ground truth.  This
script writes a self-contained record, champion_m3.json, with the
parameter point, the full 8-state table, the affine description of the
state transitions, and the exact level orders and class numbers.  It
also prints the state graph and the wreath recursion.
"""

import gzip
import json
import itertools

import large_search as ls
import long_window_report as lr

OUT = "champion_m3.json"


def bits(s, m=3):
    return [(s >> j) & 1 for j in range(m)]


def state_perm(aut, x):
    return [aut.trans[s][x] for s in range(aut.d)]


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


def affine_form(aut, x):
    """Return (L, t) with p(s) = t XOR L s over F_2^3."""
    p = state_perm(aut, x)
    t = p[0]
    cols = []
    for j in range(3):
        e = 1 << j
        cols.append(p[e] ^ t)
    L = [[(cols[j] >> i) & 1 for j in range(3)] for i in range(3)]
    ok = True
    for s in range(8):
        v = bits(s)
        out = t
        for i in range(3):
            out ^= (L[i][0] * v[0] ^ L[i][1] * v[1]
                    ^ L[i][2] * v[2]) << i
        if out != p[s]:
            ok = False
    return L, t, ok


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) % 2
             for j in range(3)] for i in range(3)]


def mat_key(M):
    return tuple(sum(M, []))


def main():
    with gzip.open("ground_truth_m3.json.gz") as fh:
        seed = json.load(fh)["top"][0]
    params = seed["params"]
    aut = ls.bitwise_automaton(params, 3)
    ns, ks, orders = lr.parse_seed_logs()
    print("params", params)
    print(" s | t0 t1 | out")
    for s in range(8):
        print("%2d | %2d %2d | %s" % (s, aut.trans[s][0], aut.trans[s][1],
                                      aut.out[s]))
    p0, p1 = state_perm(aut, 0), state_perm(aut, 1)
    G = group_closure([tuple(p0), tuple(p1)])
    L0, t0, ok0 = affine_form(aut, 0)
    L1, t1, ok1 = affine_form(aut, 1)
    print("state permutations p0", p0)
    print("state permutations p1", p1)
    print("state permutation group order", len(G))
    print("affine x=0 L", L0, "t", t0, "affine", ok0)
    print("affine x=1 L", L1, "t", t1, "affine", ok1)
    # linear group closure with 3x3 matrices as 9-tuples
    def mk(M):
        return tuple(sum(M, []))
    def mm(A, B):
        return matmul([list(A[i * 3:i * 3 + 3]) for i in range(3)],
                      [list(B[i * 3:i * 3 + 3]) for i in range(3)])
    ident = (1, 0, 0, 0, 1, 0, 0, 0, 1)
    Lset = {ident}
    front = [ident]
    while front:
        A = front.pop()
        for B in (mk(L0), mk(L1)):
            C = mk(mm(A, B))
            if C not in Lset:
                Lset.add(C)
                front.append(C)
    print("linear part group order", len(Lset))
    record = {
        "name": "m=3 champion",
        "source": "ground_truth_m3.json.gz top[0]",
        "params": params,
        "rule": "s_j' = s_j XOR (a[x][j] AND s_{j+1 mod 3}) XOR b[x][j]; "
                "output swap iff parity(s AND omask) is one",
        "omask_bits": [i for i in range(3) if params["omask"][i]],
        "trans": [list(row) for row in aut.trans],
        "out_swap": [tuple(row) == (1, 0) for row in aut.out],
        "generator_states": [0, 1],
        "state_perm_group_order": len(G),
        "linear_part_group_order": len(Lset),
        "affine": {"x0": {"L": L0, "t": t0}, "x1": {"L": L1, "t": t1}},
        "levels": {"ns": ns, "orders": orders, "classes": ks},
        "reproduction": {
            "python": "large_search.bitwise_automaton(params, 3)",
            "c_core": "large_search.evaluate_params([params], 3, 15)",
            "gap": "python3 gap_champion_fast.py and gap -q -b champion_fast.g",
            "split_test": "python3 gap_split_sweep.py --nq 10 --ne 11 "
                          "--lo 2 --hi 92 --out split_val_10_11_v2.g",
        },
    }
    with open(OUT, "w") as fh:
        json.dump(record, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
