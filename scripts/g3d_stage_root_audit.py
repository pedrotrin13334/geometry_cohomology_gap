#!/usr/bin/env python3
"""G3d stage/root presentation audit.

(A) Exhaustive check of the diameter<=2 tight-budget collapse lemma on
    P=V4 regular on A=4, states I + two independent generators:
    among all transition tables satisfying the V4 short presentation
    relators (all length <=4<=8), the level-2 group is always V4 order 4.
(B) Root-injection decorated-orbit check: P=V4 acting on A=5 as regular
    orbit of size 4 plus one fixed letter; three active states with roots
    the three nonidentity P-elements (root map injective, no root-identity
    active state). Random sparse transition tables; compute B8 stats and
    (root P-class, depth-3 cycle-type) LB. Demonstrates distinct decorated
    P-orbits do not force splitting without tight/stage hypotheses, even
    with root injection.
(C) Summary of the D29 full-root-cover collapse: g3=|P|-1=57 implies
    root set = P\\{1}; Lemma G3d-1 forces G_m isomorphic to finite D29
    under any tight-budget section assignment.
"""
import json, math, os, random, sys
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, os.path.join(ROOT, 'results', 'searches', 'cloud_selection'))
import independent_revalidate_round3 as ir

def compose(a, b):
    return tuple(a[b[i]] for i in range(len(a)))

def inv_perm(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)

def cycle_type(p):
    n = len(p); seen = [False] * n; lens = []
    for i in range(n):
        if not seen[i]:
            j = i; l = 0
            while not seen[j]:
                seen[j] = True; j = p[j]; l += 1
            lens.append(l)
    return tuple(sorted(lens))

def group_order_depth2(trans, out, A, cap=50000):
    S = len(trans)
    perms = [ir.level_perm(trans, out, s, 2, A) for s in range(S)]
    gens = list(dict.fromkeys(perms))
    ident = tuple(range(A * A)); seen = {ident}; fr = [ident]
    while fr:
        nxt = []
        for g in fr:
            for s in gens:
                h = compose(s, g)
                if h not in seen:
                    seen.add(h); nxt.append(h)
                    if len(seen) > cap:
                        return None
        fr = nxt
    return len(seen)

def part_A():
    # P=V4 regular on A=4: letters 0=(0,0),1=(1,0),2=(0,1),3=(1,1)
    # a: xor (1,0), b: xor (0,1)
    A = 4
    ident = (0, 1, 2, 3)
    a = (1, 0, 3, 2)
    b = (2, 3, 0, 1)
    out = [ident, a, b]
    # states 0=I,1=A(root a),2=B(root b); transitions entries 0..2.
    # relators V4 on generators A,B: A^2, B^2, (AB)^2 length<=4.
    total_records = 0
    sat_relators = 0
    order_hist = Counter()
    non_collapse_examples = []
    choices = [tuple(t) for t in __import__('itertools').product(range(3), repeat=A)]
    # 3^4=81 choices per active state -> 81^2=6561 tables
    for ta in choices:
        for tb in choices:
            trans = [[0, 0, 0, 0], list(ta), list(tb)]
            total_records += 1
            pA = ir.level_perm(trans, out, 1, 2, A)
            pB = ir.level_perm(trans, out, 2, 2, A)
            id2 = tuple(range(A * A))
            # A^2=1, B^2=1, (AB)^2=1
            ok = (compose(pA, pA) == id2 and compose(pB, pB) == id2
                  and compose(compose(pA, pB), compose(pA, pB)) == id2)
            if not ok:
                continue
            sat_relators += 1
            order = group_order_depth2(trans, out, A, cap=50000)
            order_hist[str(order)] += 1
            if order != 4 and len(non_collapse_examples) < 5:
                non_collapse_examples.append({'trans': trans, 'order': order})
    return {
        'total_tables': total_records,
        'tables_satisfying_V4_short_relators': sat_relators,
        'level2_order_histogram': dict(order_hist),
        'all_orders_4': set(order_hist.keys()) <= {'4'},
        'non_collapse_examples': non_collapse_examples,
        'note': 'diameter<=2 tight-budget collapse validation: any table satisfying the length<=4 defining relators of V4 has G2~=V4 finite.'
    }

