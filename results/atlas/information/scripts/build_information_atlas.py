#!/usr/bin/env python3
"""Build the information-expanded atlas.

Copies the canonical atlas to data/atlas_info.sqlite and adds the Paper B
information layer: class entropy, expected defect, growth information,
residual loss profiles, and the site information decomposition.
"""

from __future__ import annotations

import csv
import json
import shutil
import sqlite3
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent.parent / "atlas.sqlite"
DATA = Path(__file__).resolve().parent.parent / "data"
DST = DATA / "atlas_info.sqlite"


def build_information_level(con):
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS information_level (
          presentation_id INTEGER,
          name TEXT,
          family TEXT,
          source TEXT,
          degree INTEGER,
          n INTEGER,
          order_text TEXT,
          log2_order REAL,
          classes INTEGER,
          class_information REAL,
          class_entropy REAL,
          expected_defect REAL,
          alpha REAL,
          orbital_rank INTEGER,
          orbital_information REAL,
          barcode_entropy REAL,
          total_persistence REAL,
          extension_abelian TEXT,
          extension_derived2 INTEGER,
          extension_center INTEGER,
          status TEXT,
          PRIMARY KEY (presentation_id, n)
        )
        """
    )
    rows = list(csv.DictReader((DATA / "information_level.tsv").open(), delimiter="\t"))
    con.executemany(
        """
        INSERT OR REPLACE INTO information_level VALUES
        (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """,
        [
            (
                int(r["presentation_id"]),
                r["name"],
                r["family"],
                r["source"],
                int(r["degree"]) if r["degree"] else None,
                int(r["n"]),
                r["order"],
                float(r["log2_order"]) if r["log2_order"] else None,
                int(r["classes"]) if r["classes"] else None,
                float(r["class_information"]) if r["class_information"] else None,
                float(r["class_entropy"]) if r["class_entropy"] else None,
                float(r["expected_defect"]) if r["expected_defect"] else None,
                float(r["alpha"]) if r["alpha"] else None,
                int(r["orbital_rank"]) if r["orbital_rank"] else None,
                float(r["orbital_information"]) if r["orbital_information"] else None,
                float(r["barcode_entropy"]) if r["barcode_entropy"] else None,
                float(r["total_persistence"]) if r["total_persistence"] else None,
                r["extension_abelian"],
                int(r["extension_derived2"]) if r["extension_derived2"] else None,
                int(r["extension_center"]) if r["extension_center"] else None,
                r["status"],
            )
            for r in rows
        ],
    )
    print("information_level:", len(rows))


def build_residual_loss(con):
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS residual_loss (
          name TEXT,
          m INTEGER,
          order_m TEXT,
          classes_m INTEGER,
          expected_loss REAL,
          max_loss REAL,
          zero_fraction REAL,
          PRIMARY KEY (name, m)
        )
        """
    )
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS residual_loss_dist (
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
    agg, dist = [], []
    for line in (DATA / "residual_loss_raw.log").read_text().splitlines():
        if line.startswith("RL\t"):
            _, name, m, order_m, classes_m, expected, maxloss, zero = line.split("\t")
            agg.append((name, int(m), order_m, int(classes_m), float(expected), float(maxloss), float(zero)))
        elif line.startswith("RLD\t"):
            _, name, m, r, loss, elements, classes, weight = line.split("\t")
            dist.append((name, int(m), int(r), float(loss), int(elements), int(classes), float(weight)))
    con.executemany("INSERT OR REPLACE INTO residual_loss VALUES (?,?,?,?,?,?,?)", agg)
    con.executemany("INSERT OR REPLACE INTO residual_loss_dist VALUES (?,?,?,?,?,?,?)", dist)
    print("residual_loss:", len(agg), "dist:", len(dist))


def build_site_information(con):
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS site_information (
          kind TEXT,
          site_a TEXT,
          site_b TEXT,
          value REAL,
          PRIMARY KEY (kind, site_a, site_b)
        )
        """
    )
    data = json.loads((DATA / "site_information.json").read_text())
    rows = []
    for site, d in data["sites"].items():
        rows.append(("unique_information", site, "", d["unique_information"]))
        rows.append(("H_site", site, "", d["H_site"]))
    for key, value in data["pairwise_mutual_information"].items():
        a, b = key.split("|")
        rows.append(("mutual_information", a, b, value))
    for site, value in data["H_pattern_given_site"].items():
        rows.append(("H_pattern_given_site", site, "", value))
    con.executemany("INSERT OR REPLACE INTO site_information VALUES (?,?,?,?)", rows)
    print("site_information:", len(rows))



def build_level_information_content(con):
    import math

    entropy_path = DATA / "entropy_curvature_n12.json"
    entropy = {}
    if entropy_path.exists():
        data = json.loads(entropy_path.read_text())
        for row in data.get("entropy_table", []):
            entropy[("grig012", row["n"])] = row["grigorchuk"]
            entropy[("basilica", row["n"])] = row["basilica"]

    con.execute(
        """
        CREATE TABLE IF NOT EXISTS level_information_content (
          name TEXT,
          n INTEGER,
          log2_order REAL,
          b1 INTEGER,
          path_term REAL,
          gibbs_entropy REAL,
          information_content REAL,
          status TEXT,
          PRIMARY KEY (name, n)
        )
        """
    )

    # b1 from the Gibbs payload (ob1), which is the colored Betti number
    b1 = {}
    cur = con.execute(
        """
        SELECT p.name, sl.n, sv.payload
        FROM site_level sl
        JOIN presentation p ON p.id = sl.presentation_id
        JOIN site_value sv ON sv.id = sl.value_id
        WHERE sl.site = 'gibbs' AND p.name IN ('grig012', 'basilica')
        """
    )
    for name, n, payload in cur:
        try:
            b1[(name, n)] = json.loads(payload).get("ob1")
        except Exception:
            pass

    rows = []
    for name, n, log2_order in con.execute(
        "SELECT name, n, log2_order FROM information_level "
        "WHERE name IN ('grig012', 'basilica') ORDER BY name, n"
    ):
        if log2_order is None:
            continue
        b = b1.get((name, n))
        h = entropy.get((name, n), 0.0 if n == 1 else None)
        status = "complete"
        if b is None:
            status = "missing_b1"
        if h is None:
            status = "missing_entropy"
        path_term = math.log2(1 + b) if b is not None else None
        info = (
            log2_order + path_term + h
            if (path_term is not None and h is not None)
            else None
        )
        rows.append((name, n, log2_order, b, path_term, h, info, status))
    con.executemany(
        "INSERT OR REPLACE INTO level_information_content VALUES (?,?,?,?,?,?,?,?)",
        rows,
    )
    print("level_information_content:", len(rows))



def build_orbital_fine(con):
    """Add the fine orbital fingerprint (rank, colored Betti, colored edges).

    The orbital rank is a group-level invariant of the action.  The colored
    Betti number depends on the generating tuple, so it is a presentation-level
    refinement.  The two are stored with an explicit scope tag.
    """
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS orbital_fine (
          presentation_id INTEGER,
          name TEXT,
          n INTEGER,
          orank INTEGER,
          ob1 INTEGER,
          ocolored INTEGER,
          oedges INTEGER,
          scope_betti TEXT,
          PRIMARY KEY (presentation_id, n)
        )
        """
    )
    rows = []
    cur = con.execute(
        """
        SELECT sl.presentation_id, p.name, sl.n, sv.payload
        FROM site_level sl
        JOIN presentation p ON p.id = sl.presentation_id
        JOIN site_value sv ON sv.id = sl.value_id
        WHERE sl.site = 'orbital'
        """
    )
    for pid, name, n, payload in cur:
        try:
            d = json.loads(payload)
        except Exception:
            continue
        rows.append(
            (
                pid,
                name,
                n,
                d.get("orank"),
                d.get("ob1"),
                d.get("ocolored"),
                d.get("oedges"),
                "presentation",
            )
        )
    con.executemany(
        "INSERT OR REPLACE INTO orbital_fine VALUES (?,?,?,?,?,?,?,?)", rows
    )
    print("orbital_fine:", len(rows))


