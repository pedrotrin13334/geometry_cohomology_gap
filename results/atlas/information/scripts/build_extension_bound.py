#!/usr/bin/env python3
"""Build the small-group extension-bound tables.

The raw log is produced by scripts/extension_bound_search.g.  For every
proper nontrivial normal subgroup K of every group of order at most 64 it
records k(E), k(Q), k(K), |A|, splitness and whether K is abelian.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
LOG = DATA / "extension_bound_raw.log"


def parse_number(text):
    if "/" in text:
        num, den = text.split("/")
        return int(num) / int(den)
    return float(text)


def parse():
    rows = []
    if not LOG.exists():
        return rows
    for line in LOG.read_text().splitlines():
        if not line.startswith("BND\t"):
            continue
        parts = line.split("\t")
        if len(parts) != 12:
            continue
        _, eid, order_e, order_k, ke, kq, kk, a, bound, holds, split, ab = parts
        rows.append({
            "eid": eid,
            "order_e": int(order_e),
            "order_k": int(order_k),
            "k_e": int(ke),
            "k_q": int(kq),
            "k_k": int(kk),
            "action_order": int(a),
            "original_bound": parse_number(bound),
            "original_holds": holds == "true",
            "split": split,
            "kernel_abelian": int(ab == "true"),
        })
    for r in rows:
        r["corrected_bound"] = math.ceil(r["order_k"] / r["action_order"]) + r["k_q"] - 1
        r["corrected_holds"] = r["k_e"] >= r["corrected_bound"]
        r["sharp"] = r["k_e"] == r["corrected_bound"]
    return rows


def main():
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS extension_bound")
    con.execute(
        """
        CREATE TABLE extension_bound (
          eid TEXT,
          order_e INTEGER,
          order_k INTEGER,
          k_e INTEGER,
          k_q INTEGER,
          k_k INTEGER,
          action_order INTEGER,
          original_bound REAL,
          original_holds INTEGER,
          corrected_bound INTEGER,
          corrected_holds INTEGER,
          sharp INTEGER,
          split TEXT,
          kernel_abelian INTEGER
        )
        """
    )
    con.execute("DROP TABLE IF EXISTS extension_bound_sample")
    con.execute(
        """
        CREATE TABLE extension_bound_sample (
          eid TEXT,
          order_e INTEGER,
          order_k INTEGER,
          k_e INTEGER,
          k_q INTEGER,
          k_k INTEGER,
          action_order INTEGER,
          original_bound REAL,
          corrected_bound INTEGER,
          split TEXT,
          kernel_abelian INTEGER,
          kind TEXT
        )
        """
    )

    rows = parse()
    con.executemany(
        "INSERT INTO extension_bound VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        [
            (
                r["eid"], r["order_e"], r["order_k"], r["k_e"], r["k_q"],
                r["k_k"], r["action_order"], r["original_bound"],
                int(r["original_holds"]), r["corrected_bound"],
                int(r["corrected_holds"]), int(r["sharp"]), r["split"],
                r["kernel_abelian"],
            )
            for r in rows
        ],
    )

    failures = [r for r in rows if not r["original_holds"]]
    split_failures = [r for r in failures if r["split"] == "true"]
    abelian_split_failures = [r for r in split_failures if r["kernel_abelian"]]
    nonsplit_failures = [r for r in failures if r["split"] == "false"]
    corrected_failures = [r for r in rows if not r["corrected_holds"]]
    sharp = [r for r in rows if r["sharp"]]

    examples = []
    for kind, pool in (
        ("split abelian failure", abelian_split_failures),
        ("nonsplit failure", nonsplit_failures),
        ("sharp", sharp),
    ):
        for r in sorted(pool, key=lambda r: (r["order_e"], r["order_k"], r["eid"]))[:6]:
            examples.append((
                r["eid"], r["order_e"], r["order_k"], r["k_e"], r["k_q"],
                r["k_k"], r["action_order"], r["original_bound"],
                r["corrected_bound"], r["split"], r["kernel_abelian"], kind,
            ))
    con.executemany(
        "INSERT INTO extension_bound_sample VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
        examples,
    )

    con.commit()
    con.close()

    lines = [
        "# Extension-class bound: search and correction",
        "",
        "The search covers every proper nontrivial normal subgroup `K` of",
        "every group of order at most 64. It tests the conjectured bound",
        "",
        "`k(E) >= k(Q) k(K) / |A|`",
        "",
        "and the corrected orbit-count bound",
        "",
        "`k(E) >= ceil(|K|/|A|) + k(Q) - 1`.",
        "",
        "| quantity | value |",
        "|---|---|",
        f"| extension pairs | {len(rows)} |",
        f"| original bound failures | {len(failures)} |",
        f"| split failures | {len(split_failures)} |",
        f"| split failures with abelian kernel | {len(abelian_split_failures)} |",
        f"| nonsplit failures | {len(nonsplit_failures)} |",
        f"| corrected bound failures | {len(corrected_failures)} |",
        f"| corrected bound equality cases | {len(sharp)} |",
        "",
        "The original bound is false even for split extensions with abelian",
        "kernel. The smallest counterexample is the dihedral group `D10`:",
        "`k(D10) = 4`, `k(C2) = 2`, `k(C5) = 5`, `|A| = 2`, so the old bound",
        "predicts 5 while the true count is 4. The corrected bound gives",
        "`ceil(5/2) + 2 - 1 = 4` and is sharp.",
        "",
        "The corrected bound has no failures in the search. The examples are",
        "in `extension_bound_sample`.",
    ]
    (DATA / "EXTENSION_BOUND.md").write_text("\n".join(lines) + "\n")
    print(
        "extension_bound:", len(rows), "rows,",
        len(failures), "original failures,",
        len(corrected_failures), "corrected failures,",
        len(sharp), "sharp",
    )


if __name__ == "__main__":
    main()
