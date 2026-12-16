#!/usr/bin/env python3
"""Step 0 documentation: atlas discovery, schema dump, schema-fit counts."""
import hashlib
import json
import os
import sqlite3
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
BACKUP = os.path.join(ROOT, "atlas_backup", "atlas.sqlite")
# For deterministic Step 0 docs on reruns, read the preserved original backup
# if it exists; otherwise the unmodified main atlas.
SRC = BACKUP if os.path.exists(BACKUP) else MAIN
DBS = [
    ("results/atlas/atlas.sqlite", "main group atlas (schema 2): presentations, levels, growth, five-site layer"),
    ("results/atlas/information/data/atlas_extended.sqlite", "information-layer derivative atlas (604 presentations + auxiliary tables)"),
    ("results/atlas/information/data/atlas_info.sqlite", "earlier information-layer build (604 presentations; subset of extended)"),
    ("results/atlas/information/data/atlas_extended.sqlite.bak_20261212", "old backup (not used)"),
    ("results/atlas/information/data/atlas_extended.sqlite.bak_overnight_20261212", "old backup (not used)"),
    ("results/atlas/information/data/sweep.sqlite", "sweep working DB (not the group atlas)"),
    ("results/atlas/information/data/q_pass.sqlite", "q-pass working DB (not the group atlas)"),
]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)
    now = datetime.now(timezone.utc).isoformat()
    # discovery doc
    lines = [
        "# Atlas discovery (Step 0)",
        "",
        "- Working directory: `%s`" % ROOT,
        "- Discovery timestamp (UTC): `%s`" % now,
        "- Selected primary atlas database: `results/atlas/atlas.sqlite`",
        "- Format: SQLite 3 database (tables + 27 views).",
        "",
        "## Databases and data files found",
        "",
        "| path | exists | size (bytes) | sha256 | role |",
        "|---|---:|---:|---|---|",
    ]
    for rel, role in DBS:
        p = os.path.join(ROOT, rel)
        if os.path.exists(p):
            lines.append("| `%s` | yes | %d | `%s` | %s |" % (rel, os.path.getsize(p), sha256(p), role))
        else:
            lines.append("| `%s` | no | - | - | %s |" % (rel, role))
    lines += [
        "",
        "## Why `results/atlas/atlas.sqlite` is the primary atlas",
        "",
        "- It is the atlas built by `results/atlas/atlas_db.py` from the curated "
        "presentation JSON sources (`atlas_v0.json`, `family_sweep.json`, "
        "`automata3_sweep.json`, `classpoor_towers.json`, `automata2t_sweep.json`, "
        "`automata4b_enriched.json`, `automata_3_3_enriched.json`, plus the later "
        "`alt_A7A6A5` row).",
        "- It carries 605 `presentation` rows (the largest and most recent build; "
        "extended/info DBs carry 604 of the same rows), 2,593 `level` rows and "
        "604 `growth` rows.",
        "- `results/atlas/information/data/atlas_extended.sqlite` is a derivative "
        "information-layer DB with the same 604 presentation rows plus analytic "
        "tables; it is used as supplemental notes/metadata only, not modified.",
        "",
        "## JSON / source data inspected for datum extraction",
        "",
        "- `results/atlas/automata3_sweep.json` (42 representatives, explicit `trans`/`outs`)",
        "- `results/atlas/automata4b_enriched.json` (25 representatives, explicit `trans`/`outs`)",
        "- `results/atlas/automata_3_3_enriched.json` (43 representatives, explicit `trans`/`outs`)",
        "- `results/atlas/automata2t_sweep.json` (34 representatives, explicit `trans`/`outs`)",
        "- `results/searches/cloud_selection/champion_m3.json` and `champion_m4.json` "
        "(explicit 8-state and 16-state Mealy transducers)",
        "- `results/atlas/atlas_run.py` (named FR constructors and champion setup) and "
        "`results/atlas/family_sweep.py` (generalized Grigorchuk word naming)",
        "- `results/atlas/classpoor_towers.py` (iterated wreath-product tower recipe for `tw_*`)",
        "- `results/atlas/alt_growing_exact_classes.py` (alternating tower W_3 record)",
        "",
        "## Notes / documentation files read",
        "",
        "- `README.md`, `results/atlas/README.md` (1,793 lines; full atlas protocol and schema),",
        "- `results/atlas/information/README.md` and `notes/*.md` (THEORY_NOTES, PLAN, "
        "AXIS_AUDIT_2026-12-12, THEORY_MAP_DRAFT, PROPERTY_MAP, SOLVER_CHECK, "
        "INFINITE_GROUP_MAP, ORDER32_PROFILE_SCAN),",
        "- `results/atlas/information/data/*.md` (99 notes, notably STRUCTURAL_LEDGER, "
        "COMPLEXITY, STRATIFIED_SAMPLE, FAMILY_LANDSCAPE, CAMPAIGN_REPORT, "
        "INFINITE_CONSTRUCTIONS, FINITE_PRESENTATION_PROBE, EXPANSION_NOTES, CACHE),",
        "- `results/atlas/ATLAS_SYNTHESIS.md`, `GENERAL_PATH.md`, `GENERAL_PLAN.md`,",
        "- `results/literature_survey.md`, `results/logbook.md`, `results/README.md`,",
        "- SQLite `meta` table (61 key/value notes in the main atlas) and the "
        "extended DB metadata/structural tables.",
        "",
        "## Outputs added for this task (additions only)",
        "",
        "- `data/`, `scripts/`, `output/`, `docs/` created at the working-directory root.",
        "- Original database backed up to `atlas_backup/atlas.sqlite` before any write; "
        "new tables and notes are recorded in `docs/atlas_writeback.md`.",
    ]
    with open(os.path.join(ROOT, "docs", "atlas_discovery.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    # schema doc
    con = sqlite3.connect(SRC)
    tables = [r[0] for r in con.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
    views = [r[0] for r in con.execute(
        "SELECT name FROM sqlite_master WHERE type='view' ORDER BY name")]
    out = [
        "# Atlas schema (Step 0)",
        "",
        "Primary database: `results/atlas/atlas.sqlite`",
        "sha256: `%s`" % sha256(SRC),
        "",
        "## Tables, columns, types, keys, row counts",
        "",
    ]
    schema_json = {}
    for t in tables:
        cols = list(con.execute('PRAGMA table_info("%s")' % t))
        n = con.execute('SELECT COUNT(*) FROM "%s"' % t).fetchone()[0]
        schema_json[t] = {"rows": n, "columns": [{"name": c[1], "type": c[2], "notnull": bool(c[3]),
                                                  "pk": c[5]} for c in cols]}
        out += ["### `%s` (%d rows)" % (t, n), "",
                "| column | type | notnull | pk |", "|---|---|---:|---:|"]
        for c in cols:
            out.append("| `%s` | %s | %d | %d |" % (c[1], c[2], c[3], c[5]))
        out.append("")
    out += ["## Views (%d)" % len(views), "",
            ", ".join("`%s`" % v for v in views), "",
            "## Row-count summary", "",
            "| table | rows |", "|---|---:|"]
    for t in tables:
        out.append("| `%s` | %d |" % (t, schema_json[t]["rows"]))
    out += ["",
            "## Notes on the schema",
            "",
            "- `presentation` is the record table: 605 rows; `family`, `params`, "
            "`source`, `horizon`, `n_levels`, `degree` are the recipe metadata. "
            "There is no explicit `state_set`, `recursion`, `structural_type`, "
            "`branch_subgroup`, or `word_problem_level` column.",
            "- `level` has 2,593 rows for 605 presentations (levels 1..6; 1 row for "
            "`alt_A7A6A5` at n=3 with status `BALLONLY`). `order_text` stores the "
            "order as decimal text; `prime`/`exponent` are populated when the order "
            "is a prime power (2,306 rows) and NULL otherwise (287 rows).",
            "- `growth` has 604 rows (one presentation, `alt_A7A6A5`, id 605, has no "
            "growth row). `finite`, `metabelian`, `heuristic_label`, `excluded_reason` "
            "are atlas-derived fields.",
            "- `presentation_class` stores `site` (242 classes) and `symmetry` (294 "
            "classes) partitions of the 604 presentations that have class rows "
            "(the 605th `alt_A7A6A5` has no class row).",
            "- `relation` has 5 `alias` and 305 `letter_symmetry` construction relations.",
            "- `meta` has 61 key/value free-text notes; `info` notes and markdown files "
            "provide the structural/branch statements used for evidence-only labels."]
    with open(os.path.join(ROOT, "docs", "atlas_schema.md"), "w") as fh:
        fh.write("\n".join(out) + "\n")
    with open(os.path.join(ROOT, "data", "atlas_schema.json"), "w") as fh:
        json.dump(schema_json, fh, indent=1)

    # Step 0 summary counts (schema fit)
    with open(os.path.join(ROOT, "data", "extracted_datum.json")) as fh:
        dat = json.load(fh)
    nonauto = [r for r in dat["records"] if r["datum_kind"] != "finite_state_automaton"]
    step0 = {
        "generated_at": now,
        "primary_db": "results/atlas/atlas.sqlite",
        "primary_db_sha256": sha256(SRC),
        "record_count": con.execute("SELECT COUNT(*) FROM presentation").fetchone()[0],
        "field_count_presentation_table": len(list(con.execute("PRAGMA table_info(presentation)"))),
        "table_count": len(tables),
        "view_count": len(views),
        "required_output_columns": 18,
        "directly_available_columns": ["group_id", "name", "order_or_growth"],
        "derived_columns": [
            "k1", "k1_norm", "k2_theta0", "k2_theta05", "k2_theta1",
            "k3_level", "k3", "regular_branch", "contracting",
            "structural_label", "level_n", "notes",
        ],
        "missing_or_partial_columns": [
            "branch_depth (MISSING: branch subgroup K not stored in atlas; set null)",
            "extension_index (MISSING: branch subgroup K not stored in atlas; set null)",
            "self_replicating (MISSING: no atlas metadata; set null)",
            "structural_label (MISSING as schema column; derived from atlas evidence-only flags/notes; unknown -> other with AMBIGUOUS provenance)",
            "regular_branch/contracting (partial: derived only for named groups documented in notes; else null)",
        ],
        "conflicts_ambiguities_from_notes": [
            "Atlas has no per-record structural type; only structural_ledger for 5 named groups and growth finite/metabelian flags.",
            "Branch subgroup K is not stored in the atlas; branch depth/extension index and self-replicating boolean cannot be computed (null, do not guess).",
            "State set/recursion is not a column: reconstructed from family/params via JSON sweep representatives, FR named constructors, FR.GrigorchukGroups word construction, and champion JSON transducers.",
            "k1 definition for finite quotient factors M_i/M_{i+1}: 'length of shortest presentation' is not metric-specified; operationalized as minimal generator number per user decision; GAP MinimalGeneratingSet used for verification.",
            "Arbitrary maximal subgroup chains can contain non-normal steps, where M_i/M_{i+1} is not a quotient group; normal maximal chains used for numeric k2, arbitrary chains recorded in data/gap_maximal_chains.json.",
            "The 605th presentation alt_A7A6A5 has no growth row and only one BALLONLY level row (order only).",
            "Presentation records include explicit alias/letter-symmetry duplicates; all 605 rows are processed per user decision.",
        ],
        "non_automaton_records_count": len(nonauto),
        "non_automaton_record_ids": [r["presentation_id"] for r in nonauto],
        "non_automaton_by_family": {
            "wreath_tower": dat["summary"]["by_family"].get("wreath_tower", 0),
            "alternating_tower": dat["summary"]["by_family"].get("alternating_tower", 0),
        },
        "automaton_datum_records": dat["summary"]["finite_state_automaton_records"],
        "datum_encoding": {
            "automata3/automata3t/automata2t/automata4b": "explicit Mealy trans/outs JSON representatives; k1 = n states",
            "champion": "explicit Mealy transducer JSON; 8/16 states",
            "generalized_grigorchuk": "FR.GrigorchukGroups(word over {1,2,3}); 4-generator state recursion",
            "named_fr": "FR BasilicaGroup/HanoiGroup(3)/GuptaSidkiGroups(3)/FabrykowskiGuptaGroups(3); 2/3/2/2 generators",
            "non_automaton": "wreath_tower iterated wreath-product tower recipe; alternating_tower W3 presentation record",
        },
        "core_fields_gate": {
            "group_id": "present",
            "structural_type": "MISSING as column; processed under user-approved evidence-only policy",
            "state_set_and_recursion": "present by reconstruction for 518/605; 87 flagged non-automaton",
            "order_growth": "present for 604/605; id605 unknown (no growth row)",
            "decision": "proceed with documented adaptations (user approved evidence-only labels, min-generator k1(Q), all 605 rows, main atlas.sqlite)",
        },
    }
    with open(os.path.join(ROOT, "data", "step0_summary.json"), "w") as fh:
        json.dump(step0, fh, indent=1)
    print("step0_docs: record_count=%d field_count=%d direct=%d derived=%d missing/partial=%d non_automaton=%d" % (
        step0["record_count"], step0["field_count_presentation_table"],
        len(step0["directly_available_columns"]), len(step0["derived_columns"]),
        len(step0["missing_or_partial_columns"]), len(nonauto)))


if __name__ == "__main__":
    main()
