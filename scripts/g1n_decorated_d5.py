#!/usr/bin/env python3
"""G1n: general transitive-orbit decorated O4 candidate on natural D5.

General decorated sections on the natural D5 action A=Z/5 (roots
R: a->a+1, S: a->-a) were searched randomly.  A striking table:
  SH = [2,1,2,1,1],  ST = [2,1,1,1,1]
(targets 0=I,1=R(root r),2=S(root s)) has
  B8 = 3361, B8/B7 = 2.416 > 1.5, beta = 1.015 > 0.6,
  pair-LB = 16 < 17,
  |G3| = 2 * 5^18 = 7.629e12 (saturation tiny),
  |G4| >> |G3| (non-finite tower),
  G3^ab = [2,5] (abelianization only 10 classes),
so pair-LB and abelianization fail, and the table looks like an O4/F8
counterexample candidate.

Lemma G1n-B (level-truncation class lifting) -- PROVED:
For any level homomorphism pi_{m,k}:G_m->G_k (k<=m), conjugation
descends; distinct G_k-conjugacy classes of pi_{m,k}(B8) lift to
distinct G_m-classes.  Hence E_cl^{G_m}(B8) >=
E_cl^{G_k}(pi(B8)).

For the candidate, the level-2 quotient G_2 (degree 25) has order
6250, and the images of B8 (size 1848) fall into **61** G_2-conjugacy
classes; therefore E_cl^{G_3}(B8) >= 61 >= 17.  The candidate is NOT a
counterexample.  It illustrates that general O4/arbitrary decorated
tables can defeat pair-LB and abelian class bounds while still being
closed by level-truncation quotient classes.

Output: output/g1n_decorated_d5.json
"""
import json, math, os, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, os.path.join(ROOT, 'results', 'searches', 'cloud_selection'))
import automata_c
from g1e_sparse_families_check import comp, invp, cycle_type, root_pclass_setup
import g1h_monomial_wider as mw


def level2_classes_natural_d5(SH, ST):
    m = 5; A = 5; idp = list(range(A))
    r = [(a + 1) % m for a in range(A)]
    s = [(-a) % m for a in range(A)]
    outs = [idp, r, s]; trans = [[0] * A, SH, ST]
    def lev(depth):
        if depth == 1:
            return [tuple(p) for p in outs]
        prev = lev(depth - 1); n = A ** (depth - 1); res = []
        for st in range(3):
            p = [0] * (A * n)
            for a in range(A):
                ra = outs[st][a]; sec = trans[st][a]
                base = a * n; rb = ra * n; ps = prev[sec]
                for i in range(n):
                    p[base + i] = rb + ps[i]
            res.append(tuple(p))
        return res
    pl = lev(2); ident = tuple(range(A * A))
    gens = []
    for i in (1, 2):
        p = pl[i]
        if p != ident:
            gens.append(p); gens.append(invp(p))
    gens = list(dict.fromkeys(gens))
    G = {ident}; fr = [ident]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in G:
                    G.add(y); nf.append(y)
        fr = nf
    ball = {ident}; fr = [ident]
    for _ in range(8):
        nf = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in ball:
                    ball.add(y); nf.append(y)
        fr = nf
    gl = list(G); idx = {g: i for i, g in enumerate(gl)}
    par = list(range(len(gl)))
    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            par[rb] = ra
    st_inv = [(pl[i], invp(pl[i])) for i in (1, 2)]
    for g in gl:
        for sg, si in st_inv:
            h = comp(sg, comp(g, si)); union(idx[g], idx[h])
    return {
        'G2_order': len(G), 'B8_image_size': len(ball),
        'E_cl_level2_quotient': len({find(idx[g]) for g in ball}),
        'total_G2_classes': len({find(i) for i in range(len(gl))}),
    }


