#!/usr/bin/env python3
"""Audit the entropy-gap / beta-h_exact bound on explicit atlas examples.

Collects all explicit Mealy tables from results/atlas/*.json representative
records plus mealy seeds in seed_registry, dedupes raw tables, runs C-core
levels 1..3, and for completed level-3 groups computes the exact level-3
word-ball metrics (R=8): order, classes, cycle types, exact classes met,
beta, h_type, h_exact, margin, saturation, last_ratio. No atlas writes.
"""
import argparse, collections, csv, glob, hashlib, json, math, os, sqlite3, sys, time
import multiprocessing as mp
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
import long_candidate_run as lcr
import independent_revalidate_round3 as ir
from post_run_filter import seed_to_table0
from smart_large_sa_search import worker_init, atomic_json
DB=os.path.join(ROOT,'results','atlas','atlas.sqlite')
OUT=os.path.join(ROOT,'output')

def collect_tables():
    entries=[]
    # representative files with explicit trans/outs
    for p in sorted(glob.glob(os.path.join(ROOT,'results','atlas','*.json'))):
        try:
            d=json.load(open(p))
        except Exception:
            continue
        if not isinstance(d,dict) or 'representatives' not in d: continue
        for name,v in d.get('representatives',{}).items():
            if not isinstance(v,dict) or v.get('trans') is None or v.get('outs') is None:
                continue
            tr=v['trans']; ou=v['outs']
            try:
                if isinstance(tr,str): tr=json.loads(tr)
                if isinstance(ou,str):
                    import ast
                    parsed=ast.literal_eval(ou)
                    ou=[o if isinstance(o,str) else '('+','.join(map(str,o))+')' for o in parsed]
                else:
                    ou=[str(o) for o in ou]
                if not isinstance(tr,list) or not tr: continue
                A=int(d.get('alphabet',len(tr[0])))
                trans=[[int(x)-1 for x in row] for row in tr]
                out=[lcr.parse_cycle_images(o,A) for o in ou]
                if len(trans)!=len(out): continue
                if any(len(r)!=A for r in trans) or any(sorted(r)!=list(range(A)) for r in out): continue
                if any(not (0<=x<len(trans)) for r in trans for x in r): continue
                entries.append({'name':name,'kind':'atlas_rep','source_file':os.path.relpath(p,ROOT),
                                'S':len(trans),'A':A,'trans':trans,'out':out})
            except Exception:
                continue
    # mealy seeds from seed_registry batches
    con=sqlite3.connect(DB)
    rows=con.execute('select name,kind,source_batch from seed_registry').fetchall()
    con.close()
    batch_cache={}
    for name,kind,batch in rows:
        if kind!='mealy': continue
        p=os.path.join(ROOT,batch)
        if p not in batch_cache:
            batch_cache[p]=json.load(open(p)).get('seeds',[]) if os.path.exists(p) else []
        s=next((x for x in batch_cache[p] if x.get('name')==name),None)
        if s is None: continue
        try:
            tr,ou,A=seed_to_table0(s)
            entries.append({'name':name,'kind':'atlas_seed','source_file':batch,
                            'S':len(tr),'A':A,'trans':tr,'out':ou})
        except Exception:
            pass
    # dedupe raw tables
    byhash={}
    for e in entries:
        h=lcr.table_hash(e['trans'],e['out'])
        if h not in byhash:
            byhash[h]=dict(e,hash=h,aliases=[e['name']])
        else:
            byhash[h]['aliases'].append(e['name'])
    return entries, list(byhash.values())

def ccore_task(args):
    h,S,A,trans,out=args
    rows=[]
    for n in (1,2,3):
        order,classes,status=lcr.automata_c.evaluate_level_batch(A,S,[(trans,out)],n,50000,50000,threads=1)[0]
        rows.append({'n':n,'order':int(order),'classes':int(classes),'status':int(status)})
    f=lcr.features(rows)
    return h,{'rows':rows,'features':f}

