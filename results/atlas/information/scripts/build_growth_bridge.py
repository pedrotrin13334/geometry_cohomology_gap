#!/usr/bin/env python3
"""Growth bridge: level class data versus infinite conjugacy growth."""

from __future__ import annotations

import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
MD = DATA / "GROWTH_BRIDGE.md"

# Known infinite-group growth data.  The level data is read from the atlas.
KNOWN = {
    "grigorchuk": {
        "infinite_group": "Grigorchuk group",
        "word_growth": "intermediate, e^{n^0.521} to e^{n^0.767}",
        "conjugacy_growth": "intermediate, Fink lower 2^{n^sigma}, Bartholdi upper e^{n^0.767}",
        "relation": "level exponent 0.42, infinite growth intermediate",
        "source": "Fink 2014; Bartholdi 2014; Paper B",
    },
    "basilica": {
        "infinite_group": "Basilica group",
        "word_growth": "exponential",
        "conjugacy_growth": "unknown",
        "relation": "level exponent 0.50, infinite growth unknown",
        "source": "Bartholdi-Virag amenability; atlas",
    },
    "hanoi3": {
        "infinite_group": "Hanoi group H(3)",
        "word_growth": "exponential (branch group)",
        "conjugacy_growth": "unknown",
        "relation": "level exponent 0.41 at level 2, infinite growth unknown",
        "source": "atlas; branch group literature",
    },
    "gs3": {
        "infinite_group": "Gupta-Sidki group",
        "word_growth": "exponential (branch group)",
        "conjugacy_growth": "unknown",
        "relation": "level exponent 0.53, infinite growth unknown",
        "source": "atlas; branch group literature",
    },
    "fg": {
        "infinite_group": "Fabrykowski-Gupta group",
        "word_growth": "exponential (branch group)",
        "conjugacy_growth": "unknown",
        "relation": "level exponent 0.47, infinite growth unknown",
        "source": "atlas; branch group literature",
    },
    "fiber_tower_5gen": {
        "infinite_group": "five-generator fiber tower",
        "word_growth": "exponential (ball 300k at radius 8)",
        "conjugacy_growth": "open",
        "relation": "level exponent 0.39, infinite growth open",
        "source": "fiber tower computations",
    },
    "growing_rank_A5": {
        "infinite_group": "growing-rank A5 inverse limit",
        "word_growth": "exponential",
        "conjugacy_growth": "open",
        "relation": "level exponent tends to 0 (theorem), infinite growth open",
        "source": "growing-rank wreath theorem",
    },
    "aleshin": {
        "infinite_group": "Aleshin group, free F3",
        "word_growth": "exponential",
        "conjugacy_growth": "exponential (free group)",
        "relation": "level exponent 0.65, infinite growth exponential",
        "source": "Aleshin automaton; free group",
    },
    "A4_tower": {
        "infinite_group": "finite-level A4 tower",
        "word_growth": "n/a",
        "conjugacy_growth": "n/a",
        "relation": "level exponent 0.29, positive limit, finite levels",
        "source": "level-4 row",
    },
    "A5_tower": {
        "infinite_group": "finite-level A5 tower",
        "word_growth": "n/a",
        "conjugacy_growth": "n/a",
        "relation": "level exponent 0.20, positive limit, finite levels",
        "source": "level-4 row",
    },
    "A6_tower": {
        "infinite_group": "finite-level A6 tower",
        "word_growth": "n/a",
        "conjugacy_growth": "n/a",
        "relation": "level exponent 0.16, positive limit, finite levels",
        "source": "level-4 row",
    },
    "a4b_dd72c88e8a": {
        "infinite_group": "finite abelian group",
        "word_growth": "constant",
        "conjugacy_growth": "constant",
        "relation": "level exponent 1.0, finite group, polynomial growth",
        "source": "abelian control",
    },
    "A7_tower": {
        "infinite_group": "finite-level A7 tower",
        "word_growth": "n/a",
        "conjugacy_growth": "n/a",
        "relation": "level exponent 0.14, positive limit, finite levels",
        "source": "level-4 row",
    },
}


KNOWN_ALPHA = {
    "aleshin": 0.646,
    "A4_tower": 0.2865,
    "A5_tower": 0.1970,
    "A6_tower": 0.1644,
    "A7_tower": 0.1393,
    "a4b_dd72c88e8a": 1.0,
}


def main():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    rows = []
    for name, info in KNOWN.items():
        r = con.execute(
            "SELECT n, alpha, class_information FROM campaign_bits "
            "WHERE name=? ORDER BY n DESC LIMIT 1", (name,)
        ).fetchone()
        if r is None:
            continue
        k = 2 ** r["class_information"]
        class_number = str(int(round(k))) if k < 1e15 else f"{k:.6e}"
        alpha = r["alpha"] if r["alpha"] is not None else KNOWN_ALPHA.get(name)
        rows.append((
            name, r["n"], alpha, class_number,
            info["infinite_group"], info["word_growth"],
            info["conjugacy_growth"], info["relation"], info["source"],
        ))
    con.execute("DROP TABLE IF EXISTS growth_bridge")
    con.execute(
        """
        CREATE TABLE growth_bridge (
          name TEXT PRIMARY KEY,
          level INTEGER,
          alpha_level REAL,
          class_number TEXT,
          infinite_group TEXT,
          word_growth TEXT,
          conjugacy_growth TEXT,
          relation TEXT,
          source TEXT
        )
        """
    )
    con.executemany("INSERT INTO growth_bridge VALUES (?,?,?,?,?,?,?,?,?)", rows)
    con.execute("DROP VIEW IF EXISTS v_growth_bridge")
    con.execute("CREATE VIEW v_growth_bridge AS SELECT * FROM growth_bridge ORDER BY name")
    con.commit()
    con.close()

    lines = ["# Growth bridge", "",
             "The level class exponent is a finite-level invariant. The infinite",
             "conjugacy growth is a word-metric invariant. The table records both",
             "and states the known relation.", "",
             "| family | level | alpha | infinite group | word growth | conjugacy growth | relation |",
             "|---|---:|---:|---|---|---|---|"]
    for r in rows:
        alpha_str = f"{r[2]:.3f}" if r[2] is not None else "n/a"
        lines.append(
            f"| {r[0]} | {r[1]} | {alpha_str} | {r[4]} | {r[5]} | {r[6]} | {r[7]} |"
        )
    lines += ["", "## What the table says", "",
              "The level exponent does not determine the infinite conjugacy growth.",
              "Aleshin has level exponent 0.65 and exponential conjugacy growth because",
              "the infinite group is free F3. The abelian groups have level exponent 1",
              "and polynomial conjugacy growth. The Grigorchuk group has level exponent",
              "0.42 and intermediate conjugacy growth. The fiber tower has level exponent",
              "0.39 and open infinite growth.", "",
              "The strict bits order is therefore a level-wise order. It is not a",
              "growth order. The growth bridge is the open problem: find a theorem",
              "relating the level class data to the infinite growth for a class of",
              "self-similar groups, or prove that no such relation exists.", ""]
    MD.write_text("\n".join(lines))
    print("growth_bridge:", len(rows))
    print("wrote", MD)


if __name__ == "__main__":
    main()
