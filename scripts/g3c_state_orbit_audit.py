#!/usr/bin/env python3
"""G3c checks:
(A) Counterexample to any uniform tight-budget g3 bound: D_29 regular
    action, states = all nonzero group elements with trivial sections.
(B) Twin/decorated P-orbit audit on the 120 rerank cores.
(C) Random small C2/C3 decorated-orbit splitting cycle-type evidence.
"""
import json, os, sys, itertools, random, math
from collections import Counter, defaultdict
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, os.path.join(ROOT, 'results', 'searches', 'cloud_selection'))
import independent_revalidate_round3 as ir

def compose(a,b): return tuple(a[b[i]] for i in range(len(a)))
def inv_perm(p):
    q=[0]*len(p)
    for i,j in enumerate(p): q[j]=i
    return tuple(q)

# ---------- Part A: D_29 regular trivial-section counterexample ----------
def part_A():
    m=29
    A=2*m  # regular action on 58 group elements (a,b) encoded 2*a+b
    def idx(a,b): return (2*(a%m)+(b&1))
    def pt(x): return (x//2, x%2)
    # left multiplication by r=(1,0), s=(0,1); D_m presentation s r s = r^{-1}
    # group elements (a,b) represent r^a s^b; multiply:
    # (a,b)*(c,d) = (a + (-1)^b c, b+d)
    def mul(x,y):
        a,b=pt(x); c,d=pt(y)
        return idx(a + (c if b==0 else -c), (b+d)&1)
    # left regular permutations
    def L(g): return tuple(mul(g,x) for x in range(A))
    # generators r=(1,0), s=(0,1)
    r=L(idx(1,0)); s=L(idx(0,1))
    # group closure
    gens=[r,s]
    ident=tuple(range(A)); seen={ident}; frontier=[ident]
    while frontier:
        nxt=[]
        for g in frontier:
            for h in gens:
                z=compose(h,g)
                if z not in seen: seen.add(z); nxt.append(z)
        frontier=nxt
    P=seen
    order=len(P)
    # conjugacy classes in P
    idxP={g:i for i,g in enumerate(P)}; elems=list(P)
    parent=list(range(order))
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]; x=parent[x]
        return x
    def union(a,b):
        ra,rb=find(a),find(b)
        if ra!=rb: parent[rb]=ra
    for i,g in enumerate(elems):
        for h in gens:
            conj=compose(compose(h,g),inv_perm(h))
            union(i, idxP[conj])
    classes=len({find(i) for i in range(order)})
    # states = identity state 0 plus every nonzero element as root-only state
    g3=len([x for x in P if x!=ident])  # distinct nontrivial root permutations = order-1
    # Ball B8 with all nonzero states as generators: B1=P hence B8=P
    B8_size=order
    # stage1 metrics
    beta=math.log(B8_size)/8.0
    return {
        "m":m,"degree":A,"P_order":order,"K_P":classes,
        "state_set_size_nontrivial":g3,"g3":g3,
        "B8_size_with_all_nontrivial_generators":B8_size,
        "E_cl_B8":classes,"E_P_B8P":classes,
        "beta_R8":beta,"saturation":1.0,"levels_stabilize_finite":True,
        "note":"tight E_cl=E_P=16; g3=57; finite levels, beta<0.6 and saturated."
    }

# ---------- Part B: twin-orbit audit on rerank cores ----------
def compute_P_and_orbits(out,A):
    root_perms=[tuple(r) for r in out]
    gens=list(dict.fromkeys(root_perms))
    ident=tuple(range(A)); seen={ident}; frontier=[ident]
    while frontier:
        nxt=[]
        for g in frontier:
            for h in gens:
                z=compose(h,g)
                if z not in seen:
                    seen.add(z); nxt.append(z)
                    if len(seen)>5000: return None,None
        frontier=nxt
    P=list(seen)
    # orbits
    unseen=set(range(A)); orbits=[]
    while unseen:
        a=min(unseen); orb=sorted({p[a] for p in P})
        orbits.append(orb)
        unseen.difference_update(orb)
    return P,orbits

def twin_equivariant(O,O2,P,columns):
    if len(O)!=len(O2): return False
    a=O[0]
    # P-equivariant maps determined by image of a in O2 with stab(a) subset stab(a2)
    stab_a=[p for p in P if p[a]==a]
    for a2 in O2:
        if not all(p[a2]==a2 for p in stab_a): continue
        # define phi(p a)=p a2
        phi={}
        ok=True
        for p in P:
            x=p[a]; y=p[a2]
            if x in phi and phi[x]!=y: ok=False; break
            phi[x]=y
        if not ok or len(phi)!=len(O) or set(phi.values())!=set(O2): continue
        if all(columns[x]==columns[phi[x]] for x in O):
            return True
    return False

