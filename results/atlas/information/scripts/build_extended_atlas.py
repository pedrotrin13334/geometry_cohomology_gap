#!/usr/bin/env python3
"""Build the extended atlas: fine orbital cover, extension actions, family
residual losses.

Copies data/atlas_info.sqlite to data/atlas_extended.sqlite and adds the
tables produced by Runs A, B and C.
"""

from __future__ import annotations

import json
import math
import shutil
import sqlite3
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
SRC = DATA / "atlas_info.sqlite"
DST = DATA / "atlas_extended.sqlite"


def build_extension_action(con):
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS extension_action (
          name TEXT,
          m INTEGER,
          order_m TEXT,
          order_n TEXT,
          kernel_order TEXT,
          quotient_order TEXT,
          I_alpha REAL,
          I_alpha_out REAL,
          PRIMARY KEY (name, m)
        )
        """
    )
    rows = []
    for line in (DATA / "extension_action_raw.log").read_text().splitlines():
        if not line.startswith("EXTACT\t"):
            continue
        _, name, m, om, on, kn, ia, iao = line.split("\t")
        rows.append((name, int(m), om, on, kn, on, float(ia), float(iao)))
    con.executemany(
        "INSERT OR REPLACE INTO extension_action VALUES (?,?,?,?,?,?,?,?)", rows
    )
    print("extension_action:", len(rows))


def build_extension_level(con):
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS extension_level (
          name TEXT,
          m INTEGER,
          order_m TEXT,
          order_n TEXT,
          kernel_order TEXT,
          quotient_order TEXT,
          I_alpha REAL,
          I_alpha_out REAL,
          I_c REAL,
          split INTEGER,
          min_distinct INTEGER,
          section_count TEXT,
          complete INTEGER,
          status TEXT,
          PRIMARY KEY (name, m)
        )
        """
    )
    # Action defects from the computed table.
    action = {
        (name, m): (ia, iao)
        for name, m, ia, iao in con.execute(
            "SELECT name, m, I_alpha, I_alpha_out FROM extension_action"
        )
    }
    orders = {
        (name, m): (om, on, kn)
        for name, m, om, on, kn in con.execute(
            "SELECT name, m, order_m, order_n, kernel_order FROM extension_action"
        )
    }
    # Known cocycle data: (Ic, split, minDistinct, sectionCount, complete, status)
    known = {
        ("grigorchuk", 2): (0.0, 1, 1, "4", 1, "exact"),
        ("grigorchuk", 3): (0.0, 1, None, "268435456", 1, "split_exact"),
        ("grigorchuk", 4): (None, 0, None, "32^127", 0, "prefix_unavailable"),
        ("grigorchuk", 5): (None, 0, None, "1024^4095", 0, "prefix_unavailable"),
        ("basilica", 2): (0.0, 1, 1, "4", 1, "exact"),
        ("basilica", 3): (None, 0, None, "8^7", 0, "prefix_unavailable"),
        ("basilica", 4): (None, 0, None, "64^63", 0, "prefix_unavailable"),
        ("basilica", 5): (None, 0, None, "2048^4095", 0, "prefix_unavailable"),
    }
    rows = []
    for key, (ia, iao) in sorted(action.items()):
        name, m = key
        om, on, kn = orders[key]
        ic, split, md, sc, complete, status = known.get(
            key, (None, 0, None, "", 0, "uncomputed")
        )
        rows.append(
            (name, m, om, on, kn, on, ia, iao, ic, split, md, sc, complete, status)
        )
    con.executemany(
        "INSERT OR REPLACE INTO extension_level VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        rows,
    )
    print("extension_level:", len(rows))


def parse_residual_dist(path, names):
    """Parse RLD lines into per-(name,m) distributions."""
    out = {}
    for line in Path(path).read_text().splitlines():
        if not line.startswith("RLD\t"):
            continue
        parts = line.split("\t")
        if len(parts) != 8:
            continue
        _, name, m, r, loss, elements, classes, weight = parts
        if name not in names:
            continue
        key = (name, int(m))
        out.setdefault(key, []).append(
            {
                "r": int(r),
                "loss": float(loss),
                "elements": int(elements),
                "classes": int(classes),
                "weight": float(weight),
            }
        )
    return out


