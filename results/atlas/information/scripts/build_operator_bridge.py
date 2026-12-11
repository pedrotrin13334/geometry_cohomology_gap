#!/usr/bin/env python3
"""Build the operator-algebraic bridge tables and report.

The bridge has four parts:
  1. the KMS/Bernoulli comparison for the Grigorchuk group,
  2. the C*-algebraic status of the three axes,
  3. the Miller-Steinberg homology and K-theory of the Grigorchuk group,
  4. the level-kernel dictionary for the virtual endomorphisms.
"""

from __future__ import annotations

import csv
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
DB = DATA / "atlas_extended.sqlite"
KMS = DATA / "kms_comparison.tsv"
ORBITS = DATA / "grigorchuk_level_orbits_raw.log"
CSTAR = DATA / "cstar_extension_example_raw.log"


INVARIANTS = [
    ("kms_threshold", "KMS threshold",
     "For a self-similar action (G,X) the critical inverse temperature is "
     "beta_c = log|X|. There are no KMS states below beta_c. Above beta_c the "
     "KMS states on the Toeplitz algebra are parametrized by normalized "
     "traces on C*(G). At beta_c they factor through the Cuntz-Pimsner "
     "algebra O_(G,X).",
     "beta_c = 1 for Grigorchuk",
     "Laca-Raeburn-Ramagge-Whittaker, arXiv:1301.4722"),
    ("kms_unique", "Unique critical state",
     "For contracting actions the Cuntz-Pimsner algebra has a unique "
     "KMS_{beta_c} state. The canonical Grigorchuk and Basilica actions are "
     "contracting.",
     "unique KMS at beta_c",
     "Laca-Raeburn-Ramagge-Whittaker, arXiv:1301.4722"),
    ("kms_bernoulli", "Bernoulli identification",
     "If the Bernoulli measure of the G-generic set is one, the unique KMS "
     "state is the Bernoulli state. Contractivity implies the hypothesis. "
     "For the Grigorchuk group the GNS von Neumann algebra is an AFD factor "
     "of type III_{1/2}.",
     "Bernoulli, type III_{1/2}",
     "Yoshida, arXiv:1905.03986"),
    ("level_kernel_dictionary", "Level kernels and sections",
     "For v in X^n let G_v be the setwise stabilizer and let "
     "sigma_v: G_v -> G, g -> g|_v, be the virtual endomorphism. The level "
     "kernel is K_n = intersection_{|v|=n} G_v, the intersection of the "
     "domains of the virtual endomorphisms. For a level-transitive action "
     "[G:G_v] = |X|^n. These finite-index inclusions are the ones used by "
     "the transfer maps and their iterates in the Miller-Steinberg sequence.",
     "K_n = cap_{|v|=n} G_v",
     "elementary, with Miller-Steinberg arXiv:2409.02359"),
    ("cloud_cstar", "Cloud axis",
     "At finite level C*(G_n) is a direct sum of matrix algebras M_{d_pi}. "
     "The centralizer size of the class dual to pi is |G_n|/d_pi^2. The "
     "centralizer spectrum and the class distribution are determined by the "
     "finite-dimensional C*-algebra, so the cloud axis is C*-algebraic at "
     "each level.",
     "C*-algebraic at finite level",
     "elementary representation theory"),
    ("extension_not_cstar", "Extension axis",
     "C4 and V4 have isomorphic C*-algebras C^4 and identical cloud data, "
     "but 1 -> C2 -> G -> C2 -> 1 is nonsplit for C4 and split for V4. The "
     "cocycle defect is 2 for C4 and 1 for V4. The extension axis is not a "
     "C*-algebraic invariant.",
     "C4 versus V4",
     "cstar_extension_example_raw.log"),
    ("gibbs_not_cstar", "Gibbs axis",
     "The Gibbs heat capacity depends on the generating set and on the "
     "level action. At finite level the Gibbs state is a state on the "
     "matrix algebra, not on the Nekrashevych algebra. Its diagonal "
     "restriction approaches the Bernoulli KMS state, while the "
     "density-matrix Gibbs information is a finite-level deformation.",
     "action-theoretic, not C*-algebraic",
     "kms_comparison"),
    ("homology_grigorchuk", "Groupoid homology",
     "Miller-Steinberg Theorem A gives a long exact sequence relating "
     "H_n(G), the transfer maps tr^G_{G_x} and the virtual endomorphisms "
     "sigma_x to H_n of the Nekrashevych groupoid. For the Grigorchuk group "
     "H_0 = 0 and the higher homology is 2-torsion with exponents growing "
     "by one every three degrees. K_0 and K_1 of the Nekrashevych algebra "
     "are both Z.",
     "H_n pattern in groupoid_homology, K_0 = K_1 = Z",
     "Miller-Steinberg, arXiv:2409.02359"),
]