def part_B():
    A = 5; S = 4
    def perm_cycle(cyc):
        p = list(range(A))
        for c in cyc:
            for i in range(len(c)):
                p[c[i]] = c[(i + 1) % len(c)]
        return tuple(p)
    out = [tuple(range(A)), perm_cycle([(1, 2), (3, 4)]),
           perm_cycle([(1, 3), (2, 4)]), perm_cycle([(1, 4), (2, 3)])]
    random.seed(20261217)
    records = []
    for trial in range(240):
        prob = random.choice([0.08, 0.12, 0.16, 0.20, 0.25])
        trans = [[0] * A]
        for s in range(1, S):
            trans.append([random.randrange(S) if random.random() < prob else 0 for _ in range(A)])
        perms = [ir.level_perm(trans, out, s, 3, A) for s in range(S)]
        gens = []
        for s in range(1, S):
            p = perms[s]
            gens += [p, inv_perm(p)]
        gens = list(dict.fromkeys(gens))
        ident = tuple(range(A ** 3)); ball = {ident}; fr = [ident]
        cap = 2500; capped = False; sizes = {}
        for r in range(1, 9):
            nxt = []
            for g in fr:
                for s in gens:
                    h = compose(s, g)
                    if h not in ball:
                        ball.add(h); nxt.append(h)
                        if len(ball) > cap:
                            capped = True; break
                if capped: break
            fr = nxt; sizes[r] = len(ball)
            if capped: break
        if capped:
            records.append({'trial': trial, 'capped': True, 'ball': len(ball)})
            continue
        vals = set(); n2 = A ** 2
        for h in ball:
            rp = tuple(h[x * n2] // n2 for x in range(A))
            vals.add((rp, cycle_type(h)))
        b = len(ball)
        beta = math.log(b) / 8.0 if b else 0.0
        last = b / max(1, sizes.get(7, 1))
        records.append({'trial': trial, 'capped': False, 'ball': b,
                        'beta': beta, 'last_ratio': last,
                        'LB': len(vals), 'prob': prob,
                        'trans': trans})
    ok = [r for r in records if not r['capped']]
    stage = [r for r in ok if r['beta'] > 0.6 and r['last_ratio'] > 1.5]
    low = [r for r in ok if r['LB'] < 17]
    return {
        'n_trials': len(records),
        'n_capped': len(records) - len(ok),
        'n_uncapped': len(ok),
        'min_LB_uncapped': min((r['LB'] for r in ok), default=None),
        'max_LB_uncapped': max((r['LB'] for r in ok), default=None),
        'n_LB_lt_17': len(low),
        'n_stage1like_beta_ratio': len(stage),
        'stage1like_min_LB': min((r['LB'] for r in stage), default=None),
        'low_LB_examples': sorted(low, key=lambda r: (-r['ball'], r['LB']))[:5],
        'stage1like_examples': stage[:5],
        'structurally_root_injective': True,
        'orbit_sizes': [1, 4],
        'decorated_orbits_distinct': True,
        'note': 'P=V4 on 5 letters (regular 4-orbit + fixed letter), active roots are the three nonidentity elements (injective); orbits have distinct sizes so decorated orbits are automatically non-twin.'
    }

def part_C():
    # Analytic collapse summary; numbers from existing G3c output
    return {
        'P': 'D_29', 'P_order': 58, 'K(D_29)': 16,
        'root_cover_size_if_g3_57': 57,
        'P_minus_1_size': 57,
        'collapse_theorem': 'Lemma G3d-1: root set P\\{1} under tight budget forces G_m~=P (finite), for ANY section assignment.',
        'conclusion': 'The D29 high-g3 example cannot have non-finite level growth under tight E_cl=E_P=16; it is excluded from the stage-1 non-finite window, not a genuine counterexample there.'
    }

if __name__ == '__main__':
    out = {'A_diameter2_collapse_V4': part_A(),
           'B_root_injection_decorated_V4A5': part_B(),
           'C_D29_root_cover_collapse': part_C()}
    path = os.path.join(ROOT, 'output', 'g3d_stage_root_audit.json')
    with open(path, 'w') as f:
        json.dump(out, f, indent=1)
    summary = {
        'A': {k: v for k, v in out['A_diameter2_collapse_V4'].items() if k != 'non_collapse_examples'},
        'B': {k: v for k, v in out['B_root_injection_decorated_V4A5'].items()
              if k not in ('low_LB_examples', 'stage1like_examples')},
        'C': out['C_D29_root_cover_collapse']
    }
    print(json.dumps(summary, indent=1))
