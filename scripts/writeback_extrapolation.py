#!/usr/bin/env python3
"""Additions-only write-back of extrapolation-direction results and new groups."""
import hashlib
import json
import os
import sqlite3
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
BACKUP = os.path.join(ROOT, "atlas_backup", "atlas.sqlite")
DOC = os.path.join(ROOT, "docs", "atlas_writeback_extrapolation.md")
SCRIPT_VERSION = "complexity-profile-framework-v2.1-extrapolation"
META_KEY = "framework_notes_extrapolation_direction_v1"
NEW_TABLES = ["extrapolation_directions", "extrapolation_direction_groups"]
SCHEMAS = {
    "extrapolation_directions": """
        CREATE TABLE extrapolation_directions (
          experiment_id TEXT PRIMARY KEY,
          chart TEXT, p1_name TEXT, p1_k1 REAL, p1_k2 REAL,
          p2_name TEXT, p2_k1 REAL, p2_k2 REAL,
          direction_dk1 REAL, direction_dk2 REAL,
          target_k1 REAL, target_k2 REAL,
          datum_chart_family TEXT, datum_params TEXT,
          realized_name TEXT, realized_degree INTEGER, realized_states INTEGER,
          realized_order_text TEXT, realized_k1 REAL,
          realized_k2_theta0 REAL, realized_k2_theta05 REAL, realized_k2_theta1 REAL,
          k2_residual REAL, profile_preserved_tol_0_01 INTEGER,
          in_atlas_seed_set INTEGER, in_pilot_set INTEGER,
          image_outside_seed_and_pilots INTEGER, defined_on_chart_region INTEGER,
          gap_order_verified INTEGER, gap_mingen_verified INTEGER, notes TEXT
        )""",
    "extrapolation_direction_groups": """
        CREATE TABLE extrapolation_direction_groups (
          experiment_id TEXT, name TEXT PRIMARY KEY, family TEXT, params_json TEXT,
          degree INTEGER, states INTEGER, k1_v2 INTEGER, order_text TEXT,
          group_order_log2 REAL, k2_v2_theta0 REAL, k2_v2_theta05 REAL, k2_v2_theta1 REAL,
          structural_label TEXT, root_permutations_json TEXT, sections TEXT,
          target_k1 REAL, target_k2 REAL, residual REAL,
          in_atlas_seed_set INTEGER, in_pilot_set INTEGER, notes TEXT
        )""",
}
FRAMEWORK_NOTE_EXTRAPOLATION = (
    "**Direction extrapolation pilot (v2.1; effective complexity-profile space).** "
    "Two computable affine direction experiments were run in the v2 profile coordinates "
    "(k1_v2 = minimal reduced Mealy states; k2_v2^theta with factor cost l(C_p)=log2 p for "
    "cyclic primes and l(Q)=d(Q) for non-cyclic simple factors). In each experiment two "
    "datum-generated profiles p1,p2 in a parametric chart define direction p2-p1 and a "
    "third target p3 = p2 + (p2-p1); the profile-realization operator R(p,d) searches the "
    "requested parametric datum family for the group minimizing |k2 - p3.k2|, constructs "
    "its explicit trivial-section Mealy automaton datum, verifies the profile from the "
    "datum, and checks that the image lies outside both the original atlas seed set and "
    "the prior 39-pilot set. Experiment A (simple alternating chart, k1=2): p1=A_8, p2=A_10, "
    "p3=(2, 0.039392); realized by new group extrap_A15 with profile (2, 0.038216), residual "
    "0.001175, profile preserved within 0.01. Experiment B (direct-product chart at fixed "
    "n=12, k1=3,4): p1=A_12 x C2^3, p2=A_12 x C2^4, p3=(5, 0.199591); realized by new group "
    "extrap_A12_x_C2^5 with profile (5, 0.197957), residual 0.001634, profile preserved. "
    "Both new groups pass GAP checks of order and minimal generator count; both are outside "
    "the atlas seed set and prior pilot set. This is a finite-chart extrapolation pilot for "
    "realization, not a manifold tangent/connection, not unique group recovery, and not the "
    "complete operator; all results were added to the atlas in new tables only."
)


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
    orig_hash = sha256_file(BACKUP)
    pre_hash = sha256_file(DB)
    con_pre = sqlite3.connect(DB)
    pre_tables = tables(con_pre)
    verify_tables = [t for t in pre_tables if t not in NEW_TABLES]
    pre_digests = {t: digest(con_pre, t) for t in verify_tables}
    pre_meta = {k: v for k, v in con_pre.execute("SELECT key, value FROM meta")}
    pre_fn = [tuple(r) for r in con_pre.execute("SELECT * FROM framework_notes ORDER BY id")]
    con_pre.close()

    with open(os.path.join(ROOT, "data", "extrapolation_directions_full.json")) as fh:
        dat = json.load(fh)
    exps = dat["experiments"]
    groups = dat["groups"]

    con = sqlite3.connect(DB)
    existing = tables(con)
    for t in NEW_TABLES:
        if t in existing:
            con.execute('DROP TABLE "%s"' % t)
    for t in NEW_TABLES:
        con.execute(SCHEMAS[t])
    for e in exps:
        con.execute("INSERT INTO extrapolation_directions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            e["experiment_id"], e["chart"], e["p1_name"], e["p1_k1"], e["p1_k2"],
            e["p2_name"], e["p2_k1"], e["p2_k2"], e["direction_dk1"], e["direction_dk2"],
            e["target_k1"], e["target_k2"], e["datum_chart_family"], e["datum_params"],
            e["realized_name"], e["realized_degree"], e["realized_states"],
            e["realized_order_text"], e["realized_k1"], e["realized_k2_theta0"],
            e["realized_k2_theta05"], e["realized_k2_theta1"], e["k2_residual"],
            tri(e["profile_preserved_tol_0.01"]), tri(e["in_atlas_seed_set"]),
            tri(e["in_pilot_set"]), tri(e["image_outside_seed_and_pilots"]),
            tri(e["defined_on_chart_region"]), tri(e["gap_order_verified"]),
            tri(e["gap_mingen_verified"]), e["notes"]))
    for g in groups:
        con.execute("INSERT INTO extrapolation_direction_groups VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            g["experiment_id"], g["name"], g["family"], json.dumps(g["params"]),
            g["degree"], g["states"], g["k1_v2"], g["order_text"], g["group_order_log2"],
            g["k2_v2_theta0"], g["k2_v2_theta05"], g["k2_v2_theta1"],
            g["structural_label"], json.dumps(g["root_permutations"]), g["sections"],
            g["target_k1"], g["target_k2"], g["residual"],
            tri(g["in_atlas_seed_set"]), tri(g["in_pilot_set"]), g["notes"]))
    if con.execute("SELECT COUNT(*) FROM framework_notes WHERE script_version=?", (SCRIPT_VERSION,)).fetchone()[0] == 0:
        con.execute("INSERT INTO framework_notes (created_at, note, script_version) VALUES (?,?,?)",
                    (now, FRAMEWORK_NOTE_EXTRAPOLATION, SCRIPT_VERSION))
        fn_status = "appended new framework_notes row"
    else:
        fn_status = "row already present; left unchanged"
    if con.execute("SELECT 1 FROM meta WHERE key=?", (META_KEY,)).fetchone() is None:
        con.execute("INSERT INTO meta(key, value) VALUES (?,?)",
                    (META_KEY, "%s\n\ncreated_at=%s; script_version=%s" % (FRAMEWORK_NOTE_EXTRAPOLATION, now, SCRIPT_VERSION)))
        meta_status = "appended new meta key %s" % META_KEY
    else:
        meta_status = "meta key %s already present; left unchanged" % META_KEY
    con.commit()

    bad = []
    for t in verify_tables:
        if t in ("meta", "framework_notes"):
            continue
        if digest(con, t) != pre_digests[t]:
            bad.append(t)
    cur_meta = {k: v for k, v in con.execute("SELECT key, value FROM meta")}
    meta_ok = all(cur_meta.get(k) == v for k, v in pre_meta.items())
    cur_fn = [tuple(r) for r in con.execute("SELECT * FROM framework_notes ORDER BY id")]
    fn_ok = all(r in cur_fn for r in pre_fn)
    counts = {t: con.execute('SELECT COUNT(*) FROM "%s"' % t).fetchone()[0] for t in NEW_TABLES}
    con.close()
    if bad or not meta_ok or not fn_ok or sha256_file(BACKUP) != orig_hash:
        raise RuntimeError("verification failed bad=%s meta=%s fn=%s backup=%s" % (
            bad, meta_ok, fn_ok, sha256_file(BACKUP) == orig_hash))
    mod_hash = sha256_file(DB)
    lines = [
        "# Atlas write-back: extrapolation direction pilot (additions only)",
        "",
        "- Timestamp (UTC): `%s`" % now,
        "- Backup path (unchanged): `%s`, sha256 `%s`" % (os.path.relpath(BACKUP, ROOT), orig_hash),
        "- Database before write: sha256 `%s`" % pre_hash,
        "- Database after write: sha256 `%s`" % mod_hash,
        "- Script version: `%s`" % SCRIPT_VERSION,
        "- Status: **success**; no existing table/row/column/note modified.",
        "",
        "## Safety verification",
        "",
        "- Original backup unchanged: True.",
        "- Pre-existing non-new tables re-hashed identical: %d verified (excluding meta/framework_notes, whose original rows/keys remained intact: meta=%s, framework_notes=%s)." % (
            len([t for t in verify_tables if t not in ("meta", "framework_notes")]), meta_ok, fn_ok),
        "- framework_notes: %s; meta: %s." % (fn_status, meta_status),
        "",
        "## Tables added",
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
    with open(os.path.join(ROOT, "data", "writeback_extrapolation_summary.json"), "w") as fh:
        json.dump({
            "timestamp": now, "status": "success",
            "target": os.path.relpath(DB, ROOT),
            "backup_path": os.path.relpath(BACKUP, ROOT),
            "original_sha256": orig_hash, "pre_write_sha256": pre_hash,
            "modified_sha256": mod_hash, "tables_added": counts,
            "existing_tables_verified_unchanged": len([t for t in verify_tables if t not in ("meta", "framework_notes")]),
            "meta_intact": meta_ok, "framework_notes_intact": fn_ok,
            "meta_status": meta_status, "framework_notes_status": fn_status,
            "script_version": SCRIPT_VERSION,
        }, fh, indent=1)
    print("writeback_extrapolation: success tables=%s mod_sha=%s verified_existing=%d" % (
        counts, mod_hash, len([t for t in verify_tables if t not in ("meta", "framework_notes")])))


if __name__ == "__main__":
    main()
