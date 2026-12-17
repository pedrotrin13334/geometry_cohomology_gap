#!/usr/bin/env python3
"""Route C12: solvable derived-layer family with o_N=2 and huge inner defect.

For odd p and m=p^e, W=C_p wr C_m has automorphism alpha of order 2
inducing inversion on W/W' = C_p x C_m (so alpha-1 is invertible on the
odd-order abelianization).  In Q=W semidirect_alpha C_2:
  Q'=W,  o_W=[Q:W C_Q(W)]=2,
while max inner class in W is p^{m-1} (C8 wreath calculation).
This disproves any strengthening o_N>2 for nonabelian Q' in solvable
groups.  Exact certificate for p=3, m=3 (Q order 162).

Writes only output/routeC12_semidirect_o2.json.
"""
import itertools
import json
import math
import os
import time
from collections import Counter, deque

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC12_semidirect_o2.json")


def shift(v, k, p):
    m = len(v)
    return tuple(v[(i - k) % m] for i in range(m))


def w_mul(x, y, p, m):
    v, k = x
    w, l = y
    sw = shift(w, k, p)
    return (tuple((v[i] + sw[i]) % p for i in range(m)), (k + l) % m)


def w_inv(x, p, m):
    v, k = x
    nk = (-k) % m
    sv = shift(v, nk, p)
    return (tuple((-sv[i]) % p for i in range(m)), nk)


def alpha(x, p, m):
    # L = -R with (Rv)_i = v_{-i}; then L sigma = sigma^{-1} L and L^2=1.
    v, k = x
    return (tuple((-v[(-i) % m]) % p for i in range(m)), (-k) % m)


def q_mul(x, y, p, m):
    w, e = x
    u, f = y
    if e:
        u = alpha(u, p, m)
    return (w_mul(w, u, p, m), (e + f) % 2)


def q_inv(x, p, m):
    w, e = x
    if e == 0:
        return (w_inv(w, p, m), 0)
    # (w,1)^{-1} = (alpha^{-1}(w^{-1}),1): check (w,1)*(u,1)=(w alpha(u),0)=1
    # => alpha(u)=w^{-1} => u=alpha(w^{-1})
    return (alpha(w_inv(w, p, m), p, m), 1)


def main():
    global P, M
    t0 = time.time()
    P, M = 3, 3
    eW = (tuple([0] * M), 0)
    eQ = (eW, 0)
    a = ((tuple([0] * M), 1), 0)
    b = ((tuple([1] + [0] * (M - 1)), 0), 0)
    t = (eW, 1)
    gensQ = [a, b, t]
    # closure Q
    allg = list(gensQ)
    seen = {eQ}
    dq = deque([eQ])
    while dq:
        x = dq.popleft()
        for g in gensQ:
            for y in (q_mul(g, x, P, M), q_mul(q_inv(g, P, M), x, P, M)):
                if y not in seen:
                    seen.add(y)
                    dq.append(y)
    Q = list(seen)
    orderQ = len(Q)
    # W elements (w,0)
    W = [x for x in Q if x[1] == 0]
    Wset = set(W)
    orderW = len(W)
    # derived subgroup Q': normal closure of commutators of gens
    def comm(x, y):
        return q_mul(q_mul(x, y, P, M), q_mul(q_inv(x, P, M),
                                               q_inv(y, P, M), P, M), P, M)
    seeds = []
    for i in range(len(gensQ)):
        for j in range(i + 1, len(gensQ)):
            c = comm(gensQ[i], gensQ[j])
            if c != eQ and c not in seeds:
                seeds.append(c)
    # normal closure
    nseen = set(seeds)
    dq = deque(seeds)
    while dq:
        x = dq.popleft()
        for g in gensQ:
            y = q_mul(q_mul(g, x, P, M), q_inv(g, P, M), P, M)
            if y not in nseen:
                nseen.add(y)
                dq.append(y)
    # close subgroup
    sub = {eQ}
    for s in nseen:
        sub.add(s)
    changed = True
    # generate subgroup from nseen via BFS using gens? use nseen elements
    sub = {eQ}
    dq = deque([eQ])
    nlist = list(nseen)
    while dq:
        x = dq.popleft()
        for g in nlist:
            y = q_mul(g, x, P, M)
            if y not in sub:
                sub.add(y)
                dq.append(y)
    derived_order = len(sub)
    derived_equals_W = (sub == Wset)
    # centralizer of W in Q and Z(W)
    # generators of W: a,b parts
    wgens_q = [a, b]
    wgens_plain = [a[0], b[0]]
    C_Q_W = [x for x in Q
             if all(q_mul(q_mul(x, g, P, M),
                          q_inv(x, P, M), P, M) == g for g in wgens_q)]
    Z_W = [w for w in W
           if all(w_mul(w[0], g, P, M) == w_mul(g, w[0], P, M)
                  for g in wgens_plain)]
    o_W = orderQ * len(Z_W) / (orderW * len(C_Q_W))
    # conjugation orbits in W under W and under Q
    def conj_orbit_map(elems, gen_elems, qmode):
        ids = {}
        sizes = []
        oid = 0
        for x0 in elems:
            if x0 in ids:
                continue
            orb = {x0}
            ids[x0] = oid
            dq = [x0]
            while dq:
                x = dq.pop()
                for g in gen_elems:
                    if qmode:
                        y = q_mul(q_mul(g, x, P, M),
                                  q_inv(g, P, M), P, M)
                    else:
                        y = (w_mul(w_mul(g, x[0], P, M),
                                   w_inv(g, P, M), P, M), 0)
                    if y in Wset and y not in orb:
                        orb.add(y)
                        ids[y] = oid
                        dq.append(y)
            sizes.append(len(orb))
            oid += 1
        return ids, sizes
    q_gens = gensQ
    nids, nsizes = conj_orbit_map(W, wgens_plain, False)
    qids, qsizes = conj_orbit_map(W, q_gens, True)
    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC12_semidirect_o2",
        "p": P, "m": M,
        "Q_order": orderQ, "W_order": orderW,
        "derived_subgroup_order": derived_order,
        "derived_equals_W": derived_equals_W,
        "N_equals_Q_prime": derived_equals_W,
        "C_Q_W_size": len(C_Q_W),
        "Z_W_size": len(Z_W),
        "o_W_exact": o_W,
        "max_inner_W_class": max(nsizes),
        "max_Q_class_in_W": max(qsizes),
        "W_class_count_under_W": len(nsizes),
        "W_class_count_under_Q": len(qsizes),
        "F_W_full": len(nsizes) / len(qsizes),
        "inner_defect_formula_p_pow_m_minus_1": P ** (M - 1),
        "certificate_ok": (
            derived_equals_W and abs(o_W - 2) < 1e-9 and
            max(nsizes) == P ** (M - 1)),
        "family_proof_note": (
            "For odd p and m=p^e, W=C_p wr C_m; alpha(a)=a^-1, "
            "alpha(b)=b^-1 induces -1 on W/W'=C_p x C_m, hence "
            "Q'=W'[W,alpha]=W and o_W=2. Max inner class=p^{m-1}."),
        "seconds": round(time.time() - t0, 3),
    }
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
