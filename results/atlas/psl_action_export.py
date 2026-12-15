#!/usr/bin/env python3
"""Export PSL2(q) generators in its projective-line action, degree q+1.

Generators: x=[[1,1],[0,1]], y=[[0,-1],[1,0]], w=diag(g,g^-1) with g a
multiplicative generator of F_q^*.  For q prime, x and y already generate
SL2(q); for q=p^e with e>1 they only give the prime-subfield PSL2(p), and
w supplies the extension.  Field arithmetic is built directly: prime
case mod q, square case F_p[alpha]/(alpha^2-t) with t the least
non-residue.  The group order is verified by closure.
"""

import sys
from itertools import product


def small_prime(n):
    for p in range(2, n + 1):
        if n % p == 0:
            return p
    return n


def distinct_primes(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def make_field(q):
    """Return index-arithmetic for F_q: (mul, inv, embed, e0, e1, elements)."""
    p = small_prime(q)
    if p == q:  # prime field, indices are the elements
        mul = lambda i, j: (i * j) % p
        inv = lambda i: pow(i, p - 2, p)
        embed = lambda n: n % p
        return mul, inv, embed, 0, 1 % p, list(range(q))
    e = 0
    m = q
    while m > 1:
        m //= p
        e += 1
    t = None
    for cand in range(2, p):
        if pow(cand, (p - 1) // 2, p) == p - 1:
            t = cand
            break
    elems = [(a, b) for a, b in product(range(p), repeat=2)]
    idx = {v: i for i, v in enumerate(elems)}

    def mul(i, j):
        a, b = elems[i]; c, d = elems[j]
        return idx[((a * c + b * d * t) % p, (a * d + b * c) % p)]

    def inv(i):
        a, b = elems[i]
        den = (a * a - b * b * t) % p
        if den == 0:
            raise ZeroDivisionError(elems[i])
        u = pow(den, p - 2, p)
        return idx[((a * u) % p, (-b * u) % p)]

    def embed(n):
        return idx[(n % p, 0)]

    e0 = idx[(0, 0)]
    e1 = idx[(1, 0)]
    return mul, inv, embed, e0, e1, elems


def field_pow(mul, e1, base, k):
    r = e1
    for _ in range(k):
        r = mul(r, base)
    return r


def primitive_element(q, mul, e1, elems):
    order = q - 1
    divs = distinct_primes(order)
    for i in range(1, q):
        if all(field_pow(mul, e1, i, order // r) != e1 for r in divs):
            return i
    raise RuntimeError("no primitive element")


def make_ops(q):
    """Full index arithmetic including addition."""
    p = small_prime(q)
    mul, inv, embed, e0, e1, elems = make_field(q)
    if p == q:
        add = lambda i, j: (i + j) % p
    else:
        idx = {v: i for i, v in enumerate(elems)}

        def add(i, j):
            a, b = elems[i]; c, d = elems[j]
            return idx[((a + c) % p, (b + d) % p)]
    return add, mul, inv, embed, e0, e1, elems


def action_perm(mat, q, add, mul, inv, e0, e1):
    """Permutation of P^1(F_q); mat entries are field indices."""
    a, b, c, d = mat
    perm = []
    for pt in range(q + 1):
        if pt == 0:
            u, v = e1, e0
        else:
            u, v = pt - 1, e1
        num = add(mul(a, u), mul(b, v))
        den = add(mul(c, u), mul(d, v))
        if den == e0:
            perm.append(0)
        else:
            perm.append(mul(num, inv(den)) + 1)
    return perm


def closure_order(gens, n):
    ident = tuple(range(n))
    seen = {ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for g in frontier:
            for gen in gens:
                h = tuple(gen[g[i]] for i in range(n))
                if h not in seen:
                    seen.add(h)
                    nxt.append(h)
        frontier = nxt
    return len(seen)


def main():
    qs = [int(x) for x in sys.argv[1:]] or [5, 7, 9, 11, 13]
    for q in qs:
        n = q + 1
        add, mul, inv, embed, e0, e1, elems = make_ops(q)
        g = primitive_element(q, mul, e1, elems)
        p = small_prime(q)
        neg1 = embed(p - 1)                # -1 in the prime subfield
        X = [e1, e1, e0, e1]
        Y = [e0, neg1, e1, e0]             # [[0,-1],[1,0]]
        W = [g, e0, e0, inv(g)]            # diag(g, g^-1)
        perms = [action_perm(M, q, add, mul, inv, e0, e1) for M in (X, Y, W)]
        order = closure_order(perms, n)
        expected = q * (q * q - 1) // 2 if q % 2 else q * (q * q - 1)
        ok = "OK" if order == expected else "MISMATCH"
        print("q=%d degree=%d order=%d expected=%d %s"
              % (q, n, order, expected, ok), flush=True)
        path = "/tmp/fam/psl_%d_gens3.txt" % q
        with open(path, "w") as f:
            for p in perms:
                f.write(",".join(str(v + 1) for v in p) + "\n")
        print("  wrote", path, flush=True)


if __name__ == "__main__":
    main()
