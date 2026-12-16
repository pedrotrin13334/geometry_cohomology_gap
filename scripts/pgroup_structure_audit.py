#!/usr/bin/env python3
"""Audit powerfulness, minimal generator rank and class-number bounds for
p-group level-3 quotients among explicit atlas automata."""
import json, math, os, subprocess, sys, collections, tempfile
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
import independent_revalidate_round3 as ir
from atlas_gap_bound_audit import collect_tables
OUT=os.path.join(ROOT,'output')
def is_p_group(n):
    if n<=1: return None
    for p in (2,3,5,7,11,13):
        m=0; x=n
        while x%p==0: x//=p; m+=1
        if x==1: return p,m
    return None
def pt(p): return "PermList(["+",".join(str(x+1) for x in p)+"])"
def main():
    audit=json.load(open(os.path.join(OUT,'atlas_gap_bound_audit.json')))
    exact_by_hash={r['hash']:r['exact_l3'] for r in audit['records']}
    entries,uniq=collect_tables()
    # use C-core rows from audit? audit JSON has records with rows keyed hash; build map
    rows_by_hash={r['hash']:r['rows'] for r in audit['records']}
    targets=[]
    for u in uniq:
        h=u['hash']; rows=rows_by_hash.get(h)
        if not rows: continue
        r3=rows[2]
        if r3['status']!=0: continue
        order=r3['order']; classes=r3['classes']
        pp=is_p_group(order)
        if not pp: continue
        p,m=pp
        targets.append((u,p,m,order,classes,rows))
    print('p-group targets',len(targets),flush=True)
    # build GAP script
    lines=[]
    for u,p,m,order,classes,rows in targets:
        tr=u['trans']; ou=u['out']; A=u['A']
        perms=[ir.level_perm(tr,ou,s,3,A) for s in range(len(tr))]
        plist=",".join(pt(pp) for pp in perms)
        lines.append('G:=Group(%s);; Print("%s\\t",Size(G),"\\t",LogInt(Size(G),%d)-LogInt(Size(FrattiniSubgroup(G)),%d),"\\t",IsPowerfulPGroup(G),"\\n");'%(plist,u['name'],p,p))
    lines.append('QUIT;')
    gp=os.path.join('/tmp','pgroup_audit.g'); open(gp,'w').write("\n".join(lines))
    print('running gap...',flush=True)
    proc=subprocess.run(['gap','-q','-b',gp],capture_output=True,text=True,timeout=240)
    print('gap exit',proc.returncode,'stderr tail',proc.stderr[-200:],flush=True)
    gapres={}
    target_names={u['name'] for u,_,_,_,_,_ in targets}
    for line in proc.stdout.splitlines():
        parts=line.rstrip('\n').split('\t')
        if len(parts)>=4 and parts[0] in target_names:
            gapres[parts[0]]={'gap_size':int(parts[1]),'d_gap':int(parts[2]),'powerful':parts[3]=='true'}
    recs=[]
    for u,p,m,order,classes,rows in targets:
        h=u['hash']; ex=exact_by_hash.get(h) or {}
        gr=gapres.get(u['name'],{})
        d=gr.get('d_gap')
        powf=gr.get('powerful')
        alpha_g=math.log(classes)/math.log(order)
        bound_pow=(1-1/p)*(order**(1.0/d)) if d and d>0 else None
        bound_S=(1-1/p)*(order**(1.0/max(1,u['S'])))
        recs.append({'hash':h,'name':u['name'],'kind':u['kind'],'S':u['S'],'A':u['A'],
                     'p':p,'order':order,'exponent':m,'classes':classes,'alpha_g':alpha_g,
                     'd_gap':d,'powerful':powf,'powerful_bound':bound_pow,
                     'powerful_bound_pass':(classes>=bound_pow) if bound_pow is not None else None,
                     'state_bound':bound_S,'state_bound_pass':classes>=bound_S,
                     'h_exact':ex.get('h_exact'),'h_type':ex.get('h_type'),'beta':ex.get('beta'),
                     'saturation':ex.get('saturation_ball_over_order')})
    pw=[r for r in recs if r['powerful'] is True]
    non=[r for r in recs if r['powerful'] is False]
    def stats(arr,label):
        if not arr: return {'label':label,'n':0}
        return {'label':label,'n':len(arr),
                'd_counts':dict(collections.Counter(r['d_gap'] for r in arr)),
                'alpha_g_min':min(r['alpha_g'] for r in arr),
                'alpha_g_med':sorted(r['alpha_g'] for r in arr)[len(arr)//2],
                'alpha_g_max':max(r['alpha_g'] for r in arr),
                'powerful_bound_fail':sum(1 for r in arr if r['powerful_bound_pass'] is False)}
    out={'n_pgroups':len(recs),'gap_matched':len(gapres),
         'summary_all':stats(recs,'all'),'summary_powerful':stats(pw,'powerful'),
         'summary_nonpowerful':stats(non,'nonpowerful'),
         'nonpowerful_bound_failures':[r for r in non if r['powerful_bound_pass'] is False][:20],
         'records':recs}
    json.dump(out,open(os.path.join(OUT,'pgroup_structure_audit.json'),'w'),indent=1)
    print(json.dumps({k:v for k,v in out.items() if k not in ('records','nonpowerful_bound_failures')},indent=1))
    for r in recs:
        if r['powerful_bound_pass'] is False:
            print('FAIL_POWERFUL_BOUND',r['name'],'d',r['d_gap'],'p',r['p'],'ord',r['order'],'k',r['classes'],'alpha',round(r['alpha_g'],3),'bound',round(r['powerful_bound'],1),'powerful',r['powerful'],'h_exact',r['h_exact'])
if __name__=='__main__': main()
