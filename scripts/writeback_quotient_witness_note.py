#!/usr/bin/env python3
"""Additions-only framework_notes entry: universal quotient-witness strategy."""
import hashlib, json, os, sqlite3
from datetime import datetime, timezone
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB=os.path.join(ROOT,'results','atlas','atlas.sqlite')
BACKUP=os.path.join(ROOT,'atlas_backup','atlas.sqlite')
DATA=os.path.join(ROOT,'data')
DOC=os.path.join(ROOT,'docs','atlas_writeback_quotient_witness.md')
VERSION='quotient-witness-strategy-v1.0'
META_KEY='framework_notes_quotient_witness_strategy_v1'
NOTE=(
 "**Quotient-witness proof strategy for the entropy-gap bound (v1; effective stratified cloud; empirical, not a proof).** "
 "Define for a finite level quotient G_m and word ball B(R): E_cl(B)=number of G_m-conjugacy classes met by B, h_exact=log E_cl/R, beta=log|B|/R, saturation=|B|/|G_m|. "
 "Quotient monotonicity lemma (proved): for any normal N with quotient Q=G_m/N and image B_Q of B, conjugation in G_m maps onto conjugation in Q, so there is a surjection from G_m-classes met by B onto Q-classes met by B_Q; hence E_cl^{G_m}(B) >= E_cl^Q(B_Q). Therefore a proper quotient with E_cl^Q(B_Q) >= 17 at R=8 certifies h_exact >= log(17)/8 = 0.354 > 0.35. "
 "A counterexample (E_cl<=16) must satisfy the opposite universal condition: EVERY proper quotient Q has E_cl^Q(B_Q) <= 16. The universal quotient-witness statement is: every finite-state automaton level quotient in the unsaturated stage-1 window (saturation<0.5, beta>0.6, last ratio>1.5, non-finite) admits a proper normal quotient Q with E_cl^Q(B_Q) >= 17 (observed witnesses >=23). "
 "Verified sample (not exhaustive over all automata): atlas exact examples 26/26 with min witness 23; exact-rerank stage1-unsaturated cores 110/110 with min 24 max 173; exhaustive small-core census (A=2/S<=3, A=3/S=2) stage1-unsaturated cores 44/44 with min 36 max 117. Witnesses found among center G/Z, lower-central gamma_k quotients, and cyclic normal closures (the sole low-order atlas exception a2t4_0bb283416f is witnessed by an order-9 elementary abelian normal closure with Q order 144, 24 classes, ball meeting 23). "
 "Proof strategy: (1) quotient monotonicity (above); (2) minimal-counterexample setup: assume E_cl(B)<=16 and choose minimal order/measure, so all proper quotients have <=16 ball classes; (3) branch on finite quotient structure: powerful p-group branch via k(G)>=(1-p^{-1})|G|^{1/d(G)}; non-powerful p-group branch via center/lower-central/cyclic normal quotients and centralizer/section estimates (ball collision probability P_2=sum_C (|B cap C|/|B|)^2); fixed-alphabet simple-factor branch (root simple factors constrained by Sym(A)); (4) ball-coverage bridge: if ball image is near-surjective on a small quotient (diameter<=R), E_cl^Q(B_Q) is close to K(Q); otherwise use the collision-probability/centralizer bound and diagonal saturation limits (fixed-R thresholds are finite-window slices; Fink/Breuillard-Cornulier conjugacy-growth asymptotics motivate the diagonal statement). "
 "This note records an empirical finite-level theorem candidate and proof strategy, not a completed proof; no manifolds/moduli/unique recovery claims; existing atlas tables/rows/notes preserved; additions only; backup hash checked."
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
  fh.write("# Atlas write-back: quotient-witness strategy note\n\n- Timestamp: `%s`\n- Backup sha256: `%s` (unchanged)\n- Before: `%s`\n- After: `%s`\n- Existing tables verified unchanged: %d; meta intact: %s; framework_notes intact: %s.\n- New framework_notes entry: `%s`.\n"%(now,orig,pre,mod,len(pre_dig),meta_ok,fn_ok,VERSION))
 with open(os.path.join(DATA,'writeback_quotient_witness_summary.json'),'w') as fh:
  json.dump({"timestamp":now,"status":"success","pre_write_sha256":pre,"modified_sha256":mod,"original_sha256":orig,"framework_notes_version":VERSION,"existing_tables_verified":len(pre_dig),"meta_intact":meta_ok,"framework_notes_intact":fn_ok},fh,indent=1)
 print("writeback_quotient_witness: success mod_sha=%s pre_sha=%s orig_sha=%s"%(mod,pre,orig))
if __name__=='__main__': main()
