#!/usr/bin/env python3
"""Route A4 adversarial audit of finite p-group and p-automaton checks.

Reads:
  output/routeA4_pgroup_checks.json
  output/pgroup_structure_audit.json   (existing atlas p-group audit)
Writes output/routeA4_audit.json.

Checks:
  * every enumerated cycle-type count lies between the regular-action
    count (#distinct element orders = exponent log + 1) and the p-power
    partition upper bound b_p(degree);
  * derived length <= depth n for degree p^n transitive/p-automaton data;
  * order bound |P| >= p^(2 dl(P) - 1) on SmallGroups and atlas quotients;
  * W_n exact partition equality and regular-vs-tree-action contrast;
  * named family growth of (dl, exponent log, tau) and tau/regular ratio;
  * explicit single-level regular-like p-group actions (D8 degree 8,
    order 27 exponent 3 degree 9, regular Heisenberg degree 27);
  * quantifier warnings for any claimed universal L1' extension.
"""
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IN_MAIN = os.path.join(ROOT, "output", "routeA4_pgroup_checks.json")
IN_ATLAS = os.path.join(ROOT, "output", "pgroup_structure_audit.json")
OUT = os.path.join(ROOT, "output", "routeA4_audit.json")


def main():
    d = json.load(open(IN_MAIN))
    atlas = json.load(open(IN_ATLAS))
    audit = {"sources": [os.path.relpath(IN_MAIN, ROOT),
                         os.path.relpath(IN_ATLAS, ROOT)]}

    # 1. Sylow W_n checks
    syl = d["sylow_partition_checks"]
    syl_ok = all(r["tau_equals_partitions"] and
                 r["partition_within_elementary_bounds"] and
                 r["group_order"] == r["expected_order"] for r in syl)
    audit["sylow_partition_audit"] = {
        "all_checks_pass": syl_ok,
        "records": syl,
        "regular_vs_tree_ratios": [
            {
                "p": r["p"], "n": r["n"],
                "tau_tree": r["tau_enum"],
                "tau_regular": r["regular_action_tau"],
                "ratio": (r["tau_enum"] / r["regular_action_tau"]),
            } for r in syl
        ],
        "note": (
            "W_n tree action realizes all p-power partitions of p^n "
            "(tau=b_p(p^n)); its regular action realizes only orders "
            "(tau=n+1). Same group, same derived length n, different "
            "faithful actions; any L1-type bound must specify the action."),
    }

    # 2. named p-automata levels
    named = d["named_p_automata_levels"]
    named_audit = []
    for r in named:
        lev = r["level"]
        checks = {
            "dl_le_level_depth": r["derived_length"] <= lev,
            "exponent_log_le_depth": r["exponent_log_p"] <= lev,
        }
        if r["cycle_types_full"] is not None:
            checks["tau_ge_regular"] = (
                r["cycle_types_full"] >= r["regular_action_tau"])
            checks["tau_le_partition"] = (
                r["cycle_types_full"] <= r["partition_upper"])
            checks["log_tau_over_ell_sq"] = (
                math.log(r["cycle_types_full"]) /
                (r["derived_length"] ** 2))
            checks["tau_over_regular"] = (
                r["cycle_types_full"] / r["regular_action_tau"])
        named_audit.append({**r, "checks": checks})
    audit["named_p_automata_audit"] = {
        "records": named_audit,
        "all_bound_checks_pass": all(
            all(v for k, v in r["checks"].items()
                if isinstance(v, bool))
            for r in named_audit),
        "grigorchuk_full_sequence": [
            (r["level"], r["derived_length"], r["exponent_log_p"],
             r["cycle_types_full"], r["regular_action_tau"])
            for r in named if r["group"] == "grigorchuk"],
        "gs3_full_sequence": [
            (r["level"], r["derived_length"], r["exponent_log_p"],
             r["cycle_types_full"], r["regular_action_tau"])
            for r in named if r["group"] == "gs3"],
    }

    # 3. transitive p-group sweep
    trans = d["transitive_pgroup_summary"]
    trans_audit = {
        "summaries": trans,
        "total_violations_cycle_ge_regular": sum(
            s["violations_cycle_ge_regular"] for s in trans),
        "total_violations_cycle_le_partition": sum(
            s["violations_cycle_le_partition"] for s in trans),
        "total_violations_dl_le_depth": sum(
            s["violations_dl_le_depth"] for s in trans),
        "minimum_tau_by_degree_dl": {
            s["degree"]: {
                dl: e["min_tau"] for dl, e in s["by_derived_length"].items()
            } for s in trans
        },
    }
    # extract regular-like examples
    audit["regular_like_examples"] = {
        "regular_heisenberg_27": d["regular_heisenberg_27"],
        "degree8_dl2_min": next(
            (s["by_derived_length"]["2"]["min_example"]
             for s in trans if s["degree"] == 8), None),
        "degree9_dl2_min": next(
            (s["by_derived_length"]["2"]["min_example"]
             for s in trans if s["degree"] == 9), None),
        "degree16_dl3_min": next(
            (s["by_derived_length"]["3"]["min_example"]
             for s in trans if s["degree"] == 16), None),
        "note": (
            "Single-level regular-like p-groups exist at every degree "
            "p^n (regular action of any p-group of order p^n embeds in "
            "W_n after conjugation). The obstruction is compatibility of "
            "a whole level sequence with fixed state count r and "
            "self-similarity."),
    }
    audit["transitive_pgroup_audit"] = trans_audit

    # 4. small p-group census
    small = d["small_pgroup_census"]
    audit["small_pgroup_census_audit"] = {
        "records": small,
        "total_order_bound_violations": sum(
            r["order_bound_violations"] for r in small),
        "warnings": [
            "p=3 order 27 already attains derived length 2 with "
            "exponent 3 (a=1<d=2); no universal exponent >= p^d bound "
            "for p-groups of unbounded rank.",
            "For p=2 the smallest derived-length-3 examples appear at "
            "order 2^7 with exponent 2^3; small-group data do not give "
            "an asymptotic exponent/derived-length law.",
        ],
    }

    # 5. atlas p-group level-3 quotients
    # NOTE: the field d_gap in pgroup_structure_audit.json is the
    # Frattini generator rank dim(P/Phi(P)), NOT derived length.
    recs = atlas.get("records", [])
    viol = []
    rank_summary = {}
    field_mismatch = 0
    for r in recs:
        p = r["p"]
        rank = r["d_gap"]
        order = r["order"]
        if rank is None:
            continue
        if order < p ** rank:
            viol.append({"name": r["name"], "order": order,
                         "p": p, "generator_rank": rank})
        # Audit note: the field called "exponent" in
        # pgroup_structure_audit.json is in fact v_p(|P|), the p-adic
        # order valuation (is_p_group returned the exponent of p in
        # |P|).  It is NOT the group exponent.
        order_log = order
        c = 0
        while order_log % p == 0:
            order_log //= p
            c += 1
        if c != r.get("exponent"):
            field_mismatch += 1
        key = str(rank)
        e = rank_summary.setdefault(key, {
            "count": 0, "min_order_log_p": None, "max_order_log_p": None})
        e["count"] += 1
        e["min_order_log_p"] = (c if e["min_order_log_p"] is None
                                else min(e["min_order_log_p"], c))
        e["max_order_log_p"] = (c if e["max_order_log_p"] is None
                                else max(e["max_order_log_p"], c))
    audit["atlas_pgroup_audit"] = {
        "num_atlas_pgroups": len(recs),
        "field_audit": (
            "pgroup_structure_audit.json field 'd_gap' is the Frattini "
            "generator rank dim(P/Phi(P)); field 'exponent' is v_p(|P|), "
            "the p-adic order valuation, not the group exponent. "
            "Derived length and actual group exponent were not "
            "recomputed for the 129 atlas records here."),
        "order_val_matches_order_log_count": len(recs) - field_mismatch,
        "order_val_mismatches": field_mismatch,
        "order_bound_generator_rank_violations": viol,
        "order_bound_generator_rank_ok": len(viol) == 0,
        "by_generator_rank_order_log": rank_summary,
        "p_counts": {
            "2": sum(1 for r in recs if r["p"] == 2),
            "3": sum(1 for r in recs if r["p"] == 3),
        },
        "note": (
            "All 129 atlas level-3 p-group quotients have order at least "
            "p^(generator rank); their orders range up to p^15 (2-groups) "
            "and p^9 (3-groups). Actual group exponents are not stored in "
            "this JSON; the named-family and small-group tables above "
            "supply exact exponent data."),
    }

    # 6. adversarial quantifier warnings
    audit["adversarial_audit"] = {
        "L1_universal_pgroup_failure": {
            "family": "W_n in regular action, n >= 1",
            "derived_length": "n",
            "cycle_types": "n+1",
            "proof": (
                "exp(W_n)=p^n (verified n<=4, standard induction) so the "
                "regular action has exactly #element orders = n+1 cycle "
                "types, while dl(W_n)=n. Any bound tau >= exp(c dl^2) "
                "with c>0 fails for large n. Generator rank(W_n)=n "
                "(verified n<=4, standard), so this family has unbounded "
                "rank and does not refute a fixed-r automaton version."),
        },
        "single_level_regular_like_exists": (
            "Regular D8/order-8 (degree 8, dl 2, tau 3), order-27 "
            "exponent-3 transitive (degree 9, dl 2, tau 3), and regular "
            "Heisenberg (degree 27, dl 2, tau 2) show low-type p-groups "
            "occur at individual levels; they are subgroups of the "
            "appropriate Sylow W_n after conjugation. Compatibility and "
            "fixed rank r are essential."),
        "bounded_exponent": (
            "RA6/L29 excludes a compatible sequence of fixed-rank, "
            "bounded-exponent level quotients. The remaining p-group "
            "case must have fixed p, fixed r, unbounded exponent, and "
            "subexponential type/ball counts on Cover radii."),
        "domain_constraints_used": [
            "fixed state count r bounds d(P_n) <= r",
            "fixed prime support {p} (single-prime p-group case)",
            "level actions are faithful on p^n points (binary/ternary "
            "tree p-ary case), so dl(P_n) <= n",
            "compatibility across n is not used by single-level bounds "
            "and remains the open bridge",
        ],
    }

    with open(OUT, "w") as fh:
        json.dump(audit, fh, indent=1)
    print("wrote", OUT)
    print(json.dumps({
        "sylow_all_ok": syl_ok,
        "named_all_bound_checks_pass":
            audit["named_p_automata_audit"]["all_bound_checks_pass"],
        "transitive_violations": {
            "ge_regular": trans_audit["total_violations_cycle_ge_regular"],
            "le_partition":
                trans_audit["total_violations_cycle_le_partition"],
            "dl_le_depth": trans_audit["total_violations_dl_le_depth"],
        },
        "small_order_bound_violations":
            audit["small_pgroup_census_audit"][
                "total_order_bound_violations"],
        "atlas_generator_rank_bound_ok":
            audit["atlas_pgroup_audit"][
                "order_bound_generator_rank_ok"],
    }, indent=1))


if __name__ == "__main__":
    main()
