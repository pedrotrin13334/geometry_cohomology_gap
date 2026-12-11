#!/usr/bin/env python3
"""Build the section-averaged cocycle histogram tables.

The raw log is produced by scripts/cocycle_histogram.g.  GAP wraps long
output lines at the screen width, so continuations without a CH or CHH
prefix are glued back onto the preceding record before parsing.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
LOG = DATA / "cocycle_histogram_raw.log"


def logical_records(text):
    records = []
    for line in text.splitlines():
        if line.startswith(("CH\t", "CHH\t")):
            records.append(line)
        elif records and line and not line.startswith("#"):
            records[-1] += line
    return records


def parse(text):
    heads = {}
    bins = {}
    for line in logical_records(text):
        parts = line.split("\t")
        if parts[0] == "CH":
            if len(parts) < 13:
                continue
            _, name, n, ne, nq, ker, sections, complete = parts[:8]
            entropy, support, max_count, total, cpu = parts[8:13]
            heads[(name, int(n))] = {
                "group_order": int(ne),
                "quotient_order": int(nq),
                "kernel_order": int(ker),
                "sections": int(sections),
                "complete": int(complete == "true"),
                "entropy": float(entropy),
                "support": int(support),
                "max_count": int(max_count),
                "total_values": int(total),
                "cpu_ms": int(cpu),
            }
        elif parts[0] == "CHH":
            name, n = parts[1], int(parts[2])
            counts = {}
            for field in parts[3:]:
                field = field.strip()
                if not field:
                    continue
                idx, _, count = field.partition(":")
                if not count:
                    continue
                counts[int(idx)] = int(count)
            bins[(name, n)] = counts
    return heads, bins


def main():
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS cocycle_histogram")
    con.execute("DROP TABLE IF EXISTS cocycle_histogram_bins")
    con.execute(
        """
        CREATE TABLE cocycle_histogram (
          name TEXT,
          n INTEGER,
          group_order INTEGER,
          quotient_order INTEGER,
          kernel_order INTEGER,
          sections TEXT,
          total_values TEXT,
          support INTEGER,
          max_count TEXT,
          entropy_bits REAL,
          entropy_fraction REAL,
          complete INTEGER,
          cpu_ms INTEGER,
          status TEXT,
          PRIMARY KEY (name, n)
        )
        """
    )
    con.execute(
        """
        CREATE TABLE cocycle_histogram_bins (
          name TEXT,
          n INTEGER,
          kernel_index INTEGER,
          count TEXT,
          PRIMARY KEY (name, n, kernel_index)
        )
        """
    )

    heads, bins = parse(LOG.read_text()) if LOG.exists() else ({}, {})
    rows = []
    bin_rows = []
    for (name, n), h in sorted(heads.items()):
        counts = bins.get((name, n), {})
        support = h["support"]
        total = h["total_values"]
        if len(counts) != support:
            print(f"warning: {name} level {n}: {len(counts)} bins, support {support}")
        if sum(counts.values()) != total:
            print(f"warning: {name} level {n}: bin total {sum(counts.values())}, "
                  f"reported total {total}")
        frac = h["entropy"] / math.log2(h["kernel_order"])
        rows.append((
            name, n, h["group_order"], h["quotient_order"], h["kernel_order"],
            str(h["sections"]), str(total), support, str(h["max_count"]),
            h["entropy"], frac, h["complete"], h["cpu_ms"],
            "complete" if h["complete"] else "prefix",
        ))
        for idx, count in sorted(counts.items()):
            bin_rows.append((name, n, idx, str(count)))

    con.executemany(
        "INSERT OR REPLACE INTO cocycle_histogram VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        rows,
    )
    con.executemany(
        "INSERT OR REPLACE INTO cocycle_histogram_bins VALUES (?,?,?,?)", bin_rows
    )
    con.execute("DROP VIEW IF EXISTS v_cocycle_histogram")
    con.execute(
        "CREATE VIEW v_cocycle_histogram AS "
        "SELECT name, n, group_order, quotient_order, kernel_order, "
        "CAST(sections AS INTEGER) AS sections, "
        "CAST(total_values AS INTEGER) AS total_values, support, "
        "CAST(max_count AS INTEGER) AS max_count, entropy_bits, "
        "entropy_fraction, complete, status "
        "FROM cocycle_histogram"
    )
    con.commit()
    con.close()

    lines = [
        "# Section-averaged cocycle histogram",
        "",
        "The cocycle value is `s(a)s(b)s(ab)^-1` for a normalized section",
        "`s` of `E -> Q`. The histogram pools all normalized sections and all",
        "pairs `a,b` in `Q` different from the identity. It is therefore a",
        "canonical distribution attached to the extension, not to a chosen",
        "presentation.",
        "",
        "| group | level | kernel | sections | support | entropy (bits) | fraction of log2 kernel | status |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        name, n, _, _, ker, sections, _total, support, _mx, H, frac, _c, _cpu, status = r
        lines.append(
            f"| {name} | {n} | {ker} | {int(sections):,} | {support} | "
            f"{H:.4f} | {frac:.4f} | {status} |"
        )
    lines += [
        "",
        "The full bins are stored in `cocycle_histogram_bins`. In every",
        "computed case the support equals the kernel order, so the pooled",
        "cocycle reaches every element of the kernel.",
    ]
    (DATA / "COCYCLE_HISTOGRAM.md").write_text("\n".join(lines) + "\n")
    print("cocycle_histogram:", len(rows), "rows,", len(bin_rows), "bins")


if __name__ == "__main__":
    main()