def pair_lb_and_ball(SH, ST):
    m = 5; A = 5; idp = list(range(A))
    r = [(a + 1) % m for a in range(A)]
    s = [(-a) % m for a in range(A)]
    outs = [idp, r, s]
    ordP, cls = root_pclass_setup(outs, A)
    pl = automata_c.level_perms(A, 3, [[0] * A, SH, ST], outs, 3)
    perms = [tuple(int(x) for x in p) for p in pl]
    ident = tuple(range(A ** 3)); gens = []
    for p in perms:
        if p != ident:
            gens.append(p); gens.append(invp(p))
    gens = list(dict.fromkeys(gens))
    m2 = A * A; pairs = set()
    def add(p):
        rp = tuple(p[a * m2] // m2 for a in range(A))
        pairs.add((cls.get(rp), cycle_type(p)))
    seen = {ident}; fr = [ident]; sizes = {0: 1}; add(ident)
    for rr in range(1, 9):
        nf = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in seen:
                    seen.add(y); nf.append(y); add(y)
        fr = nf; sizes[rr] = len(seen)
    b8 = len(seen); b7 = sizes[7]
    return {'B8': b8, 'B7': b7, 'ratio_8_7': b8 / b7,
            'beta': math.log(b8) / 8, 'pair_LB': len(pairs)}


def gap_stats(SH, ST, depth=3):
    m = 5; A = 5; idp = list(range(A))
    r = [(a + 1) % m for a in range(A)]
    s = [(-a) % m for a in range(A)]
    outs = [idp, r, s]; trans = [[0] * A, SH, ST]
    def lev(d):
        if d == 1:
            return [tuple(p) for p in outs]
        prev = lev(d - 1); n = A ** (d - 1); res = []
        for st in range(3):
            p = [0] * (A * n)
            for a in range(A):
                ra = outs[st][a]; sec = trans[st][a]
                base = a * n; rb = ra * n; ps = prev[sec]
                for i in range(n):
                    p[base + i] = rb + ps[i]
            res.append(tuple(p))
        return res
    pl = lev(depth); ident = tuple(range(A ** depth))
    perms = [tuple(x + 1 for x in p) for i, p in enumerate(pl)
             if i > 0 and p != ident]
    if depth == 3:
        Rg = list(x + 1 for x in pl[1]); Sg = list(x + 1 for x in pl[2])
        script = (
            "R:=PermList(" + str(Rg) + ");;S:=PermList(" + str(Sg) + ");;"
            "G:=Group(R,S);;phi:=MaximalAbelianQuotient(G);;"
            "Print(\"TAG size=\",Size(G),\" ab=\",AbelianInvariants(G),"
            "\" imR=\",Order(Image(phi,R)),\" imS=\",Order(Image(phi,S)),"
            "\" range=\",Size(Range(phi)),\"\\n\");")
    else:
        script = ("G:=Group(" + ",".join("PermList(" + str(list(x)) + ")"
                                         for x in perms) + ");;"
                  "Print(\"TAG size=\",Size(G),\"\\n\");")
    try:
        out = subprocess.run(['gap', '-q'], input=script, text=True,
                             capture_output=True, timeout=30).stdout
        lines = [l.strip() for l in out.splitlines() if l.startswith('TAG')]
        return lines[0] if lines else out[:200]
    except Exception as e:
        return f'error:{e}'


def main():
    time_start = time.time()
    SH = [2, 1, 2, 1, 1]; ST = [2, 1, 1, 1, 1]
    ball = pair_lb_and_ball(SH, ST)
    l2 = level2_classes_natural_d5(SH, ST)
    g3 = gap_stats(SH, ST, depth=3)
    g4 = gap_stats(SH, ST, depth=4)
    data = {
        'candidate_table': {'SH': SH, 'ST': ST,
                            'state_targets': '0=I,1=R(root r),2=S(root s)'},
        'ball_and_pair_LB': ball,
        'level2_quotient': l2,
        'level2_lower_bound_ge_17': l2['E_cl_level2_quotient'] >= 17,
        'gap_G3_stats': g3,
        'gap_G4_size': g4,
        'lemma_G1n_B': (
            'Level-truncation class lifting: distinct conjugacy classes '
            'of pi_{m,k}(B8) in G_k yield distinct classes in G_m; '
            'E_cl^{G_m}(B8) >= E_cl^{G_k}(pi(B8)).'),
        'conclusion': (
            'Candidate passes numerical F8 window (B8=3361, ratio=2.416, '
            'beta=1.015), has non-finite tower (G4>>G3), tiny saturation, '
            'pair-LB=16<17 and abelian [2,5], but level-2 quotient has 61 '
            'classes >=17. NOT a counterexample. General O4 decorated '
            'tables can defeat pair-LB/abelian bounds; level-truncation '
            'quotients are a strong lower-bound tool. General proof GOAL.'),
        'seconds': time.time() - time_start,
    }
    path = os.path.join(ROOT, 'output', 'g1n_decorated_d5.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('candidate ball:', ball)
    print('level2:', l2)
    print('G3:', g3, '| G4:', g4)
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
