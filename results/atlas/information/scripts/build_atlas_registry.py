#!/usr/bin/env python3
"""Add the remaining computed objects and the computation registry to the
extended atlas.

Every new calculation gets a row in `computation_log`, with the script, the
raw log, the destination table and the status.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
DB = DATA / "atlas_extended.sqlite"


def build_orbital_complex(con):
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS orbital_complex (
          name TEXT,
          n INTEGER,
          order_group TEXT,
          orbitals INTEGER,
          edge_count INTEGER,
          colored_edge_count INTEGER,
          components INTEGER,
          b1 INTEGER,
          raw_log TEXT,
          PRIMARY KEY (name, n)
        )
        """
    )
    rows = []
    path = DATA / "orbital_rare2_raw.log"
    if path.exists():
        for line in path.read_text().splitlines():
            if not line.startswith("ORB\t"):
                continue
            parts = line.split("\t")
            if len(parts) != 8:
                continue
            _, name, order, orbitals, edges, colored, comps, b1 = parts
            rows.append(
                (
                    name,
                    4,
                    order,
                    int(orbitals),
                    int(edges),
                    int(colored),
                    int(comps),
                    int(b1),
                    "orbital_rare2_raw.log",
                )
            )
    con.executemany(
        "INSERT OR REPLACE INTO orbital_complex VALUES (?,?,?,?,?,?,?,?,?)", rows
    )
    print("orbital_complex:", len(rows))


def build_registry(con):
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS computation_log (
          id TEXT PRIMARY KEY,
          computation TEXT,
          script TEXT,
          raw_log TEXT,
          table_name TEXT,
          status TEXT,
          notes TEXT
        )
        """
    )
    rows = [
        ("C01", "information_layer", "experiments/information_layer.py",
         "data/information_level.tsv", "information_level", "complete",
         "2592 level rows, 604 presentations"),
        ("C02", "site_information", "experiments/site_information.py",
         "data/site_information.json", "site_information", "complete",
         "100848 decidable pairs, five-site decomposition"),
        ("C03", "fine_orbital", "experiments/build_information_atlas.py",
         "data/atlas_info.sqlite", "orbital_fine, pair_fine, pattern_fine",
         "complete", "fine orbital Betti fingerprint, presentation-level"),
        ("C04", "residual_loss_towers", "experiments/residual_loss_profile.g",
         "data/residual_loss_raw.log", "residual_loss, residual_loss_dist",
         "complete", "Grigorchuk levels 2-5, Basilica levels 2-4"),
        ("C05", "residual_loss_families",
         "experiments/residual_loss_families.g",
         "data/residual_loss_families_raw.log", "residual_loss_families",
         "partial", "Fabrykowski-Gupta levels 2-3, Gupta-Sidki level 2; Hanoi partial"),
        ("C06", "extension_action", "experiments/extension_action.g",
         "data/extension_action_raw.log", "extension_action", "complete",
         "Grigorchuk levels 2-5, Basilica levels 2-5, action defects"),
        ("C07", "extension_cocycle", "experiments/extension_site.g",
         "data/extension_site_raw.log", "extension_level", "partial",
         "Grigorchuk levels 2-3 exact; level 4 nonsplit, cocycle out of reach"),
        ("C08", "basilica_twist", "experiments/basilica_twist.g",
         "data/basilica_twist_raw.log", "extension_level", "complete",
         "Basilica levels 2-3, split at level 2, nonsplit at level 3"),
        ("C09", "section_prefix", "experiments/section_profile.g",
         "data/section_profile_raw.log", "section_profile_prefix", "prefix",
         "1M sections of 268M and 2.1M, prefix minima only"),
        ("C10", "deep_hubs", "experiments/deep_hubs.g",
         "data/deep_hubs_raw.log", "deep_hubs", "complete",
         "seven top hubs, levels 1-8"),
        ("C11", "deep_hubs_9_10", "experiments/deep_hubs_9_10.g",
         "data/deep2_raw.log", "deep_hubs", "complete",
         "two growing hubs, levels 9-10"),
        ("C12", "champion_deep", "experiments/champ_deep.g",
         "data/champ_deep_raw.log", "deep_hubs", "complete",
         "champ_m3 and champ_m4, levels 1-12, stabilize at order 512"),
        ("C13", "orbital_complex_rare", "experiments/orbital_complex.g",
         "data/orbital_rare2_raw.log", "orbital_complex", "complete",
         "canonical Fisher-colored orbital complex at level 4 for the rare 01111 pairs"),
        ("C14", "atlas_information_build",
         "experiments/build_information_atlas.py", "data/atlas_info.sqlite",
         "information_level, site_information, orbital_fine, pair_fine",
         "complete", "rebuilds the information-expanded atlas"),
        ("C15", "atlas_extended_build",
         "experiments/build_extended_atlas.py", "data/atlas_extended.sqlite",
         "extension_action, extension_level, residual_loss_families, section_profile_prefix",
         "complete", "adds the extension and family transport layers"),
        ("C16", "atlas_deep_build", "experiments/build_deep_hubs.py",
         "data/atlas_extended.sqlite", "deep_hubs", "complete",
         "adds the deep-level profiles and champion sequences"),
        ("C18", "gibbs_entropy", "experiments/gibbs_entropy.py",
         "data/gibbs_entropy.tsv", "gibbs_entropy, spectral_eigenvalues",
         "complete", "11 families, levels 1-8 binary and 1-6 ternary"),
        ("C22", "fisher_path", "experiments/fisher_path.py",
         "data/fisher_path.tsv, data/fisher_path.json",
         "fisher_path, fisher_path_points, fisher_metric", "complete",
         "Gaussian Fisher length of the level curves"),
        ("C20", "tree_axis", "experiments/build_tree_axis.py",
         "data/extension_actions_families_raw.log, data/extension_actions_small_raw.log",
         "extension_families, tree_axis", "complete",
         "joins cloud, extension and Gibbs on the common families"),
        ("C21", "growing_rank_axis", "experiments/growing_rank_fixed.py",
         "data/growing_rank_axis.tsv", "growing_rank_axis", "complete",
         "fixed four-generator growing-rank family, n=2..20"),
        ("C19", "gibbs_atlas_build", "experiments/build_gibbs_atlas.py",
         "data/atlas_extended.sqlite", "gibbs_entropy, spectral_eigenvalues",
         "complete", "adds the Gibbs entropy and eigenvalue layer"),
        ("C17", "atlas_registry_build", "experiments/build_atlas_registry.py",
         "data/atlas_extended.sqlite", "orbital_complex, computation_log",
         "complete", "adds the orbital complex table and the computation registry"),
    ]
    con.executemany(
        "INSERT OR REPLACE INTO computation_log VALUES (?,?,?,?,?,?,?)", rows
    )
    con.execute("DROP VIEW IF EXISTS v_computation_log")
    con.execute("CREATE VIEW v_computation_log AS SELECT * FROM computation_log ORDER BY id")
    con.execute("DROP VIEW IF EXISTS v_orbital_complex")
    con.execute("CREATE VIEW v_orbital_complex AS SELECT * FROM orbital_complex ORDER BY name")
    print("computation_log:", len(rows))


def main():
    con = sqlite3.connect(DB)
    build_orbital_complex(con)
    build_registry(con)
    con.commit()
    con.close()


if __name__ == "__main__":
    main()
