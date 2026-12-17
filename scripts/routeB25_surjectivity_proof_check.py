#!/usr/bin/env python3
"""Route B25 checks supporting the all-D centralizer surjectivity proof.

Checks:
  1. X_D has a unique cycle of maximal length 3^D containing point 0,
     for D=1..4.
  2. Base-cycle coboundary lemma: for L=3,9,27, twist a at position 0,
     any t supported on at most two positions with values a,a^-1 (both
     orders) is in im(s -> s X s^-1 X^-1), with an explicit s in <a>.
Writes output/routeB25_surjectivity_proof_check.json.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens


def cyc_perm(n, cyc):
    p = list(range(n))
    for i in range(len(cyc)):
        p[cyc[i]] = cyc[(i + 1) % len(cyc)]
    return tuple(p)


def cycles_of(p):
    n = len(p)
    seen = [False] * n
    out = []
    for i in range(n):
        if not seen[i]:
            c = []
            j = i
            while not seen[j]:
                seen[j] = True
                c.append(j)
                j = p[j]
            out.append(c)
    return out


def main():
    rows = []
    for D in range(1, 5):
        ms = {d: d + 4 for d in range(1, D + 1)}
        gx, _ = build_gens(D, ms)
        cs = cycles_of(gx)
        lengths = sorted((len(c) for c in cs), reverse=True)
        unique_max = lengths[0] == 3 ** D and (len(lengths) == 1 or lengths[1] < lengths[0])
        zero_in_max = any(0 in c and len(c) == 3 ** D for c in cs)
        rows.append(dict(
            D=D, bit_degree=len(gx), num_cycles=len(cs),
            max_cycle_length=lengths[0], expected_max=3 ** D,
            second_max=(lengths[1] if len(lengths) > 1 else None),
            unique_max_cycle=unique_max,
            zero_in_max_cycle=zero_in_max,
        ))

    # Lemma checks with explicit construction in <a>.
    # Along cycle positions 0..L-1, recurrence s_{i+1}=t_{i+1} a_i s_i a_i^-1.
    # Since t_i,a_i are powers of a (order3), all commute: s_{i+1}=t_{i+1} s_i.
    # Product of t entries a*a^-1 or a^-1*a is 1, so closure holds.
    exponent = {0: 0, 1: 1, 2: 2}  # a^0, a^1, a^2; with a^3=1
    lemma_rows = []
    all_ok = True
    for L in (3, 9, 27):
        ok_count = 0
        bad = 0
        # test all ordered distinct position pairs and both value orientations
        for u1 in range(L):
            for u2 in range(L):
                if u1 == u2:
                    continue
                for val1, val2 in ((2, 1), (1, 2)):  # a^-1=a^2, a^1
                    t = [0] * L
                    t[u1] = val1
                    t[u2] = val2
                    # twist f_0=a => exponent1 at v=0 else0
                    # recurrence s_{i+1}=t_{i+1}+s_i (mod3) because f commutes
                    s = [0] * L
                    cur = 0
                    # start s_0=0, propagate positions i->i+1 mod L
                    s[0] = 0
                    for i in range(L - 1):
                        nxt = (i + 1) % L
                        cur = (t[nxt] + cur) % 3
                        s[nxt] = cur
                    # final closure to index0: edge v=L-1 -> u=0 uses t_0
                    closing = (t[0] + s[L - 1]) % 3
                    # check recurrence directly all edges
                    good = (closing == s[0])
                    if good:
                        for i in range(L):
                            v = i
                            u = (i + 1) % L
                            if s[u] != (t[u] + s[v]) % 3:
                                good = False
                                break
                    if good:
                        ok_count += 1
                    else:
                        bad += 1
        all_ok = all_ok and bad == 0
        lemma_rows.append(dict(L=L, tested=2 * L * (L - 1),
                               ok=ok_count, bad=bad))

    out = dict(
        source="routeB25_surjectivity_proof_check",
        cycle_rows=rows,
        all_cycle_checks=all(r["unique_max_cycle"] and r["zero_in_max_cycle"]
                             for r in rows),
        lemma_rows=lemma_rows,
        all_lemma_checks=all_ok,
    )
    p = ROOT / "output/routeB25_surjectivity_proof_check.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
