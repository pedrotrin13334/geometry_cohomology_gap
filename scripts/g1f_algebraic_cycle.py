#!/usr/bin/env python3
"""G1f: algebraic depth-3 cycle-type evaluator for arbitrary words in the
dihedral {I,R,S} template (R root rotation with sections R on support T,
S root reflection root-only), plus canonical B8 word list builder.

Representation of a word w (string over R, r=R^{-1}, S=S^{-1}) as:
  root affine map sigma_w(a) = alpha*a + beta (mod m), alpha in {+1,-1};
  first-level section exponents e_w(a) in Z, meaning the depth-2 section
  at letter a is R^{e_w(a)} as an element of G_2.
The depth-3 cycle type is computed by the wreath/valuation formula:
  cycle type of R^E on depth 2 (m^2 points):
    E == 0 mod m^2      -> m^2 fixed points
    E == 0 mod m !=0 m^2 -> m cycles of length m
    otherwise            -> one cycle of length m^2
  and a top root cycle of length L with cycle-product exponent E yields
    E ==0 mod m^2: m^2 cycles length L
    E ==0 mod m !=0 m^2: m cycles length L*m
    else: one cycle length L*m^2.
Only cycle lengths in {1,2,m,m^2,m^3,2m,2m^2} can occur; we encode the
cycle type as a tuple of counts in fixed order.
"""
from collections import defaultdict, Counter

LENGTH_KEYS = ("1", "2", "m", "m2", "m3", "2m", "2m2")  # symbolic keys

def sym_word(m, word):
    """Return (alpha, beta, terms) for word string over R,r,S.
    e_w(a) = sum coeff * eps(slope*a + shift mod m) over terms.
    Composition convention: fold cur := cur * h with section formula
    e_{g h}(a) = e_g(sigma_h(a)) + e_h(a), sigma_g sigma_h.
    """
    return _sym_word_clean(m, word)

def _sym_word_clean(m, word):
    alpha, beta = 1, 0
    e_terms = []
    for ch in word:
        if ch == 'R':
            ah, bh = 1, 1; eh = [(1, 0, 1)]
        elif ch == 'r':
            ah, bh = 1, -1; eh = [(1, -1, -1)]
        elif ch == 'S':
            ah, bh = -1, 0; eh = []
        else:
            raise ValueError("bad char " + ch)
        new = [(sl * ah, (sl * bh + sh) % m, c)
               for sl, sh, c in e_terms]
        new += [(sl, sh % m, c) for sl, sh, c in eh]
        d = defaultdict(int)
        for sl, sh, c in new:
            d[(sl, sh % m)] += c
        e_terms = [(sl, sh, c) for (sl, sh), c in d.items() if c]
        old_alpha = alpha
        alpha = old_alpha * ah
        beta = (old_alpha * bh + beta) % m
    return alpha, beta, e_terms

def eval_e(m, Tmask, terms):
    eps = [(Tmask >> i) & 1 for i in range(m)]
    out = []
    for a in range(m):
        s = 0
        for sl, sh, c in terms:
            pos = (sl * a + sh) % m
            if eps[pos]:
                s += c
        out.append(s)
    return out

def _ct_key(m, length):
    if length == 1: return "1"
    if length == 2: return "2"
    if length == m: return "m"
    if length == m * m: return "m2"
    if length == m * m * m: return "m3"
    if length == 2 * m: return "2m"
    if length == 2 * m * m: return "2m2"
    return f"x{length}"

def signature(m, alpha, beta, e, Tsize=None):
    """Return canonical tuple of (length_key,count) sorted; Tsize unused."""
    ct = Counter()
    mm = m * m

    def add(E, L):
        E %= mm
        if E == 0:
            ct[_ct_key(m, L)] += mm
        elif E % m == 0:
            ct[_ct_key(m, L * m)] += m
        else:
            ct[_ct_key(m, L * m * m)] += 1

    if alpha == 1:
        if beta % m == 0:
            for a in range(m):
                add(e[a], 1)
        else:
            add(sum(e) % mm, m)
    else:
        inv2 = (m + 1) // 2
        astar = (beta * inv2) % m
        add(e[astar], 1)
        seen = {astar}
        for a in range(m):
            if a in seen:
                continue
            b = (alpha * a + beta) % m
            seen.add(a); seen.add(b)
            if b == a:
                continue
            add((e[a] + e[b]) % mm, 2)
    return tuple(sorted(ct.items()))

