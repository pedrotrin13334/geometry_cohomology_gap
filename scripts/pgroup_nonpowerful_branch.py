#!/usr/bin/env python3
"""Non-powerful p-group branch: LCS powerful term P, Phi(P), k(G/Phi(P))."""
import json, math, os, subprocess, sys, collections
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
import independent_revalidate_round3 as ir
from atlas_gap_bound_audit import collect_tables
OUT=os.path.join(ROOT,'output')
def pt(p): return "PermList(["+",".join(str(x+1) for x in p)+"])"
def main():
    d=json.load(open(os.path.join(OUT,'pgroup_structure_audit.json')))
    non=[r for r in d['records'] if r['powerful'] is False]
    print('nonpowerful targets',len(non),flush=True)
    entries,uniq=collect_tables(); byname={u['name']:u for u in uniq}
    lines=[]; names=set()
    for r in non:
        nm=r['name']; u=byname.get(nm)
        if u is None: continue
        names.add(nm)
        perms=[ir.level_perm(u['trans'],u['out'],s,3,u['A']) for s in range(len(u['trans']))]
        plist=",".join(pt(p) for p in perms)
        p=r['p']
        lines.append(
          f'G:=Group({plist});; p:={p};; L:=LowerCentralSeries(G);; '
          f'P:=G;; for i in [2..Length(L)] do if IsPowerfulPGroup(L[i]) then P:=L[i]; break; fi; od; '
          f'FP:=FrattiniSubgroup(P);; Q:=FactorGroup(G,FP);; '
          f'Print("{nm}\\t",Size(P),"\\t",LogInt(Size(P),p)-LogInt(Size(FrattiniSubgroup(P)),p),"\\t",Size(FP),"\\t",Size(Q),"\\t",NrConjugacyClasses(Q),"\\t",NrConjugacyClasses(P),"\\n");')
    lines.append('QUIT;')
    gp='/tmp/pgroup_nonpw.g'; open(gp,'w').write("\n".join(lines))
    print('running gap...',flush=True)
    proc=subprocess.run(['gap','-q','-b',gp],capture_output=True,text=True,timeout=300)
    print('gap exit',proc.returncode,'stdout lines',len(proc.stdout.splitlines()),'stderr tail',proc.stderr[-150:],flush=True)
    gmap={}
    for line in proc.stdout.splitlines():
        parts=line.rstrip('\n').split('\t')
        if len(parts)>=7 and parts[0] in names:
            try:
                gmap[parts[0]]={'P_size':int(parts[1]),'P_d':int(parts[2]),'PhiP_size':int(parts[3]),
                                'Q_size':int(parts[4]),'k_Q':int(parts[5]),'k_P':int(parts[6])}
            except Exception: pass
    recs=[]
    for r in non:
        nm=r['name']; g=gmap.get(nm)
        if not g: continue
        p=r['p']; order=r['order']; k=r['classes']; dP=g['P_d']
        claim_rhs=(p*dP*math.log(dP,p)/24.0) if dP>1 else 0.0
        rec={'name':nm,'p':p,'order':order,'classes':k,'alpha_g':r['alpha_g'],
             'd_G':r['d_gap'],'powerful_bound':r['powerful_bound'],
             'h_exact':r['h_exact'],'beta':r['beta'],'saturation':r['saturation'],
             'P_size':g['P_size'],'P_d':dP,'PhiP_size':g['PhiP_size'],
             'Q_size':g['Q_size'],'k_Q':g['k_Q'],'k_P':g['k_P'],
             'claim35_rhs':claim_rhs,'claim35_pass':g['k_Q']>=claim_rhs,
             'kP_over_index':g['k_P']/(order/g['P_size']) if g['P_size'] else None,
             'powerful_bound_fail':r['powerful_bound_pass'] is False}
        recs.append(rec)
    fails=[r for r in recs if not r['claim35_pass']]
    pb=[r for r in recs if r['powerful_bound_fail']]
    out={'n_nonpowerful':len(non),'gap_matched':len(gmap),
         'claim35_pass':sum(1 for r in recs if r['claim35_pass']),
         'claim35_fail':len(fails),
         'powerful_bound_failure_n':len(pb),
         'powerful_bound_failure_records':pb,
         'P_size_dist':dict(collections.Counter(str(r['P_size']) for r in recs).most_common(15)),
         'Q_size_dist':dict(collections.Counter(str(r['Q_size']) for r in recs).most_common(15)),
         'kQ_equals_kG':sum(1 for r in recs if r['k_Q']==r['classes']),
         'records':recs}
    json.dump(out,open(os.path.join(OUT,'pgroup_nonpowerful_branch.json'),'w'),indent=1)
    print(json.dumps({k:v for k,v in out.items() if k not in ('records','powerful_bound_failure_records')},indent=1))
    for r in pb:
        print('KNOWN_FAIL',r)
    # summary by P_d/Q_size for failure group context
    for r in recs:
        if r['powerful_bound_fail']:
            print('FAIL_DETAIL',r)
if __name__=='__main__': main()
