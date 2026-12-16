#!/usr/bin/env python3
"""Additions-only write-back of v2 tables, pilots, and v2 framework note."""
import hashlib
import json
import os
import sqlite3
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from framework_text_v2 import FRAMEWORK_NOTE_V2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
BACKUP = os.path.join(ROOT, "atlas_backup", "atlas.sqlite")
DOC = os.path.join(ROOT, "docs", "atlas_writeback_v2.md")
SCRIPT_VERSION = "complexity-profile-framework-v2.0"
META_KEY = "framework_notes_complexity_profile_v2"

NEW_TABLES = [
    "complexity_profiles_v2", "profile_fibers_v2", "region_boxes_v2",
    "region_separation_v2", "projection_residuals_v2", "generative_parameters_v2",
    "projection_sensitivity_v2", "extrapolation_pilots", "realization_operator_pilot",
    "region_boxes_extended_v2", "region_separation_extended_v2", "fibers_extended_v2",
    "pilot_generator_verification",
]
SCHEMAS = {
    "complexity_profiles_v2": """
        CREATE TABLE complexity_profiles_v2 (
          group_id INTEGER PRIMARY KEY,
          k1_v2 INTEGER, k1_norm_v2 REAL,
          k2_v2_theta0 REAL, k2_v2_theta05 REAL, k2_v2_theta1 REAL,
          k3_level TEXT, k3 REAL,
          branch_depth INTEGER, extension_index INTEGER,
          regular_branch INTEGER, contracting INTEGER, self_replicating INTEGER,
          structural_label TEXT, level_n INTEGER, notes_v2 TEXT,
          computed_at TEXT, script_version TEXT,
          FOREIGN KEY(group_id) REFERENCES presentation(id)
        )""",
    "profile_fibers_v2": """
        CREATE TABLE profile_fibers_v2 (
          profile_k1 INTEGER, profile_k2 REAL, fiber_size INTEGER,
          group_ids TEXT, mixed_label_flag INTEGER,
          PRIMARY KEY(profile_k1, profile_k2)
        )""",
    "region_boxes_v2": """
        CREATE TABLE region_boxes_v2 (
          label TEXT PRIMARY KEY, min_k1 REAL, max_k1 REAL,
          min_k2 REAL, max_k2 REAL, centroid_k1 REAL, centroid_k2 REAL, count INTEGER
        )""",
    "region_separation_v2": """
        CREATE TABLE region_separation_v2 (
          label_a TEXT, label_b TEXT, min_distance REAL, overlap_flag INTEGER,
          PRIMARY KEY(label_a, label_b)
        )""",
    "projection_residuals_v2": """
        CREATE TABLE projection_residuals_v2 (
          group_id INTEGER PRIMARY KEY, residual REAL,
          nearest_neighbor_id INTEGER, weights_used TEXT
        )""",
    "generative_parameters_v2": """
        CREATE TABLE generative_parameters_v2 (
          region TEXT, parameter_name TEXT, parameter_range TEXT, profile_changes TEXT
        )""",
    "projection_sensitivity_v2": """
        CREATE TABLE projection_sensitivity_v2 (
          variant TEXT PRIMARY KEY, x TEXT, y TEXT, w1 REAL, w2 REAL,
          n INTEGER, median REAL, mean REAL, p95 REAL, max REAL, zero_fraction REAL
        )""",
    "extrapolation_pilots": """
        CREATE TABLE extrapolation_pilots (
          pilot_id TEXT PRIMARY KEY, name TEXT, family TEXT, construction TEXT,
          degree INTEGER, states_k1_v2 INTEGER, order_text TEXT, group_order_log2 REAL,
          k1_v2 INTEGER, k1_norm_v2 REAL,
          k2_v2_theta0 REAL, k2_v2_theta05 REAL, k2_v2_theta1 REAL,
          k3_level TEXT, k3 REAL, structural_label TEXT, level_n INTEGER,
          in_seed_set INTEGER, notes TEXT
        )""",
    "realization_operator_pilot": """
        CREATE TABLE realization_operator_pilot (
          target_k1 INTEGER, target_k2_theta05 REAL, chosen_pilot_id TEXT,
          chosen_group TEXT, datum_construction TEXT, datum_degree INTEGER,
          datum_states INTEGER, actual_k1 INTEGER, actual_k2_theta05 REAL,
          abs_k2_residual REAL, profile_preserved_tol_0_01 INTEGER,
          in_seed_set INTEGER, defined_on_region_grid INTEGER, image_outside_seed INTEGER
        )""",
    "region_boxes_extended_v2": """
        CREATE TABLE region_boxes_extended_v2 (
          label TEXT PRIMARY KEY, min_k1 REAL, max_k1 REAL,
          min_k2 REAL, max_k2 REAL, centroid_k1 REAL, centroid_k2 REAL, count INTEGER
        )""",
    "region_separation_extended_v2": """
        CREATE TABLE region_separation_extended_v2 (
          label_a TEXT, label_b TEXT, min_distance REAL, overlap_flag INTEGER,
          PRIMARY KEY(label_a, label_b)
        )""",
    "fibers_extended_v2": """
        CREATE TABLE fibers_extended_v2 (
          profile_k1 INTEGER, profile_k2 REAL, fiber_size INTEGER,
          group_ids TEXT, mixed_label_flag INTEGER,
          PRIMARY KEY(profile_k1, profile_k2)
        )""",
    "pilot_generator_verification": """
        CREATE TABLE pilot_generator_verification (
          name TEXT PRIMARY KEY, size_gap TEXT, size_expected TEXT,
          mingen_gap INTEGER, k1_expected INTEGER,
          order_ok INTEGER, mingen_ok INTEGER
        )""",
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def tables(con):
    return [r[0] for r in con.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]


def digest(con, t):
    cur = con.execute('SELECT * FROM "%s"' % t)
    cols = [d[0] for d in cur.description]
    rows = sorted(tuple("" if x is None else str(x) for x in r) for r in cur.fetchall())
    h = hashlib.sha256()
    h.update(json.dumps(cols).encode())
    for r in rows:
        h.update(json.dumps(r).encode())
    return h.hexdigest()


def tri(v):
    if v is None:
        return None
    if isinstance(v, str):
        return 1 if v.lower() in ("true", "1", "yes") else 0
    return 1 if v else 0


def main():
    now = datetime.now(timezone.utc).isoformat()
    if not os.path.exists(BACKUP):
        raise RuntimeError("original backup missing at %s" % BACKUP)
    orig_hash = sha256_file(BACKUP)
    pre_hash = sha256_file(DB)

    con_pre = sqlite3.connect(DB)
    pre_tables = tables(con_pre)
    pre_verify_tables = [t for t in pre_tables if t not in NEW_TABLES]
    pre_digests = {t: digest(con_pre, t) for t in pre_verify_tables}
    pre_meta = {k: v for k, v in con_pre.execute("SELECT key, value FROM meta")}
    pre_fn_rows = [tuple(r) for r in con_pre.execute("SELECT * FROM framework_notes ORDER BY id")] if "framework_notes" in pre_tables else []
    con_pre.close()

    with open(os.path.join(ROOT, "data", "profiles_v2_full.json")) as fh:
        profiles = json.load(fh)["records"]
    def load(name):
        with open(os.path.join(ROOT, "output", name)) as fh:
            return json.load(fh)["records"]
    fibers = load("fibers_v2.json")
    boxes = load("region_boxes_v2.json")
    sep = load("region_separation_v2.json")
    resid = load("projection_residuals_v2.json")
    gp = load("generative_parameters_v2.json")
    sens = load("projection_sensitivity_v2.json")
    pilots = load("extrapolation_pilots.json")
    rp = load("realization_operator_pilot.json")
    boxes_ext = load("region_boxes_extended_v2.json")
    sep_ext = load("region_separation_extended_v2.json")
    fib_ext = load("fibers_extended_v2.json")
    with open(os.path.join(ROOT, "data", "pilot_generator_verification.json")) as fh:
        pver = json.load(fh)["rows"]

    con = sqlite3.connect(DB)
    existing_now = tables(con)
    for t in NEW_TABLES:
        if t in existing_now:
            con.execute('DROP TABLE "%s"' % t)
    for t in NEW_TABLES:
        con.execute(SCHEMAS[t])

    for r in profiles:
        con.execute("""INSERT INTO complexity_profiles_v2 VALUES
          (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""", (
            r["group_id"], r["k1_v2"], r["k1_norm_v2"],
            r["k2_v2_theta0"], r["k2_v2_theta05"], r["k2_v2_theta1"],
            str(r["k3_level"]) if r["k3_level"] is not None else None, r["k3"],
            r["branch_depth"], r["extension_index"],
            tri(r["regular_branch"]), tri(r["contracting"]), tri(r["self_replicating"]),
            r["structural_label"], r["level_n"], r["notes_v2"], now, SCRIPT_VERSION))
    for f in fibers:
        con.execute("INSERT INTO profile_fibers_v2 VALUES (?,?,?,?,?)", (
            f["profile_k1"], f["profile_k2"], f["fiber_size"],
            json.dumps(f["group_ids"]), tri(f["mixed_label_flag"])))
    for b in boxes:
        con.execute("INSERT INTO region_boxes_v2 VALUES (?,?,?,?,?,?,?,?)", (
            b["label"], b["min_k1"], b["max_k1"], b["min_k2"], b["max_k2"],
            b["centroid_k1"], b["centroid_k2"], b["count"]))
    for s in sep:
        con.execute("INSERT INTO region_separation_v2 VALUES (?,?,?,?)", (
            s["label_a"], s["label_b"], s["min_distance"], tri(s["overlap_flag"])))
    for r in resid:
        con.execute("INSERT INTO projection_residuals_v2 VALUES (?,?,?,?)", (
            r["group_id"], r["residual"], r["nearest_neighbor_id"], r["weights_used"]))
    for g in gp:
        con.execute("INSERT INTO generative_parameters_v2 VALUES (?,?,?,?)", (
            g["region"], g["parameter_name"], g["parameter_range"], g["profile_changes"]))
    for s in sens:
        con.execute("INSERT INTO projection_sensitivity_v2 VALUES (?,?,?,?,?,?,?,?,?,?,?)", (
            s["variant"], s["x"], s["y"], s["w1"], s["w2"], s["n"],
            s["median"], s["mean"], s["p95"], s["max"], s["zero_fraction"]))
    for p in pilots:
        con.execute("INSERT INTO extrapolation_pilots VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            p["pilot_id"], p["name"], p["family"], p["construction"], p["degree"],
            p["states_k1_v2"], p["order_text"], p["group_order_log2"],
            p["k1_v2"], p["k1_norm_v2"], p["k2_v2_theta0"], p["k2_v2_theta05"],
            p["k2_v2_theta1"], str(p["k3_level"]), p["k3"], p["structural_label"],
            p["level_n"], tri(p["in_seed_set"]), p["notes"]))
    for r in rp:
        con.execute("INSERT INTO realization_operator_pilot VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            r["target_k1"], r["target_k2_theta05"], r["chosen_pilot_id"], r["chosen_group"],
            r["datum_construction"], r["datum_degree"], r["datum_states"],
            r["actual_k1"], r["actual_k2_theta05"], r["abs_k2_residual"],
            tri(r["profile_preserved_tol_0.01"]), tri(r["in_seed_set"]),
            tri(r["defined_on_region_grid"]), tri(r["image_outside_seed"])))
    for b in boxes_ext:
        con.execute("INSERT INTO region_boxes_extended_v2 VALUES (?,?,?,?,?,?,?,?)", (
            b["label"], b["min_k1"], b["max_k1"], b["min_k2"], b["max_k2"],
            b["centroid_k1"], b["centroid_k2"], b["count"]))
    for s in sep_ext:
        con.execute("INSERT INTO region_separation_extended_v2 VALUES (?,?,?,?)", (
            s["label_a"], s["label_b"], s["min_distance"], tri(s["overlap_flag"])))
    for f in fib_ext:
        con.execute("INSERT INTO fibers_extended_v2 VALUES (?,?,?,?,?)", (
            f["profile_k1"], f["profile_k2"], f["fiber_size"],
            json.dumps(f["group_ids"]), tri(f["mixed_label_flag"])))
    for v in pver:
        con.execute("INSERT INTO pilot_generator_verification VALUES (?,?,?,?,?,?,?)", (
            v["name"], v["size_gap"], v["size_expected"], v["mingen_gap"],
            v["k1_expected"], tri(v["order_ok"]), tri(v["mingen_ok"])))

    # additions to framework_notes and meta (only if not present from a prior rerun)
    fn_existing = con.execute("SELECT COUNT(*) FROM framework_notes WHERE script_version=?", (SCRIPT_VERSION,)).fetchone()[0]
    if fn_existing == 0:
        con.execute("INSERT INTO framework_notes (created_at, note, script_version) VALUES (?,?,?)",
                    (now, FRAMEWORK_NOTE_V2, SCRIPT_VERSION))
        fn_status = "appended new framework_notes row for v2"
    else:
        fn_status = "v2 framework_notes row already present; left unchanged"
    if con.execute("SELECT 1 FROM meta WHERE key=?", (META_KEY,)).fetchone() is None:
        con.execute("INSERT INTO meta(key, value) VALUES (?,?)",
                    (META_KEY, "%s\n\ncreated_at=%s; script_version=%s" % (FRAMEWORK_NOTE_V2, now, SCRIPT_VERSION)))
        meta_status = "appended new meta key %s" % META_KEY
    else:
        meta_status = "meta key %s already present; left unchanged" % META_KEY
    con.commit()

    # verification: all pre-existing tables except meta and framework_notes unchanged
    bad = []
    for t in pre_verify_tables:
        if t in ("meta", "framework_notes"):
            continue
        if digest(con, t) != pre_digests[t]:
            bad.append(t)
    new_meta = {k: v for k, v in con.execute("SELECT key, value FROM meta")}
    meta_intact = all(new_meta.get(k) == v for k, v in pre_meta.items())
    fn_after = [tuple(r) for r in con.execute("SELECT * FROM framework_notes ORDER BY id")]
    fn_intact = all(r in fn_after for r in pre_fn_rows)
    # ensure original backup original tables untouched by this script (no write to backup)
    backup_hash_unchanged = sha256_file(BACKUP) == orig_hash
    counts = {}
    for t in NEW_TABLES:
        counts[t] = con.execute('SELECT COUNT(*) FROM "%s"' % t).fetchone()[0]
    con.close()
    if bad or not meta_intact or not fn_intact or not backup_hash_unchanged:
        raise RuntimeError("verification failed: bad=%s meta_intact=%s fn_intact=%s backup=%s" % (
            bad, meta_intact, fn_intact, backup_hash_unchanged))
    mod_hash = sha256_file(DB)

    lines = [
        "# Atlas write-back v2 record (additions only)",
        "",
        "- Timestamp (UTC): `%s`" % now,
        "- Original atlas backup path: `%s` (unchanged; sha256 `%s`)" % (
            os.path.relpath(BACKUP, ROOT), orig_hash),
        "- Database before v2 write: sha256 `%s`" % pre_hash,
        "- Database after v2 write: sha256 `%s`" % mod_hash,
        "- Script version: `%s`" % SCRIPT_VERSION,
        "- Status: **success** (additions only; no original table/row/column/note modified)",
        "",
        "## Safety verification",
        "",
        "- Original backup unchanged: `%s`." % backup_hash_unchanged,
        "- All pre-existing tables except `meta` and `framework_notes` re-hashed and identical: **%d** tables checked." % (
            len([t for t in pre_tables if t not in ("meta", "framework_notes")])),
        "- `meta` original keys/values (including v1 key) intact: `%s`; v2 note: %s." % (meta_intact, meta_status),
        "- `framework_notes` existing rows intact: `%s`; %s." % (fn_intact, fn_status),
        "",
        "## Tables added in v2",
        "",
        "| table | rows |",
        "|---|---:|",
    ]
    for t in NEW_TABLES:
        lines.append("| `%s` | %d |" % (t, counts[t]))
    lines += ["", "## Schema", "", "```sql"]
    for t in NEW_TABLES:
        lines.append(SCHEMAS[t].strip() + ";")
    lines += ["```", ""]
    with open(DOC, "w") as fh:
        fh.write("\n".join(lines))
    with open(os.path.join(ROOT, "data", "writeback_v2_summary.json"), "w") as fh:
        json.dump({
            "timestamp": now, "status": "success",
            "target": os.path.relpath(DB, ROOT),
            "backup_path": os.path.relpath(BACKUP, ROOT),
            "original_sha256": orig_hash, "pre_write_sha256": pre_hash,
            "modified_sha256": mod_hash,
            "tables_added": counts,
            "existing_tables_verified_unchanged": len([t for t in pre_verify_tables if t not in ("meta", "framework_notes")]),
            "meta_intact": meta_intact, "framework_notes_intact": fn_intact,
            "meta_status": meta_status, "framework_notes_status": fn_status,
            "script_version": SCRIPT_VERSION,
        }, fh, indent=1)
    print("writeback_v2: status=success tables=%s pre_sha=%s mod_sha=%s verified_existing=%d" % (
        counts, pre_hash, mod_hash, len([t for t in pre_verify_tables if t not in ("meta", "framework_notes")])))


if __name__ == "__main__":
    main()
