#!/usr/bin/env python3
"""Light route-D30 scan: small binary Mealy automata (2 and 3 states).

Checks level-transitivity at levels 1..4, finite-level group orders,
top-branch rigid stabilizer data, and finite-level section-surjectivity.
Single-threaded, bounded group-enumeration cap.
"""
import itertools, json, sys
from collections import Counter

CAP = 8192

def apply_state(state, w, n, aut):
    if n == 0:
        return 0
    pidx, s0, s1 = aut[state]
    first = (w >> (n - 1)) & 1
    rest = w & ((1 << (n - 1)) - 1)
    out_first = first if pidx == 0 else 1 - first
    sec = s0 if first == 0 else s1
    return (out_first << (n - 1)) | apply_state(sec, rest, n - 1, aut)

def gen_perms(aut, n):
    N = 1 << n
    return [tuple(apply_state(s, w, n, aut) for w in range(N)) for s in range(len(aut))]

def orbit_transitive(perms, n):
    N = 1 << n
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for p in perms:
            y = p[x]
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == N

def compose(p, q):
    # p after q
    return tuple(p[q[i]] for i in range(len(p)))

def gen_group(gens, N, cap=CAP):
    ident = tuple(range(N))
    frontier = [ident]
    seen = {ident}
    idx = 0
    while idx < len(frontier):
        p = frontier[idx]
        idx += 1
        for g in gens:
            q = tuple(p[g[i]] for i in range(N))
            if q not in seen:
                seen.add(q)
                if len(seen) > cap:
                    return None
                seen.add(q)
                frontier.append(q)
    return frontier

def perm_order(p):
    n = len(p)
    seen = [False] * n
    o = 1
    from math import gcd
    for i in range(n):
        if not seen[i]:
            l = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            o = o * l // gcd(o, l) if l else o
    return o

def analyze(aut, nstates):
    perms_by_n = {}
    for n in range(1, 5):
        perms = gen_perms(aut, n)
        if not orbit_transitive(perms, n):
            return None
        perms_by_n[n] = perms
    # cheap groups at levels 2 and 3 (max orders 24, 128)
    G = {}
    grps = {}
    for n in (2, 3):
        N = 1 << n
        grp = gen_group(perms_by_n[n], N, 256)
        grps[n] = grp
        G[n] = None if grp is None else len(grp)
    if G[3] is None:
        return {"orders": G}
    # level-3 rigid stabilizer fixing branch 1 pointwise (indices 4..7 fixed)
    grp3 = grps[3]
    rigid = [p for p in grp3 if all(p[i] == i for i in range(4, 8))]
    rigid_nonid = [p for p in rigid if p != tuple(range(8))]
    transient = True
    rigid_orders = []
    for p in rigid_nonid:
        pref = tuple(p[2*j] >> 1 for j in range(4))
        if pref != tuple(range(4)):
            transient = False
        rigid_orders.append(perm_order(p))
    # section-surjectivity at level3: root-id elements' branch-0 sections in S4
    secgens = []
    for p in grp3:
        if p[0] < 4 and p[4] >= 4:
            secgens.append(tuple(p[u] for u in range(4)))
    secgrp = gen_group(secgens, 4, 24) if secgens else None
    sec_size = len(secgrp) if secgrp is not None else None
    return {
        "orders": G,
        "rigid_size": len(rigid),
        "rigid_nonid_orders": sorted(set(rigid_orders)),
        "rigid_transient": transient,
        "sec_size_l3": sec_size,
        "sec_equals_G2": (sec_size == G[2] if sec_size is not None else None),
    }

def all_aut(nstates):
    opts = []
    for pidx in (0, 1):
        for s0 in range(nstates):
            for s1 in range(nstates):
                opts.append((pidx, s0, s1))
    for combo in itertools.product(opts, repeat=nstates):
        yield combo

def main():
    out = {}
    for m in (2, 3):
        total = 0
        trans = 0
        results = []
        for aut in all_aut(m):
            total += 1
            r = analyze(aut, m)
            if r is not None:
                trans += 1
                results.append((aut, r))
        summary = Counter()
        examples = {}
        for aut, r in results:
            key = (r["orders"][2], r["orders"][3],
                   r.get("rigid_size"), tuple(r.get("rigid_nonid_orders", [])),
                   r.get("rigid_transient"), r.get("sec_equals_G2"))
            summary[key] += 1
            examples.setdefault(key, aut)
        classes_out = []
        for k, c in summary.most_common():
            aut = examples[k]
            perms4 = gen_perms(aut, 4)
            grp4 = gen_group(perms4, 16, 32768)
            l4 = {"orders_L23": list(k[:2]), "count": c, "example": aut}
            if grp4 is None:
                l4["G4"] = ">32768"
            else:
                l4["G4"] = len(grp4)
                rigid = [p for p in grp4 if all(p[i] == i for i in range(8, 16))]
                nonid = [p for p in rigid if p != tuple(range(16))]
                trans = all(tuple(p[2*j] >> 1 for j in range(8)) == tuple(range(8))
                            for p in nonid)
                secgens = [tuple(p[u] for u in range(8)) for p in grp4
                           if p[0] < 8 and p[8] >= 8]
                secgrp = gen_group(secgens, 8, 5000) if secgens else None
                l4.update({
                    "rigid_L4": len(rigid),
                    "rigid_orders_L4": sorted({perm_order(p) for p in nonid}),
                    "rigid_transient_L4": trans,
                    "sec_equals_G3": (len(secgrp) == k[1]) if secgrp else None,
                })
                if len(grp4) <= 512:
                    perms5 = gen_perms(aut, 5)
                    if orbit_transitive(perms5, 5):
                        grp5 = gen_group(perms5, 32, 8192)
                        l4["G5"] = None if grp5 is None else len(grp5)
                    else:
                        l4["G5"] = "not_transitive"
            classes_out.append(l4)
        out[f"m{m}"] = {
            "total": total,
            "transitive_to_L4": trans,
            "classes": classes_out,
        }
        print(f"m={m} total={total} transitive_L1..4={trans}")
    print(json.dumps(out, indent=1))

if __name__ == "__main__":
    main()
