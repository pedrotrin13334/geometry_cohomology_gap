#!/usr/bin/env python3
"""Additions-only atlas note: audit correction proper quotient-witness."""
import hashlib, json, os, sqlite3
from datetime import datetime, timezone
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB=os.path.join(ROOT,'results','atlas','atlas.sqlite')
BACKUP=os.path.join(ROOT,'atlas_backup','atlas.sqlite')
DATA=os.path.join(ROOT,'data')
DOC=os.path.join(ROOT,'docs','atlas_writeback_proper_quotient_witness_correction.md')
VERSION='quotient-witness-audit-correction-v1.0'
META_KEY='framework_notes_quotient_witness_correction_v1'
NOTE=(
 "**Audit correction: universal proper quotient-witness statement is FALSE (v1; replaces the over-strong empirical reading of quotient-witness-strategy-v1.0; previous note retained unchanged).** "
 "Assumption audit found prior quotient-witness counts included improper quotients N=1 (Q=G itself) via center/derived when Z(G)=1 or G'=1. Restricting to proper quotients (nontrivial normal N, |Q|<|G|): atlas 26 -> 15/26 proper witnesses >=17; exact-rerank 110 -> 66/110; exhaustive small-core census 44 -> 36/44 (total 117/180, not 180/180). Center quotient G/Z(G) is trivial/improper when Z(G)=1. "
 "Explicit counterexample: longrun_03_d7a1e5a3 (order 41472, stage1 unsaturated, ball 8803, K(G)=37, E_cl(B)=36, h_exact=0.448>0.35). GAP finds a unique minimal normal subgroup M of order 64 (elementary abelian C2^6, fourth derived subgroup: derived series 41472,20736,6912,1728,64,1). Every nontrivial normal subgroup contains M, so every proper quotient factors through G/M; G/M (order 648) has only 14 conjugacy classes (ball meets 14). Hence every proper quotient Q has K(Q)<=14 and E_cl^Q(B_Q)<=14<17: no proper quotient witness >=17 exists, although E_cl^G(B)=36. The same obstruction applies to longrun_04_14d9a2ab and other trivial-center monolithic groups. "
 "Consequences: quotient monotonicity lemma remains valid and still proves the exact bound when a quotient witness exists, but the universal proper quotient-witness route is refuted and the center-quotient witness lemma is false as a universal statement. The proof programme must handle the monolithic/no-witness case directly via collision probability P_2, centralizer/section bounds, or a lifting/splitting lemma for conjugacy classes over a minimal normal subgroup M (in longrun_03, G/M has 14 classes but G has 36; conjugation splits classes over M). Minimal-counterexample condition (all proper quotients <=16 ball classes) is necessary but NOT contradictory by itself (longrun_03 satisfies it yet E_cl=36), so lifting/splitting is essential. "
 "Additions-only correction note; existing tables/rows/notes and previous framework note unchanged; backup hash checked."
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
def main():
 now=datetime.now(timezone.utc).isoformat(); orig=sha(BACKUP); pre=sha(DB)
 con=sqlite3.connect(DB)
 tabs=[r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
 pre_dig={t:digest(con,t) for t in tabs if t not in ('meta','framework_notes')}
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
  fh.write("# Atlas write-back: proper quotient-witness audit correction\n\n- Timestamp: `%s`\n- Backup sha256: `%s` (unchanged)\n- Before: `%s`\n- After: `%s`\n- Existing tables verified unchanged: %d; meta intact: %s; framework_notes intact: %s.\n- New framework_notes entry: `%s`.\n"%(now,orig,pre,mod,len(pre_dig),meta_ok,fn_ok,VERSION))
 with open(os.path.join(DATA,'writeback_proper_quotient_witness_correction_summary.json'),'w') as fh:
  json.dump({"timestamp":now,"status":"success","pre_write_sha256":pre,"modified_sha256":mod,"original_sha256":orig,"framework_notes_version":VERSION,"existing_tables_verified":len(pre_dig),"meta_intact":meta_ok,"framework_notes_intact":fn_ok},fh,indent=1)
 print("writeback_correction: success mod=%s pre=%s orig=%s"%(mod,pre,orig))
if __name__=='__main__': main()
