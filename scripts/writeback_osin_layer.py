#!/usr/bin/env python3
"""Additions-only write-back of Osin-layer candidate/probe tables."""
import hashlib, json, os, sqlite3
from datetime import datetime, timezone
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
BACKUP = os.path.join(ROOT, "atlas_backup", "atlas.sqlite")
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "output")
DOC = os.path.join(ROOT, "docs", "atlas_writeback_osin_layer.md")
VERSION = "q-distortion-osin-layer-v1.0"
META_KEY = "framework_notes_q_distortion_osin_layer_v1"
NEW = ["osin_layer_candidates", "osin_ansatz_extrapolation"]
NOTE = (
    "**q-distortion / Osin layer (v1; effective stratified cloud).** "
    "Part A joins the expanded q-distortion pass (79 candidates) with Osin "
    "eligibility flags: 52 positive delta, 58 positive delta_g, 64 q<=g, "
    "54 stage-1, 0 stage-2, 15 shallow iota=1 gauge-caution rows; 35 "
    "non-gauge-caution stage-1 q<=g positive-margin base candidates are "
    "recorded in osin_layer_candidates. The Osin quotient over a prescribed "
    "profinite completion preserves finite level quotients/four-axis finite "
    "coordinates; the infinite conjugacy-growth collapse is not proved and "
    "requires open conditions (conjugacy depth lemma, stationary Osin limit, "
    "mixing-time bridge H1, finite presentability of the base). Part B is a "
    "small GAP stage-2 fixed-target ansatz extrapolation probe: 5/6 extended "
    "candidates have trivial abelianization and no low-index subgroup <=6 "
    "but Size times out at 8s; one has abelianization [11]. Timeout/absence "
    "of small quotients is not proof of infinitude or a counterexample. "
    "Additions-only tables osin_layer_candidates and osin_ansatz_extrapolation; "
    "existing tables/rows/notes verified unchanged and backup hash checked."
)
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as fh:
        for b in iter(lambda: fh.read(1<<20), b''): h.update(b)
    return h.hexdigest()
def digest(con,t):
    cur=con.execute('SELECT * FROM "%s"'%t); cols=[d[0] for d in cur.description]
    rows=sorted(tuple("" if x is None else str(x) for x in r) for r in cur.fetchall())
    h=hashlib.sha256(); h.update(json.dumps(cols).encode())
    for r in rows: h.update(json.dumps(r).encode())
    return h.hexdigest()
