#!/usr/bin/env python3
"""Information decomposition of the five-site separation relation.

Each pair of presentations has a five-symbol status vector in {0,1,2}^5,
where 0 = agrees, 1 = separates, 2 = undecidable.  The script computes

  H(all five statuses)
  H(site | other four)        unique information of one site
  I(site_i ; site_j)          pairwise shared information
  H(pattern | site)           residual uncertainty

The unique information is the principled version of "necessity": a site is
necessary for the pair relation if H(site | others) > 0.  The pair relation is
not the isomorphism relation, so the numbers describe the separation
structure, not the groups themselves.
"""

from __future__ import annotations

import json
import math
import sqlite3
from collections import Counter
from pathlib import Path

DB = Path(__file__).resolve().parent.parent.parent / "atlas.sqlite"
OUT = Path(__file__).resolve().parent.parent / "data"
OUT.mkdir(parents=True, exist_ok=True)

SITES = ["level_growth", "cloud", "extension", "orbital", "gibbs"]


def entropy(counts: Counter, total: int) -> float:
    h = 0.0
    for c in counts.values():
        if c:
            p = c / total
            h -= p * math.log2(p)
    return h


def joint_entropy(rows, cols):
    c = Counter(tuple(r[col] for col in cols) for r in rows)
    return entropy(c, len(rows))


def main():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    rows = [
        dict(r)
        for r in cur.execute(
            "SELECT level_growth, cloud, extension, orbital, gibbs FROM pair "
            "WHERE level_growth != 2 AND cloud != 2 AND extension != 2 "
            "AND orbital != 2 AND gibbs != 2"
        )
    ]
    total = len(rows)
    print("pairs:", total)

    h_all = joint_entropy(rows, SITES)
    print(f"H(all five) = {h_all:.6f} bits")
    print(f"log2(3^5)  = {math.log2(3**5):.6f} bits")

    result = {"pairs": total, "H_all": h_all, "sites": {}}

    for s in SITES:
        others = [t for t in SITES if t != s]
        h_others = joint_entropy(rows, others)
        h_s = entropy(Counter(r[s] for r in rows), total)
        unique = h_all - h_others
        result["sites"][s] = {
            "H_site": h_s,
            "H_others": h_others,
            "unique_information": unique,
        }
        print(
            f"{s:14s} H={h_s:.6f}  H(others)={h_others:.6f}  "
            f"unique={unique:.6f}"
        )

    # Pairwise mutual information
    mi = {}
    for i, a in enumerate(SITES):
        for b in SITES[i + 1 :]:
            h_a = entropy(Counter(r[a] for r in rows), total)
            h_b = entropy(Counter(r[b] for r in rows), total)
            h_ab = joint_entropy(rows, [a, b])
            value = h_a + h_b - h_ab
            mi[f"{a}|{b}"] = value
            print(f"I({a}; {b}) = {value:.6f}")

    result["pairwise_mutual_information"] = mi

    # The pattern distribution
    patterns = Counter(tuple(r[s] for s in SITES) for r in rows)
    result["patterns"] = {
        "".join(str(x) for x in k): v for k, v in patterns.most_common()
    }
    print("\nTop patterns:")
    for k, v in patterns.most_common(15):
        print("  ", "".join(str(x) for x in k), v)

    # Conditional entropy H(pattern | site) for each site
    cond = {}
    for s in SITES:
        h_cond = 0.0
        for val in set(r[s] for r in rows):
            subset = [r for r in rows if r[s] == val]
            if subset:
                h_cond += (len(subset) / total) * joint_entropy(subset, SITES)
        cond[s] = h_cond
        print(f"H(pattern | {s}) = {h_cond:.6f}")
    result["H_pattern_given_site"] = cond

    (OUT / "site_information.json").write_text(json.dumps(result, indent=2))
    print(f"\nwrote {OUT / 'site_information.json'}")


if __name__ == "__main__":
    main()
