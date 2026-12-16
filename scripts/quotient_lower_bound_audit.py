#!/usr/bin/env python3
"""Test conjugation-invariant quotient lower bounds E_cl(B) >= E_cl(Q, image B)
for the 26 unsaturated stage-1 atlas examples."""
import json, math, os, sys, collections, multiprocessing as mp, time
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
import independent_revalidate_round3 as ir
from atlas_gap_bound_audit import collect_tables
from smart_large_sa_search import worker_init
OUT=os.path.join(ROOT,'output')
def comp(a,b): return ir.compose(a,b)
def invp(a): return ir.inv_perm(a)
def subgroup_closure(gens, ident):
    S={ident}; st=[ident]
    gl=list(gens)
    while st:
        x=st.pop()
        for g in gl:
            y=comp(g,x)
            if y not in S: S.add(y); st.append(y)
    return S
def normal_subgroup(init_gens, Ggens):
    if not init_gens: return {tuple(range(len(Ggens[0])))}
    ident=tuple(range(len(Ggens[0])))
    Gp=list(Ggens)+[invp(g) for g in Ggens]
    # conjugate closure candidate
    cand=set(); st=list(init_gens)
    while st:
        x=st.pop()
        if x in cand: continue
        cand.add(x)
        for s in Gp:
            y=comp(comp(s,x),invp(s))
            if y not in cand: st.append(y)
    chosen=[]; S={ident}
    for g in list(cand):
        if g in S: continue
        chosen.append(g)
        S=subgroup_closure(chosen, ident)
    return S
def quotient_stats(Nset, elems, perms, ball, ident):
    coset_of={}; reps=[]
    for g in elems:
        if g in coset_of: continue
        cid=len(reps); reps.append(g)
        for n in Nset:
            coset_of[comp(g,n)]=cid
    q=len(reps)
    ballc={coset_of[b] for b in ball if b in coset_of}
    par=list(range(q))
    def find(x):
        while par[x]!=x:
            par[x]=par[par[x]]; x=par[x]
        return x
    def union(a,b):
        ra,rb=find(a),find(b)
        if ra!=rb: par[rb]=ra
    Gp=perms+[invp(g) for g in perms]
    for c,x in enumerate(reps):
        for s in Gp:
            y=comp(comp(s,x),invp(s))
            union(c,coset_of[y])
    roots={find(c) for c in range(q)}
    ball_roots={find(c) for c in ballc}
    return {'Q_size':q,'K_Q':len(roots),'E_cl_Q':len(ball_roots),'ball_cosets':len(ballc)}
def analyze(args):
    name, A, trans, out = args
    S=len(trans); m=3; ident=tuple(range(A**m))
    perms=[ir.level_perm(trans,out,s,m,A) for s in range(S)]
    seen={ident}; elems=[ident]; fr=[ident]
    while fr:
        nxt=[]
        for g in fr:
            for s in perms:
                h=comp(s,g)
                if h not in seen:
                    seen.add(h); elems.append(h); nxt.append(h)
                    if len(elems)>50000:
                        return name,{'status':'ORDER_BOUND'}
        fr=nxt
    order=len(elems)
    ball={ident}; fr=[ident]
    for R in range(1,9):
        nxt=[]
        for x in fr:
            for g in perms+[invp(p) for p in perms]:
                y=comp(g,x)
                if y not in ball: ball.add(y); nxt.append(y)
        fr=nxt
        if not nxt: break
    def comm(a,b): return comp(comp(invp(a),invp(b)),comp(a,b))
    def inv_set(s):
        return {invp(x) for x in s}
    quotients={}
    # derived
    comms=[comm(a,b) for a in perms for b in perms]
    D=normal_subgroup(comms,perms)
    quotients['derived']=quotient_stats(D,elems,perms,ball,ident)
    # center
    C={x for x in elems if all(comp(g,x)==comp(x,g) for g in perms)}
    quotients['center']=quotient_stats(C,elems,perms,ball,ident)
    # lower central gamma3, gamma4
    prev=D
    for k in range(3,6):
        if len(prev)<=3000:
            gens=[comm(p,x) for p in perms for x in prev]
        else:
            # sample generating-ish subset: use up to 200 elements
            xs=list(prev)[:200]
            gens=[comm(p,x) for p in perms for x in xs]
        N=normal_subgroup(gens,perms)
        if len(N)==len(prev): break
        quotients['gamma%d'%k]=quotient_stats(N,elems,perms,ball,ident)
        prev=N
        if len(N)<=1: break
    max_lb=max(q['E_cl_Q'] for q in quotients.values())
    if max_lb < 17:
        best_q = None; best_meta = None; seen_N = set()
        for x in elems:
            N = normal_subgroup([x], perms)
            fs = frozenset(N)
            if fs in seen_N or len(N) == order:
                continue
            seen_N.add(fs)
            if len(N) <= 1:
                continue
            q = quotient_stats(N, elems, perms, ball, ident)
            if best_q is None or q['E_cl_Q'] > best_q['E_cl_Q']:
                best_q = q; best_meta = {'N_size': len(N)}
        if best_q is not None:
            quotients['cyclic_normal_closure_best'] = dict(best_q, **best_meta)
            max_lb = max(max_lb, best_q['E_cl_Q'])
    return name,{'status':'OK','order':order,'ball':len(ball),'quotients':quotients,
                 'max_quotient_lower_bound':max_lb}
def main():
    t0=time.time()
    bi=json.load(open(os.path.join(OUT,'ball_intersection_audit.json')))
    uns_names={r['name'] for r in bi['records'] if r['stage1'] and r['saturation']<0.5}
    entries,uniq=collect_tables(); by={u['name']:u for u in uniq}
    tasks=[(nm,by[nm]['A'],by[nm]['trans'],by[nm]['out']) for nm in sorted(uns_names) if nm in by]
    print('targets',len(tasks),flush=True)
    ctx=mp.get_context('spawn'); res={}
    with ctx.Pool(4,initializer=worker_init) as pool:
        for nm,r in pool.imap_unordered(analyze,tasks,chunksize=1):
            res[nm]=r
            print('done',nm,r.get('status'),'max_lb',r.get('max_quotient_lower_bound'),flush=True)
    recs=[]
    for nm in sorted(uns_names):
        r=res.get(nm,{'status':'MISSING'})
        recs.append({'name':nm,'result':r})
    ok=[r for r in recs if r['result'].get('status')=='OK']
    all_lbs=[r['result']['max_quotient_lower_bound'] for r in ok]
    out={'elapsed_seconds':round(time.time()-t0,2),'n_targets':len(tasks),
         'n_ok':len(ok),'bound_ge_17':sum(1 for x in all_lbs if x>=17),
         'min_lb':min(all_lbs) if all_lbs else None,'max_lb':max(all_lbs) if all_lbs else None,
         'records':recs}
    json.dump(out,open(os.path.join(OUT,'quotient_lower_bound_audit.json'),'w'),indent=1)
    print(json.dumps({k:v for k,v in out.items() if k!='records'},indent=1))
    for r in ok:
        resd=r['result']; qs=resd['quotients']
        best=max(qs.items(),key=lambda kv:kv[1]['E_cl_Q'])
        print('LB',r['name'],'order',resd['order'],'maxlb',resd['max_quotient_lower_bound'],'best',best[0],best[1])
if __name__=='__main__': main()
