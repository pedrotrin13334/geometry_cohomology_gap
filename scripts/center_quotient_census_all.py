#!/usr/bin/env python3
"""Center-quotient witness census over all exact census cores in exhaustive_small_core_census."""
import json, os, sys, time, collections, multiprocessing as mp
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
import independent_revalidate_round3 as ir
import exhaustive_small_core_census as esc
from quotient_lower_bound_audit import quotient_stats, normal_subgroup
from smart_large_sa_search import worker_init
OUT=os.path.join(ROOT,'output')
def worker(args):
    cid,A,tr,ou=args; S=len(tr); m=3; ident=tuple(range(A**m))
    perms=[ir.level_perm(tr,ou,s,m,A) for s in range(S)]
    seen={ident}; elems=[ident]; fr=[ident]
    while fr:
        nxt=[]
        for g in fr:
            for s in perms:
                h=ir.compose(s,g)
                if h not in seen:
                    seen.add(h); elems.append(h); nxt.append(h)
                    if len(elems)>50000: return cid,{'status':'ORDER_BOUND'}
        fr=nxt
    order=len(elems)
    ball={ident}; fr=[ident]
    for R in range(1,9):
        nxt=[]
        for x in fr:
            for g in perms+[ir.inv_perm(p) for p in perms]:
                y=ir.compose(g,x)
                if y not in ball: ball.add(y); nxt.append(y)
        fr=nxt
        if not nxt: break
    C={x for x in elems if all(ir.compose(g,x)==ir.compose(x,g) for g in perms)}
    qz=quotient_stats(C,elems,perms,ball,ident)
    res={'status':'OK','order':order,'ball':len(ball),'center_size':len(C),'center_quotient':qz}
    if qz['E_cl_Q']<17:
        # look for some proper quotient witness via cyclic normal closures
        best=None; bestN=None; seenN=set()
        for x in elems:
            N=normal_subgroup([x],perms)
            fs=frozenset(N)
            if len(N)>=order or len(N)<=1 or fs in seenN: continue
            seenN.add(fs)
            q=quotient_stats(N,elems,perms,ball,ident)
            if best is None or q['E_cl_Q']>best['E_cl_Q']:
                best=q; bestN=len(N)
        res['fallback_best']=best; res['fallback_N_size']=bestN
    return cid,res
def main():
    t0=time.time()
    c=json.load(open(os.path.join(OUT,'exhaustive_small_core_census.json')))
    need={r['cid'] for r in c['records'] if r.get('exact_l3',{}).get('status')=='OK'}
    cores,_=esc.enumerate_canonical(); by={x['cid']:x for x in cores}
    tasks=[(cid,by[cid]['A'],by[cid]['trans'],by[cid]['out']) for cid in sorted(need) if cid in by]
    print('targets',len(tasks),flush=True)
    ctx=mp.get_context('spawn'); res={}
    with ctx.Pool(4,initializer=worker_init) as pool:
        for i,(cid,r) in enumerate(pool.imap_unordered(worker,tasks,chunksize=1)):
            res[cid]=r
            if (i+1)%50==0: print('done',i+1,'/',len(tasks),'elapsed',round(time.time()-t0,1),flush=True)
    ok=[(cid,r) for cid,r in res.items() if r.get('status')=='OK']
    fails=[(cid,r) for cid,r in ok if r['center_quotient']['E_cl_Q']<17]
    out={'elapsed_seconds':round(time.time()-t0,2),'n_targets':len(tasks),'n_ok':len(ok),
         'center_witness_ge17':sum(1 for cid,r in ok if r['center_quotient']['E_cl_Q']>=17),
         'center_failures':len(fails),
         'center_min':min((r['center_quotient']['E_cl_Q'] for cid,r in ok),default=None),
         'failure_records':[{'cid':cid,'result':r} for cid,r in fails],
         'records':[{'cid':cid,'result':r} for cid,r in ok]}
    # separate failures where fallback also <17
    out['fallback_below17']=sum(1 for cid,r in fails if (r.get('fallback_best') or {}).get('E_cl_Q',0)<17)
    json.dump(out,open(os.path.join(OUT,'center_quotient_census_all.json'),'w'),indent=1)
    print({k:v for k,v in out.items() if k not in ('records','failure_records')},flush=True)
    for cid,r in fails[:30]:
        print('CF',cid,'order',r['order'],'ball',r['ball'],'Z',r['center_size'],'center_q',r['center_quotient'],'fallback',r.get('fallback_best'),flush=True)
if __name__=='__main__': main()
