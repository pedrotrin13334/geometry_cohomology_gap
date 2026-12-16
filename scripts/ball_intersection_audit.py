#!/usr/bin/env python3
"""Ball-conjugacy-class intersection audit on exact atlas examples."""
import json, math, os, sys, collections, multiprocessing as mp, time
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
import independent_revalidate_round3 as ir
from atlas_gap_bound_audit import collect_tables
from smart_large_sa_search import worker_init
OUT=os.path.join(ROOT,'output')
def metrics_task(args):
    h,trans,out,A=args
    S=len(trans); m=3; perms=[ir.level_perm(trans,out,s,m,A) for s in range(S)]
    n=A**m; ident=tuple(range(n)); seen={ident}; elems=[ident]; fr=[ident]
    while fr:
        nxt=[]
        for g in fr:
            for s in perms:
                x=ir.compose(s,g)
                if x not in seen:
                    seen.add(x); elems.append(x); nxt.append(x)
                    if len(elems)>50000:
                        return h,{'status':'ORDER_BOUND'}
        fr=nxt
    order=len(elems); idx={g:i for i,g in enumerate(elems)}; gens=perms+[ir.inv_perm(p) for p in perms]
    par=list(range(order))
    def find(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    def union(a,b):
        ra,rb=find(a),find(b)
        if ra!=rb: par[rb]=ra
    for gi,g in enumerate(elems):
        for s in gens: union(gi,idx[ir.compose(ir.compose(s,g),ir.inv_perm(s))])
    cid=[find(i) for i in range(order)]; sizes=collections.Counter(cid)
    ball={ident}; fr=[ident]; rows=[]
    for R in range(1,9):
        nxt=[]
        for x in fr:
            for g in gens:
                y=ir.compose(g,x)
                if y not in ball: ball.add(y); nxt.append(y)
        fr=nxt
        cnt=collections.Counter(cid[idx[y]] for y in ball)
        inter=sorted(cnt.values())
        E_cl=len(cnt); maxi=inter[-1]; maxcls=max(sizes[c] for c in cnt)
        sum_sq=sum(a*a for a in inter)
        H_cls=-sum((a/len(ball))*math.log(a/len(ball)) for a in inter) if inter else 0.0
        cs_lower=(len(ball)*len(ball))/sum_sq if sum_sq else 0.0
        sat=len(ball)/order
        max_fill=max((a/sizes[c]) for c,a in cnt.items())
        max_fill_ratio=max_fill/sat if sat>0 else None
        rows.append({'R':R,'ball':len(ball),'E_cl':E_cl,'max_inter':maxi,
                     'max_inter_frac':maxi/len(ball),
                     'lower_h':math.log(len(ball)/maxi)/R,
                     'cs_lower_h':math.log(cs_lower)/R if cs_lower>0 else 0.0,
                     'h_exact':math.log(E_cl)/R,
                     'H_class':H_cls,
                     'H_ge_log17':H_cls>=math.log(17),
                     'max_class_size':maxcls,
                     'saturation':sat,'max_fill_ratio':max_fill_ratio})
        if not nxt: break
    return h,{'status':'OK','order':order,'out':rows}
def main():
    t0=time.time()
    audit=json.load(open(os.path.join(OUT,'atlas_gap_bound_audit.json')))
    exok={r['hash']:r for r in audit['records'] if r['exact_l3'].get('status')=='OK'}
    entries,uniq=collect_tables()
    tasks=[(u['hash'],u['trans'],u['out'],u['A']) for u in uniq if u['hash'] in exok]
    ctx=mp.get_context('spawn'); res={}
    with ctx.Pool(4,initializer=worker_init) as pool:
        for h,r in pool.imap_unordered(metrics_task,tasks,chunksize=2): res[h]=r
    recs=[]
    for h,r in res.items():
        if r.get('status')!='OK': continue
        a=exok[h]; ex=a['exact_l3']; f=a['features']
        final=r['out'][-1]
        recs.append({'hash':h,'name':a['name'],'kind':a['kind'],'S':a['S'],'A':a['A'],
                     'beta':ex['beta'],'h_type':ex['h_type'],'margin':ex['margin'],
                     'h_exact':ex['h_exact'],'saturation':ex['saturation_ball_over_order'],
                     'stage1':ex['stage1'],'stage2':ex['stage2'],
                     'rows':r['out'],'final':final})
    uns_s1=[r for r in recs if r['stage1'] and r['saturation']<0.5]
    out={'n':len(recs),'elapsed':round(time.time()-t0,2),
         'stage1_unsat_n':len(uns_s1),
         'stage1_unsat_lower_h_min':min((r['final']['lower_h'] for r in uns_s1),default=None),
         'stage1_unsat_cs_lower_h_min':min((r['final']['cs_lower_h'] for r in uns_s1),default=None),
         'stage1_unsat_cs_gt035':sum(1 for r in uns_s1 if r['final']['cs_lower_h']>0.35),
         'stage1_unsat_h_exact_min':min((r['h_exact'] for r in uns_s1),default=None),
         'stage1_unsat_lower_h_gt035':sum(1 for r in uns_s1 if r['final']['lower_h']>0.35),
         'stage1_unsat_max_inter_frac_max':max((r['final']['max_inter_frac'] for r in uns_s1),default=None),
         'stage1_unsat_max_fill_ratio_max':max((r['final']['max_fill_ratio'] for r in uns_s1 if r['final']['max_fill_ratio'] is not None),default=None),
         'stage1_unsat_max_fill_ratio_min':min((r['final']['max_fill_ratio'] for r in uns_s1 if r['final']['max_fill_ratio'] is not None),default=None),
         'stage1_unsat_H_class_min':min((r['final']['H_class'] for r in uns_s1),default=None),
         'stage1_unsat_H_ge_log17':sum(1 for r in uns_s1 if r['final']['H_ge_log17']),
         'records':recs}
    json.dump(out,open(os.path.join(OUT,'ball_intersection_audit.json'),'w'),indent=1)
    print({k:v for k,v in out.items() if k!='records'})
    for r in sorted(uns_s1,key=lambda r:r['final']['lower_h'])[:15]:
        fin=r['final']
        print('UNS',r['name'],'S',r['S'],'A',r['A'],'beta',round(r['beta'],3),'h_ex',round(r['h_exact'],3),
              'low_h',round(fin['lower_h'],3),'max_frac',round(fin['max_inter_frac'],3),'max_inter',fin['max_inter'],'maxcls',fin['max_class_size'],'sat',round(r['saturation'],2))
if __name__=='__main__': main()
