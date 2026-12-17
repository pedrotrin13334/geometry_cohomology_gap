#!/usr/bin/env python3
"""Route B2 diagnostics: inverse-fiber transfer identity and lifting data.

Reads existing atlas/probe outputs (no writes to atlas) and records:
  * exact inverse-fiber invariant-count diagnostics for D4 R=1..8,
  * cumulative-mass/max-fiber lower bounds (diagnostic, rounded masses),
  * radius-growth ratios and fixed-radius tower class growth from routeBC.
Output: output/routeB2_fiber_transfer_checks.json
"""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D4_PATH = ROOT / "results/atlas/alt_D4_fiber_histogram.json"
BC_PATH = ROOT / "output/routeBC_transfer_checks.json"
OUT_PATH = ROOT / "output/routeB2_fiber_transfer_checks.json"


def load(path: Path):
    return json.loads(path.read_text())


def cumulative_bound(ball: int, mass_le: float, threshold: int, max_fiber: int) -> float:
    """If mass_le is the fraction of ball points in fibers <= threshold,
    then #fibers >= mass_le*ball/threshold + (1-mass_le)*ball/max_fiber.
    (Reported masses are rounded to 2 decimals; diagnostic only.)
    """
    tail = max(0.0, 1.0 - mass_le)
    return (mass_le * ball) / threshold + (tail * ball) / max_fiber


def main() -> None:
    d4 = load(D4_PATH)
    bc = load(BC_PATH)

    rows = d4["rows"]
    fd = {entry["R"]: entry for entry in d4["fiber_distribution"]}

    inverse_identity = []
    for row in rows:
        R = int(row["R"])
        ball = int(row["ball"])
        inv = int(row["invariants"])
        max_fiber = int(row["max_fiber"])
        entry = {
            "R": R,
            "ball": ball,
            "exact_invariants": inv,
            "max_fiber": max_fiber,
            "inverse_expectation_E_1_over_F": inv / ball,
            "invariant_count_fraction": inv / ball,
            "log_invariants_per_R": math.log(inv) / R if R else None,
            "exact_invariants_over_max_fiber_ratio": inv / (ball / max_fiber),
        }
        frow = fd.get(R, {})
        # Guard against count/rounding slips in the recorded summary.
        mean = frow.get("mean")
        entry["reported_mean_fiber"] = mean
        if mean is not None:
            entry["mean_times_invariants"] = mean * inv
            entry["count_rounding_gap"] = mean * inv - ball
        bounds = {}
        for threshold in (8, 16, 32):
            key = f"mass_le_{threshold}"
            if key in frow:
                mass = float(frow[key])
                bound = cumulative_bound(ball, mass, threshold, max_fiber)
                bounds[str(threshold)] = {
                    "mass_fraction": mass,
                    "lower_bound_invariants": bound,
                    "actual_over_bound": inv / bound if bound else None,
                }
        entry["cumulative_threshold_bounds"] = bounds
        inverse_identity.append(entry)

    # Reported T_R8_threshold_64 diagnostic from routeBC.
    t64 = bc.get("T_R8_threshold_64", {})
    row8 = next(r for r in rows if int(r["R"]) == 8)
    t64_bound = None
    if t64:
        mass = float(t64.get("mass_fraction", t64.get("mass_fraction_le_64", 0.0)))
        # Accept several recorded key spellings defensively.
        if mass == 0.0:
            for k in ("mass", "mass_le_64", "mass_fraction"):
                if k in t64:
                    mass = float(t64[k])
                    break
        t64_bound = cumulative_bound(int(row8["ball"]), mass, 64, int(row8["max_fiber"]))
    t64_diag = {
        "source": t64,
        "recomputed_bound_if_mass_available": t64_bound,
        "actual_invariants": int(row8["invariants"]),
        "actual_over_recomputed_bound": (
            int(row8["invariants"]) / t64_bound if t64_bound else None
        ),
    }

    # Radius-growth diagnostics (only recorded table entries, no extrapolation).
    radius_growth = bc.get("radius_growth", {})
    radius_summary = {}
    for level, table in radius_growth.items():
        exact_ratios = [v.get("exact_ratio") for v in table.values() if v.get("exact_ratio") is not None]
        cycle_ratios = [v.get("cycle_ratio") for v in table.values() if v.get("cycle_ratio") is not None]
        even_2step = {
            key: val for key, val in table.items()
            if int(key.split("->")[0]) % 2 == 0
            and key.endswith("->" + str(int(key.split("->")[0]) + 2))
        }
        radius_summary[str(level)] = {
            "recorded_pairs": len(table),
            "min_exact_ratio": min(exact_ratios) if exact_ratios else None,
            "max_exact_ratio": max(exact_ratios) if exact_ratios else None,
            "min_cycle_ratio": min(cycle_ratios) if cycle_ratios else None,
            "even_start_2step": even_2step,
        }

    # Fixed-R tower growth: exact_invariants at adjacent levels.
    fixed = bc.get("fixed_R_stabilization", {})
    tower = {}
    for Rkey, levels in fixed.items():
        ordered = sorted(levels.items(), key=lambda kv: int(kv[0]))
        steps = []
        for (m, a), (mp, b) in zip(ordered, ordered[1:]):
            if a.get("exact_invariants") and b.get("exact_invariants"):
                steps.append({
                    "from_level": int(m),
                    "to_level": int(mp),
                    "exact_invariant_ratio": b["exact_invariants"] / a["exact_invariants"],
                    "cycle_ratio": (
                        b["cycle_types"] / a["cycle_types"] if a.get("cycle_types") else None
                    ),
                })
        tower[str(Rkey)] = steps

    out = {
        "description": "Route B2 inverse-fiber transfer identity and lifting diagnostics",
        "status_note": (
            "Exact count identities follow from RB10 and exact invariants; cumulative "
            "threshold bounds use rounded mass fractions in the atlas summary and are "
            "diagnostic unless recomputed from unrounded fiber lists."
        ),
        "inverse_fiber_identity_D4": inverse_identity,
        "T_R8_threshold_64_diagnostic": t64_diag,
        "radius_growth_summary": radius_summary,
        "fixed_R_tower_growth": tower,
    }
    OUT_PATH.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
