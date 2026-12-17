#!/usr/bin/env python3
"""Route B8 consolidated audit and rate-matching summary (lightweight)."""
from __future__ import annotations
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text())


def main():
    ext = load("output/routeB8_shell_mechanisms_ext.json")
    cen = load("output/routeB8_centralizer.json")
    b5 = load("output/routeB5_tower_metrics.json")

    checks = {}

    # Extended shell mechanism identities.
    ext_ok = True
    for D in ("2", "3"):
        for sh in ext["depths"][D]["shells"]:
            ext_ok = ext_ok and all(sh["identity_checks"].values())
    checks["extended_shell_mechanism_identities"] = ext_ok

    # Centralizer RB39 bound consistency.
    cen_ok = True
    for D in ("2", "3", "4"):
        for row in cen["towers"][D]["centralizer_rows"]:
            lhs = math.ceil(row["ball_t"] / row["centralizer_count"])
            cen_ok = cen_ok and (lhs == row["RB39_max_fiber_lower_bound"])
    checks["centralizer_RB39_lower_bounds"] = cen_ok

    # Rate-matching diagnostics at R=10 for D=4.
    rate_rows = {}
    for model in ("alternating", "fixed5"):
        rows = {r["R"]: r for r in b5["models"][model]["4"]["rows"]}
        row = rows[10]
        Btop = row["ball"]
        # get ball sizes per quotient level from B5 depths
        Bs = {}
        for j in (1, 2, 3):
            if j == 1:
                Bs[j] = 60  # A5 exact at R10
            else:
                qrows = {r["R"]: r for r in
                         b5["models"][model][str(j)]["rows"]}
                Bs[j] = qrows[10]["ball"]
        rate_rows[model] = {}
        for j in (1, 2, 3):
            Nact = row["levels"][str(j)]["N_point_composite"]
            rate_rows[model][str(j)] = dict(
                ball_bottom=Bs[j],
                log_ball_top_over_10=math.log(Btop) / 10,
                log_ball_bottom_over_10=math.log(Bs[j]) / 10,
                word_growth_rate_gap=(math.log(Btop) - math.log(Bs[j])) / 10,
                N_glob_actual=Nact,
                ball_ratio_lower_bound=math.ceil(Btop / Bs[j]),
            )
    # Deep j=3 must have equal ball sizes and N=1 (injective projection).
    checks["deep_j3_balls_equal"] = all(
        rate_rows[m]["3"]["N_glob_actual"] == 1 and
        rate_rows[m]["3"]["word_growth_rate_gap"] == 0.0
        for m in ("alternating", "fixed5")
    )
    # j=2 word-rate gaps tiny (<0.05), j=1 large (~0.7).
    checks["j2_rate_matches_j1_mismatches"] = all(
        abs(rate_rows[m]["2"]["word_growth_rate_gap"]) < 0.05
        and rate_rows[m]["1"]["word_growth_rate_gap"] > 0.5
        for m in ("alternating", "fixed5")
    )

    out = dict(
        source="routeB8_audit",
        all_checks_ok=all(checks.values()),
        checks=checks,
        extended_shell_W3_R8_10=ext["depths"]["3"]["shells"][-1],
        centralizer_lower_bounds={
            D: cen["towers"][D]["centralizer_rows"] for D in ("2", "3", "4")
        },
        rate_matching_R10=rate_rows,
    )
    p = ROOT / "output/routeB8_audit.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
    if not out["all_checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
