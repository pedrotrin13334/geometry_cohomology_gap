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
        ("C35", "growth_bridge", "scripts/build_growth_bridge.py",
         "data/GROWTH_BRIDGE.md", "growth_bridge", "complete",
         "level class data versus infinite conjugacy growth"),
        ("C36", "cocycle_histogram", "scripts/build_cocycle_histogram.py",
         "data/cocycle_histogram_raw.log",
         "cocycle_histogram, cocycle_histogram_bins", "complete",
         "full section-averaged cocycle histogram, Basilica level 3 complete"),
        ("C37", "extension_bound", "scripts/build_extension_bound.py",
         "data/extension_bound_raw.log", "extension_bound", "complete",
         "small-group extension pairs up to order 64, old bound refuted, corrected bound sharp"),
        ("C38", "kms_comparison", "scripts/kms_comparison.py",
         "data/kms_comparison.tsv", "kms_comparison", "complete",
         "Grigorchuk diagonal Gibbs state versus the Bernoulli KMS state, levels 1-10"),
        ("C39", "operator_bridge", "scripts/build_operator_bridge.py",
         "data/OPERATOR_BRIDGE.md",
         "operator_invariants, groupoid_homology, level_transitivity, cstar_extension_example",
         "complete",
         "KMS/Bernoulli comparison, C*-algebraic status, Miller-Steinberg Grigorchuk homology/K-theory"),
        ("C40", "spectral_atlas", "scripts/spectral_atlas.py",
         "data/SPECTRAL_ATLAS.md", "spectral_atlas", "complete",
         "KNS level measures, Kesten gaps and binned spectral entropy"),
        ("C41", "spectral_bridge", "scripts/build_spectral_bridge.py",
         "data/SPECTRAL_BRIDGE.md",
         "spectral_comparison, fisher_spectral_pairs, spectral_invariants",
         "complete",
         "Gibbs/Kesten separation and Fisher/Kesten separation"),
        ("C42", "complexity", "scripts/build_complexity.py",
         "data/COMPLEXITY.md", "complexity_bounds", "complete",
         "explicit time and memory bounds with atlas limits"),
        ("C43", "package_release", "PackageInfo.g, tst/testall.g",
         "data/package_test.log", "none", "complete",
         "version 0.2.0, GAPDoc and package tests pass"),
        ("C44", "structural_ledger", "scripts/build_structural_ledger.py",
         "data/STRUCTURAL_LEDGER.md, data/structural_checks_raw.log",
         "structural_ledger", "complete",
         "branch, weakly branch, just infinite and torsion status for six families"),
        ("C45", "a_tower_spectra", "scripts/build_a_tower_spectra.py",
         "data/a4_tower_spectrum_raw.log, data/a5_tower_spectrum_raw.log, data/a6_tower_spectrum_raw.log",
         "a_tower_spectrum", "complete",
         "A4, A5 and A6 level-2 centralizer spectra, A7 boundary recorded"),
        ("C46", "stratified_sample", "scripts/build_stratified_sample.py",
         "data/STRATIFIED_SAMPLE.md", "stratified_sample", "complete",
         "24 infinite families against 13 automata across max-index quantiles"),
        ("C47", "p_local_wreath", "scripts/build_p_local_wreath.py",
         "data/p_local_wreath_raw.log", "p_local_wreath", "complete",
         "first pro-p wreath try: UT3 wr Sylow_p(S_n) is class-rich, symmetric top preserves decay"),
        ("C48", "pro_p_iwahori_wreath", "scripts/build_pro_p_iwahori_wreath.py",
         "data/pro_p_iwahori_wreath_raw.log", "pro_p_iwahori_wreath", "complete",
         "pro-p Iwahori model on the projective line is class-rich, alpha 0.55-0.63"),
        ("C49", "pro_p_self_similar", "scripts/build_pro_p_self_similar.py",
         "data/pro_p_self_similar_raw.log", "pro_p_self_similar", "complete",
         "pro-p self-similar UT_n(Z/p^m) and congruence families, alpha decreasing"),
        ("C50", "rover_nekrashevych", "scripts/build_rover_nekrashevych.py",
         "data/ROVER_NEKRASHEVYCH.md", "rover_nekrashevych", "complete",
         "finitely presented V_4(A_4) candidate, level quotients are the A4 tower"),
        ("C51", "growing_degree", "scripts/build_growing_degree.py",
         "data/growing_degree_test_raw.log", "growing_degree_tower", "complete",
         "growing-degree tower S_(n+1) wr G_(n-1), alpha 1, 0.514, 0.330, limit zero proved"),
        ("C52", "fixed_alternating", "scripts/build_fixed_alternating.py",
         "data/fixed_alternating_level2_raw.log", "fixed_alternating_bounds",
         "complete",
         "fixed local degree A_d, finitely presented V_d(A_d), upper alpha log k(A_d)/log|A_d| -> 0"),
        ("C53", "bounded_activity_obstruction",
         "scripts/build_bounded_activity.py", "data/BOUNDED_ACTIVITY.md",
         "bounded_activity_obstruction, houghton_normal_quotients", "complete",
         "finite germ extensions and Houghton ambient group both closed by the normality obstruction"),
        ("C54", "houghton_attachment",
         "scripts/build_houghton_attachment.py", "data/HOUGHTON_ATTACHMENT.md",
         "houghton_attachment", "complete",
         "H_3(G_infinity) finitely presented via finite L-presentation and Houghton shift, finite quotients have alpha -> 0"),
        ("C55", "lpresentation", "scripts/build_lpresentation.py",
         "data/LPRESENTATION.md", "lpresentation_check", "complete",
         "finite L-presentation of the tower with shift endomorphism, Houghton shift gives finite presentation"),
        ("C56", "conjugacy_growth", "scripts/build_conjugacy_growth.py",
         "data/CONJUGACY_GROWTH.md", "conjugacy_growth", "complete",
         "H_3(G_infinity) has exponential conjugacy growth, not a Guba-Sapir counterexample"),
        ("C57", "cyclic_attachment", "scripts/build_cyclic_attachment.py",
         "data/CYCLIC_ATTACHMENT.md", "cyclic_attachment", "complete",
         "G_infinity rtimes Z finitely presented, no Houghton quotient, sign lamplighter forces exponential conjugacy growth"),
        ("C58", "alternating_attachment",
         "scripts/build_alternating_attachment.py",
         "data/ALTERNATING_ATTACHMENT.md", "alternating_attachment",
         "candidate",
         "simple alternating tower finitely presented by L-induction, no finite shift-invariant quotient, growth open"),
        ("C59", "growth_test", "scripts/build_growth_test.py",
         "data/GROWTH_TEST.md", "growth_test", "complete",
         "word and conjugacy growth of Gamma_A are open, orbit-counting lemma missing"),
        ("C60", "decoupling", "scripts/build_decoupling.py",
         "data/DECOUPLING.md", "decoupling", "candidate",
         "free subsemigroup route decouples word growth from conjugacy growth, group and finite presentation unchanged"),
        ("C61", "free_subsemigroup", "scripts/build_free_subsemigroup.py",
         "data/FREE_SEMIGROUP.md", "free_subsemigroup", "candidate",
         "z and xz candidate free subsemigroup, triangular recovery strategy, orbit-counting lemma open"),
        ("C62", "alternating_lpresentation",
         "scripts/build_alternating_lpresentation.py",
         "data/ALTERNATING_LPRESENTATION.md", "alternating_lpresentation",
         "complete",
         "alternating tower finite L-presentation theorem, Gamma_A finitely presented, growth open"),
        ("C63", "orbit_counting", "scripts/build_orbit_counting.py",
         "data/ORBIT_COUNTING.md", "orbit_counting", "complete",
         "orbit-counting strategy, L(n) threshold and shift orbit bound open"),
        ("C64", "threshold_estimate", "scripts/build_threshold_estimate.py",
         "data/THRESHOLD_ESTIMATE.md", "threshold_estimate", "candidate",
         "conditional orbit-counting theorem, L(n) <= e^(c sqrt n) is the remaining estimate"),
        ("C65", "threshold_obstruction",
         "scripts/build_threshold_obstruction.py",
         "data/THRESHOLD_OBSTRUCTION.md", "threshold_obstruction", "complete",
         "L(n) >= D_(n-1), threshold conjecture false, support-size reformulation open"),
        ("C66", "spine_confinement", "scripts/build_spine_confinement.py",
         "data/SPINE_CONFINEMENT.md", "spine_confinement", "candidate",
         "spine confinement and word-length upper bound proved, local class-growth open"),
        ("C67", "local_class_growth",
         "scripts/build_local_class_growth.py",
         "data/LOCAL_CLASS_GROWTH.md", "local_class_growth", "candidate",
         "local class-growth e^(O(sqrt L)) proved, tuple count exponential, shift-orbit count open"),
        ("C68", "necklace_counting",
         "scripts/build_necklace_counting.py",
         "data/NECKLACE_COUNTING.md", "necklace_counting", "complete",
         "necklace proof of subexponential conjugacy growth, exponential word growth open"),
        ("C69", "guba_sapir", "scripts/build_guba_sapir.py",
         "data/GUBA_SAPIR_COUNTEREXAMPLE.md", "guba_sapir_counterexample",
         "complete",
         "Gamma_A finitely presented, exponential word growth, subexponential conjugacy growth, Guba-Sapir counterexample"),
        ("C70", "family_counterexamples",
         "scripts/build_family_counterexamples.py",
         "data/FAMILY_COUNTEREXAMPLES.md", "family_counterexamples",
         "complete",
         "countable family Gamma_d, d>=5, of Guba-Sapir counterexamples"),
        ("C71", "general_family", "scripts/build_general_family.py",
         "data/GENERAL_FAMILY.md", "general_family", "complete",
         "five hypotheses H1-H5, alternating family certified, symmetric fails, Chevalley open"),
        ("C34", "canonical_gibbs", "scripts/build_canonical_gibbs.py",
         "data/canonical_gibbs_raw.log", "canonical_gibbs", "complete",
         "generating-set-independent color-layer heat capacity"),
        ("C33", "critique_ledger", "scripts/build_critique_ledger.py",
         "data/CRITIQUE_LEDGER.md", "critique_ledger", "in_progress",
         "18 expert critiques with priority, status and completion criteria"),
        ("C32", "submersion_renyi2", "scripts/submersion_path_renyi2.py",
         "data/submersion_renyi2_run.log",
         "submersion_path_renyi2, submersion_points_renyi2", "complete",
         "Renyi-2 submersion path lengths"),
        ("C31", "cocycle_entropy", "scripts/build_cocycle_entropy.py",
         "data/cocycle_entropy_raw.log", "cocycle_entropy", "partial",
         "level-2 kernels are split, cocycle entropy zero"),
        ("C30", "extra_families", "scripts/build_extra_families.py",
         "data/fiber_tower_spectrum_raw.log, data/aleshin_classes_raw.log",
         "campaign_bits, campaign_renyi2", "complete",
         "fiber tower, Aleshin, A4-A7 partial rows"),
        ("C29", "renyi2_bits", "scripts/build_renyi2_bits.py",
         "data/atlas_extended.sqlite", "campaign_renyi2",
         "complete", "Renyi-2 cloud coordinate and bits vector"),
        ("C28", "information_bits", "scripts/build_information_bits.py",
         "data/atlas_extended.sqlite", "campaign_bits",
         "complete", "bits-based class, extension and Gibbs information vector"),
        ("C27", "submersion_path", "scripts/submersion_path.py",
         "data/submersion_run.log", "submersion_path, submersion_points",
         "complete", "partial submersion Fisher metric: exact class and Gibbs, Gaussian extension"),
        ("C24", "fiber_tower_gibbs", "scripts/fiber_tower_gibbs.py",
         "data/fiber_tower_gibbs.tsv", "campaign_level tier 6", "complete",
         "level-3 action on 400 points, 4-gen and 5-gen"),
        ("C25", "fiber_tower_extension", "scripts/fiber_tower_extension.g",
         "data/fiber_tower_extension_raw.log", "campaign_level tier 6",
         "complete", "G5 order 103,680,000, kernel 3,600, Ialpha 12.8138"),
        ("C26", "fiber_tower_atlas", "scripts/build_fiber_tower_atlas.py",
         "data/atlas_extended.sqlite", "campaign_level tier 6", "complete",
         "adds the fiber tower profile to the campaign"),
        ("C23", "campaign", "scripts/build_campaign_atlas.py",
         "data/campaign_gibbs.tsv, data/campaign_extension_raw.log",
         "campaign_level, campaign_family", "complete",
         "84 families, 278 level rows, tiers 1-5"),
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
