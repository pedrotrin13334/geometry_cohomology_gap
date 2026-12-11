#!/usr/bin/env python3
"""Generate the 22,095 class representatives of A7 wr A7.

The classes are (class of sigma, decoration of the cycles of sigma by
the 9 A7 classes) modulo the centralizer of sigma.  Each decoration is
encoded in base 9; the orbits under the centralizer image on the cycles
are enumerated with a bitset, and one representative per orbit is
written to a7_parallel/a7_classes.tsv.

Usage: python3 -u a7_classgen.py
"""

import os

import a7_lib as al

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "a7_parallel", "a7_classes.tsv")
os.makedirs(os.path.dirname(OUT), exist_ok=True)


def cached():
    if not os.path.exists(OUT):
        return False
    n = 0
    for line in open(OUT):
        if line.strip() and not line.startswith("class"):
            n += 1
    return n == 22095


def main():
    if cached():
        print("class representatives already cached in %s" % OUT)
        return
    if os.path.exists(OUT):
        os.remove(OUT)
    total = 0
    with open(OUT, "w") as fh:
        fh.write("class\tsigma\tblocks\n")
        for sidx, sigma in enumerate(al.CREPS):
            cyc = al.cycles(sigma)
            m = len(cyc)
            C = al.centralizer(sigma)
            image = sorted(set(al.induced_perm(g, cyc) for g in C))
            gens = al.find_gens(image, m)
            pow9 = [9 ** j for j in range(m)]
            seen = bytearray(9 ** m)
            count = 0
            for state in range(9 ** m):
                if seen[state]:
                    continue
                count += 1
                total += 1
                digits = [(state // pow9[j]) % 9 for j in range(m)]
                blocks = [al.IDENTITY] * al.N
                for j, c in enumerate(cyc):
                    blocks[c[0]] = al.CREPS[digits[j]]
                fh.write("%d\t%s\t%s\n" % (
                    total,
                    ",".join(str(x) for x in sigma),
                    ",".join(str(x) for b in blocks for x in b)))
                seen[state] = 1
                queue = [state]
                while queue:
                    s = queue.pop()
                    ds = [(s // pow9[j]) % 9 for j in range(m)]
                    for gen in gens:
                        ns = 0
                        for j in range(m):
                            ns += ds[j] * pow9[gen[j]]
                        if not seen[ns]:
                            seen[ns] = 1
                            queue.append(ns)
            print("sigma class %d cycles %d |C| %d decorations %d gens %d"
                  % (sidx, m, len(C), count, len(gens)), flush=True)
    print("total classes", total, flush=True)


if __name__ == "__main__":
    main()