def part_B():
    rr=json.load(open(os.path.join(ROOT,'output','exact_class_rerank_results.json')))
    rows=rr['ranked_unsaturated_exact_l3']
    recs=[]; twin_cores=0; multi_orbit=0; orbit_counts=Counter()
    for row in rows:
        A=row['A']; trans=row['core_trans']; out=row['core_out']; S=len(trans)
        P,orbits=compute_P_and_orbits(out,A)
        if P is None:
            recs.append({'core_id':row['core_id'],'status':'P_CAPPED'}); continue
        cols=[tuple(trans[s][a] for s in range(S)) for a in range(A)]
        twins=[]
        for i in range(len(orbits)):
            for j in range(i+1,len(orbits)):
                if twin_equivariant(orbits[i],orbits[j],P,cols):
                    twins.append((i,j))
        twin=(len(twins)>0)
        if twin: twin_cores+=1
        if len(orbits)>1: multi_orbit+=1
        orbit_counts[len(orbits)]+=1
        recs.append({'core_id':row['core_id'],'A':A,'S':S,'P_order':len(P),
                     'orbit_sizes':sorted(len(o) for o in orbits),
                     'twin_pairs':twins,'twin_compressible':twin,
                     'g3':row.get('k1_nontrivial'),'E_cl':row.get('l3_classes_met_ball'),
                     'stage1':row.get('proxy_stage1')})
    return {'n':len(recs),'twin_compressible_cores':twin_cores,
            'multi_orbit_cores':multi_orbit,
            'orbit_count_distribution':dict(orbit_counts),
            'records':recs}

# ---------- Part C: random small decorated-orbit splitting evidence ----------
def cycle_type_of_perm(p):
    n=len(p); seen=[False]*n; lens=[]
    for i in range(n):
        if not seen[i]:
            j=i;l=0
            while not seen[j]: seen[j]=True; j=p[j]; l+=1
            lens.append(l)
    return tuple(sorted(lens))

def part_C():
    random.seed(20261217)
    # C2 on A=4: two pairs (0,1),(2,3), sigma swaps both pairs.
    # states S=2; random twin-reduced tables with distinct decorated pairs.
    A=4; S=2
    sigma=[1,0,3,2]
    rows=[]
    for trial in range(80):
        out=[sigma, list(range(A))] if trial%2==0 else [sigma, sigma]
        trans=[[random.randrange(S) for _ in range(A)] for _ in range(S)]
        P,orbits=compute_P_and_orbits(out,A)
        cols=[tuple(trans[s][a] for s in range(S)) for a in range(A)]
        # count decorated pairs up to twin
        twin=twin_equivariant(orbits[0],orbits[1],P,cols) if len(orbits)==2 else None
        if twin: continue
        # depth3 perms via automata_c? use ir.level_perm for A=4,64 points, S=2
        perms=[ir.level_perm(trans,out,s,3,A) for s in range(S)]
        # ball B8 from generators and inverses, cap 2000
        gens=[]
        for p in perms:
            gens += [p, ir.inv_perm(p)]
        gens=list(dict.fromkeys(gens))
        ident=tuple(range(A**3)); ball={ident}; fr=[ident]; capped=False
        for _ in range(8):
            nxt=[]
            for g in fr:
                for s in gens:
                    h=ir.compose(s,g)
                    if h not in ball:
                        ball.add(h); nxt.append(h)
                        if len(ball)>2000: capped=True; break
                if capped: break
            if capped: break
            fr=nxt
        # root class on first digit + cycle type
        root_map=[]
        n2=A**2
        for h in ball:
            rp=tuple((h[a*n2]//n2) for a in range(A))
            root_map.append((rp, cycle_type_of_perm(h)))
        lb=len(set(root_map))
        rows.append({'trial':trial,'out_kind':'distinct' if out[0]!=out[1] else 'same',
                     'trans':trans,'decorated_twin':twin,'ball':len(ball),'capped':capped,
                     'root_ctype_LB':lb})
    tw=[r for r in rows if not r['decorated_twin']]
    return {'n_non_twin':len(tw),'min_LB':min((r['root_ctype_LB'] for r in tw),default=None),
            'max_LB':max((r['root_ctype_LB'] for r in tw),default=None),
            'capped_fraction':sum(1 for r in tw if r['capped'])/max(1,len(tw)),
            'sample':tw[:15]}

if __name__=='__main__':
    out={'A_D29_counterexample':part_A(),'B_rerank_twin_orbits':part_B(),'C_random_C2_decorated':part_C()}
    path=os.path.join(ROOT,'output','g3c_state_orbit_audit.json')
    json.dump(out,open(path,'w'),indent=1)
    print(json.dumps({'A':out['A_D29_counterexample'],
                      'B':{k:v for k,v in out['B_rerank_twin_orbits'].items() if k!='records'},
                      'C':{k:v for k,v in out['C_random_C2_decorated'].items() if k!='sample'}},indent=1))