def build_pair_fine(con):
    """Recompute the pair table with the fine orbital fingerprint.

    A pair that the orbital rank does not separate is separated by the fine
    fingerprint when the `ob1` vectors differ on their common levels.  Every
    other status is unchanged.
    """
    payload = {}
    for pid, n, ob1 in con.execute(
        "SELECT presentation_id, n, ob1 FROM orbital_fine"
    ):
        payload.setdefault(pid, {})[n] = ob1

    con.execute("DROP TABLE IF EXISTS pair_fine")
    con.execute(
        """
        CREATE TABLE pair_fine (
          a INTEGER, b INTEGER,
          level_growth INTEGER, cloud INTEGER, extension INTEGER,
          orbital INTEGER, orbital_fine INTEGER, gibbs INTEGER,
          pattern TEXT,
          PRIMARY KEY (a, b)
        )
        """
    )
    rows = []
    cur = con.execute(
        """
        SELECT a, b, level_growth, cloud, extension, orbital, gibbs
        FROM pair
        WHERE level_growth != 2 AND cloud != 2 AND extension != 2
          AND orbital != 2 AND gibbs != 2
        """
    )
    for a, b, lg, cl, ex, orb, gi in cur:
        common = sorted(set(payload.get(a, {})) & set(payload.get(b, {})))
        orb_fine = orb
        if common and orb == 0:
            va = tuple(payload[a][n] for n in common)
            vb = tuple(payload[b][n] for n in common)
            if va != vb:
                orb_fine = 1
        pattern = f"{lg}{cl}{ex}{orb_fine}{gi}"
        rows.append((a, b, lg, cl, ex, orb, orb_fine, gi, pattern))
    con.executemany(
        "INSERT OR REPLACE INTO pair_fine VALUES (?,?,?,?,?,?,?,?,?)", rows
    )
    print("pair_fine:", len(rows))