def parse_kms():
    rows = []
    with KMS.open() as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            rows.append((
                r["name"], int(r["n"]), int(r["n_vertices"]),
                int(r["generators"]),
                float(r["diag_uniform_bernoulli_bits"]),
                float(r["diag_skew_bernoulli_bits"]),
                float(r["diag_skew_uniform_bits"]),
                float(r["diag_uniform_range"]),
                float(r["gibbs_information_bits"]),
            ))
    return rows


def parse_orbits():
    rows = []
    if not ORBITS.exists():
        return rows
    for line in ORBITS.read_text().splitlines():
        if not line.startswith("GRIGORB\t"):
            continue
        parts = line.split("\t")
        if len(parts) != 5:
            continue
        _, n, order, orbits, sizes = parts
        rows.append(("grigorchuk", int(n), order, int(orbits), sizes.strip()))
    return rows


def parse_cstar():
    rows = []
    if not CSTAR.exists():
        return rows
    for line in CSTAR.read_text().splitlines():
        if not line.startswith("CSTAREXT\t"):
            continue
        parts = line.split("\t")
        if len(parts) != 7:
            continue
        _, name, order, kernel, mind, complete, entropy = parts
        rows.append((
            name, int(order), int(kernel), int(mind), int(complete == "true"),
            float(entropy), "C^4", int(int(mind) == 1),
        ))
    return rows


def homology_rows():
    rows = []
    for n in range(0, 10):
        if n == 0:
            H = "0"
        elif n % 3 == 0:
            H = f"(Z/2)^{n // 3 + 1}"
        elif n % 3 == 1:
            H = f"(Z/2)^{(n - 1) // 3}"
        else:
            H = f"(Z/2)^{(n + 1) // 3}"
        rows.append(("grigorchuk", n, H))
    return rows


