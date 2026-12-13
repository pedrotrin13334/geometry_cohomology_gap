#!/usr/bin/env python3
"""Rebuild the expanded atlas from the cached logs.

This does not rerun GAP.  It parses the stored raw logs and rebuilds
data/atlas_info.sqlite and data/atlas_extended.sqlite in a few seconds.

Usage:
    python3 experiments/build_all.py

To recompute a GAP layer, rerun the corresponding script in experiments/
and then run this rebuild.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = [
    "build_information_atlas.py",
    "build_extended_atlas.py",
    "build_deep_hubs.py",
    "build_gibbs_atlas.py",
    "spectral_atlas.py",
    "build_spectral_bridge.py",
    "build_tree_axis.py",
    "build_growing_rank_atlas.py",
    "fisher_path.py",
    "build_campaign_atlas.py",
    "build_fiber_tower_atlas.py",
    "build_canonical_gibbs.py",
    "build_information_bits.py",
    "build_renyi2_bits.py",
    "build_extra_families.py",
    "build_a_tower_spectra.py",
    "build_finite_family_feed.py",
    "build_stratified_sample.py",
    "build_p_local_wreath.py",
    "build_pro_p_iwahori_wreath.py",
    "build_pro_p_self_similar.py",
    "build_rover_nekrashevych.py",
    "build_growing_degree.py",
    "build_fixed_alternating.py",
    "build_bounded_activity.py",
    "build_houghton_attachment.py",
    "build_lpresentation.py",
    "build_conjugacy_growth.py",
    "build_cyclic_attachment.py",
    "build_alternating_attachment.py",
    "build_growth_test.py",
    "build_decoupling.py",
    "build_free_subsemigroup.py",
    "build_alternating_lpresentation.py",
    "build_orbit_counting.py",
    "build_threshold_estimate.py",
    "build_threshold_obstruction.py",
    "build_spine_confinement.py",
    "build_local_class_growth.py",
    "build_necklace_counting.py",
    "build_weighted_necklace.py",
    "build_guba_sapir.py",
    "build_family_counterexamples.py",
    "build_general_family.py",
    "build_chevalley_families.py",
    "build_psl_target.py",
    "build_classical_families.py",
    "build_validation.py",
    "build_engineering_barrier.py",
    "build_burger_mozes.py",
    "build_burger_mozes_conjugacy.py",
    "build_hnn_limit.py",
    "build_hnn_ansatz.py",
    "build_hnn_fixed_target.py",
    "build_certificate.py",
    "build_candidate_structure.py",
    "field_orbit_formula.py",
    "build_distortion_check.py",
    "build_branch_barrier.py",
    "build_sarithmetic_twist.py",
    "build_hybrid.py",
    "submersion_path.py",
    "submersion_path_renyi2.py",
    "build_cocycle_entropy.py",
    "build_cocycle_histogram.py",
    "build_extension_bound.py",
    "kms_comparison.py",
    "build_operator_bridge.py",
    "build_complexity.py",
    "build_structural_ledger.py",
    "build_growth_bridge.py",
    "build_critique_ledger.py",
    "build_family_landscape.py",
    "build_information_laws.py",
    "build_information_search.py",
    "build_infinite_constructions.py",
    "build_reverse_atlas.py",
    "build_universal_construction.py",
    "build_mixture_construction.py",
    "build_manifold_topology.py",
    "build_local_fisher_curvature.py",
    "build_shape_operator.py",
    "build_presentation_group.py",
    "build_wreath_template.py",
    "build_clean_test.py",
    "build_q_distortion.py",
    "build_canonical_section.py",
    "build_expert_literature_critique.py",
    "build_channel_candidates.py",
    "build_channel_followup.py",
    "build_full_tree_resolver.py",
    "build_distortion_mixing.py",
    "build_finite_presentation_probe.py",
    "build_representation_zeta.py",
    "build_spectral_measures.py",
    "build_composition_defect.py",
    "build_spectral_extension.py",
    "build_iota_gauge.py",
    "build_cost_bound.py",
    "build_kernel_rank.py",
    "build_sandwich_check.py",
    "build_level4_bounds.py",
    "build_index2_class.py",
    "build_matroid_class.py",
    "build_rank_gradient.py",
    "build_class_fusion.py",
    "build_fusion_family.py",
    "build_axis_separation.py",
    "build_law_ledger.py",
    "build_atlas_registry.py",
    "build_family_expansion.py",
]


def main():
    for step in STEPS:
        path = HERE / step
        print(f"== {step}")
        result = subprocess.run([sys.executable, str(path)])
        if result.returncode != 0:
            raise SystemExit(f"{step} failed with code {result.returncode}")
    print("done")


if __name__ == "__main__":
    main()
