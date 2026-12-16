#!/usr/bin/env python3
"""Local S=3 extensions of the unique unsaturated exact-poor A=3/S=2 core.

Parent core (from exact_class_rerank core 813bb90ab54c / A3S2_0093):
trans [[1,1,0],[0,0,0]], out [[1,0,2],[0,2,1]] (orders 6,18,54; ball/order .315).
Enumerate S=3 tables keeping states 0,1 as parent, adding state 2 with any
output permutation (6) and any transition row over {0,1,2} (27), optionally
redirecting one old transition entry to state 2 (6 choices) -> up to 972
variants.  C-screen, ball census, exact level-3 checks; look for a
counterexample to the beta/h_exact frontier. No atlas writes.
"""
import itertools, json, math, os, sys, time, multiprocessing as mp
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
import long_candidate_run as lcr
from smart_large_sa_search import screen_chunk, worker_init
from exact_class_rerank import exact_group_ball
OUT=os.path.join(ROOT,'output')
def gen_tables():
    t0=[1,1,0]; t1=[0,0,0]; o0=[1,0,2]; o1=[0,2,1]
    perms=[list(p) for p in itertools.permutations(range(3))]
    tables={}
    for o2 in perms:
        for tr2 in itertools.product(range(3),repeat=3):
            for mod in [-1,0,1,2,3,4,5]:
                tr=[t0[:],t1[:],list(tr2)]
                if mod>=0:
                    # mod encodes (row 0..1, col 0..2) = mod (0..5) mapping row*3+col
                    row=mod//3; col=mod%3
                    tr[row][col]=2
                ou=[o0[:],o1[:],o2[:]]
                h=lcr.table_hash(tr,ou)
                tables[h]=(tr,ou,mod)
    return [(h,tr,ou,mod) for h,(tr,ou,mod) in tables.items()]
def ball_batch(batch):
    out=[]
    for h,tr,ou,A,S in batch:
        b=lcr.ball_census_np(tr,ou,A,4 if A==3 else 3,8,cap=15000)
        out.append((h,b))
    return out
def exact_batch(batch):
    out=[]
    for h,tr,ou,A in batch:
        t=time.time(); res=exact_group_ball(tr,ou,A,3,R=8,order_cap=50000,ball_cap=15000,states_cap=4)
        res['elapsed_sec']=round(time.time()-t,3)
        out.append((h,res))
    return out
def main():
    t0=time.time(); tabs=gen_tables()
    print('variants',len(tabs),flush=True)
    ctx=mp.get_context('spawn')
    chunk=40
    chunks=[tabs[i:i+chunk] for i in range(0,len(tabs),chunk)]
    screened=[]
    rec_chunks=[[{'S':len(tr),'A':3,'trans':tr,'out':ou,'mod':mod,'hint':h} for h,tr,ou,mod in ch] for ch in chunks]
    with ctx.Pool(4,initializer=worker_init) as pool:
        for sub in pool.imap_unordered(screen_chunk,rec_chunks):
            screened.extend(sub)
    print('screened',len(screened),'elapsed',round(time.time()-t0,1),flush=True)
    # ball census all with A=3 S=3 (m=4)
    jobs=[]
    meta={}
    for r in screened:
        h=r['hash']; tr=r['trans']; ou=r['out']; S=len(tr); A=r['A']
        meta[h]=r
        if S<=4:
            jobs.append((h,tr,ou,A,S))
    balls={}
    bchunks=[jobs[i::4] for i in range(4)]
    with ctx.Pool(4,initializer=worker_init) as pool:
        for sub in pool.map(ball_batch, bchunks):
            for h,b in sub:
                balls[h]=b
    recs=[]
    for h,r in meta.items():
        b=balls.get(h) or {}
        f=r.get('features') or {}
        if b.get('status')=='OK':
            beta=b.get('beta',0.0); ht=b.get('h_type',9); margin=b.get('margin',9)
            s1=bool((not f.get('finite')) and beta>0.6 and (b.get('ball_last_ratio') or 0)>1.5 and not b.get('ball_capped'))
            s2=bool(not b.get('ball_capped') and ht<=0.35 and margin<=0.05)
            recs.append({'hash':h,'S':len(r['trans']),'A':r['A'],'rows':r['rows'],
                         'features':f,'ball':b,'s1':s1,'s2':s2,
                         'trans':r['trans'],'out':r['out']})
    # choose exact-check set: promising h_type<=.35 or beta>=.35 or parent-like low ht
    cand=[r for r in recs if (r['ball'].get('h_type',9)<=0.4 or r['ball'].get('beta',0)>=0.35 or r['s1'] or r['s2'])]
    cand.sort(key=lambda r:(not r['s1'], not (r['ball'].get('h_type',9)<=0.4), r['ball'].get('beta',0), r['hash']))
    check=cand[:120]
    ex_tasks=[(r['hash'],r['trans'],r['out'],r['A']) for r in check]
    exmap={}
    if ex_tasks:
        echo=[ex_tasks[i::4] for i in range(4)]
        with ctx.Pool(4,initializer=worker_init) as pool:
            for sub in pool.map(exact_batch, echo):
                for h,res in sub: exmap[h]=res
    # also save full table info for recs
    byhash={r['hash']:r for r in meta.values()}
    out=[]
    for r in recs:
        h=r['hash']; rr=byhash[h]
        item=dict(r); item['trans']=rr['trans']; item['out']=rr['out']
        item['exact_l3']=exmap.get(h)
        out.append(item)
    # stats
    uns=[]; bp=[]
    for r in out:
        ex=r.get('exact_l3') or {}
        if ex.get('status')=='OK':
            sat=ex.get('saturation_ball_over_order'); he=ex.get('h_exact_final'); beta=r['ball'].get('beta')
            if sat is not None and sat<0.5:
                if beta and beta>=0.4: bp.append((he,beta,r))
                if he is not None and he<=0.35 and r['s1']: uns.append(r)
    summary={'generated_at':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),
             'script':'scripts/gap_bound_local_counterexample.py','elapsed_seconds':round(time.time()-t0,2),
             'variants':len(tabs),'screened':len(screened),'ball_ok':len(recs),
             'exact_checked':len(exmap),'exact_ok':sum(1 for r in exmap.values() if r.get('status')=='OK'),
             'stage1':sum(1 for r in out if r['s1']),'stage2':sum(1 for r in out if r['s2']),
             'exact_gate_pass':len(uns),
             'beta_ge_04_unsat_min_h_exact':min((x[0] for x in bp),default=None),
             'beta_ge_04_unsat_points':len(bp),
             'top':[{k:v for k,v in r.items() if k not in ('trans','out')} for r in sorted(out,key=lambda r:(r['ball'].get('beta',0) - (r.get('exact_l3') or {}).get('h_exact_final',0)),reverse=True)[:30]]}
    json.dump(summary,open(os.path.join(OUT,'gap_bound_local_counterexample.json'),'w'),indent=1)
    print('done', {k:v for k,v in summary.items() if k not in ('top',)}, flush=True)
    for r in sorted(out,key=lambda r:r['ball'].get('beta',0),reverse=True)[:10]:
        ex=r.get('exact_l3') or {}
        print('TOP',r['hash'][:10],'S',r['S'],'beta',round(r['ball'].get('beta',0),3),
              'ht',round(r['ball'].get('h_type',9),3),'m',round(r['ball'].get('margin',9),3),
              's1',r['s1'],'s2',r['s2'],'ex',ex.get('status'),'h',ex.get('h_exact_final'),'sat',ex.get('saturation_ball_over_order'))
if __name__=='__main__': main()
