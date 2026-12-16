#!/usr/bin/env python3
"""Test quotient-witness property on all exact-rerank stage1-unsaturated cores."""
import json, os, sys, multiprocessing as mp, time
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
from quotient_lower_bound_audit import analyze
from smart_large_sa_search import worker_init
OUT=os.path.join(ROOT,'output')
def main():
    t0=time.time()
    d=json.load(open(os.path.join(OUT,'exact_class_rerank_results.json')))
    cores=[c for c in d['all_cores_summary']
           if c.get('proxy_stage1') and c.get('l3_status')=='OK'
           and c.get('l3_saturation') is not None and c['l3_saturation']<0.5
           and c.get('core_trans') is not None and c.get('reduced_states')<=8]
    tasks=[(c['core_id'],c['A'],c['core_trans'],c['core_out']) for c in cores]
    print('targets',len(tasks),flush=True)
    ctx=mp.get_context('spawn'); res={}
    with ctx.Pool(4,initializer=worker_init) as pool:
        for i,(nm,r) in enumerate(pool.imap_unordered(analyze,tasks,chunksize=1)):
            res[nm]=r
            if (i+1)%10==0:
                print('done',i+1,'/',len(tasks),'elapsed',round(time.time()-t0,1),flush=True)
    recs=[]
    for c in cores:
        nm=c['core_id']; r=res.get(nm,{'status':'MISSING'})
        recs.append({'core_id':nm,'A':c['A'],'r':c['reduced_states'],
                     'l3_order':c.get('l3_order'),'l3_classes':c.get('l3_classes_total'),
                     'l3_h_exact':c.get('l3_h_exact'),'l3_sat':c.get('l3_saturation'),
                     'proxy_beta':c.get('proxy_ball_beta'),'proxy_h_type':c.get('proxy_ball_h_type'),
                     'result':r})
    ok=[r for r in recs if r['result'].get('status')=='OK']
    lbs=[r['result']['max_quotient_lower_bound'] for r in ok]
    fails=[r for r in ok if r['result']['max_quotient_lower_bound']<17]
    out={'elapsed_seconds':round(time.time()-t0,2),'n_targets':len(tasks),'n_ok':len(ok),
         'n_ge17':sum(1 for x in lbs if x>=17),'n_fail_lt17':len(fails),
         'min_lb':min(lbs) if lbs else None,'max_lb':max(lbs) if lbs else None,
         'fails':fails,'records':recs}
    json.dump(out,open(os.path.join(OUT,'quotient_witness_census.json'),'w'),indent=1)
    print({k:v for k,v in out.items() if k not in ('records','fails')},flush=True)
    for r in fails:
        print('FAIL',r['core_id'],'A',r['A'],'r',r['r'],'order',r['l3_order'],'hex',r['l3_h_exact'],
              'maxlb',r['result']['max_quotient_lower_bound'],'quotients',r['result'].get('quotients'),flush=True)
if __name__=='__main__': main()