def main():
    con = sqlite3.connect(DB)

    con.execute("DROP TABLE IF EXISTS kms_comparison")
    con.execute(
        """
        CREATE TABLE kms_comparison (
          name TEXT,
          n INTEGER,
          beta_c REAL,
          n_vertices INTEGER,
          generators INTEGER,
          diag_uniform_bernoulli_bits REAL,
          diag_skew_bernoulli_bits REAL,
          diag_skew_uniform_bits REAL,
          diag_uniform_range REAL,
          gibbs_information_bits REAL,
          PRIMARY KEY (name, n)
        )
        """
    )
    kms = [(r[0], r[1], 0.6931471805599453, r[2], r[3], r[4], r[5], r[6], r[7], r[8]) for r in parse_kms()]
    con.executemany(
        "INSERT INTO kms_comparison VALUES (?,?,?,?,?,?,?,?,?,?)", kms
    )

    con.execute("DROP TABLE IF EXISTS operator_invariants")
    con.execute(
        """
        CREATE TABLE operator_invariants (
          id TEXT PRIMARY KEY,
          topic TEXT,
          statement TEXT,
          value TEXT,
          source TEXT
        )
        """
    )
    con.executemany(
        "INSERT INTO operator_invariants VALUES (?,?,?,?,?)", INVARIANTS
    )

    con.execute("DROP TABLE IF EXISTS groupoid_homology")
    con.execute(
        """
        CREATE TABLE groupoid_homology (
          name TEXT,
          n INTEGER,
          homology TEXT,
          PRIMARY KEY (name, n)
        )
        """
    )
    con.executemany(
        "INSERT INTO groupoid_homology VALUES (?,?,?)", homology_rows()
    )

    con.execute("DROP TABLE IF EXISTS level_transitivity")
    con.execute(
        """
        CREATE TABLE level_transitivity (
          name TEXT,
          n INTEGER,
          group_order TEXT,
          orbit_count INTEGER,
          orbit_sizes TEXT,
          PRIMARY KEY (name, n)
        )
        """
    )
    con.executemany(
        "INSERT INTO level_transitivity VALUES (?,?,?,?,?)", parse_orbits()
    )

    con.execute("DROP TABLE IF EXISTS cstar_extension_example")
    con.execute(
        """
        CREATE TABLE cstar_extension_example (
          name TEXT PRIMARY KEY,
          order_group INTEGER,
          order_kernel INTEGER,
          min_distinct INTEGER,
          complete INTEGER,
          cocycle_entropy REAL,
          cstar TEXT,
          split INTEGER
        )
        """
    )
    con.executemany(
        "INSERT INTO cstar_extension_example VALUES (?,?,?,?,?,?,?,?)",
        parse_cstar(),
    )

    con.commit()
    con.close()

    lines = [
        "# Operator-algebraic bridge",
        "",
        "## The two states",
        "",
        "Nekrashevych's Cuntz-Pimsner algebra `O_(G,X)` carries the gauge",
        "dynamics. Laca, Raeburn, Ramagge and Whittaker prove that the",
        "critical inverse temperature is `beta_c = log|X|`, that there are no",
        "KMS states below it, and that at and above it the KMS states are",
        "controlled by traces on `C*(G)`. For contracting actions, including",
        "the Grigorchuk and Basilica actions, there is a unique critical KMS",
        "state. Yoshida identifies it with the Bernoulli state under a",
        "genericity hypothesis that contractivity supplies. For the",
        "Grigorchuk group the GNS von Neumann algebra is an AFD factor of",
        "type III_{1/2}.",
        "",
        "The Laplacian Gibbs state `rho_n(theta)` is a state on the matrix",
        "algebra of level `n`. The KMS state restricts to a probability",
        "measure on `X^n`, so the relevant comparison is the position",
        "diagonal of `rho_n(theta)`.",
        "",
        "## The Grigorchuk comparison",
        "",
        "| level | vertices | D(uniform diagonal || Bernoulli) | D(skew diagonal || Bernoulli) | Gibbs deformation (bits) |",
        "|---:|---:|---:|---:|---:|",
    ]
    for r in kms:
        lines.append(
            f"| {r[1]} | {r[3]} | {r[5]:.6f} | {r[6]:.6f} | {r[9]:.6f} |"
        )
    lines += [
        "",
        "The diagonal deviation from the Bernoulli measure falls by roughly",
        "one half at each level, from 0.0246 bits at level 2 to 0.000258 bits",
        "at level 10. This is consistent with the diagonal restriction of the",
        "Gibbs state converging to the Bernoulli KMS state.",
        "",
        "The last column is the Gibbs information of the strict bits vector.",
        "It is the density-matrix relative entropy between the skew and",
        "uniform Gibbs states. It is not the distance to the Bernoulli",
        "state, and it does not decay. It measures a finite-level deformation",
        "inside the matrix algebra.",
        "",
        "The honest comparison is therefore: the finite-level Gibbs state is",
        "not the KMS state, but its diagonal shadow approaches the Bernoulli",
        "KMS state. The KMS state is the correct boundary object. The Gibbs",
        "bits measure a different, level-wise deformation.",
        "",
        "## Which axes are C*-algebraic",
        "",
        "* The cloud axis is C*-algebraic at each finite level. The",
        "  centralizer spectrum is read from the dimensions of the irreducible",
        "  representations of `C*(G_n)`.",
        "* The extension axis is not C*-algebraic. `C4` and `V4` have the same",
        "  C*-algebra `C^4` and the same cloud data, but the extension",
        "  `1 -> C2 -> G -> C2 -> 1` is nonsplit for `C4` and split for `V4`.",
        "  The cocycle defect is 2 and 1 respectively.",
        "* The Gibbs axis is action-theoretic. It depends on the generating",
        "  set and the level action. Its diagonal limit is the KMS/Bernoulli",
        "  state, but the heat capacity and the Gibbs bits are not invariants",
        "  of `C*(G)`.",
        "",
        "The strict bits order is a finite-level action-theoretic order, not",
        "a C*-algebraic invariant.",
        "",
        "## Groupoid homology and K-theory",
        "",
        "Miller and Steinberg prove long exact sequences for the homology of",
        "Nekrashevych's groupoid and the K-theory of `O_(G,X)`. The maps are",
        "",
        "`Phi_n = sum_{x in T} H_n(sigma_x) o tr^G_{G_x}`,",
        "",
        "with the analogous formula in K-theory. The transfer is along the",
        "finite-index stabilizer `G_x` and the virtual endomorphism is",
        "`sigma_x(g) = g|_x`.",
        "",
        "For the Grigorchuk group:",
        "",
        "| n | H_n |",
        "|---:|---|",
    ]
    for name, n, H in homology_rows():
        lines.append(f"| {n} | {H} |")
    lines += [
        "",
        "`K_0` and `K_1` of the Nekrashevych algebra are both `Z`.",
        "",
        "The level-kernel dictionary connects this sequence to the extension",
        "site. The level kernel is",
        "",
        "`K_n = intersection_{|v|=n} G_v`,",
        "",
        "the intersection of the domains of the virtual endomorphisms. For a",
        "level-transitive action the index is `[G:G_v] = |X|^n`. The Grigorchuk",
        "action is level-transitive at the computed levels 1 to 6,",
        "so the transfer indices are `2^n`.",
        "",
        "The extension class is invisible to K-theory. `C4` and `V4` both",
        "have `K_0 = Z^4`, but different extension classes. This is why the",
        "extension coordinate is combinatorial rather than K-theoretic.",
        "",
        "## Ledger",
        "",
        "* O3.1 is satisfied by the Grigorchuk KMS comparison.",
        "* O3.2 is satisfied by the C*-algebraic status table.",
        "* O3.3 is satisfied by the Miller-Steinberg computation and the",
        "  level-kernel dictionary.",
        "",
        "References: Laca-Raeburn-Ramagge-Whittaker, arXiv:1301.4722.",
        "Yoshida, arXiv:1905.03986. Miller-Steinberg, arXiv:2409.02359.",
    ]
    (DATA / "OPERATOR_BRIDGE.md").write_text("\n".join(lines) + "\n")
    print("operator bridge:", len(INVARIANTS), "invariants,", len(kms),
          "KMS rows,", len(homology_rows()), "homology rows")


if __name__ == "__main__":
    main()
