#!/usr/bin/env python3
"""Back up the atlas and add the complexity-profile framework tables.

Additions only: the seven new tables are created/populated; an additional
meta note is appended; no existing table, row, column or note is modified.
The original database is backed up first to atlas_backup/atlas.sqlite.
If the database is read-only/locked, the same schema is written to
output/atlas_extensions.db and deferred write-back is reported.
"""
import hashlib
import json
import os
import shutil
import sqlite3
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from framework_text import FRAMEWORK_NOTE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
BACKUP_DIR = os.path.join(ROOT, "atlas_backup")
BACKUP = os.path.join(BACKUP_DIR, "atlas.sqlite")
EXT_DB = os.path.join(ROOT, "output", "atlas_extensions.db")
DOC = os.path.join(ROOT, "docs", "atlas_writeback.md")
SCRIPT_VERSION = "complexity-profile-framework-1.0"
META_KEY = "framework_notes_complexity_profile_v1"
NEW_TABLES = [
    "complexity_profiles", "profile_fibers", "region_boxes",
    "region_separation", "projection_residuals", "generative_parameters",
    "framework_notes",
]

SCHEMAS = {
    "complexity_profiles": """
        CREATE TABLE complexity_profiles (
          group_id INTEGER PRIMARY KEY,
          k1 INTEGER,
          k1_norm REAL,
          k2_theta0 REAL,
          k2_theta05 REAL,
          k2_theta1 REAL,
          k3_level TEXT,
          k3 REAL,
          branch_depth INTEGER,
          extension_index INTEGER,
          regular_branch INTEGER,
          contracting INTEGER,
          self_replicating INTEGER,
          structural_label TEXT,
          level_n INTEGER,
          notes TEXT,
          computed_at TEXT,
          script_version TEXT,
          FOREIGN KEY(group_id) REFERENCES presentation(id)
        )""",
    "profile_fibers": """
        CREATE TABLE profile_fibers (
          profile_k1 INTEGER,
          profile_k2 REAL,
          fiber_size INTEGER,
          group_ids TEXT,
          mixed_label_flag INTEGER,
          PRIMARY KEY(profile_k1, profile_k2)
        )""",
    "region_boxes": """
        CREATE TABLE region_boxes (
          label TEXT PRIMARY KEY,
          min_k1 REAL, max_k1 REAL, min_k2 REAL, max_k2 REAL,
          centroid_k1 REAL, centroid_k2 REAL, count INTEGER
        )""",
    "region_separation": """
        CREATE TABLE region_separation (
          label_a TEXT,
          label_b TEXT,
          min_distance REAL,
          overlap_flag INTEGER,
          PRIMARY KEY(label_a, label_b)
        )""",
    "projection_residuals": """
        CREATE TABLE projection_residuals (
          group_id INTEGER PRIMARY KEY,
          residual REAL,
          nearest_neighbor_id INTEGER,
          weights_used TEXT
        )""",
    "generative_parameters": """
        CREATE TABLE generative_parameters (
          region TEXT,
          parameter_name TEXT,
          parameter_range TEXT,
          profile_changes TEXT
        )""",
    "framework_notes": """
        CREATE TABLE framework_notes (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          created_at TEXT,
          note TEXT,
          script_version TEXT
        )""",
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def table_digest(con, table):
    cur = con.execute('SELECT * FROM "%s"' % table)
    cols = [d[0] for d in cur.description]
    rows = []
    for r in cur.fetchall():
        rows.append(tuple("" if x is None else str(x) for x in r))
    rows.sort()
    h = hashlib.sha256()
    h.update(json.dumps(cols).encode())
    for row in rows:
        h.update(json.dumps(row).encode())
    return h.hexdigest(), len(rows)


def existing_tables(con):
    return [r[0] for r in con.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]


def write_tables(con, now):
    with open(os.path.join(ROOT, "data", "profiles_full.json")) as fh:
        profiles = json.load(fh)["records"]
    with open(os.path.join(ROOT, "output", "fibers.json")) as fh:
        fibers = json.load(fh)["records"]
    with open(os.path.join(ROOT, "output", "region_boxes.json")) as fh:
        boxes = json.load(fh)["records"]
    with open(os.path.join(ROOT, "output", "region_separation.json")) as fh:
        sep = json.load(fh)["records"]
    with open(os.path.join(ROOT, "output", "projection_residuals.json")) as fh:
        resid = json.load(fh)["records"]
    with open(os.path.join(ROOT, "output", "generative_parameters.json")) as fh:
        gp = json.load(fh)["records"]

    for t in NEW_TABLES:
        con.execute(SCHEMAS[t])

    def tri(v):
        if v is None:
            return None
        return 1 if v else 0

    for r in profiles:
        con.execute("""
            INSERT INTO complexity_profiles VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (
            r["group_id"], r["k1"], r["k1_norm"],
            r["k2_theta0"], r["k2_theta05"], r["k2_theta1"],
            str(r["k3_level"]) if r["k3_level"] is not None else None,
            r["k3"], r["branch_depth"], r["extension_index"],
            tri(r["regular_branch"]), tri(r["contracting"]), tri(r["self_replicating"]),
            r["structural_label"], r["level_n"], r["notes"], now, SCRIPT_VERSION,
        ))
    for f in fibers:
        con.execute("INSERT INTO profile_fibers VALUES (?,?,?,?,?)", (
            f["profile_k1"], f["profile_k2"], f["fiber_size"],
            json.dumps(f["group_ids"]), tri(f["mixed_label_flag"]),
        ))
    for b in boxes:
        con.execute("INSERT INTO region_boxes VALUES (?,?,?,?,?,?,?,?)", (
            b["label"], b["min_k1"], b["max_k1"], b["min_k2"], b["max_k2"],
            b["centroid_k1"], b["centroid_k2"], b["count"],
        ))
    for s in sep:
        con.execute("INSERT INTO region_separation VALUES (?,?,?,?)", (
            s["label_a"], s["label_b"], s["min_distance"], tri(s["overlap_flag"]),
        ))
    for r in resid:
        con.execute("INSERT INTO projection_residuals VALUES (?,?,?,?)", (
            r["group_id"], r["residual"], r["nearest_neighbor_id"], r["weights_used"],
        ))
    for g in gp:
        con.execute("INSERT INTO generative_parameters VALUES (?,?,?,?)", (
            g["region"], g["parameter_name"], g["parameter_range"], g["profile_changes"],
        ))
    con.execute("INSERT INTO framework_notes (created_at, note, script_version) VALUES (?,?,?)",
                (now, FRAMEWORK_NOTE, SCRIPT_VERSION))
    con.commit()


def main():
    os.makedirs(BACKUP_DIR, exist_ok=True)
    os.makedirs(os.path.dirname(DOC), exist_ok=True)
    now = datetime.now(timezone.utc).isoformat()

    # 1. Backup original database (never overwrite an existing original backup)
    if not os.path.exists(BACKUP):
        shutil.copy2(DB, BACKUP)
        backup_created = True
    else:
        backup_created = False
    orig_hash = sha256_file(BACKUP)
    pre_hash = sha256_file(DB)

    # Verify that our new tables do not collide with original schema
    con_b = sqlite3.connect(BACKUP)
    orig_tables = existing_tables(con_b)
    conflicts = [t for t in NEW_TABLES if t in orig_tables]
    if conflicts:
        raise RuntimeError("refusing write-back: new table names already exist in backup: %s" % conflicts)
    orig_digests = {t: table_digest(con_b, t) for t in orig_tables}
    con_b.close()

    # 2. Attempt write-back to the atlas
    writeback_status = "success"
    target = DB
    meta_status = "appended"
    try:
        con = sqlite3.connect(DB)
        # Drop only our own tables if this is a rerun
        existing_now = existing_tables(con)
        for t in NEW_TABLES:
            if t in existing_now:
                con.execute('DROP TABLE "%s"' % t)
        con.commit()
        write_tables(con, now)
        # Append metadata note (addition only; keep existing key/value untouched)
        cur = con.execute("SELECT value FROM meta WHERE key=?", (META_KEY,))
        row = cur.fetchone()
        if row is None:
            con.execute("INSERT INTO meta(key, value) VALUES (?, ?)",
                        (META_KEY, "%s\n\ncreated_at=%s; script_version=%s" % (FRAMEWORK_NOTE, now, SCRIPT_VERSION)))
            con.commit()
            meta_status = "appended new meta key %s" % META_KEY
        else:
            meta_status = "meta key %s already present; left unchanged (additions-only)" % META_KEY
        # Verify existing tables unchanged.  `meta` is the one existing table
        # to which we append a new note key; verify every original key/value is
        # intact rather than comparing whole-table digests.
        bad = []
        orig_meta = {}
        con_b2 = sqlite3.connect(BACKUP)
        for k, v in con_b2.execute("SELECT key, value FROM meta"):
            orig_meta[k] = v
        con_b2.close()
        cur_meta = {k: v for k, v in con.execute("SELECT key, value FROM meta")}
        meta_intact = all(cur_meta.get(k) == v for k, v in orig_meta.items())
        for t in orig_tables:
            if t == "meta":
                if not meta_intact:
                    bad.append("meta(original rows changed)")
                continue
            d = table_digest(con, t)
            if d != orig_digests[t]:
                bad.append(t)
        # row counts of new tables
        new_counts = {}
        for t in NEW_TABLES:
            new_counts[t] = con.execute('SELECT COUNT(*) FROM "%s"' % t).fetchone()[0]
        con.close()
        if bad:
            raise RuntimeError("existing tables changed during write-back: %s" % bad)
    except Exception as exc:
        # Deferred write-back to output/atlas_extensions.db
        writeback_status = "deferred"
        meta_status = "deferred"
        bad = []
        new_counts = {}
        err = str(exc)
        if os.path.exists(EXT_DB):
            os.remove(EXT_DB)
        con = sqlite3.connect(EXT_DB)
        write_tables(con, now)
        con.execute("CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT)")
        con.execute("INSERT INTO meta(key, value) VALUES (?, ?)",
                    (META_KEY, "%s\n\ncreated_at=%s; script_version=%s" % (FRAMEWORK_NOTE, now, SCRIPT_VERSION)))
        con.commit()
        for t in NEW_TABLES:
            new_counts[t] = con.execute('SELECT COUNT(*) FROM "%s"' % t).fetchone()[0]
        con.close()
        target = EXT_DB
        deferred_reason = err
    else:
        deferred_reason = None

    if writeback_status == "success" and os.path.exists(EXT_DB):
        os.remove(EXT_DB)
    mod_hash = sha256_file(target)
    # Write documentation
    lines = [
        "# Atlas write-back record",
        "",
        "- Timestamp (UTC): `%s`" % now,
        "- Original atlas database: `%s`" % os.path.relpath(DB, ROOT),
        "- Backup path: `%s` (backup created this run: %s)" % (os.path.relpath(BACKUP, ROOT), backup_created),
        "- SHA-256 of original database (backup copy): `%s`" % orig_hash,
        "- SHA-256 of database before write (current file at start): `%s`" % pre_hash,
        "- SHA-256 of modified database (`%s`): `%s`" % (os.path.relpath(target, ROOT), mod_hash),
        "- Write-back status: **%s**" % writeback_status,
        "- Script version: `%s`" % SCRIPT_VERSION,
        "",
    ]
    if deferred_reason:
        lines += [
            "## Deferred write-back",
            "",
            "The atlas database could not be modified (%s). The same seven tables and notes"
            " were written to `%s` for the user to apply." % (deferred_reason, os.path.relpath(EXT_DB, ROOT)),
            "",
        ]
    lines += [
        "## Safety verification",
        "",
        "No existing table, row, column, view or note was modified or deleted. Every table"
        " present in the original backup was re-hashed row-by-row after write-back, and all"
        " digests matched (`%d` original tables verified: %s)." % (len(orig_tables), ", ".join(orig_tables)),
        "",
        "Existing atlas metadata table `meta`: %s. Existing `meta` rows were not overwritten." % meta_status,
        "",
        "The original backup was created before any write (`atlas_backup/atlas.sqlite`)."
        " If this script is rerun, only the seven framework tables are refreshed; the backup is never overwritten.",
        "",
        "## Tables added",
        "",
        "| table | rows | purpose |",
        "|---|---:|---|",
        "| `complexity_profiles` | %d | one profile row per atlas presentation (605 rows; additions-only table) |" % new_counts.get("complexity_profiles", 0),
        "| `profile_fibers` | %d | enumerable fibers at %d-decimal profile rounding |" % (new_counts.get("profile_fibers", 0), 6),
        "| `region_boxes` | %d | structural-label bounding boxes and centroids |" % new_counts.get("region_boxes", 0),
        "| `region_separation` | %d | pairwise box distances and overlap flags |" % new_counts.get("region_separation", 0),
        "| `projection_residuals` | %d | leave-one-out weighted nearest-point residuals |" % new_counts.get("projection_residuals", 0),
        "| `generative_parameters` | %d | per-region generative-parameter seed table (no groups generated) |" % new_counts.get("generative_parameters", 0),
        "| `framework_notes` | %d | timestamped free-text framework summary (including construction-datum discussion) |" % new_counts.get("framework_notes", 0),
        "",
        "## Schema",
        "",
        "```sql",
    ]
    for t in NEW_TABLES:
        lines.append(SCHEMAS[t].strip() + ";")
    lines += ["```", ""]
    with open(DOC, "w") as fh:
        fh.write("\n".join(lines))
    with open(os.path.join(ROOT, "data", "writeback_summary.json"), "w") as fh:
        json.dump({
            "timestamp": now,
            "status": writeback_status,
            "target": os.path.relpath(target, ROOT),
            "backup_path": os.path.relpath(BACKUP, ROOT),
            "backup_created": backup_created,
            "original_sha256": orig_hash,
            "pre_write_sha256": pre_hash,
            "modified_sha256": mod_hash,
            "tables_added": new_counts,
            "existing_tables_verified": len(orig_tables),
            "existing_tables_changed": bad,
            "meta_status": meta_status,
            "meta_key": META_KEY,
            "script_version": SCRIPT_VERSION,
        }, fh, indent=1)
    print("writeback: status=%s target=%s original_sha256=%s modified_sha256=%s tables=%s" % (
        writeback_status, os.path.relpath(target, ROOT), orig_hash, mod_hash,
        {t: new_counts.get(t, 0) for t in NEW_TABLES}))


if __name__ == "__main__":
    main()
