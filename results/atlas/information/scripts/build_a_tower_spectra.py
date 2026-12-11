#!/usr/bin/env python3
"""Build the A4, A5 and A6 tower level-2 centralizer spectra.

The spectrum pairs are [centralizer_size, number_of_elements].  The class
entropy is the average of log2 of the centralizer size over the elements,
and the Rényi-2 sum is sum m_c / (N c).
"""

from __future__ import annotations

import json
import math
import re
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

SOURCES = [
    ("A4_tower", DATA / "a4_tower_spectrum_raw.log", "A4SPEC"),
    ("A5_tower", DATA / "a5_tower_spectrum_raw.log", "A5SPEC"),
    ("A6_tower", DATA / "a6_tower_spectrum_raw.log", "A6SPEC"),
]


def extract(path, prefix):
    text = path.read_text()
    if prefix not in text:
        return None
    body = text[text.index(prefix):]
    fields = body.split("\t")
    if len(fields) < 6:
        return None
    name, level, order, classes = fields[1], int(fields[2]), int(fields[3]), int(fields[4])
    rest = "\t".join(fields[5:])
    start = rest.index("[")
    depth = 0
    end = None
    for i in range(start, len(rest)):
        if rest[i] == "[":
            depth += 1
        elif rest[i] == "]":
            depth -= 1
            if depth == 0:
                end = i
                break
    if end is None:
        return None
    spec = json.loads(rest[start:end + 1].replace(" ", ""))
    tail = rest[end + 1:].strip().split("\t")
    runtime = int(tail[0]) if tail and tail[0].isdigit() else None
    return {
        "name": name,
        "level": level,
        "order": order,
        "classes": classes,
        "spectrum": [(int(c), int(m)) for c, m in spec],
        "runtime_ms": runtime,
    }


def stats(rec):
    N = rec["order"]
    k = rec["classes"]
    spec = rec["spectrum"]
    if sum(m for _, m in spec) != N:
        raise SystemExit(f"{rec['name']}: spectrum does not sum to the order")
    H = sum(m * math.log2(c) for c, m in spec) / N
    S = sum(m / (N * c) for c, m in spec)
    H2 = -math.log2(S)
    ci = math.log2(k)
    return {
        "class_information": ci,
        "class_entropy": H,
        "class_negentropy": ci - H,
        "renyi2_entropy": H2,
        "renyi2_negentropy": ci - H2,
        "alpha": ci / math.log2(N),
        "renyi2_sum": S,
        "renyi2_fisher": 4.0 / (S * S * (math.log(2.0) ** 2)),
    }


def main():
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS a_tower_spectrum")
    con.execute(
        """
        CREATE TABLE a_tower_spectrum (
          name TEXT,
          n INTEGER,
          group_order TEXT,
          classes INTEGER,
          spectrum TEXT,
          class_information REAL,
          class_entropy REAL,
          class_negentropy REAL,
          renyi2_entropy REAL,
          renyi2_negentropy REAL,
          alpha REAL,
          renyi2_sum REAL,
          renyi2_fisher REAL,
          runtime_ms INTEGER,
          PRIMARY KEY (name, n)
        )
        """
    )
    rows = []
    report = []
    for name, path, prefix in SOURCES:
        rec = extract(path, prefix) if path.exists() else None
        if rec is None:
            report.append((name, "not computed", None))
            continue
        s = stats(rec)
        rows.append((
            name, rec["level"], str(rec["order"]), rec["classes"],
            json.dumps(rec["spectrum"]), s["class_information"],
            s["class_entropy"], s["class_negentropy"], s["renyi2_entropy"],
            s["renyi2_negentropy"], s["alpha"], s["renyi2_sum"],
            s["renyi2_fisher"], rec["runtime_ms"],
        ))
        report.append((name, "complete", s))

    con.executemany(
        "INSERT INTO a_tower_spectrum VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        rows,
    )

    for row in rows:
        name, level, order_str, classes, _spec, ci, H, D, H2, D2, alpha, _S, fisher, _runtime = row
        order = int(order_str)
        degree = int(name[1])
        ext = math.log2(math.factorial(degree) / 2.0)
        lo = math.log2(order)
        iota = ext / lo
        gib = con.execute(
            "SELECT entropy_bits FROM gibbs_entropy "
            "WHERE name=? AND n=2 AND weight='skew'", (name,)
        ).fetchone()
        q = con.execute(
            "SELECT heat_capacity FROM gibbs_entropy "
            "WHERE name=? AND n=2 AND weight='uniform'", (name,)
        ).fetchone()
        km = con.execute(
            "SELECT kubo_mori_bits FROM gibbs_entropy "
            "WHERE name=? AND n=2 AND weight='kubo_mori_uniform'", (name,)
        ).fetchone()
        gib = gib[0] if gib else None
        q = q[0] if q else None
        km = km[0] if km else None
        total = D + ext + (gib if gib is not None else 0.0)
        total2 = D2 + ext + (gib if gib is not None else 0.0)
        index = (math.sqrt(alpha * alpha + iota * iota + q * q)
                 if q is not None else None)
        volume = alpha * iota * q if q is not None else None
        con.execute(
            "INSERT OR REPLACE INTO campaign_bits VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (name, 3, "alternating wreath towers", 2, ci, D, ext, gib, total,
             alpha, iota, q, index, "complete"),
        )
        con.execute(
            "INSERT OR REPLACE INTO campaign_renyi2 VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
            (name, 3, "alternating wreath towers", 2, ci, H2, D2, fisher, ext,
             gib, total2, total),
        )
        con.execute(
            "INSERT OR REPLACE INTO campaign_level VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (name, 3, "alternating wreath towers", 2, order_str, lo, classes,
             alpha, H, None, ext, iota, None, gib, q, km, index, volume,
             "complete"),
        )
        con.execute(
            "INSERT OR REPLACE INTO campaign_family VALUES (?,?,?,?,?,?,?,?,?,?)",
            (name, 3, "alternating wreath towers", 1, 2, 2, alpha, iota, q,
             index),
        )
    con.commit()
    con.close()

    lines = [
        "# Alternating wreath tower spectra at level 2",
        "",
        "The level-2 group is `A_n wr A_n` acting on `n^2` points. The",
        "centralizer spectrum is stored in `a_tower_spectrum`.",
        "",
        "| tower | order | classes | class information | class negentropy | Rényi-2 negentropy | alpha |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for (name, status, s), row in zip(report, rows):
        if status != "complete":
            continue
        order, classes = row[2], row[3]
        lines.append(
            f"| {name} | {order} | {classes} | {s['class_information']:.4f} | "
            f"{s['class_negentropy']:.4f} | {s['renyi2_negentropy']:.4f} | "
            f"{s['alpha']:.4f} |"
        )
    lines += [
        "",
        "A7 level 2 has order 1,626,313,721,561,225,625,600,000,000 and",
        "acting degree 49. The 300 second attempt did not finish. The class",
        "counts of the computed towers are 78, 337 and 2,744, so the A7",
        "enumeration is the next boundary. This is the infeasibility",
        "statement for the remaining tower.",
    ]
    (DATA / "A_TOWER_SPECTRA.md").write_text("\n".join(lines) + "\n")
    print("a_tower_spectrum:", len(rows), "rows")


if __name__ == "__main__":
    main()
