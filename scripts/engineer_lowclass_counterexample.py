#!/usr/bin/env python3
"""Engineer low-conjugacy-class automaton mutants around longrun_03 to test barrier."""
import json, os, sys, time, multiprocessing as mp, collections
import numpy as np
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
import long_candidate_run as lcr
from smart_large_sa_search import screen_chunk, worker_init, table_valid, structured_variants
from atlas_gap_bound_audit import collect_tables
OUT=os.path.join(ROOT,'output')
def ball_batch(batch):
    out=[]
    for r in batch:
        A=r['A']; S=len(r['trans']); m=3 if A==3 and S>3 else (4 if A==3 else (6 if A==2 else 3))
        try:
            b=lcr.ball_census_np(r['trans'],r['out'],A,m,8,cap=15000)
        except Exception as e:
            b={'status':'ERR','note':str(e)}
        out.append((r['hash'],b))
    return out
def main():
    t0=time.time()
    entries,uniq=collect_tables(); by={u['name']:u for u in uniq}
    parent=dict(by['longrun_03_d7a1e5a3'])
    parent['hash']=lcr.table_hash(parent['trans'],parent['out'])
    rng=np.random.default_rng(20261216)
    pool={parent['hash']:parent}
    # structured variants + random mutations
    try:
        sv=structured_variants(parent)
        for v in sv:
            h=lcr.table_hash(v['trans'],v['out']); pool.setdefault(h,dict(v,S=v['S'],A=v['A'],hash=h))
    except Exception: pass
    for _ in range(6000):
        nt,no=lcr.mutate((parent['trans'],parent['out']),parent['S'],parent['A'],rng)
        if table_valid({'S':parent['S'],'A':parent['A'],'trans':nt,'out':no}):
            h=lcr.table_hash(nt,no)
            if h not in pool:
                pool[h]={'hash':h,'S':parent['S'],'A':parent['A'],'trans':nt,'out':no}
            if len(pool)>=6000: break
    items=list(pool.values()); print('pool',len(items),flush=True)
    chunks=[items[i:i+40] for i in range(0,len(items),40)]
    ctx=mp.get_context('spawn'); screened=[]
    with ctx.Pool(4,initializer=worker_init) as px:
        for sub in px.imap_unordered(screen_chunk,chunks):
            screened.extend(sub)
    print('screened',len(screened),'t',round(time.time()-t0,1),flush=True)
    cand=[]
    for r in screened:
        rows=r.get('rows') or []
        if len(rows)>=3 and rows[2].get('status')==0 and rows[2].get('order',0)>0:
            f=r.get('features') or {}
            if f.get('n_ok',0)>=2 and not f.get('finite'):
                cand.append(r)
    cand.sort(key=lambda r:(r['rows'][2]['classes'],r['rows'][2]['order'],r['hash']))
    print('candidates',len(cand),'best K3',[(r['rows'][2]['classes'],r['rows'][2]['order'],r['hash'][:10]) for r in cand[:10]],flush=True)
    sel=cand[:160]
    bjobs=[sel[i::4] for i in range(4)]
    bmap={}
    with ctx.Pool(4,initializer=worker_init) as px:
        for sub in px.map(ball_batch,bjobs):
            for h,b in sub: bmap[h]=b
    out=[]
    for r in sel:
        b=bmap.get(r['hash']) or {}; f=r.get('features') or {}; rows=r['rows']
        K3=rows[2]['classes']; order3=rows[2]['order']
        beta=b.get('beta',0.0) if b.get('status')=='OK' else 0.0
        ratio=b.get('ball_last_ratio') or 0.0
        capped=bool(b.get('ball_capped'))
        sat=b.get('ball',0)/order3 if b.get('status')=='OK' and order3 else None
        s1=bool(b.get('status')=='OK' and (not f.get('finite')) and beta>0.6 and ratio>1.5 and not capped)
        unsat=bool(sat is not None and sat<0.5)
        out.append({'hash':r['hash'],'K3':K3,'order3':order3,'rows':rows,'features':f,'ball':{k:b.get(k) for k in ('status','ball','types','max_fiber','beta','margin','h_type','ball_last_ratio','ball_capped')},'saturation':sat,'stage1':s1,'unsat':unsat})
    out.sort(key=lambda x:(not x['unsat'],not x['stage1'],x['K3'],x['hash']))
    summary={'elapsed':round(time.time()-t0,2),'pool':len(items),'screened':len(screened),'cand':len(cand),
             'n_K3_le16':sum(1 for x in out if x['K3']<=16),
             'n_stage1_unsat':sum(1 for x in out if x['stage1'] and x['unsat']),
             'n_stage1_unsat_K_le25':sum(1 for x in out if x['stage1'] and x['unsat'] and x['K3']<=25),
             'top':out[:40]}
    json.dump(summary,open(os.path.join(OUT,'engineer_lowclass_counterexample.json'),'w'),indent=1)
    print({k:v for k,v in summary.items() if k!='top'})
    for x in out[:15]:
        print('CAND',x['hash'][:10],'K3',x['K3'],'ord',x['order3'],'ball',x['ball'].get('ball'),'beta',round(x['ball'].get('beta') or 0,3),'ratio',round(x['ball'].get('ball_last_ratio') or 0,2),'h_t',round(x['ball'].get('h_type') or 9,3),'m',round(x['ball'].get('margin') or 9,3),'sat',round(x['saturation'] or 9,2),'s1',x['stage1'],'unsat',x['unsat'])
if __name__=='__main__': main()