def pclass(m, alpha, beta):
    if alpha == 1:
        if beta % m == 0:
            return ("id",)
        j = beta % m
        return ("rot", min(j, (-j) % m))
    return ("refl",)

def pair_of_word(m, Tmask, sym):
    alpha, beta, terms = sym
    e = eval_e(m, Tmask, terms)
    return (pclass(m, alpha, beta), signature(m, alpha, beta, e))

def build_canonical_words_bfs(m, T, cap=50000):
    """Build canonical shortest BFS words for B_8 in the template using
    automata_c level-3 perms; returns list of word strings."""
    import os, sys
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    # scripts path already holds g1_sparse_orbit_splitting_check
    if os.path.join(root, "scripts") not in sys.path:
        sys.path.insert(0, os.path.join(root, "scripts"))
    import g1_sparse_orbit_splitting_check as g
    trans, outs = g.template(m, T)
    cmod = None
    sys.path.insert(0, os.path.join(root, "results", "searches", "cloud_selection"))
    import automata_c
    pl = automata_c.level_perms(m, 3, trans, outs, 3)
    perms = [tuple(int(x) for x in p) for p in pl]
    gens = [(perms[1], 'R'), (g.inv_perm_tuple(perms[1]), 'r'), (perms[2], 'S')]
    ident = tuple(range(m ** 3))
    ball = {ident: ""}
    front = [ident]
    for _ in range(1, 9):
        nxt = []
        for x in front:
            w = ball[x]
            for hh, ch in gens:
                y = tuple(hh[x[i]] for i in range(len(x)))
                if y not in ball:
                    ball[y] = w + ch
                    nxt.append(y)
                    if len(ball) > cap:
                        raise RuntimeError("cap")
        front = nxt
    return list(ball.values())

if __name__ == "__main__":
    # self-test on small m against direct permutations
    import os, sys, random
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, os.path.join(root, "scripts"))
    import g1_sparse_orbit_splitting_check as g
    sys.path.insert(0, os.path.join(root, "results", "searches", "cloud_selection"))
    import automata_c
    for m in (11, 13):
        T = {0, 2, 5, 7}
        Tmask = sum(1 << x for x in T)
        trans, outs = g.template(m, T)
        pl = [tuple(int(x) for x in p) for p in automata_c.level_perms(m, 3, trans, outs, 3)]
        R, S = pl[1], pl[2]
        Ri = g.inv_perm_tuple(R)
        st = {'R': R, 'r': Ri, 'S': S}
        def comp(a, b): return tuple(a[b[i]] for i in range(len(a)))
        rng = random.Random(0)
        for _ in range(50):
            word = ''.join(rng.choice('RrS') for _ in range(rng.randint(1, 8)))
            p = tuple(range(m ** 3))
            for ch in word:
                p = comp(p, st[ch])
            ct_actual = g.cyc_type(p)
            alpha, beta, terms = sym_word(m, word)
            e = eval_e(m, Tmask, terms)
            sig = signature(m, alpha, beta, e)
            # expand signature via keys
            mp = {"1": 1, "2": 2, "m": m, "m2": m*m, "m3": m**3, "2m": 2*m, "2m2": 2*m*m}
            ct_formula = []
            for key, cnt in sig:
                ct_formula += [mp[key]] * cnt
            ct_formula.sort()
            if tuple(ct_formula) != ct_actual:
                print("MISMATCH", m, word, sig, ct_formula[:10], ct_actual[:10])
                raise SystemExit(1)
        print("m", m, "self-test ok")
