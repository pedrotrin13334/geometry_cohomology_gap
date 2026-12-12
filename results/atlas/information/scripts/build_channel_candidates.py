#!/usr/bin/env python3
"""The channel-saturated candidate class.

The q pass found a new positive-margin class: ternary level-2
automata with iota near 1, alpha near 0.43, q near 0.3-0.4, and
q <= g. This script identifies the class.

Level-2 isomorphisms (GAP):

  auto_025434  = Hanoi towers group H_3 at level 2
  auto_002498  = S_3 wr S_3 at level 2, and the full Aut(T_3) at level 3
  auto_011953  has the same level-order tower as H_3 but 17 classes
               against 14, so it is not H_3

The level-order towers are super-exponential:

  H_3 / auto_011953: 6, 648, 816293376, 1.631774e27, ...
  auto_002498:       6, 1296, 13060694016, 6.683747e30, ...
  auto_015357:       6, 1296, 1632586752, 3.263548e27, ...

The positive q-margin is automatic at iota=1: alpha - iota < 0, so
any q > 0 gives delta > 0. The source-channel bound is vacuous. The
real questions are the conjugacy growth and the finite presentability
of the branch-like groups, both open.

The script writes channel_candidates, channel_candidate_levels, feeds
the level-2 points into campaign_level tier 16, and writes
data/CHANNEL_CANDIDATES.md.
"""

from __future__ import annotations

import math
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"

FULL_AUT = {1: 6, 2: 1296, 3: 13060694016, 4: 1.337e31}

# name, cell, style, order2, classes2, alpha, iota, q, gap, g,
# delta, identification, tower, note
CANDS = [
    (
        "auto_025434", "auto_d3_s2_n2_uniform", "uniform",
        648, 14, 0.4076462599, 1.0, 0.3888888889,
        0.2168406266, 0.6956924889, 0.9812426290,
        "Hanoi3", [6, 648, 816293376, 1.631774235698698e27],
        "level-2 group isomorphic to HanoiGroup(3)",
    ),
    (
        "auto_011953", "auto_d3_s2_n2_constant", "constant",
        648, 17, 0.4376368828, 1.0, 0.4274691358,
        0.1376275643, 0.9025950611, 0.9898322530,
        "648 sibling", [6, 648, 816293376, 1.631774235698698e27],
        "same order tower as Hanoi3 but 17 classes against 14",
    ),
    (
        "auto_015357", "auto_d3_s3_n2_constant", "constant",
        1296, 22, 0.4312859101, 0.9032867982, 0.3888888889,
        0.2324081208, 0.6641379887, 0.8608897770,
        "full-tree dense, level-3 index 8",
        [6, 1296, 1632586752, 3.263548471397396e27],
        "level 2 full S3 wr S3, level 3 order 1/8 of full Aut_3",
    ),
    (
        "auto_002498", "auto_d3_s4_n2_mixed", "mixed",
        1296, 22, 0.4312859101, 0.9032867982, 0.3858024691,
        0.2291582711, 0.6705470115, 0.8578033572,
        "full-tree dense, level-3 full",
        [6, 1296, 13060694016, 6.683747269421867e30],
        "level 3 order equals full Aut_3, level 4 index 2",
    ),
    (
        "auto_039152", "auto_d3_s5_n2_permutation", "permutation",
        1296, 22, 0.4312859101, 0.9032867982, 0.3417283951,
        0.1701182629, 0.8061358123, 0.8137292832,
        "full-tree dense", [6, 1296, 1632586752, 3.263548471397396e27],
        "level-2 full S3 wr S3",
    ),
    (
        "auto_022118", "auto_d3_s5_n2_uniform", "uniform",
        1296, 22, 0.4312859101, 0.9032867982, 0.2802469136,
        0.2112193988, 0.7076463175, 0.7522478017,
        "full-tree dense", [6, 1296, 1632586752, 3.263548471397396e27],
        "level-2 full S3 wr S3",
    ),
    (
        "auto_001223", "auto_d3_s3_n2_uniform", "uniform",
        1296, 22, 0.4312859101, 0.9032867982, 0.2702331962,
        0.3424664216, 0.4876978331, 0.7422340843,
        "full-tree dense", [6, 1296, 1632586752, 3.263548471397396e27],
        "level-2 full S3 wr S3",
    ),
    (
        "auto_047678", "auto_d3_s4_n2_permutation", "permutation",
        1296, 22, 0.4312859101, 0.9032867982, 0.2430555556,
        0.1231910526, 0.9530290517, 0.7150564437,
        "full-tree dense", [6, 1296, 1632586752, 3.263548471397396e27],
        "level-2 full S3 wr S3",
    ),
]


