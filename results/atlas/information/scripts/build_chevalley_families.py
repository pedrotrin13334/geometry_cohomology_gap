#!/usr/bin/env python3
"""Record the Chevalley-family assessment and PSL class data.

The natural next targets are the Chevalley families PSL_n(q), PSU_n(q),
PSp_2n(q) and PSO families with q fixed and n growing. They have:
* uniform Steinberg presentations (H1 plausible),
* simple local groups (H2 yes),
* partition-like class structure (H3 plausible),
* highest-level detection with a root element (H4 plausible),
* transitive actions on projective or polar spaces (H5 yes).

The PSL class data for small n,q is computed in GAP. The class number
grows slowly while the order grows fast, confirming class-poorness.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
RAW = DATA / "psl_class_data_raw.log"


def main():
    rows = []
    if RAW.exists():
        for line in RAW.read_text().splitlines():
            if not line.startswith("PSL\t"):
                continue
            parts = line.split("\t")
            if len(parts) != 5:
                continue
            _, n, q, order, classes = parts
            n, q, order, classes = int(n), int(q), int(order), int(classes)
            alpha = math.log2(classes) / math.log2(order)
            rows.append((n, q, order, classes, alpha))

    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS psl_class_data")
    con.execute(
        """
        CREATE TABLE psl_class_data (
          n INTEGER,
          q INTEGER,
          group_order TEXT,
          classes INTEGER,
          alpha REAL,
          PRIMARY KEY (n, q)
        )
        """
    )
    con.executemany(
        "INSERT INTO psl_class_data VALUES (?,?,?,?,?)",
        [(n, q, str(order), classes, alpha)
         for n, q, order, classes, alpha in rows],
    )
    con.execute("DROP TABLE IF EXISTS chevalley_families")
    con.execute(
        """
        CREATE TABLE chevalley_families (
          family TEXT PRIMARY KEY,
          H1 TEXT,
          H2 TEXT,
          H3 TEXT,
          H4 TEXT,
          H5 TEXT,
          status TEXT
        )
        """
    )
    families = [
        (
            "PSL_n(q)",
            "supported, GKKL uniform 7-generator presentation",
            "yes, simple",
            "supported structurally by Feit-Fine q-partitions; "
            "word-length defect open",
            "plausible, root element",
            "yes, projective space",
            "candidate",
        ),
        (
            "PSU_n(q)",
            "plausible, Steinberg presentation",
            "yes, simple",
            "plausible, q-partition structure; word-length defect open",
            "plausible, root element",
            "yes, polar space",
            "candidate",
        ),
        (
            "PSp_2n(q)",
            "plausible, Steinberg presentation",
            "yes, simple",
            "plausible, q-coloured partitions",
            "plausible, root element",
            "yes, polar space",
            "candidate",
        ),
        (
            "PSO families",
            "plausible, Steinberg presentation",
            "yes, simple",
            "plausible, q-coloured partitions",
            "plausible, root element",
            "yes, polar space",
            "candidate",
        ),
        (
            "Suzuki and Ree",
            "unclear, no obvious nested embeddings",
            "yes, simple",
            "plausible",
            "plausible",
            "yes",
            "open",
        ),
        (
            "alternating A_(d+n-1)",
            "yes, 3-cycle presentation",
            "yes, simple",
            "yes, defect bound",
            "yes, highest-level detection",
            "yes, blocks",
            "certified",
        ),
    ]
    con.executemany(
        "INSERT INTO chevalley_families VALUES (?,?,?,?,?,?,?)", families
    )
    con.commit()
    con.close()

    lines = [
        "# Chevalley-family targets",
        "",
        "The natural next targets are the Chevalley families with `q`",
        "fixed and `n` growing: `PSL_n(q)`, `PSU_n(q)`, `PSp_2n(q)` and",
        "the `PSO` families.",
        "",
        "## Hypothesis check",
        "",
        "| family | H1 | H2 | H3 | H4 | H5 | status |",
        "|---|---|---|---|---|---|---|",
    ]
    for family, h1, h2, h3, h4, h5, status in families:
        lines.append(
            f"| {family} | {h1} | {h2} | {h3} | {h4} | {h5} | {status} |"
        )
    lines += [
        "",
        "## Literature support",
        "",
        "H1 is supported by Guralnick-Kantor-Kassabov-Lubotzky,",
        "*Presentation of finite simple groups: a computational",
        "approach*, JAMS 21 (2008). They give a uniform presentation of",
        "`PSL(n,q)` with 7 generators and 26 relations, independent of",
        "`n` and `q`.",
        "",
        "H3 is supported structurally by Feit-Fine and Macdonald. The",
        "number of conjugacy classes of `GL_n(q)` is the coefficient of",
        "`t^n` in",
        "",
        "    prod_{i>=1} (1 - t^i)/(1 - q t^i),",
        "",
        "and `k(SL_n(q)) ~ q^(n-1)`. The classes are q-coloured",
        "partitions. The remaining check is the word-length defect",
        "relation: a class of word length at most `L` should have defect",
        "at most `C L`.",
        "",
        "## PSL class data",
        "",
        "| n | q | order | classes | alpha |",
        "|---:|---:|---:|---:|---:|",
    ]
    for n, q, order, classes, alpha in rows:
        lines.append(
            f"| {n} | {q} | {order} | {classes} | {alpha:.4f} |"
        )
    lines += [
        "",
        "The class number grows slowly while the order grows fast. At",
        "`PSL(4,3)` there are 29 classes out of 6,065,280 elements, with",
        "exponent 0.216. This is the class-poor behaviour the construction",
        "needs.",
        "",
        "## Status",
        "",
        "`PSL_n(q)`, `PSU_n(q)`, `PSp_2n(q)` and the `PSO` families are",
        "candidates. H1 and H3 need verification. The alternating family",
        "remains the only certified one.",
        "",
        "The tables are `psl_class_data` and `chevalley_families`.",
    ]
    (DATA / "CHEVALLEY_FAMILIES.md").write_text("\n".join(lines) + "\n")
    print("psl_class_data:", len(rows), "rows")
    print("chevalley_families:", len(families), "families")


if __name__ == "__main__":
    main()