def exact_metrics(trans,out,A,R=8,order_cap=50000,ball_cap=25000):
    S=len(trans); m=3; n=A**m
    perms=[ir.level_perm(trans,out,s,m,A) for s in range(S)]
    ident=tuple(range(n)); seen={ident}; elems=[ident]; frontier=[ident]
    while frontier:
        nxt=[]
        for g in frontier:
            for s in perms:
                h=ir.compose(s,g)
                if h not in seen:
                    seen.add(h); elems.append(h); nxt.append(h)
                    if len(elems)>order_cap:
                        return {'status':'ORDER_BOUND','order_cap':order_cap,'elements_found':len(elems)}
        frontier=nxt
    order=len(elems); idx={g:i for i,g in enumerate(elems)}
    gens=perms+[ir.inv_perm(p) for p in perms]
    parent=list(range(order))
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]; x=parent[x]
        return x
    def union(a,b):
        ra,rb=find(a),find(b)
        if ra!=rb: parent[rb]=ra
    for gi,g in enumerate(elems):
        for s in gens:
            conj=ir.compose(ir.compose(s,g),ir.inv_perm(s))
            union(gi,idx[conj])
    cid=[find(i) for i in range(order)]
    classes_total=len(set(cid))
    ball={ident}; frontier=[ident]; seen_cls={cid[idx[ident]]}
    types={ir.cycle_type(ident)}; hist=collections.Counter()
    sizes=[1]; capped=False
    for r in range(1,R+1):
        nxt=[]
        for x in frontier:
            for g in gens:
                y=ir.compose(g,x)
                if y not in ball:
                    ball.add(y); nxt.append(y); seen_cls.add(cid[idx[y]])
                    ct=ir.cycle_type(y); types.add(ct); hist[ct]+=1
                    if len(ball)>=ball_cap:
                        capped=True; break
            if capped: break
        sizes.append(len(ball)); frontier=nxt
        if capped or not nxt: break
    Rf=len(sizes)-1
    ball_n=len(ball)
    E_type=len(types)
    E_cl=len(seen_cls)
    max_f=hist.most_common(1)[0][1] if hist else 1
    beta=math.log(ball_n)/Rf if Rf>0 else 0.0
    gamma_max=math.log(max_f)/Rf if Rf>0 and max_f>0 else 0.0
    h_type=math.log(E_type)/Rf if Rf>0 else 0.0
    h_exact=math.log(E_cl)/Rf if Rf>0 else 0.0
    sat=ball_n/order if order else None
    last_ratio=sizes[-1]/sizes[-2] if len(sizes)>=2 and sizes[-2] else None
    return {'status':'OK','level':m,'R_final':Rf,'order':order,'classes_total':classes_total,
            'ball':ball_n,'E_type':E_type,'E_cl':E_cl,'types':E_type,'max_fiber':max_f,
            'beta':beta,'gamma_max':gamma_max,'margin':beta-gamma_max,
            'h_type':h_type,'h_exact':h_exact,'saturation_ball_over_order':sat,
            'last_ratio':last_ratio,'ball_capped':capped,
            'exact_class_poor':h_exact<=0.35,
            'exact_unsaturated_class_poor':bool(h_exact<=0.35 and sat is not None and sat<0.5)}

def exact_task(args):
    h,trans,out,A=args
    t=time.time(); res=exact_metrics(trans,out,A)
    res['elapsed_sec']=round(time.time()-t,3)
    return h,res

