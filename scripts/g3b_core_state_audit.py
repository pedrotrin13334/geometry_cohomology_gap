#!/usr/bin/env python3
"""Targeted G3 audit of exact rerank cores: root P-classes of effective
state roots, multiplicities, depth-3 cycle-type comparison, E_P values,
and tight-budget status.  Uses existing exact_class_rerank_results.json."""
import json, os, sys, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import independent_revalidate_round3 as ir

def cycle_type(p):
    n=len(p); seen=[False]*n; lens=[]
    for i in range(n):
        if not seen[i]:
            j=i; l=0
            while not seen[j]:
                seen[j]=True; j=p[j]; l+=1
            lens.append(l)
    return tuple(sorted(lens))

def inv_perm(p):
    q=[0]*len(p)
    for i,j in enumerate(p): q[j]=i
    return tuple(q)

def group_closure(gens):
    ident=tuple(range(len(gens[0])))
    seen={ident}; elems=[ident]; frontier=[ident]
    while frontier:
        nxt=[]
        for g in frontier:
            for s in gens:
                h=ir.compose(s,g)
                if h not in seen:
                    seen.add(h); elems.append(h); nxt.append(h)
        frontier=nxt
    return elems

def conjugated(x,g):
    return ir.compose(ir.compose(g,x), inv_perm(g))

def main():
    data=json.load(open(os.path.join(ROOT,'output','exact_class_rerank_results.json')))
    cores=data['ranked_unsaturated_exact_l3']
    recs=[]
    for row in cores:
        A=row['A']; trans=row['core_trans']; out=[tuple(o) for o in row['core_out']]
        S=len(trans)
        # effective depth-3 state permutations
        p3=[ir.level_perm(trans, [list(o) for o in out], s, 3, A) for s in range(S)]
        ident3=tuple(range(A**3))
        eff=[(s,p3[s]) for s in range(S) if p3[s]!=ident3]
        # dedup by permutation
        uniq={}
        for s,p in eff:
            uniq.setdefault(p, []).append(s)
        eff_reps=[(ss[0],p) for p,ss in uniq.items()]
        g3=len(eff_reps)
        # root group closure from all state roots
        roots=list(dict.fromkeys(out))
        P=group_closure(roots)
        Pset=set(P)
        # root conjugacy classes in P
        def pclass_rep(p):
            cl=[conjugated(p,g) for g in P]
            return min(cl)
        root_class={p:pclass_rep(p) for p in P}
        # state root classes among effective states (using first state index for perm)
        state_root_classes=collections.Counter()
        state_by_rootclass=collections.defaultdict(list)
        for s,p in eff_reps:
            rc=root_class[out[s]]
            state_root_classes[rc]+=1
            state_by_rootclass[rc].append((s,cycle_type(p),out[s]))
        # cycle types of effective state perms
        ctypes=collections.Counter(cycle_type(p) for s,p in eff_reps)
        # mixed cycle types inside same root class
        mixed_root_class=[]
        for rc,lst in state_by_rootclass.items():
            cts={c for s,c,ro in lst}
            if len(cts)>1:
                mixed_root_class.append({'multiplicity':len(lst),'cycle_types':len(cts)})
        # root B8 class count E_P
        identP=tuple(range(A))
        # symmetric generators from all state roots and inverses
        rgens=[]
        for r in set(out):
            rgens.append(r); rgens.append(inv_perm(r))
        seen={identP}; frontier=[identP]
        for _ in range(8):
            nxt=[]
            for g in frontier:
                for s in rgens:
                    h=ir.compose(s,g)
                    if h not in seen:
                        seen.add(h); nxt.append(h)
            frontier=nxt
        E_P=len({root_class[p] for p in seen})
        recs.append({
            'core_id': row['core_id'], 'A':A, 'raw_states':S, 'reduced_states':row.get('reduced_states'),
            'g3':g3, 'L3_order':row.get('l3_order'), 'E_cl_l3_ball':row.get('l3_classes_met_ball'),
            'P_order':len(P), 'E_P_root_B8':E_P, 'tight_EP16': (E_P==16 and row.get('l3_classes_met_ball')==E_P),
            'state_root_class_count':len(state_by_rootclass),
            'max_root_class_multiplicity':max(state_root_classes.values()) if state_root_classes else 0,
            'root_class_multiplicities':list(sorted(state_root_classes.values(), reverse=True)),
            'mixed_cycle_types_in_root_class':mixed_root_class,
            'distinct_state_cycle_types':len(ctypes),
            'root_identity_states_total':sum(1 for r in out if r==identP),
            'duplicate_root_outputs':S-len(set(out)),
        })
    summary={
        'n_cores':len(recs),
        'g3_dist':dict(collections.Counter(r['g3'] for r in recs)),
        'state_root_class_count_dist':dict(collections.Counter(r['state_root_class_count'] for r in recs)),
        'max_root_class_mult_dist':dict(collections.Counter(r['max_root_class_multiplicity'] for r in recs)),
        'E_P_dist':dict(collections.Counter(r['E_P_root_B8'] for r in recs)),
        'tight_EP16_count':sum(1 for r in recs if r['tight_EP16']),
        'cores_with_mixed_cycle_types_in_root_class':sum(1 for r in recs if r['mixed_cycle_types_in_root_class']),
        'g3_4_records':[r for r in recs if r['g3']>=4],
        'g3_3_max_mult_records':[r for r in recs if r['g3']==3 and r['max_root_class_multiplicity']>=3][:10],
    }
    out={'summary':summary,'records':recs}
    path=os.path.join(ROOT,'output','g3b_core_state_audit.json')
    json.dump(out, open(path,'w'), indent=1)
    print(json.dumps(summary, indent=1))

if __name__=='__main__': main()
