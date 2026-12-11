#!/usr/bin/env python3
"""General structural formula for every class of A wr A.

For g = (a; sigma), let C run over the cycles of sigma on the d blocks
and let P_C be the product of the a's around C.  The centralizer is an
extension of K = prod C(P_C) by T = {tau in C_A(sigma) : P_{tau(C)}
conjugate to P_C for all C}.  Along a tau-orbit of sigma-cycles the
products of the conjugating elements give q in C(P_C), and the cycle
count of (b;tau) on the cycles of g is the sum of the cycle counts of
the q's.  Hence

  N(g) = (1/|T|) sum_{tau in T} prod_{cycles of tau on sigma-cycles}
             M(P_C),
  M(P) = (1/|C(P)|) sum_{q in C(P)} c_B^(cycles of q on cycles of P).

For sigma = id this reduces to the validated base-element formula.
The script validates against every row in the cached GAP shards, then
computes the full profile for all 2,744 classes and the exact class
numbers of B wr (A6 wr A6).
"""

import json
import math
import os
from datetime import datetime, timezone

import structural_base_formula as sbf

HERE = os.path.dirname(os.path.abspath(__file__))
CLASSES = os.path.join(HERE, "a6_parallel", "classes.tsv")
HYBRID = os.path.join(HERE, "a6_hybrid")
OUT_JSON = os.path.join(HERE, "a6_formula_full.json")
OUT_TSV = os.path.join(HERE, "a6_formula_full.tsv")

BASES = [
    ("A4", 12, 4),
    ("A5", 60, 5),
    ("PSL27", 168, 6),
    ("A6", 360, 7),
    ("A7", 2520, 9),
    ("A8", 20160, 14),
    ("M11", 7920, 10),
    ("M12", 95040, 15),
]

_mcache = {}


def M(p, cB):
    key = (p, cB)
    if key not in _mcache:
        _mcache[key] = sbf.internal_avg(p, cB)
    return _mcache[key]


def cycle_product(blocks, cyc):
    """a_{sigma^{l-1}(i)} o ... o a_i on the internal points."""
    p = blocks[cyc[0]]
    for x in cyc[1:]:
        p = sbf.comp(blocks[x], p)
    return p


def general_contribution(sigma, blocks, cB):
    sig = tuple(sigma)
    cycles = sbf.cycles(sig)
    pos = {}
    for idx, c in enumerate(cycles):
        for x in c:
            pos[x] = idx
    P = [cycle_product(blocks, c) for c in cycles]
    Pcls = [sbf.CLS[p] for p in P]
    T = []
    for tau in sbf.AELEMS:
        if sbf.comp(tau, sig) != sbf.comp(sig, tau):
            continue
        target = []
        ok = True
        for idx, c in enumerate(cycles):
            t = pos[tau[c[0]]]
            if Pcls[t] != Pcls[idx]:
                ok = False
                break
            target.append(t)
        if ok:
            T.append(tuple(target))
    assert T, (sigma, blocks)
    total = 0
    for perm in T:
        prod = 1
        for cyc in sbf.cycles(perm):
            prod *= M(P[cyc[0]], cB)
        total += prod
    assert total % len(T) == 0
    return total // len(T)


def shard_refs():
    refs = {}
    for w in range(8):
        path = os.path.join(HYBRID, "hybrid_profile_%d.tsv" % w)
        if not os.path.exists(path):
            continue
        for line in sbf.read_joined(path):
            parts = line.split("\t")
            if parts[0] in ("IMG", "CLS") and len(parts) >= 6:
                try:
                    idx = int(parts[1])
                    size = int(parts[2])
                    hist = [int(x) for x in parts[4].split(",")] if parts[4] else []
                except ValueError:
                    continue
                s = sum(h * 7 ** n for n, h in enumerate(hist, start=1))
                if s % size == 0:
                    refs[idx] = s // size
    return refs


def main():
    reps = {}
    for line in sbf.read_joined(CLASSES):
        parts = line.split("\t")
        if parts[0] == "CLASS":
            reps[int(parts[1])] = [int(x) for x in parts[2].split(",")]
    decoded = {}
    for i, images in reps.items():
        decoded[i] = sbf.decode(images)
    refs = shard_refs()
    checked = 0
    mismatches = 0
    examples = []
    for i, ref in refs.items():
        if i not in decoded:
            continue
        sigma, blocks = decoded[i]
        got = general_contribution(sigma, blocks, 7)
        checked += 1
        if got != ref:
            mismatches += 1
            if len(examples) < 5:
                examples.append((i, ref, got))
    print("validation checked", checked, "mismatches", mismatches,
          examples, flush=True)
    if mismatches:
        raise SystemExit("general formula validation failed")

    totals = {name: 0 for name, _, _ in BASES}
    rows = []
    for count, i in enumerate(sorted(decoded), start=1):
        sigma, blocks = decoded[i]
        vals = {}
        for name, _, cA in BASES:
            v = general_contribution(sigma, blocks, cA)
            vals[name] = v
            totals[name] += v
        rows.append((i, vals))
        if count % 250 == 0:
            print("class", count, "/", len(decoded), flush=True)

    with open(OUT_TSV, "w") as fh:
        fh.write("class\t" + "\t".join(name for name, _, _ in BASES) + "\n")
        for i, vals in rows:
            fh.write("%d\t%s\n"
                     % (i, "\t".join(str(vals[name]) for name, _, _ in BASES)))
    results = []
    for name, border, cA in BASES:
        k = totals[name]
        order = border ** 36 * 360 ** 7
        results.append(dict(
            base=name, colors=cA, order=str(order), classes=str(k),
            log10_order=round(math.log10(order), 2),
            log10_classes=round(math.log10(k), 2),
            alpha=math.log(k) / math.log(order)))
    tower = [
        dict(level=1, order="360", classes="7",
             alpha=math.log(7) / math.log(360)),
        dict(level=2, order=str(360 ** 7), classes="2744",
             alpha=math.log(2744) / math.log(360 ** 7)),
        dict(level=3, order=results[3]["order"],
             classes=results[3]["classes"], alpha=results[3]["alpha"]),
    ]
    payload = dict(
        generated=datetime.now(timezone.utc).isoformat(),
        source="a6_formula_full",
        method="general sigma-orbit cycle-index formula",
        classes_total=len(decoded),
        validation=dict(checked=checked, mismatches=mismatches,
                        examples=examples),
        tower=tower,
        results=results,
        per_class_file=OUT_TSV)
    with open(OUT_JSON, "w") as fh:
        json.dump(payload, fh, indent=1)
    print("wrote", OUT_JSON)
    print("A6 tower:")
    for r in tower:
        print("  level %d order 1e%.2f classes 1e%.2f alpha=%.4f"
              % (r["level"], math.log10(int(r["order"])),
                 math.log10(int(r["classes"])), r["alpha"]))
    for r in results:
        print("  %-5s order 1e%.2f classes 1e%.2f alpha=%.4f"
              % (r["base"], r["log10_order"], r["log10_classes"],
                 r["alpha"]))


if __name__ == "__main__":
    main()