def main():
    t0=time.time(); entries,uniq=collect_tables()
    print('explicit entries',len(entries),'unique tables',len(uniq),'elapsed',round(time.time()-t0,1),flush=True)
    ctx=mp.get_context('spawn')
    tasks=[(u['hash'],u['S'],u['A'],u['trans'],u['out']) for u in uniq]
    cmeta={}
    with ctx.Pool(4,initializer=worker_init) as pool:
        for h,res in pool.imap_unordered(ccore_task,tasks,chunksize=2):
            cmeta[h]=res
    print('ccore done elapsed',round(time.time()-t0,1),flush=True)
    # exact tasks only where level3 completed order<=50000
    etasks=[]
    for u in uniq:
        h=u['hash']; r3=cmeta[h]['rows'][2]
        if r3['status']==0 and 0<r3['order']<=50000:
            etasks.append((h,u['trans'],u['out'],u['A']))
    print('exact tasks',len(etasks),'of',len(uniq),flush=True)
    emeta={}
    with ctx.Pool(4,initializer=worker_init) as pool:
        for idx,(h,res) in enumerate(pool.imap_unordered(exact_task,etasks,chunksize=1)):
            emeta[h]=res
            if (idx+1)%50==0:
                print(' exact',idx+1,'/',len(etasks),'elapsed',round(time.time()-t0,1),flush=True)
    recs=[]
    for u in uniq:
        h=u['hash']; cm=cmeta[h]; rows=cm['rows']; f=cm['features']; ex=emeta.get(h)
        if ex is None:
            r3=rows[2]
            ex={'status':'ORDER_BOUND' if r3['status']!=0 else 'SKIPPED','order3_row':r3['order']}
        rec={'hash':h,'name':u['name'],'aliases':u['aliases'],'kind':u['kind'],'source_file':u['source_file'],
             'S':u['S'],'A':u['A'],'rows':rows,'features':f,'exact_l3':ex}
        if ex.get('status')=='OK':
            ex['stage1']=bool((not f.get('finite')) and ex['beta']>0.6 and (ex.get('last_ratio') or 0)>1.5 and not ex.get('ball_capped'))
            ex['stage2']=bool((not ex.get('ball_capped')) and ex['h_type']<=0.35 and ex['margin']<=0.05)
            ex['exact_gate_pass']=bool(ex['stage1'] and ex.get('exact_unsaturated_class_poor'))
        recs.append(rec)
    # summary
    ok=[r for r in recs if r['exact_l3'].get('status')=='OK']
    unsat=[r for r in ok if (r['exact_l3'].get('saturation_ball_over_order') or 1.0)<0.5]
    vio=[r for r in unsat if r['exact_l3']['beta']>=0.4 and r['exact_l3']['h_exact']<0.35]
    strict_vio=[r for r in unsat if r['exact_l3']['stage1'] and r['exact_l3']['h_exact']<=0.35]
    # bound check at same levels: unsat beta>=0.4 min h_exact
    beta_ge04=[r for r in unsat if r['exact_l3']['beta']>=0.4]
    summary={
        'generated_at':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),
        'script':'scripts/atlas_gap_bound_audit.py','elapsed_seconds':round(time.time()-t0,2),
        'explicit_entries':len(entries),'unique_tables':len(uniq),
        'by_kind':collections.Counter(e['kind'] for e in entries),
        'by_SA':{f'{k[0]}_{k[1]}':v for k,v in collections.Counter((u['S'],u['A']) for u in uniq).items()},
        'exact_ok':len(ok),'exact_order_bound':sum(1 for r in recs if r['exact_l3'].get('status')=='ORDER_BOUND'),
        'exact_skipped_other':sum(1 for r in recs if r['exact_l3'].get('status') not in ('OK','ORDER_BOUND')),
        'stage1':sum(1 for r in ok if r['exact_l3']['stage1']),
        'stage2':sum(1 for r in ok if r['exact_l3']['stage2']),
        'exact_unsaturated_class_poor':sum(1 for r in ok if r['exact_l3']['exact_unsaturated_class_poor']),
        'exact_gate_pass':sum(1 for r in ok if r['exact_l3']['exact_gate_pass']),
        'unsat_beta_ge_04':len(beta_ge04),
        'unsat_beta_ge_04_min_h_exact':min((r['exact_l3']['h_exact'] for r in beta_ge04),default=None),
        'bound_violations_beta04_h<035':len(vio),
        'strict_gate_violations':len(strict_vio),
        'violations':[{k:r.get(k) for k in ('hash','name','aliases','kind','S','A','rows')} | {'exact':r['exact_l3']} for r in vio],
        'records':recs,
        'top_unsat_by_beta':sorted([{'hash':r['hash'],'name':r['name'],'kind':r['kind'],'S':r['S'],'A':r['A'],
                                      'features':r['features'],'exact_l3':r['exact_l3']} for r in unsat],
                                     key=lambda x:x['exact_l3']['beta'],reverse=True)[:30]
    }
    p=os.path.join(OUT,'atlas_gap_bound_audit.json'); atomic_json(p,summary)
    atomic_json(os.path.join(ROOT,'data','atlas_gap_bound_audit.json'),summary)
    fields=['hash','name','kind','source_file','S','A','exact_status','order3','classes3','ball','E_type','E_cl',
            'beta','h_type','margin','h_exact','saturation','last_ratio','stage1','stage2','exact_gate','alpha_class','finite']
    pcsv=os.path.join(OUT,'atlas_gap_bound_audit.csv')
    with open(pcsv,'w',newline='') as fh:
        w=csv.DictWriter(fh,fieldnames=fields); w.writeheader()
        for r in recs:
            ex=r['exact_l3']; feat=r['features']; rows=r['rows']
            w.writerow({'hash':r['hash'],'name':r['name'],'kind':r['kind'],'source_file':r['source_file'],
                'S':r['S'],'A':r['A'],'exact_status':ex.get('status'),
                'order3':rows[2]['order'],'classes3':rows[2]['classes'],
                'ball':ex.get('ball'),'E_type':ex.get('E_type'),'E_cl':ex.get('E_cl'),
                'beta':ex.get('beta'),'h_type':ex.get('h_type'),'margin':ex.get('margin'),
                'h_exact':ex.get('h_exact'),'saturation':ex.get('saturation_ball_over_order'),
                'last_ratio':ex.get('last_ratio'),'stage1':ex.get('stage1'),'stage2':ex.get('stage2'),
                'exact_gate':ex.get('exact_gate_pass'),'alpha_class':feat.get('alpha_class'),
                'finite':feat.get('finite')})
    print('wrote',p,pcsv,flush=True)
    print({k:v for k,v in summary.items() if k not in ('records','violations','top_unsat_by_beta','by_kind','by_SA')},flush=True)
    print('by_SA',summary['by_SA'],flush=True)
    for r in summary['top_unsat_by_beta'][:10]:
        ex=r['exact_l3']
        print('TOP',r['name'][:22],r['kind'],'S',r['S'],'A',r['A'],'ord',ex['order'],'beta',round(ex['beta'],3),
              'h_t',round(ex['h_type'],3),'h_ex',round(ex['h_exact'],3),'sat',round(ex['saturation_ball_over_order'],2),
              's1',ex['stage1'],'gate',ex['exact_gate_pass'],flush=True)

if __name__=='__main__': main()