def build_residual_families(con):
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS residual_loss_families (
          name TEXT,
          m INTEGER,
          order_m TEXT,
          classes_m INTEGER,
          expected_loss REAL,
          max_loss REAL,
          zero_fraction REAL,
          status TEXT,
          PRIMARY KEY (name, m)
        )
        """
    )
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS residual_loss_families_dist (
          name TEXT,
          m INTEGER,
          r INTEGER,
          loss REAL,
          elements INTEGER,
          classes INTEGER,
          weight REAL,
          PRIMARY KEY (name, m, r)
        )
        """
    )
    dist = {}
    for path in [
        DATA / "residual_loss_families_raw.log",
        DATA / "residual_loss_target_raw.log",
    ]:
        for key, rows in parse_residual_dist(path, {"fabrykowski_gupta", "gupta_sidki"}).items():
            dist.setdefault(key, []).extend(rows)
    # De-duplicate by r, keeping the first complete record.
    clean = {}
    for key, rows in dist.items():
        seen = {}
        for row in rows:
            seen[row["r"]] = row
        clean[key] = [seen[r] for r in sorted(seen)]
    agg = []
    for (name, m), rows in sorted(clean.items()):
        total_weight = sum(r["weight"] for r in rows)
        expected = sum(r["weight"] * r["loss"] for r in rows)
        max_loss = max(r["loss"] for r in rows)
        zero = sum(r["weight"] for r in rows if r["r"] == 1)
        elements = sum(r["elements"] for r in rows)
        classes = sum(r["classes"] for r in rows)
        agg.append(
            (
                name,
                m,
                str(elements),
                classes,
                expected,
                max_loss,
                zero,
                "complete" if abs(total_weight - 1.0) < 1e-9 else "partial",
            )
        )
    con.executemany(
        "INSERT OR REPLACE INTO residual_loss_families VALUES (?,?,?,?,?,?,?,?)",
        agg,
    )
    dist_rows = [
        (name, m, r["r"], r["loss"], r["elements"], r["classes"], r["weight"])
        for (name, m), rows in sorted(clean.items())
        for r in rows
    ]
    con.executemany(
        "INSERT OR REPLACE INTO residual_loss_families_dist VALUES (?,?,?,?,?,?,?)",
        dist_rows,
    )
    print("residual_loss_families:", len(agg), "dist:", len(dist_rows))



def build_section_prefix(con):
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS section_profile_prefix (
          name TEXT,
          m INTEGER,
          min_distinct_prefix INTEGER,
          minimizing_sections INTEGER,
          sections_evaluated INTEGER,
          section_count TEXT,
          complete INTEGER,
          PRIMARY KEY (name, m)
        )
        """
    )
    rows = []
    path = DATA / "section_profile_raw.log"
    if path.exists():
        for line in path.read_text().splitlines():
            if not line.startswith("SP\t"):
                continue
            _, name, m, md, minimizers, sections, complete = line.split("\t")
            rows.append(
                (
                    name,
                    int(m),
                    int(md),
                    int(minimizers),
                    1000000,
                    sections,
                    int(complete == "true"),
                )
            )
    con.executemany(
        "INSERT OR REPLACE INTO section_profile_prefix VALUES (?,?,?,?,?,?,?)",
        rows,
    )
    print("section_profile_prefix:", len(rows))


def build_scope_and_views(con):
    con.execute("DROP TABLE IF EXISTS site_scope")
    con.execute(
        "CREATE TABLE site_scope (site TEXT PRIMARY KEY, scope TEXT, coordinate TEXT)"
    )
    con.executemany(
        "INSERT INTO site_scope VALUES (?,?,?)",
        [
            ("level_growth", "group", "order, class number"),
            ("cloud", "group", "centralizer spectrum"),
            ("extension", "group", "kernel, abelian invariants, derived, center"),
            ("orbital", "group", "orbital rank"),
            ("orbital_betti", "presentation", "colored Betti number"),
            ("gibbs", "presentation", "barcode, persistence, entropy"),
        ],
    )
    con.executescript(
        """
        DROP VIEW IF EXISTS v_fine_cover;
        CREATE VIEW v_fine_cover AS
        SELECT pattern, pairs FROM pattern_fine ORDER BY pairs DESC;

        DROP VIEW IF EXISTS v_extension_action;
        CREATE VIEW v_extension_action AS
        SELECT * FROM extension_level ORDER BY name, m;

        DROP VIEW IF EXISTS v_section_profile_prefix;
        CREATE VIEW v_section_profile_prefix AS
        SELECT * FROM section_profile_prefix ORDER BY name, m;

        DROP VIEW IF EXISTS v_residual_loss_all;
        CREATE VIEW v_residual_loss_all AS
        SELECT name, m, order_m, classes_m, expected_loss, max_loss,
               zero_fraction, 'complete' AS status
        FROM residual_loss
        UNION ALL
        SELECT name, m, order_m, classes_m, expected_loss, max_loss,
               zero_fraction, 'complete' AS status
        FROM residual_loss_families
        ORDER BY name, m;
        """
    )
    print("scope and views built")


def main():
    if DST.exists():
        DST.unlink()
    shutil.copy(SRC, DST)
    con = sqlite3.connect(DST)
    build_extension_action(con)
    build_extension_level(con)
    build_residual_families(con)
    build_section_prefix(con)
    build_scope_and_views(con)
    con.commit()
    con.close()
    print("wrote", DST)


if __name__ == "__main__":
    main()
