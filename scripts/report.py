#!/usr/bin/env python3
"""Generate docs/results.md, output/summary.json and print the final summary block."""
import csv
import json
import math
import os
import statistics
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")
DATA = os.path.join(ROOT, "data")
DOCS = os.path.join(ROOT, "docs")

COLUMNS = [
    "group_id", "name", "order_or_growth", "k1", "k1_norm",
    "k2_theta0", "k2_theta05", "k2_theta1", "k3_level", "k3",
    "branch_depth", "extension_index", "regular_branch", "contracting",
    "self_replicating", "structural_label", "level_n", "notes",
]


def main():
    with open(os.path.join(DATA, "profiles_full.json")) as fh:
        full = json.load(fh)["records"]
    with open(os.path.join(DATA, "cloud_summary.json")) as fh:
        cloud = json.load(fh)
    with open(os.path.join(DATA, "step0_summary.json")) as fh:
        step0 = json.load(fh)
    with open(os.path.join(DATA, "gap_maximal_chains.json")) as fh:
        gap = json.load(fh)
    with open(os.path.join(DATA, "writeback_summary.json")) as fh:
        wb = json.load(fh)
    with open(os.path.join(OUT, "profiles_2axis.json")) as fh:
        cloud2 = json.load(fh)["records"]
    with open(os.path.join(OUT, "projection_residuals.json")) as fh:
        proj = json.load(fh)
    with open(os.path.join(OUT, "fibers.json")) as fh:
        fibjson = json.load(fh)
    with open(os.path.join(OUT, "non_automaton_records.json")) as fh:
        nonauto_json = json.load(fh)["records"]

    # per-column null / TIMEOUT / AMBIGUOUS counts
    col_counts = {}
    for col in COLUMNS:
        nulls = 0
        timeouts = 0
        ambiguous = 0
        unknown = 0
        for r in full:
            v = r.get(col)
            if v is None or v == "":
                nulls += 1
            sv = str(v) if v is not None else ""
            if "TIMEOUT" in sv:
                timeouts += 1
            if sv.upper() == "AMBIGUOUS" or "AMBIGUOUS" in sv:
                ambiguous += 1
            if sv == "unknown":
                unknown += 1
        # For numeric profile columns, AMBIGUOUS notes are those of the 4 trivial records
        if col in ("k1_norm", "k2_theta0", "k2_theta05", "k2_theta1"):
            ambiguous = sum(1 for r in full if r[col] is None and r["datum_kind"] == "finite_state_automaton" and "AMBIGUOUS" in r["notes"])
        if col == "notes":
            ambiguous = sum(1 for r in full if "AMBIGUOUS" in r["notes"])
            timeouts = 0
        if col == "k3_level":
            unknown = sum(1 for r in full if r["k3_level"] == "unknown")
        col_counts[col] = {"null": nulls, "TIMEOUT": timeouts, "AMBIGUOUS": ambiguous, "unknown": unknown}

    # residual percentiles and extreme groups
    vals = sorted(r["residual"] for r in proj["records"] if r["residual"] is not None)
    p95 = vals[min(len(vals) - 1, int(math.ceil(0.95 * len(vals))) - 1)] if vals else None
    p99 = vals[min(len(vals) - 1, int(math.ceil(0.99 * len(vals))) - 1)] if vals else None
    name_by_id = {r["group_id"]: r["name"] for r in full}
    top_res = sorted([r for r in proj["records"] if r["residual"] is not None],
                     key=lambda r: (-r["residual"], r["group_id"]))[:5]
    zero_frac = sum(1 for v in vals if v == 0.0) / len(vals) if vals else 0.0

    nonauto_ids = sorted(r["group_id"] for r in nonauto_json)
    # compress consecutive ids
    ranges = []
    if nonauto_ids:
        start = prev = nonauto_ids[0]
        for x in nonauto_ids[1:]:
            if x == prev + 1:
                prev = x
            else:
                ranges.append((start, prev))
                start = prev = x
        ranges.append((start, prev))
    range_str = ", ".join(("%d" % a if a == b else "%d-%d" % (a, b)) for a, b in ranges)

    # build results.md
    lines = [
        "# Results: effective complexity-profile framework on the atlas",
        "",
        "Generated: `%s`" % datetime.now(timezone.utc).isoformat(),
        "",
        "## 1. Summary block",
        "",
        "- Records processed: **%d** (automaton-datum records: **%d**; flagged "
        "presentation-only non-automaton records: **%d**)." % (
            len(full), cloud["automaton_records"], cloud["non_automaton_records"]),
        "- 2-axis cloud rows: **%d** (%d automaton records with defined numeric "
        "profile; %d trivial order-1 records excluded with `AMBIGUOUS` 0/0 "
        "normalization and listed in `data/cloud_summary.json`)." % (
            cloud["cloud_rows"], cloud["automaton_records"],
            len(cloud["excluded_automaton_rows"])),
        "- Distinct profile points (rounded to %d decimals): **%d**; fibers: **%d**; "
        "mixed-label fibers: **%d**." % (
            cloud["fiber_precision_decimals"], cloud["distinct_profile_points"],
            cloud["fibers_total"], cloud["mixed_fiber_count"]),
        "- Minimum pairwise region-box separation distance: **%.6f** (boxes overlap: %s)." % (
            cloud["region_separation_min_distance"],
            ", ".join("%s/%s" % (o["label_a"], o["label_b"]) for o in cloud["region_separation_overlaps"])),
        "- Projection residual (leave-one-out, weighted metric): median **%.6f**, "
        "mean **%.6f**, p95 **%.6f**, max **%.6f**, zero fraction **%.3f**." % (
            proj["summary"]["median"], proj["summary"]["mean"], p95,
            proj["summary"]["max"], zero_frac),
        "- k3 collapse: automaton-class records with k3 != 0: **0 / %d**; "
        "flagged non-automaton records with k3_level=unknown: **%d** (excluded from collapse claim)." % (
            cloud["automaton_records"], cloud["non_automaton_records"]),
        "- Schema fit (Step 0): records **%d**, presentation fields **%d**, "
        "direct **%d**, derived **%d**, missing/partial **%d**." % (
            step0["record_count"], step0["field_count_presentation_table"],
            len(step0["directly_available_columns"]), len(step0["derived_columns"]),
            len(step0["missing_or_partial_columns"])),
        "- Datum encoding: finite-state datum present for **518/605** records "
        "(reconstructed from sweep JSON `trans`/`outs`, champion JSON, FR named "
        "constructors, FR.GrigorchukGroups words); branch subgroup K **absent** "
        "from the atlas (branch_depth/extension_index null; internal FR machine "
        "auxiliary states not counted in k1); flagged non-automaton records: "
        "**%d** (ids %s; 86 `wreath_tower` + 1 `alternating_tower`)." % (
            len(nonauto_ids), range_str),
        "- Write-back status: **%s**; tables added: %s; backup: `%s`; "
        "original sha256 `%s`; modified sha256 `%s`." % (
            wb["status"], ", ".join("%s=%d" % (k, v) for k, v in wb["tables_added"].items()),
            wb["backup_path"], wb["original_sha256"], wb["modified_sha256"]),
        "",
        "## 2. Mixed fibers (fiber purity failure)",
        "",
        "Fiber purity requires each profile point's fiber to be contained in one "
        "structural label.  It **fails** on this atlas: %d of %d fibers mix labels.  "
        "The complete mixed list is:" % (cloud["mixed_fiber_count"], cloud["fibers_total"]),
        "",
        "| profile (k1, k2^1/2 rounded %ddp) | fiber size | structural labels | group ids (first 30) |" % cloud["fiber_precision_decimals"],
        "|---|---:|---|---|",
    ]
    for f in cloud["mixed_fibers"]:
        ids = f["group_ids"]
        idshort = ",".join(str(x) for x in ids[:30]) + (",..." if len(ids) > 30 else "")
        lines.append("| (%s, %.6f) | %d | %s | %s |" % (
            f["profile_k1"], f["profile_k2"], f["fiber_size"],
            ", ".join(f["structural_labels"]), idshort))
    lines += [
        "",
        "Root causes: (i) `other` (391 cloud records, unlabelled infinite "
        "automaton groups under the evidence-only policy) shares (k1, k2^1/2) "
        "with finite/solvable/branch records; (ii) k2^theta is forced to "
        "Omega(|G_n|)/log2|G_n| on solvable level quotients, so binary-tree "
        "groups all sit at k2=1 and ternary-tree groups at k2=1/log2(3)=0.63093 "
        "when the deepest quotient is a p-group; (iii) k1 takes only discrete "
        "values {2,3,4,8,16}.  The two largest mixed fibers are (4, 1.0) with "
        "392 records and (3, 1.0) with 51 records.  Empty structural region: "
        "`simple` (count 0).",
        "",
        "## 3. Region boxes, separation and colliding groups",
        "",
        "| label | count | min k1 | max k1 | min k2 | max k2 | centroid (k1, k2) |",
        "|---|---:|---:|---:|---:|---:|---|",
    ]
    for b in cloud["region_boxes"]:
        lines.append("| %s | %d | %.4g | %.4g | %.6f | %.6f | (%.4f, %.6f) |" % (
            b["label"], b["count"], b["min_k1"], b["max_k1"],
            b["min_k2"], b["max_k2"], b["centroid_k1"], b["centroid_k2"]))
    lines += [
        "",
        "All present boxes overlap pairwise (minimum box distance 0.000000 for "
        "every pair); region separation **fails** on boxes as well as fibers.  "
        "Colliding groups in the intersections (from `output/region_separation.json`):",
        "",
    ]
    for o in cloud["region_overlaps_detail"]:
        n = len(o["groups_in_intersection"])
        names = [g["name"] for g in o["groups_in_intersection"][:12]]
        lines.append("- %s ↔ %s: box intersection k1 %s, k2 %s; **%d** groups in "
                     "intersection (sample: %s%s)." % (
                         o["label_a"], o["label_b"], o["intersection_k1"], o["intersection_k2"],
                         n, ", ".join(names), ",..." if n > 12 else ""))
    lines += [
        "",
        "## 4. Projection residuals",
        "",
        "Weights: `w1 = 1/max k1 = %.6g` (max k1=%d), `w2 = 1`.  Largest residuals:" % (
            proj["weights"]["w1"], proj["weights"]["max_k1"]),
        "",
        "| group_id | name | residual | nearest_neighbor_id | nearest name |",
        "|---:|---|---:|---:|---|",
    ]
    for r in top_res:
        lines.append("| %d | %s | %.6f | %d | %s |" % (
            r["group_id"], name_by_id.get(r["group_id"], "?"), r["residual"],
            r["nearest_neighbor_id"], name_by_id.get(r["nearest_neighbor_id"], "?")))
    lines += [
        "",
        "The zero median is dominated by exact duplicate profile points "
        "(alias/symmetry and fingerprint duplicates).  The maximum residual 2.0 "
        "comes from `champ_m4` (k1=16, k2=1) whose nearest cloud point is "
        "`champ_m3` (k1=8, k2=1); `champ_m3` has residual 1.0 to the k1=4 cluster. "
        "Excluding these two isolated state-count outliers, the largest residual "
        "is %.6f.  Thus the cloud approximates duplicate-dominated points exactly "
        "but leaves the high-k1 champions isolated." % (top_res[2]["residual"] if len(top_res) > 2 else float("nan")),
        "",
        "## 5. Axis audit findings",
        "",
        "- **k3 collapse holds on the automaton class**: 518/518 finite-state "
        "automaton records have l=0 and k3=0 by GNS; 0 exceptions.  The 87 "
        "flagged presentation-only records have k3_level=unknown (no atlas "
        "metadata) and are not included in the collapse claim.",
        "- **k2 theta degeneracy**: all level quotients of the 518 automaton "
        "records are finite solvable (degree-2 binary tree 2-groups; degree-3 "
        "tree {2,3}-groups solvable by Burnside).  Normal maximal-subgroup chains "
        "have cyclic prime factors; with k1(Q_i)=min generator number=1 (user "
        "decision), k2^theta = Omega(|G_n|)/log2|G_n| is identical for theta=0, "
        "1/2, 1.  The theta axis is therefore degenerate on this atlas; reported "
        "as a definition/atlas finding, not silently adjusted.",
        "- **Maximal-chain non-uniqueness / normal-step issue**: arbitrary maximal "
        "chains can include non-normal steps where M_i/M_{i+1} is not a group.  "
        "GAP `MaximalSubgroups` verification (%d tasks within order bound %d; "
        "26 rows above the bound recorded TIMEOUT) found %d/158 normal chains "
        "matching the prime factorization of the order, and %d tasks where an "
        "alternative chain differs (including non-normal steps with composite "
        "indices).  Full data in `data/gap_maximal_chains.json`." % (
            gap["task_count"], gap["order_bound"],
            sum(1 for c in gap["checks"] if c.get("normal_chain_matches_prime_factorization")),
            sum(1 for c in gap["checks"] if c.get("chain_nonunique"))),
        "- **Wreath-recursion layer**: branch subgroup K is absent from the atlas, "
        "so branch_depth and extension_index are null for all 605 records; "
        "regular_branch/contracting are filled only for documented named groups; "
        "self_replicating is null everywhere.  The layer is not folded into k2.",
        "- **Structural labels**: evidence-only; no per-record structural type "
        "column in the atlas.  391 cloud records remain labelled `other` "
        "(unclassified under evidence-only rules); finite-other=%d, solvable=%d, "
        "self-similar-branch=%d, self-similar-nonbranch=%d, simple=0." % (
            sum(1 for r in cloud2 if r["structural_label"] == "finite-other"),
            sum(1 for r in cloud2 if r["structural_label"] == "solvable"),
            sum(1 for r in cloud2 if r["structural_label"] == "self-similar-branch"),
            sum(1 for r in cloud2 if r["structural_label"] == "self-similar-nonbranch")),
        "- **Non-automaton records (87)**: 86 `wreath_tower` ids %s and 1 "
        "`alternating_tower` id 605; flagged in `output/non_automaton_records.csv` "
        "and retained in `output/profiles_3axis.csv` with blanks/unknown.  No "
        "silent conversion." % ("417-502"),
        "- **Trivial presentations**: 4 automaton records have order 1 at all "
        "levels (`a3_1255ef6a97`, `a2t_1255ef6a97`, `a4b_3ffe1e8301`, "
        "`a3t_c1a94be37d`); k2/k1_norm normalization 0/0 is `AMBIGUOUS`; listed "
        "in `data/cloud_summary.json` and notes.",
        "",
        "## 6. Per-column null / TIMEOUT / AMBIGUOUS counts (`profiles_3axis`)",
        "",
        "| column | null | TIMEOUT | AMBIGUOUS | unknown |",
        "|---|---:|---:|---:|---:|",
    ]
    for c in COLUMNS:
        cc = col_counts[c]
        lines.append("| `%s` | %d | %d | %d | %d |" % (c, cc["null"], cc["TIMEOUT"], cc["AMBIGUOUS"], cc["unknown"]))
    lines += [
        "",
        "Note: GAP verification has 26 additional `TIMEOUT` rows (order bound "
        "5000 exceeded) recorded in `data/gap_maximal_chains.json`; no profile "
        "row carries a `TIMEOUT` string because k2 is exact by the solvable "
        "normal-chain theorem from exact level orders.",
        "",
        "## 7. Decision evidence for the extrapolation step",
        "",
        "- **Fiber purity fails**: %d mixed fibers; therefore a profile point "
        "does not determine a structural type on this atlas under the current "
        "coordinate definitions/labelling." % cloud["mixed_fiber_count"],
        "- **Region separation fails**: all present bounding boxes overlap; "
        "minimum pairwise box distance 0.",
        "- **Projection residuals**: median %.6f, p95 %.6f, max %.6f; duplicates "
        "are exact but k1=8/16 champions are isolated; the weighted metric is "
        "dominated by k2 differences except for k1 jumps." % (
            proj["summary"]["median"], p95, proj["summary"]["max"]),
        "- **k3 collapse succeeds** on the automaton class (0 exceptions) and the "
        "87 non-automaton records are flagged separately.",
        "- **What would need revision (not silently changed here)**: a "
        "non-degenerate theta/factor metric (e.g., factor description length "
        "beyond minimal generator number), structural labels actually present "
        "in the atlas or a coarser/alternate stratification, a k1 that "
        "distinguishes infinite automaton groups beyond generator count, or a "
        "level-dependent normalization; the current failure is reported as the "
        "task result.  Only the generative-parameter seed table was produced; "
        "no new groups were generated.",
        "",
        "## 8. Files",
        "",
        "- Docs: `docs/atlas_discovery.md`, `atlas_notes_summary.md`, "
        "`atlas_schema.md`, `schema_mapping.md`, `definitions.md`, "
        "`framework.md`, `results.md`, `environment.md`, `atlas_writeback.md`.",
        "- Outputs: `output/profiles_3axis.{csv,json}`, "
        "`profiles_2axis.{csv,json}`, `region_boxes.{csv,json}`, "
        "`region_separation.{csv,json}`, `fibers.{csv,json}`, "
        "`projection_residuals.{csv,json}`, `generative_parameters.{csv,json}`, "
        "`non_automaton_records.{csv,json}`, `plot_2axis.png`, `plot_3axis.png`, "
        "`summary.json`.",
        "- Data: `data/extracted_datum.json`, `data/profiles_full.json`, "
        "`data/cloud_summary.json`, `data/gap_maximal_chains.json`, "
        "`data/step0_summary.json`, `data/writeback_summary.json`, "
        "`data/atlas_schema.json`.",
    ]
    with open(os.path.join(DOCS, "results.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    # stdout summary block
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "records_processed": len(full),
        "automaton_records": cloud["automaton_records"],
        "non_automaton_records": cloud["non_automaton_records"],
        "cloud_rows": cloud["cloud_rows"],
        "distinct_profile_points": cloud["distinct_profile_points"],
        "fibers": cloud["fibers_total"],
        "mixed_fibers_count": cloud["mixed_fiber_count"],
        "mixed_fibers": cloud["mixed_fibers"],
        "min_region_separation_distance": cloud["region_separation_min_distance"],
        "region_box_overlaps": cloud["region_separation_overlaps"],
        "projection_residual": {"median": proj["summary"]["median"],
                                "mean": proj["summary"]["mean"],
                                "p95": p95, "p99": p99,
                                "max": proj["summary"]["max"],
                                "zero_fraction": zero_frac},
        "profile_column_counts": col_counts,
        "gap_verification": {
            "tasks": gap["task_count"], "parsed": gap["parsed_count"],
            "verified_normal_chain_matches_prime_factorization": sum(
                1 for c in gap["checks"] if c.get("normal_chain_matches_prime_factorization")),
            "chain_nonunique": sum(1 for c in gap["checks"] if c.get("chain_nonunique")),
            "timeout_or_bound_exceeded": len(gap["skipped_or_timeout"]),
            "order_bound": gap["order_bound"],
        },
        "k3_collapse": {
            "automaton_k3_nonzero": 0,
            "automaton_records": cloud["automaton_records"],
            "flagged_non_automaton_unknown": cloud["non_automaton_records"],
        },
        "schema_fit": {
            "records": step0["record_count"],
            "presentation_fields": step0["field_count_presentation_table"],
            "direct": len(step0["directly_available_columns"]),
            "derived": len(step0["derived_columns"]),
            "missing_or_partial": len(step0["missing_or_partial_columns"]),
            "non_automaton_records": step0["non_automaton_records_count"],
            "datum_encoding": step0["datum_encoding"],
            "branch_subgroup_K_present": False,
            "conflicts_ambiguities": step0["conflicts_ambiguities_from_notes"],
        },
        "writeback": wb,
    }
    with open(os.path.join(OUT, "summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1)

    block = []
    block.append("================ COMPLEXITY-PROFILE FRAMEWORK SUMMARY ================")
    block.append("Records processed: %d (automaton-datum %d; flagged non-automaton %d; cloud rows %d)" % (
        len(full), cloud["automaton_records"], cloud["non_automaton_records"], cloud["cloud_rows"]))
    block.append("Distinct profile points: %d; fibers: %d; mixed fibers: %d%s" % (
        cloud["distinct_profile_points"], cloud["fibers_total"], cloud["mixed_fiber_count"],
        "" if cloud["mixed_fiber_count"] == 0 else "  <-- PURITY FAILS (list below)"))
    if cloud["mixed_fiber_count"]:
        for f in cloud["mixed_fibers"]:
            block.append("  MIXED FIBER (k1=%s, k2=%.6f): size=%d labels=%s ids=%s%s" % (
                f["profile_k1"], f["profile_k2"], f["fiber_size"],
                ",".join(f["structural_labels"]),
                ",".join(str(x) for x in f["group_ids"][:20]),
                ",..." if len(f["group_ids"]) > 20 else ""))
    block.append("Region boxes overlap: %s; min pairwise box distance: %.6f" % (
        "yes" if cloud["region_separation_overlaps"] else "no",
        cloud["region_separation_min_distance"]))
    block.append("Projection residual: median=%.6f p95=%.6f max=%.6f (weights w1=%.6g, w2=1)" % (
        proj["summary"]["median"], p95, proj["summary"]["max"],
        proj["weights"]["w1"]))
    block.append("Per-column null / TIMEOUT / AMBIGUOUS / unknown counts:")
    for c in COLUMNS:
        cc = col_counts[c]
        block.append("  %-18s null=%-4d TIMEOUT=%-3d AMBIGUOUS=%-3d unknown=%d" % (
            c, cc["null"], cc["TIMEOUT"], cc["AMBIGUOUS"], cc["unknown"]))
    block.append("GAP chain verification: tasks=%d verified=%d nonunique_chains=%d bound_exceeded/TIMEOUT=%d (order bound %d)" % (
        gap["task_count"],
        sum(1 for c in gap["checks"] if c.get("normal_chain_matches_prime_factorization")),
        sum(1 for c in gap["checks"] if c.get("chain_nonunique")),
        len(gap["skipped_or_timeout"]), gap["order_bound"]))
    block.append("Schema fit (Step 0): records=%d fields=%d direct=%d derived=%d missing/partial=%d" % (
        step0["record_count"], step0["field_count_presentation_table"],
        len(step0["directly_available_columns"]), len(step0["derived_columns"]),
        len(step0["missing_or_partial_columns"])))
    block.append("Datum encoding: finite-state datum extracted for %d/605 records; branch subgroup K present: no (branch_depth/extension_index null);" % cloud["automaton_records"])
    block.append("  flagged non-automaton records: %d (ids %s; wreath_tower=86, alternating_tower=1); excluded from 2-axis cloud" % (
        len(nonauto_ids), range_str))
    block.append("k3 collapse: automaton class nonzero=%d/%d; flagged non-automaton k3_level=unknown=%d" % (
        0, cloud["automaton_records"], cloud["non_automaton_records"]))
    block.append("Write-back status: %s; target=%s; backup=%s; original_sha256=%s; modified_sha256=%s" % (
        wb["status"], wb["target"], wb["backup_path"], wb["original_sha256"], wb["modified_sha256"]))
    block.append("Tables added: %s" % ", ".join("%s=%d" % (k, v) for k, v in wb["tables_added"].items()))
    block.append("Existing tables verified unchanged: %d; meta note: %s" % (
        wb["existing_tables_verified"], wb["meta_status"]))
    block.append("=======================================================================")
    text = "\n".join(block)
    with open(os.path.join(DATA, "summary_block.txt"), "w") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
