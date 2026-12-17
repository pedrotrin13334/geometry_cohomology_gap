#!/usr/bin/env python3
"""G1e: rigorous GAP MaximalAbelianQuotient certificate for m=11,13
low cycle-type-LB cases of the dihedral {I,R,S} template.
For each low case, computes an actual GAP epimorphism G_3 -> abelian group
and records AbelianInvariants(Range), orders of images of R and S.
Output: output/g1e_abelian_maq.json
"""
import json,os,sys,subprocess,tempfile,time
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,'scripts'))
import g1_sparse_orbit_splitting_check as g

def maq(m,T,timeout=180):
    trans,outs=g.template(m,T)
    pl=g.automata_c.level_perms(m,3,trans,outs,3)
    R=[int(x)+1 for x in pl[1]]; S=[int(x)+1 for x in pl[2]]
    script=[
      'SizeScreen([1000,100000]);;',
      'R:=PermList(%s);;'%str(R),
      'S:=PermList(%s);;'%str(S),
      'G:=Group(R,S);;',
      'iso:=MaximalAbelianQuotient(G);;',
      'Print("RESULT ",AbelianInvariants(Range(iso))," ",Order(Range(iso)),'
      '" ",Order(Image(iso,R))," ",Order(Image(iso,S)),"\\n");',
      'QUIT;']
    with tempfile.NamedTemporaryFile('w',suffix='.g',delete=False) as f:
        f.write('\n'.join(script)+'\n'); path=f.name
    t0=time.time()
    try:
        out=subprocess.run(['gap','-q',path],capture_output=True,text=True,timeout=timeout)
        lines=[l for l in out.stdout.splitlines() if l.startswith('RESULT ')]
        if lines:
            parts=lines[-1][7:].split()
            # format: [ invs ] order target orderR orderS
            # parse between [ ]
            s=lines[-1][7:]
            a=s.index('['); b=s.index(']')
            invs=json.loads(s[a:b+1].replace(' ',''))
            nums=s[b+1:].split()
            return {'invs':invs,'range_order':int(nums[0]),'ord_R':int(nums[1]),'ord_S':int(nums[2]),
                    'elapsed':time.time()-t0}
        return {'error':out.stderr[-200:],'elapsed':time.time()-t0}
    except Exception as e:
        return {'error':str(e),'elapsed':time.time()-t0}
    finally:
        try: os.unlink(path)
        except: pass

def main():
    cases=[]
    # m=11: all cosingleton shifts + original low patterns
    for t in range(11):
        cases.append((11,'cosingleton_missing_%d'%t,set(range(11))-{t},'cosingleton_shift'))
    orig=json.load(open(os.path.join(ROOT,'output','g1_sparse_orbit_splitting_check.json')))
    for r0 in orig:
        if r0['m']==11 and r0.get('cycle_type_Pclass_LB',99)<17:
            cases.append((11,'orig_'+r0['pattern'],set(r0['T_R']),'orig_low'))
    # m=13: cosingleton shifts reported low + any original low
    for t in [1,2,3,9,10,11]:
        cases.append((13,'cosingleton_missing_%d'%t,set(range(13))-{t},'cosingleton_shift'))
    for r0 in orig:
        if r0['m']==13 and r0.get('cycle_type_Pclass_LB',99)<17:
            cases.append((13,'orig_'+r0['pattern'],set(r0['T_R']),'orig_low'))
    # dedup by (m,T)
    seen=set(); out=[]
    for m,name,T,fam in cases:
        key=(m,tuple(sorted(T)))
        if key in seen: continue
        seen.add(key)
        res=maq(m,T)
        rec={'m':m,'pattern':name,'family':fam,'T_size':len(T),'T':sorted(T)}
        rec.update(res)
        # certificate: cyclic factor C_{q^2} or product with orderR>16 or orderS etc
        rec['certifies_17']=bool(rec.get('ord_R',0)>=17 or rec.get('ord_S',0)>=17 or
                                 (rec.get('range_order',0)>1 and max(rec.get('invs',[0]))>=17))
        out.append(rec)
        print(json.dumps(rec),flush=True)
    with open(os.path.join(ROOT,'output','g1e_abelian_maq.json'),'w') as f:
        json.dump(out,f,indent=1)
    print('wrote',len(out))
if __name__=='__main__': main()