def main():
    con = sqlite3.connect(DB)
    con.execute("DROP TABLE IF EXISTS channel_candidates")
    con.execute(
        """
        CREATE TABLE channel_candidates (
          name TEXT PRIMARY KEY, cell TEXT, style TEXT,
          order2 INTEGER, classes2 INTEGER,
          alpha REAL, iota REAL, q REAL, gap REAL, gap_exponent REAL,
          delta REAL, delta_g REAL, identification TEXT, note TEXT,
          word_growth TEXT, conjugacy_growth TEXT, finite_presentation TEXT
        )
        """
    )
    rows = []
    for (name, cell, style, order2, classes2, alpha, iota, q,
         gap, g, delta, ident, tower, note) in CANDS:
        delta_g = g - alpha + iota
        rows.append((
            name, cell, style, order2, classes2, alpha, iota, q,
            gap, g, delta, delta_g, ident, note,
            "exponential (large level action)",
            "unknown",
            "not known; Hanoi3 has an L-presentation",
        ))
    con.executemany(
        "INSERT INTO channel_candidates VALUES "
        "(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", rows
    )

    con.execute("DROP TABLE IF EXISTS channel_candidate_levels")
    con.execute(
        """
        CREATE TABLE channel_candidate_levels (
          name TEXT, level INTEGER, ord REAL, classes INTEGER,
          full_aut REAL, ratio REAL, status TEXT,
          PRIMARY KEY (name, level)
        )
        """
    )
    lrows = []
    for (name, cell, style, order2, classes2, alpha, iota, q,
         gap, g, delta, ident, tower, note) in CANDS:
        for i, order in enumerate(tower, start=1):
            full = FULL_AUT.get(i)
            ratio = (order / full) if full else None
            status = "class number known" if i == 2 else (
                "order only, class number out of reach"
            )
            lrows.append((
                name, i, float(order),
                classes2 if i == 2 else None,
                float(full) if full else None,
                ratio, status,
            ))
    con.executemany(
        "INSERT INTO channel_candidate_levels VALUES (?,?,?,?,?,?,?)",
        lrows,
    )

    # feed level-2 points into the campaign as tier 16
    feed_rows = []
    for (name, cell, style, order2, classes2, alpha, iota, q,
         gap, g, delta, ident, tower, note) in CANDS:
        fam = "channel_" + name
        log2_order = math.log2(order2)
        log2_classes = math.log2(classes2)
        index = math.sqrt(alpha * alpha + iota * iota + q * q)
        volume = alpha * iota * q
        feed_rows.append((
            fam, 16, "channel saturated", 2, str(order2),
            log2_order, classes2, alpha, None, None,
            iota * log2_order, iota, None, None, q, None,
            index, volume, "channel-saturated candidate",
        ))
    con.executemany(
        """
        INSERT OR REPLACE INTO campaign_level (
          name, tier, tier_label, n, order_text, log2_order, classes,
          alpha, class_entropy, expected_defect, extension_Ialpha,
          iota, m2, gibbs_entropy, heat_capacity, kubo_mori_bits,
          information_index, information_volume, status
        ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """,
        feed_rows,
    )
    for (name, cell, style, order2, classes2, alpha, iota, q,
         gap, g, delta, ident, tower, note) in CANDS:
        fam = "channel_" + name
        con.execute(
            """
            INSERT OR REPLACE INTO campaign_family VALUES
            (?,?,?,?,?,?,?,?,?,?)
            """,
            (fam, 16, "channel saturated", 1, 2, 2, alpha, iota, q,
             math.sqrt(alpha * alpha + iota * iota + q * q)),
        )
    con.commit()
    con.close()

    lines = [
        "# The channel-saturated candidate class",
        "",
        "The q pass found a positive-margin class: ternary level-2",
        "automata with iota near 1, alpha near 0.43 and q near 0.3.",
        "Level-2 GAP isomorphisms identify the class.",
        "",
        "## Identifications",
        "",
        "* `auto_025434` is the Hanoi towers group H_3 at level 2.",
        "* `auto_002498` is S_3 wr S_3 at level 2 and the full",
        "  Aut(T_3) at level 3.",
        "* `auto_011953` has the same level-order tower as H_3 but 17",
        "  classes against 14, so it is not H_3.",
        "",
        "The level-order towers are super-exponential.",
        "",
        "| name | level 2 | level 3 | level 4 | identification |",
        "|---|---|---|---|---|",
    ]
    for (name, cell, style, order2, classes2, alpha, iota, q,
         gap, g, delta, ident, tower, note) in CANDS:
        lines.append(
            f"| {name} | {tower[1]:.3e} | {tower[2]:.3e} | "
            f"{tower[3]:.3e} | {ident} |"
        )

    lines += [
        "",
        "The full ternary-tree orders are 6, 1296, 1.3060694e10 and",
        "1.337e31. `auto_002498` matches the full group at level 3 and",
        "has index 2 at level 4. `auto_015357` is index 8 at level 3.",
        "",
        "## The level-2 points",
        "",
        "| name | order | classes | alpha | iota | q | gap | g | delta |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for (name, cell, style, order2, classes2, alpha, iota, q,
         gap, g, delta, ident, tower, note) in CANDS:
        lines.append(
            f"| {name} | {order2} | {classes2} | {alpha:.3f} | "
            f"{iota:.3f} | {q:.3f} | {gap:.3f} | {g:.3f} | "
            f"{delta:.3f} |"
        )

    lines += [
        "",
        "## What the class is",
        "",
        "* It is the maximal-channel ternary branch regime, not an",
        "  unknown family. It contains Hanoi3 and dense finitely",
        "  generated subgroups of the full ternary-tree group.",
        "* The positive q-margin is automatic at iota=1. Since",
        "  alpha-iota<0, any q>0 gives delta>0. The source-channel",
        "  bound is vacuous.",
        "* The gap-margin is positive as well, but the gap-margin is",
        "  conservative and the mixing-time hypothesis is the real",
        "  issue.",
        "* The word growth is exponential from the large level action.",
        "  The conjugacy growth is unknown.",
        "* The finite-presentation status is open. Hanoi3 has an",
        "  L-presentation, not a finite one. The dense subgroups of",
        "  the full ternary-tree group are not known to be finitely",
        "  presented.",
        "",
        "## The genuinely new object",
        "",
        "`auto_011953` is the one candidate not identified with a known",
        "named group. It has the same order tower as Hanoi3 but a",
        "different class number at level 2, 17 against 14. It is a",
        "648-order sibling of Hanoi3. Its conjugacy growth, finite",
        "presentability and branch status are open.",
        "",
        "## Next steps",
        "",
        "* Compute the conjugacy growth of auto_011953 at higher",
        "  levels and compare with Hanoi3.",
        "* Search for an L-presentation or a finite presentation of",
        "  the 648 sibling.",
        "* Compute q and the gap at level 3 from the 27-point action.",
        "  The level-3 class number is out of reach, so alpha is an",
        "  estimate.",
        "* Test whether the 1296-order dense subgroups are branch",
        "  groups and whether they are finitely presented.",
        "",
        "## Caveats",
        "",
        "* The level-2 identification is exact. The higher-level",
        "  identification is by order tower, not by an explicit",
        "  isomorphism.",
        "* The q and gap values are the level-2 generating-set values.",
        "* The conjugacy growth and finite presentability are open.",
        "",
        "Tables: `channel_candidates`, `channel_candidate_levels`.",
        "Campaign tier 16 holds the level-2 points.",
    ]
    (DATA / "CHANNEL_CANDIDATES.md").write_text("\n".join(lines) + "\n")
    print(f"channel_candidates: {len(CANDS)} candidates, "
          f"{len(lrows)} level rows, feed {len(feed_rows)}")


if __name__ == "__main__":
    main()
