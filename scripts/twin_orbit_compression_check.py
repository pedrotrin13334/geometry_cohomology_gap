#!/usr/bin/env python3
"""Computational check of Lemma 31 (alphabet twin-orbit compression).

Constructs small Mealy automata with one suspended/rotational root orbit
and an extra twin orbit, computes the level-2 (and where feasible level-3)
group orders before and after deleting the twin orbit, and verifies they
are equal.  Also checks the fixed-letter twin case (P-orbits of size 1).
"""
import json, os, random, sys, itertools
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def compose(a, b):
    return tuple(a[b[i]] for i in range(len(a)))

def level_perm(trans, out, s, m, A):
    n = A ** m
    p = []
    for idx in range(n):
        x = idx; digits = []
        for _ in range(m):
            digits.append(x % A); x //= A
        digits.reverse()
        q = s; img = 0
        for a in digits:
            b = out[q][a]
            img = img * A + b
            q = trans[q][a]
        p.append(img)
    return tuple(p)

def group_order(trans, out, m, A, cap=150000):
    S = len(trans)
    gens = [level_perm(trans, out, s, m, A) for s in range(S)]
    ident = tuple(range(A ** m))
    seen = {ident}; frontier = [ident]
    while frontier:
        nxt = []
        for g in frontier:
            for s in gens:
                h = compose(s, g)
                if h not in seen:
                    seen.add(h); nxt.append(h)
                    if len(seen) > cap:
                        return None
        frontier = nxt
    return len(seen)

def delete_orbit(trans, out, A, keep, old_to_new):
    """Restrict alphabet to 'keep' letters (list of old letters), remap."""
    newA = len(keep)
    new_out = [[old_to_new[out[s][a]] for a in keep] for s in range(len(trans))]
    new_trans = [[trans[s][a] for a in keep] for s in range(len(trans))]
    return new_trans, new_out

def check_dihedral_twin():
    """P=C2 acting on r pairs (alphabet 2r); state0 root = product of swaps,
    state1 root = identity; choose transition columns so two pairs are twin,
    then delete one of them and compare level-2/3 orders."""
    random.seed(7)
    results = []
    r = 3  # 3 pairs, make pairs 1 and 2 twins, delete pair2
    A = 2 * r
    S = 2
    # root outputs: state0 flips every pair, state1 identity on all letters
    out0 = []
    for a in range(A):
        out0.append(a ^ 1)
    out = [out0, list(range(A))]
    # columns: each letter gets a section state 0/1.  Pair0 random,
    # pair1 and pair2 identical (up to orientation: same order)
    cols = []
    pair_cols = []
    for p in range(r):
        pair_cols.append([random.randrange(S), random.randrange(S)])
    pair_cols[2] = list(pair_cols[1])
    trans = [[0] * A for _ in range(S)]
    for p in range(r):
        for b in (0, 1):
            a = 2 * p + b
            for s in range(S):
                # give the two states different columns on a letter: use
                # pair column for state0, complement for state1
                trans[s][a] = pair_cols[p][b] if s == 0 else pair_cols[p][1 - b]
    orig = {}
    for m in (2, 3):
        orig[m] = group_order(trans, out, m, A, cap=150000)
    # delete pair 2 (letters 4,5)
    keep = [0, 1, 2, 3]
    old_to_new = {a: i for i, a in enumerate(keep)}
    t2, o2 = delete_orbit(trans, out, A, keep, old_to_new)
    red = {m: group_order(t2, o2, m, 4, cap=150000) for m in (2, 3)}
    results.append({
        "case": "C2 three pairs, pairs 1==2 twin, delete pair2",
        "A_before": A, "A_after": 4,
        "pair_cols": pair_cols,
        "order_before": orig, "order_after": red,
        "match_level2": orig[2] == red[2],
        "match_level3": orig[3] == red[3],
    })
    return results

def check_fixed_twin():
    """A=3: state0 swaps letters 0,1 and fixes 2; duplicate fixed letter 2
    into letter 3 with identical columns; delete letter 3."""
    # Start with A=3, S=2; state0 root (0 1), state1 root identity.
    out = [[1, 0, 2], [0, 1, 2]]
    trans = [[1, 0, 1], [0, 0, 1]]
    orig = {m: group_order(trans, out, m, 3, cap=150000) for m in (2, 3)}
    # add fixed twin letter 3 equal to letter 2 column
    A = 4
    out4 = [[1, 0, 2, 3], [0, 1, 2, 3]]
    trans4 = [trans[s] + [trans[s][2]] for s in range(2)]
    o4 = {m: group_order(trans4, out4, m, 4, cap=150000) for m in (2, 3)}
    # delete letter 3
    keep = [0, 1, 2]; old_to_new = {a: a for a in keep}
    t3, out3 = delete_orbit(trans4, out4, 4, keep, old_to_new)
    r3 = {m: group_order(t3, out3, m, 3, cap=150000) for m in (2, 3)}
    return [{
        "case": "fixed letter 2 duplicated as letter3, delete letter3",
        "A_before": 4, "A_after": 3,
        "order_base_A3": orig,
        "order_before": o4, "order_after": r3,
        "match_level2": o4[2] == r3[2],
        "match_level3": o4[3] == r3[3],
    }]

def main():
    res = check_dihedral_twin() + check_fixed_twin()
    outpath = os.path.join(ROOT, "output", "twin_orbit_compression_check.json")
    with open(outpath, "w") as f:
        json.dump(res, f, indent=1)
    print(json.dumps(res, indent=1))

if __name__ == "__main__":
    main()
