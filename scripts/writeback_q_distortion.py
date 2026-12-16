#!/usr/bin/env python3
"""Additions-only write-back of q-distortion candidate table."""
import hashlib, json, os, sqlite3
from datetime import datetime, timezone
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
BACKUP = os.path.join(ROOT, "atlas_backup", "atlas.sqlite")
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "output")
DOC = os.path.join(ROOT, "docs", "atlas_writeback_q_distortion.md")
SCRIPT_VERSION = "q-distortion-candidates-v1.0"
META_KEY = "framework_notes_q_distortion_candidates_v1"
NEW_TABLE = "q_distortion_candidates"
NOTE = (
    "**q-distortion candidate pass (v1).** Computed alpha, iota, q, gap, g, "
    "delta=q-alpha+iota and delta_g=g-alpha+iota on 71 explicit automaton "
    "candidates (anchors, 19 counterexample seeds, type-poor neighborhood and "
    "extrapolation candidates) using the atlas q-pass definitions: GAP for "
    "level order/classes/ActionDefects and numpy for the generating-set "
    "Laplacian spectrum. Feasibility: order<=100000, kernel<=300, degree<=256; "
    "71/71 computed with GAP exit 0. 45 have delta>0, 54 delta_g>0, 60 q<=g; "
    "among 46 with exponential ball records, 30 delta>0, 44 delta_g>0, 46 "
    "q<=g. Shallow level-2 iota=1 entries are gauge-inflated (action-defect "
    "convention); deeper n>=3 examples such as 0a5720270f67 and 3af54b71de5e "
    "have delta~0.5, delta_g~0.9-1.1, q<=g, but ball h_type~0.31-0.35 and "
    "margin~0.10-0.18, so no stage-1+stage-2+positive-margin survivor yet. "
    "The q-distortion theorem is conditional on the mixing-time hypothesis and "
    "q<=g; positive delta is a candidate region, not a proof. This remains an "
    "effective stratified cloud, not a manifold; realization is many-to-one. "
    "Additions-only table q_distortion_candidates records all 71 rows; existing "
    "tables/rows/notes are verified unchanged and the original backup hash is "
    "checked."
)

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def digest(con, t):
    cur = con.execute('SELECT * FROM "%s"' % t)
    cols = [d[0] for d in cur.description]
    rows = sorted(tuple("" if x is None else str(x) for x in r) for r in cur.fetchall())
    h = hashlib.sha256(); h.update(json.dumps(cols).encode())
    for r in rows: h.update(json.dumps(r).encode())
    return h.hexdigest()

def tables(con):
    return [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]

def main():
    now = datetime.now(timezone.utc).isoformat()
    orig_hash = sha(BACKUP); pre_hash = sha(DB)
    con = sqlite3.connect(DB)
    pre_tables = tables(con)
    verify_tables = [t for t in pre_tables if t != NEW_TABLE]
    pre_dig = {t: digest(con, t) for t in verify_tables if t not in ("meta", "framework_notes")}
    pre_meta = {k: v for k, v in con.execute("SELECT key,value FROM meta")}
    pre_fn = [tuple(r) for r in con.execute("SELECT * FROM framework_notes ORDER BY id")]
    records = json.load(open(os.path.join(OUT, "q_distortion_candidates.json")))["records"]
    con.execute("DROP TABLE IF EXISTS %s" % NEW_TABLE)
    con.execute("""CREATE TABLE q_distortion_candidates (
        name TEXT PRIMARY KEY, source TEXT, S INTEGER, A INTEGER, level INTEGER,
        degree INTEGER, ord INTEGER, classes INTEGER, kernel INTEGER,
        alpha REAL, iota REAL, q REAL, gap REAL, gap_exponent_g REAL,
        delta REAL, delta_g REAL, q_le_g INTEGER, status_q TEXT,
        generated_at TEXT, script_version TEXT
    )""")
    for r in records:
        con.execute("INSERT OR REPLACE INTO q_distortion_candidates VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            r["name"], r.get("source"), r.get("S"), r.get("A"), r.get("level"),
            r.get("degree"), r.get("order"), r.get("classes"), r.get("kernel"),
            r.get("alpha"), r.get("iota"), r.get("q"), r.get("gap"),
            r.get("gap_exponent_g"), r.get("delta"), r.get("delta_g"),
            (1 if r.get("q_le_g") is True else (0 if r.get("q_le_g") is False else None)),
            r.get("status_q"), now, SCRIPT_VERSION))
    if con.execute("SELECT 1 FROM framework_notes WHERE script_version=?", (SCRIPT_VERSION,)).fetchone() is None:
        con.execute("INSERT INTO framework_notes (created_at, note, script_version) VALUES (?,?,?)", (now, NOTE, SCRIPT_VERSION))
    if con.execute("SELECT 1 FROM meta WHERE key=?", (META_KEY,)).fetchone() is None:
        con.execute("INSERT INTO meta(key,value) VALUES (?,?)", (META_KEY, NOTE + "\n\ncreated_at=%s; script_version=%s" % (now, SCRIPT_VERSION)))
    con.commit()
    bad = [t for t in verify_tables if t not in ("meta", "framework_notes") and digest(con, t) != pre_dig.get(t)]
    cur_meta = {k: v for k, v in con.execute("SELECT key,value FROM meta")}
    meta_ok = all(cur_meta.get(k) == v for k, v in pre_meta.items())
    cur_fn = [tuple(r) for r in con.execute("SELECT * FROM framework_notes ORDER BY id")]
    fn_ok = all(r in cur_fn for r in pre_fn)
    count = con.execute("SELECT COUNT(*) FROM q_distortion_candidates").fetchone()[0]
    con.close()
    if bad or not meta_ok or not fn_ok or sha(BACKUP) != orig_hash:
        raise RuntimeError("verification failed bad=%s meta=%s fn=%s backup=%s" % (bad, meta_ok, fn_ok, sha(BACKUP) == orig_hash))
    mod_hash = sha(DB)
    with open(DOC, "w") as fh:
        fh.write("\n".join([
            "# Atlas write-back: q-distortion candidates (additions only)", "",
            "- Timestamp (UTC): `%s`" % now,
            "- Backup: `atlas_backup/atlas.sqlite`, sha256 `%s` (unchanged)" % orig_hash,
            "- Database before: `%s`" % pre_hash,
            "- Database after: `%s`" % mod_hash,
            "- New table: `%s` rows=%d" % (NEW_TABLE, count),
            "- Existing tables re-hashed unchanged: %d; meta original keys intact: %s; framework_notes old rows intact: %s." % (
                len(verify_tables) - (1 if "meta" in verify_tables else 0) - (1 if "framework_notes" in verify_tables else 0), meta_ok, fn_ok),
            "- No existing atlas record/table/note was modified; additions only.", "",
        ]) + "\n")
    with open(os.path.join(DATA, "writeback_q_distortion_summary.json"), "w") as fh:
        json.dump({"timestamp": now, "status": "success", "pre_write_sha256": pre_hash,
                   "modified_sha256": mod_hash, "original_sha256": orig_hash,
                   "table_rows": count, "script_version": SCRIPT_VERSION}, fh, indent=1)
    print("writeback_q_distortion: success rows=%d mod_sha=%s" % (count, mod_hash))

if __name__ == "__main__":
    main()