def build_pattern_tables(con):
    con.execute("DROP TABLE IF EXISTS pattern_fine")
    con.execute(
        """
        CREATE TABLE pattern_fine (
          pattern TEXT PRIMARY KEY,
          pairs INTEGER
        )
        """
    )
    con.executemany(
        "INSERT INTO pattern_fine VALUES (?,?)",
        list(
            con.execute(
                "SELECT pattern, COUNT(*) FROM pair_fine GROUP BY pattern "
                "ORDER BY COUNT(*) DESC"
            )
        ),
    )
    con.execute("DROP TABLE IF EXISTS family_five_fine")
    con.execute(
        """
        CREATE TABLE family_five_fine (
          family_a TEXT,
          family_b TEXT,
          all_five INTEGER,
          PRIMARY KEY (family_a, family_b)
        )
        """
    )
    con.executemany(
        "INSERT INTO family_five_fine VALUES (?,?,?)",
        list(
            con.execute(
                """
                SELECT fa, fb, COUNT(*) FROM (
                  SELECT CASE WHEN pa.family <= pb.family THEN pa.family ELSE pb.family END AS fa,
                         CASE WHEN pa.family <= pb.family THEN pb.family ELSE pa.family END AS fb
                  FROM pair_fine pf
                  JOIN presentation pa ON pa.id = pf.a
                  JOIN presentation pb ON pb.id = pf.b
                  WHERE pf.pattern = '11111'
                ) GROUP BY fa, fb ORDER BY COUNT(*) DESC
                """
            )
        ),
    )
    print("pattern_fine:", con.execute("SELECT COUNT(*) FROM pattern_fine").fetchone()[0])
    print(
        "family_five_fine:",
        con.execute("SELECT COUNT(*) FROM family_five_fine").fetchone()[0],
    )


def build_views(con):
    con.executescript(
        """
        DROP VIEW IF EXISTS v_information_family;
        CREATE VIEW v_information_family AS
        SELECT family,
               COUNT(DISTINCT name) AS presentations,
               COUNT(*) AS level_rows,
               AVG(class_entropy) AS mean_class_entropy,
               AVG(expected_defect) AS mean_expected_defect,
               AVG(alpha) AS mean_alpha,
               MIN(alpha) AS min_alpha,
               MAX(alpha) AS max_alpha
        FROM information_level
        WHERE class_entropy IS NOT NULL
        GROUP BY family;

        DROP VIEW IF EXISTS v_residual_loss;
        CREATE VIEW v_residual_loss AS
        SELECT * FROM residual_loss ORDER BY name, m;

        DROP VIEW IF EXISTS v_site_information;
        CREATE VIEW v_site_information AS
        SELECT * FROM site_information ORDER BY kind, value DESC;

        DROP VIEW IF EXISTS v_level_information_content;
        CREATE VIEW v_level_information_content AS
        SELECT * FROM level_information_content ORDER BY name, n;

        DROP VIEW IF EXISTS v_orbital_fine;
        CREATE VIEW v_orbital_fine AS
        SELECT * FROM orbital_fine ORDER BY name, n;

        DROP VIEW IF EXISTS v_pair_fine_summary;
        CREATE VIEW v_pair_fine_summary AS
        SELECT pa.name AS name_a, pb.name AS name_b, pf.pattern,
               (pf.level_growth = 1) + (pf.cloud = 1) + (pf.extension = 1)
                 + (pf.orbital_fine = 1) + (pf.gibbs = 1) AS separating_sites
        FROM pair_fine pf
        JOIN presentation pa ON pa.id = pf.a
        JOIN presentation pb ON pb.id = pf.b;
        """
    )
    print("views built")


def main():
    if DST.exists():
        DST.unlink()
    shutil.copy(SRC, DST)
    con = sqlite3.connect(DST)
    build_information_level(con)
    build_residual_loss(con)
    build_site_information(con)
    build_level_information_content(con)
    build_orbital_fine(con)
    build_pair_fine(con)
    build_pattern_tables(con)
    build_views(con)
    con.commit()
    con.close()
    print("wrote", DST)


if __name__ == "__main__":
    main()
