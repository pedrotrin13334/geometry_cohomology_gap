#!/usr/bin/env python3
"""G2c audit: explicit short-relator-valid derived-invisible q-kernel
candidates for the standard cyclic seeds q=5,9,11.

For each q we build the 2-active-state (plus identity) Mealy level-2
permutations from section sets:
  H sections H on a subset S of letters, identity elsewhere;
  M sections identity everywhere (so M_2^2=1 and [M,M^H] may hold);
and check:
  - geometric short relators M^2=1 and [M,M^H]=1 at level 2;
  - H order and whether H^q is nontrivial/derived (GAP);
  - B_8 ball size, root P-classes, depth-2 cycle-type lower bound;
  - exact E_cl(B_8) for q=5 via GAP conjugacy classes.
"""
import json, math, os, subprocess, sys, tempfile, time
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def idx(q, i, b):
    return 2 * (i % q) + b


def build_root(q, maskpair):
    A = 2 * q
    r = [idx(q, (a // 2) + 1, a % 2) for a in range(A)]
    m = [idx(q, a // 2, 1 - (a % 2)) if (a // 2) in maskpair else a
         for a in range(A)]
    return A, r, m


def level_perm(trans, outs, s, mlev, A):
    n = A ** mlev
    p = np.empty(n, dtype=np.int32)
    for x0 in range(n):
        x = x0; digs = []
        for _ in range(mlev):
            digs.append(x % A); x //= A
        digs.reverse(); qq = s; img = 0
        for a in digs:
            b = outs[qq][a]
            img = img * A + b
            qq = trans[qq][a]
        p[x0] = img
    return p


def inv_perm(p):
    z = np.empty_like(p)
    z[p] = np.arange(len(p), dtype=np.int32)
    return z


def compose(a, b):
    return a[b]


def power_perm(p, k):
    ident = np.arange(len(p), dtype=np.int32)
    res = ident; base = p
    if k < 0:
        base = inv_perm(p); k = -k
    while k:
        if k & 1:
            res = compose(base, res)
        base = compose(base, base)
        k //= 2
    return res


def perm_order(p):
    seen = np.zeros(len(p), dtype=bool); o = 1
    for i in range(len(p)):
        if not seen[i]:
            j = i; l = 0
            while not seen[j]:
                seen[j] = True; j = int(p[j]); l += 1
            o = math.lcm(o, l)
    return o


def cycle_type(p):
    n = len(p); seen = np.zeros(n, dtype=bool); cnt = {}
    for i in range(n):
        if not seen[i]:
            j = i; l = 0
            while not seen[j]:
                seen[j] = True; j = int(p[j]); l += 1
            cnt[l] = cnt.get(l, 0) + 1
    return tuple(sorted(cnt.items()))


def p_class(rootperm, q):
    d = (int(rootperm[0]) // 2) % q
    mask = tuple(int(rootperm[2 * i]) % 2 for i in range(q))
    if d != 0:
        return ('d', int(d))
    best = min(tuple(mask[(i + k) % q] for i in range(q)) for k in range(q))
    return ('m', best)


def gap_check(H, M, q, exact_classes=False, timeout=110):
    A = 2 * q
    H1 = [int(x) + 1 for x in H]; M1 = [int(x) + 1 for x in M]
    lines = ["SizeScreen([1000,100000]);;",
             f"H:=PermList({H1});;", f"M:=PermList({M1});;",
             "G:=Group(H,M);;", f"Print(\"GAPINFO Size \",Size(G),\" Ab \",AbelianInvariants(G),\" OrdH \",Order(H),\" HqDer \",IsSubgroup(DerivedSubgroup(G),Subgroup(G,[H^%d])),\"\\n\");" % q]
    if exact_classes:
        lines += [
            "id:=One(G);; gens:=[H,H^-1,M,M^-1];;",
            "ball:=[id];; bset:=Set([id]);; front:=[id];;",
            "for rad in [1..8] do new:=[];",
            "  for x in front do for g in gens do y:=g*x;",
            "    if not y in bset then AddSet(bset,y); Add(ball,y); Add(new,y); fi;",
            "  od; od; front:=new; od;",
            "cl:=ConjugacyClasses(G);; counts:=[];;",
            "for c in cl do inter:=Filtered(AsList(c), x -> x in bset);",
            "  if Length(inter)>0 then Add(counts,Length(inter)); fi; od;",
            "Print(\"GAPEXACT Ball \",Length(ball),\" ClassesMet \",Length(counts),\" GroupClasses \",Length(cl),\"\\n\");",
        ]
    lines.append("QUIT;")
    script = "\n".join(lines)
    with tempfile.NamedTemporaryFile('w', suffix='.g', delete=False) as f:
        f.write(script); path = f.name
    try:
        t = time.time()
        out = subprocess.run(['gap', '-q', path], capture_output=True, text=True, timeout=timeout)
        res = {'seconds': round(time.time() - t, 2), 'returncode': out.returncode}
        for key in ('GAPINFO', 'GAPEXACT'):
            for l in out.stdout.splitlines():
                if l.startswith(key):
                    res[key] = l[len(key):].strip()
        return res
    except Exception as e:
        return {'error': str(e)}
    finally:
        os.unlink(path)


def evaluate(q, maskpair, S, do_gap=True, exact_classes=False):
    A, r, m = build_root(q, maskpair)
    idp = list(range(A))
    trans = [[0] * A,
             [1 if a in S else 0 for a in range(A)],
             [0] * A]
    outs = [idp, r, m]
    H = level_perm(trans, outs, 1, 2, A)
    M = level_perm(trans, outs, 2, 2, A)
    ident = np.arange(A * A, dtype=np.int32)
    Hinv = inv_perm(H); Minv = inv_perm(M)
    M2_ok = bool(np.array_equal(power_perm(M, 2), ident))
    Mh = compose(compose(H, M), Hinv)
    comm = compose(compose(M, Mh), compose(Minv, inv_perm(Mh)))
    comm_ok = bool(np.array_equal(comm, ident))
    Horder = perm_order(H)
    # B8 ball
    gens = [H, Hinv, M, Minv]
    ball = {ident.tobytes()}; elems = [ident]; front = [ident]; sizes = {}
    for rad in range(1, 9):
        nxt = []
        for x in front:
            for g in gens:
                y = g[x]; key = y.tobytes()
                if key not in ball:
                    ball.add(key); elems.append(y); nxt.append(y)
        front = nxt; sizes[str(rad)] = len(elems)
    comb = set(); roots = set(); cts = set()
    for p in elems:
        rp = [int(p[a * A]) // A for a in range(A)]
        c = p_class(rp, q)
        cc = cycle_type(p)
        roots.add(c); cts.add(cc); comb.add((c, cc))
    out = {
        'q': q, 'maskpair': list(maskpair), 'S': sorted(S), 'A': A,
        'S_size': len(S),
        'S_even_count': sum(1 for a in S if a % 2 == 0),
        'S_odd_count': sum(1 for a in S if a % 2 == 1),
        'M2_identity_depth2': M2_ok,
        'comm_M_MH_identity_depth2': comm_ok,
        'H_order_depth2': Horder,
        'Hq_nontrivial': Horder % q != 0 or not np.array_equal(power_perm(H, q), ident),
        'ball_sizes': sizes, 'B8': len(elems),
        'root_classes': len(roots),
        'distinct_cycle_types': len(cts),
        'cycle_type_LB': len(comb),
    }
    if do_gap:
        out['gap'] = gap_check(H, M, q, exact_classes=exact_classes)
    return out


def main():
    cases = [
        (5, (0, 1), [0, 1, 2, 3, 4], True),   # exact class test
        (9, (0, 3), [0, 1, 2, 4, 6, 8, 10, 12, 14], False),
        (11, (0, 1), [0, 1, 2, 4, 6, 8, 10, 12, 14, 16, 18], False),
    ]
    out = {'cases': []}
    for q, mp, S, exact in cases:
        out['cases'].append(evaluate(q, mp, S, do_gap=True, exact_classes=exact))
    p = os.path.join(ROOT, 'output', 'g2c_derived_invisible_audit.json')
    with open(p, 'w') as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
