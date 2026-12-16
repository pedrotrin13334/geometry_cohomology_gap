#!/usr/bin/env python3
"""Additions-only framework_notes entry for the entropy-gap obstruction."""
import hashlib, json, os, sqlite3
from datetime import datetime, timezone
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB=os.path.join(ROOT,'results','atlas','atlas.sqlite')
BACKUP=os.path.join(ROOT,'atlas_backup','atlas.sqlite')
DATA=os.path.join(ROOT,'data')
DOC=os.path.join(ROOT,'docs','atlas_writeback_entropy_gap.md')
VERSION='entropy-gap-obstruction-v1.0'
META_KEY='framework_notes_entropy_gap_obstruction_v1'
NOTE=(
 "**Entropy-gap obstruction note (v1; effective stratified cloud).** "
 "Exact-level-3 revalidation/frontier analysis of 713 core records (2453 canonical cores from 5116 raw pool tables; exhaustive small-core census union: 459 canonical cores from 8200 raw A=2/S<=3 and A=3/S=2 tables) shows a stable two-level entropy gap between coarse cycle-type concentration and exact conjugacy-class splitting in word balls. Define E_type(B) and E_cl(B) as the numbers of cycle types and exact conjugacy classes met by a level-ball B of radius R, h_type=log E_type/R, h_exact=log E_cl/R, splitting gap Delta=h_exact-h_type=(1/R)log(E_cl/E_type), normalized ball class density kappa_ball=log E_cl/log|B|=h_exact/beta, and quotient class density kappa_quot=log K(G_n)/log|G_n|. Across exact-l3 records: 154 stage-1 unsaturated (ball/order<0.5) cores have min h_exact=0.3973 (q10=0.4371), zero with h_exact<=0.35, median h_exact/h_type=1.46, median Delta=0.148; 84 have h_type<=0.35 but none exact-poor. Plateau core level-3 B(8): 6547 elements, 14 cycle types (including identity), 85 exact classes; dominant (9,9,9) fiber has 4466 elements split into 30 conjugacy classes. A=5 candidate 4692a2ffae: ball 1482, 13 cycle types, 29 exact classes. Delta decreases with R as the finite quotient approaches saturation (plateau R=1..8: 0.511 to 0.225; 4692: 0.405 to 0.100), so fixed-R thresholds are finite-window slices; analytic formulation must use diagonal balls B_n(R_n) with saturation controlled and normalized kappa_ball/kappa_quot. Exhaustive small-core census: stage-1 151, stage-2 25, stage-1&2 0, exact gate 0, full sieve 0 (exact-l3 OK 408, ORDER_BOUND 51). Candidate (not proven) gap-bound conjecture: for fixed finite-state core/state bound, unsaturated exponential balls satisfy a positive lower bound on kappa_ball (or on conjugacy splitting inside cycle-type fibers) incompatible with the combined stage-1 (beta>0.6) and exact h_exact<=0.35 window; equivalently low h_type/cycle-type concentration cannot coexist with few exact classes without saturation/finite collapse. This is an empirical/stratified-cloud obstruction statement, not a manifold or proof; realization remains many-to-one. Additions-only note; existing tables/rows/notes verified unchanged; backup hash checked."
)
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as fh:
  for b in iter(lambda:fh.read(1<<20),b''): h.update(b)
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
 pre_dig={t:digest(con,t) for t in pre_tables if t not in ('meta','framework_notes')}
 pre_meta={k:v for k,v in con.execute("SELECT key,value FROM meta")}
 pre_fn=[tuple(r) for r in con.execute("SELECT * FROM framework_notes ORDER BY id")]
 if con.execute("SELECT 1 FROM framework_notes WHERE script_version=?",(VERSION,)).fetchone() is None:
  con.execute("INSERT INTO framework_notes (created_at,note,script_version) VALUES (?,?,?)",(now,NOTE,VERSION))
 if con.execute("SELECT 1 FROM meta WHERE key=?",(META_KEY,)).fetchone() is None:
  con.execute("INSERT INTO meta(key,value) VALUES (?,?)",(META_KEY,NOTE+"\n\ncreated_at=%s; script_version=%s"%(now,VERSION)))
 con.commit()
 bad=[t for t in pre_dig if digest(con,t)!=pre_dig[t]]
 cur_meta={k:v for k,v in con.execute("SELECT key,value FROM meta")}
 meta_ok=all(cur_meta.get(k)==v for k,v in pre_meta.items())
 cur_fn=[tuple(r) for r in con.execute("SELECT * FROM framework_notes ORDER BY id")]
 fn_ok=all(r in cur_fn for r in pre_fn)
 con.close()
 if bad or not meta_ok or not fn_ok or sha(BACKUP)!=orig:
  raise RuntimeError("verification failed %s %s %s %s"%(bad,meta_ok,fn_ok,sha(BACKUP)==orig))
 mod=sha(DB)
 with open(DOC,'w') as fh:
  fh.write("# Atlas write-back: entropy-gap obstruction note\n\n- Timestamp: `%s`\n- Backup sha256: `%s` (unchanged)\n- Before: `%s`\n- After: `%s`\n- Existing tables verified unchanged: %d; meta intact: %s; framework_notes intact: %s.\n- New framework_notes entry: `%s`.\n"%(now,orig,pre,mod,len(pre_dig),meta_ok,fn_ok,VERSION))
 with open(os.path.join(DATA,'writeback_entropy_gap_summary.json'),'w') as fh:
  json.dump({"timestamp":now,"status":"success","pre_write_sha256":pre,"modified_sha256":mod,"original_sha256":orig,"framework_notes_version":VERSION,"existing_tables_verified":len(pre_dig),"meta_intact":meta_ok,"framework_notes_intact":fn_ok},fh,indent=1)
 print("writeback_entropy_gap: success mod_sha=%s pre_sha=%s orig_sha=%s"% (mod,pre,orig))
if __name__=='__main__': main()