def tables(con):
    return [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
def main():
    now=datetime.now(timezone.utc).isoformat()
    orig=sha(BACKUP); pre=sha(DB)
    con=sqlite3.connect(DB)
    pre_tables=tables(con)
    verify=[t for t in pre_tables if t not in NEW]
    pre_dig={t:digest(con,t) for t in verify if t not in ('meta','framework_notes')}
    pre_meta={k:v for k,v in con.execute("SELECT key,value FROM meta")}
    pre_fn=[tuple(r) for r in con.execute("SELECT * FROM framework_notes ORDER BY id")]
    cand=json.load(open(os.path.join(OUT,'osin_layer_candidates.json')))['records']
    probe=json.load(open(os.path.join(OUT,'osin_ansatz_extrapolation.json')))['records']
    for t in NEW:
        con.execute('DROP TABLE IF EXISTS "%s"'%t)
    con.execute("""CREATE TABLE osin_layer_candidates (
      name TEXT PRIMARY KEY, source TEXT, S INTEGER, A INTEGER, level INTEGER,
      degree INTEGER, ord INTEGER, classes INTEGER, alpha REAL, iota REAL,
      q REAL, gap REAL, gap_exponent_g REAL, delta REAL, delta_g REAL,
      q_le_g INTEGER, stage1 INTEGER, stage2 INTEGER, stage3 INTEGER,
      ball_h_type REAL, ball_margin REAL, ball_beta REAL, ball_ratio REAL,
      gauge_caution_iota1_shallow INTEGER, osin_eligible_base INTEGER,
      direction TEXT, priority_score REAL, preserved_layer TEXT,
      target_changed_layer TEXT, missing_conditions TEXT,
      generated_at TEXT, script_version TEXT
    )""")
    for x in cand:
        con.execute("INSERT OR REPLACE INTO osin_layer_candidates VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            x['name'],x.get('source'),x.get('S'),x.get('A'),x.get('level'),x.get('degree'),
            x.get('order'),x.get('classes'),x.get('alpha'),x.get('iota'),x.get('q'),
            x.get('gap'),x.get('g'),x.get('delta'),x.get('delta_g'),
            1 if x.get('q_le_g') is True else (0 if x.get('q_le_g') is False else None),
            1 if x.get('stage1') else 0, 1 if x.get('stage2') else 0, 1 if x.get('stage3') else 0,
            x.get('ball_h_type'),x.get('ball_margin'),x.get('ball_beta'),x.get('ball_ratio'),
            1 if x.get('gauge_caution_iota1_shallow') else 0,
            1 if x.get('osin_eligible_base') else 0,x.get('direction'),x.get('priority_score'),
            x.get('preserved_layer'),x.get('target_changed_layer'),x.get('missing_conditions'),
            now,VERSION))
    con.execute("""CREATE TABLE osin_ansatz_extrapolation (
      name TEXT PRIMARY KEY, description TEXT, w TEXT, psi_a TEXT, psi_t TEXT,
      abelian TEXT, abelian_trivial INTEGER, low_index_count_le6 INTEGER,
      size INTEGER, status TEXT, seconds REAL, note TEXT,
      generated_at TEXT, script_version TEXT
    )""")
    for r in probe:
        con.execute("INSERT OR REPLACE INTO osin_ansatz_extrapolation VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            r['name'],r.get('description'),r.get('w'),r.get('psi_a'),r.get('psi_t'),
            r.get('abelian'),1 if r.get('abelian_trivial') else 0,
            r.get('low_index_count_le6'),r.get('size'),r.get('status'),r.get('seconds'),
            r.get('note'),now,VERSION))
    if con.execute("SELECT 1 FROM framework_notes WHERE script_version=?",(VERSION,)).fetchone() is None:
        con.execute("INSERT INTO framework_notes (created_at,note,script_version) VALUES (?,?,?)",(now,NOTE,VERSION))
    if con.execute("SELECT 1 FROM meta WHERE key=?",(META_KEY,)).fetchone() is None:
        con.execute("INSERT INTO meta(key,value) VALUES (?,?)",(META_KEY,NOTE+"\n\ncreated_at=%s; script_version=%s"%(now,VERSION)))
    con.commit()
    bad=[t for t in verify if t not in ('meta','framework_notes') and digest(con,t)!=pre_dig.get(t)]
    cur_meta={k:v for k,v in con.execute("SELECT key,value FROM meta")}
    meta_ok=all(cur_meta.get(k)==v for k,v in pre_meta.items())
    cur_fn=[tuple(r) for r in con.execute("SELECT * FROM framework_notes ORDER BY id")]
    fn_ok=all(r in cur_fn for r in pre_fn)
    counts={t:con.execute('SELECT COUNT(*) FROM "%s"'%t).fetchone()[0] for t in NEW}
    con.close()
    if bad or not meta_ok or not fn_ok or sha(BACKUP)!=orig:
        raise RuntimeError("verification failed %s %s %s %s"%(bad,meta_ok,fn_ok,sha(BACKUP)==orig))
    mod=sha(DB)
    with open(DOC,'w') as fh:
        fh.write("# Atlas write-back: Osin layer\n\n- Timestamp: `%s`\n- Backup sha256: `%s` (unchanged)\n- Before: `%s`\n- After: `%s`\n- Tables: %s\n- Existing tables verified unchanged: %d; meta intact: %s; framework_notes intact: %s.\n"%(now,orig,pre,mod,counts,len(verify)-2,meta_ok,fn_ok))
    with open(os.path.join(DATA,'writeback_osin_layer_summary.json'),'w') as fh:
        json.dump({"timestamp":now,"status":"success","pre_write_sha256":pre,"modified_sha256":mod,"original_sha256":orig,"tables":counts,"script_version":VERSION},fh,indent=1)
    print("writeback_osin_layer: success tables=%s mod_sha=%s"%(counts,mod))
if __name__=='__main__': main()
