#!/usr/bin/env python3
"""Add the Gibbs entropy and spectral computations to the atlas."""

from __future__ import annotations

import csv
import json
import sqlite3
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def build_gibbs(con):
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS gibbs_entropy (
          name TEXT,
          degree INTEGER,
          n INTEGER,
          n_vertices INTEGER,
          generators INTEGER,
          weight TEXT,
          theta TEXT,
          m2 REAL,
          entropy_bits REAL,
          heat_capacity REAL,
          kubo_mori_bits REAL,
          kubo_mori_nats REAL,
          seconds REAL,
          PRIMARY KEY (name, n, weight)
        )
        """
    )
    rows = []
    with (DATA / "gibbs_entropy.tsv").open() as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            def f(key):
                v = r.get(key, "")
                return None if v in ("", "None") else float(v)

            rows.append(
                (
                    r["name"],
                    int(r["degree"]),
                    int(r["n"]),
                    int(r["N"]),
                    int(r["generators"]),
                    r["weight"],
                    r["theta"],
                    f("m2"),
                    f("entropy_bits"),
                    f("heat_capacity"),
                    f("kubo_mori_bits"),
                    f("kubo_mori_nats"),
                    f("seconds"),
                )
            )
    con.executemany(
        "INSERT OR REPLACE INTO gibbs_entropy VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
        rows,
    )
    print("gibbs_entropy:", len(rows))


def build_spectra(con):
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS spectral_eigenvalues (
          name TEXT,
          n INTEGER,
          n_vertices INTEGER,
          degree INTEGER,
          generators INTEGER,
          m2 REAL,
          eigenvalues TEXT,
          PRIMARY KEY (name, n)
        )
        """
    )
    data = json.loads((DATA / "gibbs_entropy.json").read_text())
    rows = []
    for key, val in data.get("spectra", {}).items():
        name, n = key.split("|")
        rows.append(
            (
                name,
                int(n),
                int(val["N"]),
                int(val["degree"]),
                int(val["generators"]),
                float(val["m2"]),
                json.dumps(val["eigenvalues"]),
            )
        )
    con.executemany(
        "INSERT OR REPLACE INTO spectral_eigenvalues VALUES (?,?,?,?,?,?,?)", rows
    )
    print("spectral_eigenvalues:", len(rows))


def build_views(con):
    con.executescript(
        """
        DROP VIEW IF EXISTS v_gibbs_entropy;
        CREATE VIEW v_gibbs_entropy AS
        SELECT * FROM gibbs_entropy ORDER BY name, n, weight;

        DROP VIEW IF EXISTS v_gibbs_skew;
        CREATE VIEW v_gibbs_skew AS
        SELECT * FROM gibbs_entropy WHERE weight = 'skew'
        ORDER BY name, n;

        DROP VIEW IF EXISTS v_gibbs_heat;
        CREATE VIEW v_gibbs_heat AS
        SELECT name, degree, n, n_vertices, generators, m2, heat_capacity
        FROM gibbs_entropy WHERE weight = 'uniform'
        ORDER BY name, n;

        DROP VIEW IF EXISTS v_gibbs_kubo;
        CREATE VIEW v_gibbs_kubo AS
        SELECT name, degree, n, n_vertices, generators, kubo_mori_bits, kubo_mori_nats
        FROM gibbs_entropy WHERE weight = 'kubo_mori_uniform'
        ORDER BY name, n;
        """
    )
    print("gibbs views built")


def main():
    con = sqlite3.connect(DB)
    build_gibbs(con)
    build_spectra(con)
    build_views(con)
    con.commit()
    con.close()


if __name__ == "__main__":
    main()
