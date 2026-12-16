#!/usr/bin/env python3
"""Quotient witness audit on exhaustive small-core census stage1-unsaturated cores."""
import json, sys, os, time, multiprocessing as mp
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
import exhaustive_small_core_census as esc
from quotient_lower_bound_audit import analyze
from smart_large_sa_search import worker_init
OUT=os.path.join(ROOT,'output')
def main():
    t0=time.time()
    c=json.load(open(os.path.join(OUT,'exhaustive_small_core_census.json')))
    uns=[r for r in c['records'] if r.get('stage1') and r.get('exact_l3',{}).get('status')=='OK'
         and (r['exact_l3'].get('saturation_ball_over_order') or 1)<0.5]
    need={r['cid'] for r in uns}
    cores,_=esc.enumerate_canonical()
    by={x['cid']:x for x in cores}
    tasks=[(cid,by[cid]['A'],by[cid]['trans'],by[cid]['out']) for cid in sorted(need) if cid in by]
    print('matched',len(tasks),'of',len(need),'enum time',round(time.time()-t0,1),flush=True)
    ctx=mp.get_context('spawn'); res={}
    with ctx.Pool(4,initializer=worker_init) as pool:
        for nm,r in pool.imap_unordered(analyze,tasks,chunksize=1):
            res[nm]=r
    ok=[(nm,r) for nm,r in res.items() if r.get('status')=='OK']
    lbs=[r['max_quotient_lower_bound'] for nm,r in ok]
    fails=[(nm,r) for nm,r in ok if r['max_quotient_lower_bound']<17]
    out={'n':len(tasks),'ok':len(ok),'ge17':sum(1 for x in lbs if x>=17),
         'min':min(lbs) if lbs else None,'max':max(lbs) if lbs else None,
         'fails':[{'cid':nm,'result':r} for nm,r in fails],
         'records':[{'cid':nm,'result':r} for nm,r in ok]}
    json.dump(out,open(os.path.join(OUT,'quotient_witness_census_small.json'),'w'),indent=1)
    print('ok',len(ok),'ge17',out['ge17'],'min',out['min'],'max',out['max'],'elapsed',round(time.time()-t0,1))
    for nm,r in fails:
        print('FAIL',nm,r)
if __name__=='__main__': main()
