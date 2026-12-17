#!/usr/bin/env python3
"""Route C12: symbolic proof certificate for Basilica weak branch.

Uses the Mealy recursion a=(1,b)sigma, b=(1,a) (section at input 0
first).  Verifies exact free-word section identities:
  c=[a,b] = (b a b^{-1}, a^{-1}),
  [a^2,b] = (1, c^{-1}),
  a^{-1}[a^2,b]a = (c^{-1}, 1),
  a^{-1} c a = (a^{-1}, a),
  a^2 = (b,b), b=(1,a).
These imply psi(G') contains {c,1),(1,c)} and conjugation by
root-fixing elements with first sections a,b (hence by all of G), so
G' x G' <= psi(G').

Writes only output/routeC12_basilica_wb.json.
"""
import json
import os
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeC12_basilica_wb.json")

SEC = {
    ('a', 1): [(), (('b', 1),)],
    ('b', 1): [(), (('a', 1),)],
    ('a', -1): [(('b', -1),), ()],
    ('b', -1): [(), (('a', -1),)],
}


def reduce_word(w):
    out = []
    for g, e in w:
        if out and out[-1][0] == g and out[-1][1] == -e:
            out.pop()
        else:
            out.append((g, e))
    return tuple(out)


def mul(*ws):
    return reduce_word(sum((tuple(w) for w in ws), ()))


def inv(w):
    return tuple((g, -e) for g, e in reversed(w))


def section(w, v):
    res = []
    for i, (g, e) in enumerate(w):
        p = 0
        for gg, ee in w[i + 1:]:
            if gg == 'a':
                p ^= 1
        res.extend(SEC[(g, e)][v ^ p])
    return reduce_word(tuple(res))


def to_str(w):
    if not w:
        return "1"
    return "".join(g if e == 1 else g.upper() for g, e in w)


def main():
    t0 = time.time()
    a = (('a', 1),)
    b = (('b', 1),)
    A = inv(a)
    B = inv(b)
    c = mul(a, b, A, B)
    d = mul(a, a, b, A, A, B)
    dA = mul(A, d, a)
    cA = mul(A, c, a)
    a2 = mul(a, a)
    checks = []

    def add(name, w, expect0, expect1):
        s0 = section(w, 0)
        s1 = section(w, 1)
        checks.append({
            "name": name,
            "word": to_str(w),
            "section0": to_str(s0),
            "section1": to_str(s1),
            "expected0": to_str(expect0),
            "expected1": to_str(expect1),
            "ok": (to_str(s0) == to_str(expect0)
                   and to_str(s1) == to_str(expect1)),
            "root_fixing": (sum(1 for g, e in w if g == 'a') % 2 == 0),
        })

    add("c=[a,b]", c, mul(b, a, B), A)
    add("[a^2,b]", d, (), inv(c))
    add("a^{-1}[a^2,b]a", dA, inv(c), ())
    add("a^{-1} c a", cA, A, a)
    add("a^2", a2, b, b)
    add("b", b, (), a)

    result = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "routeC12_basilica_wb",
        "recursion": "a=(1,b)sigma, b=(1,a); c=[a,b]=a b a^-1 b^-1",
        "checks": checks,
        "all_ok": all(x["ok"] for x in checks),
        "proof_outline": (
            "d=[a^2,b] in G' has sections (1,c^-1); d^{a^-1} has "
            "sections (c^-1,1). Conjugation by a^2=(b,b) gives "
            "first-coordinate conjugation by b; by c^{a^-1}=(a^-1,a) "
            "gives first-coordinate conjugation by a^-1 (and its inverse "
            "by a). Since G' is the normal closure of c under G, "
            "(c^g,1) and (1,c^g) lie in psi(G') for all g in G; products "
            "give G' x G' <= psi(G')."),
        "seconds": round(time.time() - t0, 3),
    }
    with open(OUT, "w") as fh:
        json.dump(result, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
