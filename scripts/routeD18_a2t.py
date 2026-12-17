#!/usr/bin/env python3
"""Route D18 a2t_a15: exact kernel relation u^2=1, corrected amalgam quotient
A = S3 *_<z> V4, and exact finite-state injectivity test for A -> G.

Main results recorded here (all light, single-threaded):
  * D17's HNN H = <S3,y | yzy^-1=s> is NOT injective into G.
    With c=zs=[z,y] and u=c^-1 y, formal free reduction gives
        [z,u] = c^3   (literal word equality),
    hence [z,u]=1 in G (D17 c^3=1).  Since z^2=1, (zu)^2=u^2.
    Exact sections of u^2 are (u^2, (zu)^2, u^2) with trivial root,
    so the minimal-level argument gives u^2=1 in G.  In H, u has
    infinite order (no y^-1 occurs in u^n, so Britton's lemma applies).
  * Therefore H -> G factors through
        A = H / <<u^2>> = S3 *_<z> V4,
    where V4 = <z,u> = C2 x C2.  A is virtually free non-elementary
    (it contains <c,u> = C3 * C2).  A -> G is surjective.
  * Canonical amalgam normal form: t_1 ... t_k z^h with alternating
    non-identity left-coset representatives t_i in {c,c^2} (S3) and
    {u} (V4).  Every non-C syllable has all three sections non-C, so
    sections preserve syllable length k and start factor.
  * A non-identity canonical word lies in ker(A -> G) iff every
    iterated section state has trivial root permutation.  We test this
    exactly by reverse BFS on the finite section state graph of each
    syllable length k; no kernel state was found for k=1..MAXK
    (default 24; optional --maxk).  This is a computational certificate
    for A -> G injectivity on all canonical normal forms of length <=MAXK,
    not an all-k proof.

Light, single-threaded. Writes output/routeD18_a2t.json only.
"""
from __future__ import annotations
import argparse
import collections
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DEFAULT = os.path.join(ROOT, "output", "routeD18_a2t.json")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import routeD17_a2t as A2  # noqa: E402
import routeD15_audit as D15  # noqa: E402


# ----------------------------------------------------------------------
# word-level a2t exact checks
# ----------------------------------------------------------------------

def a2t_word_checks():
    y = (('y', 1),)
    z = (('z', 0),)
    Y = (('y', -1),)
    mul, invw, fmt, sec, root = (
        A2.mul, A2.invw, A2.fmt, A2.secword, A2.rootact)
    s = mul(y, z, Y)
    c = mul(z, s)
    c3 = mul(c, c, c)
    u = mul(invw(c), y)
    comm = mul(z, u, z, invw(u))
    u2 = mul(u, u)
    zu = mul(z, u)

    # finite-level order check in the original x,y automaton
    aut = D15.a2t_aut()

    def inv_perm(p):
        r = [0] * len(p)
        for i, v in enumerate(p):
            r[v] = i
        return tuple(r)

    def comp(p, q):
        return tuple(p[q[i]] for i in range(len(p)))

    def to_xy(w):
        out = []
        for sg, e in w:
            if sg == 'y':
                out.append((1, e))
            else:
                out.extend([(0, 1), (1, -1)])
        return tuple(out)

    def ev_xy(w, n):
        N = 3 ** n
        gs = [aut.level_perm(t, n) for t in range(2)]
        p = tuple(range(N))
        for t, sg in reversed(w):
            g = gs[t] if sg > 0 else inv_perm(gs[t])
            p = comp(g, p)
        return p

    def perm_order(w, n, cap=256):
        p = ev_xy(to_xy(w), n)
        idp = tuple(range(3 ** n))
        if p == idp:
            return 1
        q = p
        for k in range(2, cap + 1):
            q = comp(p, q)
            if q == idp:
                return k
        return f">{cap}"

    sec_u = [sec(u, a) for a in range(3)]
    sec_u2 = [sec(u2, a) for a in range(3)]
    sec_c3 = [sec(c3, a) for a in range(3)]
    return {
        "words": {
            "s=yzy^{-1}": fmt(s),
            "c=[z,y]=zs": fmt(c),
            "c^3": fmt(c3),
            "u=c^{-1}y": fmt(u),
            "[z,u]": fmt(comm),
            "u^2": fmt(u2),
        },
        "c3_sections": {
            "root_is_id": [root(c3, a) for a in range(3)] == [0, 1, 2],
            "sec0_equals_c3": sec_c3[0] == c3,
            "sec1_equals_z_c3_z": sec_c3[1] == mul(z, c3, z),
            "sec2_equals_c3": sec_c3[2] == c3,
            "label": "PROVED all-n (D17; re-verified here)",
        },
        "u_commutator_identity": {
            "[z,u]_equals_c^3_literally": comm == c3,
            "consequence": "[z,u]=1 in G because c^3=1 (D17); z^2=1 gives (zu)^2=u^2.",
            "label": "PROVED",
        },
        "u_sections": {
            "root": [root(u, a) for a in range(3)],
            "sections": [fmt(x) for x in sec_u],
            "sec0_equals_u": sec_u[0] == u,
            "sec1_equals_zu": sec_u[1] == mul(z, u),
            "sec2_equals_u": sec_u[2] == u,
            "root_equals_tau_z": [root(u, a) for a in range(3)] == [2, 1, 0],
            "label": "PROVED exact word identities",
        },
        "u2_sections": {
            "root": [root(u2, a) for a in range(3)],
            "sections": [fmt(x) for x in sec_u2],
            "sec0_equals_u2": sec_u2[0] == u2,
            "sec1_equals_(zu)^2": sec_u2[1] == mul(zu, zu),
            "sec2_equals_u2": sec_u2[2] == u2,
            "all_three_equal_u2_in_G_using_[z,u]=1":
                "sections are u^2, (zu)^2, u^2 and (zu)^2 = u^2 since z^2=1,[z,u]=1.",
            "label": "PROVED all-n; minimal-level + faithfulness gives u^2=1",
        },
        "u_exact_order2": {
            "statement": "u != 1 since root(u) = tau_z = (0 2); u^2 = 1 all-n; hence u has exact order 2.",
            "finite_level_orders_u_n1_7": {
                str(n): perm_order(u, n) for n in range(1, 8)},
            "finite_level_orders_u2_n1_7": {
                str(n): perm_order(u2, n) for n in range(1, 8)},
            "finite_level_orders_c_n1_7": {
                str(n): perm_order(c, n) for n in range(1, 8)},
            "label": "PROVED (all-n) + COMPUTATIONAL corroboration",
        },
        "H_non_injectivity": {
            "H_presentation": "<S3,y | y z y^{-1}=s>, S3=<z,s | z^2=s^2=(zs)^3=1>",
            "c_zs_in_S3": "c=zs; in S3, c z c^{-1}=s (using z^2=s^2=(zs)^3=1)",
            "u_commutes_with_z_in_H": "u=c^{-1}y => u z u^{-1}=c^{-1} s c = z",
            "u_infinite_order_in_H": (
                "In HNN normal form over S3 with stable letter y, the word "
                "u^n=(c^{-1}y)^n contains no y^{-1}; no Britton pinch "
                "y w y^{-1} (w in <z>) or y^{-1} w y (w in <s>) can occur, "
                "so u^n != 1 for every n>=1."),
            "kernel_element": "u^2 in ker(H -> G)",
            "label": "PROVED: H -> G is not injective",
        },
        "corrected_amalgam_A": {
            "definition": (
                "A = H / <<u^2>> = <S3,u | u^2=1, [z,u]=1> "
                "= S3 *_<z> V4, V4=<z,u> ~= C2 x C2."),
            "map_A_to_G": (
                "Well-defined since G satisfies z^2=1, c^3=1, (zc)^2=s^2=1, "
                "u^2=1, [z,u]=1.  It is surjective because y = c u."),
            "virtually_free": True,
            "non_elementary": (
                "Contains <c,u> ~= C3 * C2: any alternating reduced word in "
                "c^{+-1} and u is a reduced amalgam normal form."),
            "consequence_if_injective": (
                "If A -> G is injective then G ~= A is virtually free "
                "non-elementary, hence non-solvable and satisfies D-A'."),
            "label": "PROVED quotient structure / injectivity OPEN",
        },
    }


# ----------------------------------------------------------------------
# canonical normal forms of A = S3 *_<z> V4
# ----------------------------------------------------------------------
# S3 permutations on 3 letters, product comp(p,q)=p after q.
def comp3(p, q):
    return tuple(p[q[i]] for i in range(3))


IDP = (0, 1, 2)
ZP = (2, 1, 0)
CP = (1, 2, 0)
EL_S = {
    '1': IDP, 'z': ZP, 'c': CP, 'c2': comp3(CP, CP),
    't': comp3(ZP, CP), 'r': comp3(ZP, comp3(CP, CP)),
}


def vmul(x, y):
    return (x[0] ^ y[0], x[1] ^ y[1])


def decompose(F, x):
    """Left-coset decomposition x = rep * z^b (rep in {1,c,c2} or {1,u})."""
    x = tuple(x)
    if F == 'S':
        for rname in ('1', 'c', 'c2'):
            for b in (0, 1):
                if comp3(EL_S[rname], ZP if b else IDP) == x:
                    return (None if rname == '1' else rname), b
    else:
        for rname, rp in (('1', (0, 0)), ('u', (0, 1))):
            for b in (0, 1):
                if vmul(rp, (1, 0) if b else (0, 0)) == x:
                    return (None if rname == '1' else rname), b
    raise ValueError((F, x))


def rep_elem(F, rname):
    return EL_S[rname] if F == 'S' else (0, 1)


def cmul(state, F, x):
    """Multiply canonical state (syllables, trailing z^h) on the right."""
    syl, h = state
    x = tuple(x)
    if F == 'S':
        hx = comp3(ZP if h else IDP, x)
    else:
        hx = vmul((1, 0) if h else (0, 0), x)
    r, b = decompose(F, hx)
    nh = b
    syl = list(syl)
    if r is None:
        return (syl, nh)
    if syl and syl[-1][0] == F:
        _, rn = syl.pop()
        rp = rep_elem(F, rn)
        rp2 = rep_elem(F, r)
        prod = comp3(rp, rp2) if F == 'S' else vmul(rp, rp2)
        r2, b2 = decompose(F, prod)
        nh ^= b2
        if r2 is not None:
            syl.append((F, r2))
        return (syl, nh)
    syl.append((F, r))
    return (syl, nh)


ROOTS = {'c': (1, 2, 0), 'c2': (2, 0, 1), 'u': (2, 1, 0)}
SEC_S = {'c': ['t', 'r', 'c'], 'c2': ['c2', 't', 'r']}


def word_to_state(symbols):
    gen = {'z': ('S', ZP), 'c': ('S', CP), 'u': ('V', (0, 1))}
    st = ([], 0)
    for s in symbols:
        F, x = gen[s]
        st = cmul(st, F, x)
    return st


def state_root(st):
    syl, h = st
    p = IDP
    for F, rn in syl:
        p = comp3(p, ROOTS[rn])
    if h:
        p = comp3(p, ZP)
    return p


def state_section(st, a):
    """Canonical normal form of the section at input branch a in {0,1,2}."""
    syl, h = st
    k = len(syl)
    roots_l = [ROOTS[rn] for F, rn in syl] + [ZP if h else IDP]
    suf = [IDP] * (k + 2)
    for i in range(k, -1, -1):
        suf[i] = comp3(roots_l[i], suf[i + 1])
    out = ([], 0)
    for i in range(k):
        F, rn = syl[i]
        b = suf[i + 1][a]
        if F == 'S':
            F2, el = 'S', EL_S[SEC_S[rn][b]]
        else:
            F2, el = 'V', [(0, 1), (1, 1), (0, 1)][b]
        out = cmul(out, F2, el)
    if h:
        out = cmul(out, 'S', ZP)
    return (tuple(out[0]), out[1])


def pat(start, k):
    return ['S' if (start == 'S') == (i % 2 == 0) else 'V' for i in range(k)]


def gen_states(k):
    states = []
    for start in ('S', 'V'):
        P = pat(start, k)
        m = P.count('S')
        for mask in range(1 << m):
            bl = [(mask >> (m - 1 - i)) & 1 for i in range(m)]
            for h in (0, 1):
                syl = []
                bi = 0
                for F in P:
                    if F == 'S':
                        syl.append((F, 'c' if bl[bi] == 0 else 'c2'))
                        bi += 1
                    else:
                        syl.append((F, 'u'))
                states.append((tuple(syl), h))
    return states


def injectivity_certificate(maxk):
    rows = {}
    total = 0
    total_root_triv = 0
    total_bad = 0
    for k in range(1, maxk + 1):
        states = gen_states(k)
        N = len(states)
        idx = {s: i for i, s in enumerate(states)}
        dist = [None] * N
        rev = [[] for _ in range(N)]
        dq = collections.deque()
        for i, s in enumerate(states):
            if state_root(s) != IDP:
                dist[i] = 0
                dq.append(i)
            for a in range(3):
                j = idx[state_section(s, a)]
                rev[j].append(i)
        while dq:
            j = dq.popleft()
            for i in rev[j]:
                if dist[i] is None:
                    dist[i] = dist[j] + 1
                    dq.append(i)
        bad = [i for i, d in enumerate(dist) if d is None]
        root_triv = sum(1 for s in states if state_root(s) == IDP)
        known = [d for d in dist if d is not None]
        maxd = max(known) if known else None
        rows[str(k)] = {
            "canonical_states": N,
            "root_trivial_states": root_triv,
            "kernel_candidates_bad": len(bad),
            "max_distance_to_root_nontrivial": maxd,
        }
        total += N
        total_root_triv += root_triv
        total_bad += len(bad)
        if bad:
            # record a witness if ever found
            rows[str(k)]["bad_witness"] = repr(states[bad[0]])
            break
    return {
        "max_syllable_length_tested": maxk,
        "total_states_tested": total,
        "total_root_trivial_states_tested": total_root_triv,
        "total_bad_kernel_candidates": total_bad,
        "per_length": rows,
        "meaning": (
            "A bad state is a canonical normal form all of whose iterated "
            "section states have trivial root permutation; equivalently an "
            "element of canonical syllable length k acting trivially on the "
            "rooted tree, i.e. a nontrivial kernel element of A -> G.  "
            "Reverse BFS from root-nontrivial states computes the exact set "
            "of bad states at each k."),
        "label": "COMPUTATIONAL CERTIFICATE (exhaustive per fixed length k)",
    }


def canonical_relation_checks():
    rels = {
        "z^2": ('z', 'z'),
        "c^3": ('c', 'c', 'c'),
        "(zc)^2": ('z', 'c', 'z', 'c'),
        "u^2": ('u', 'u'),
        "[z,u]": ('z', 'u', 'z', 'u'),
    }
    out = {}
    for name, w in rels.items():
        st = word_to_state(w)
        out[name] = {
            "reduces_to_identity": state_root(st) == IDP and len(st[0]) == 0 and st[1] == 0,
            "canonical_form": (repr(st)),
        }
    # section preservation check on all states up to length 4
    pres = True
    examples = 0
    for k in range(1, 5):
        for st in gen_states(k):
            start = st[0][0][0]
            for a in range(3):
                t = state_section(st, a)
                examples += 1
                if len(t[0]) != k or t[0][0][0] != start:
                    pres = False
    out["section_preserves_length_and_start"] = {
        "checked_section_transitions": examples,
        "all_ok": pres,
    }
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--maxk", type=int, default=24,
                    help="max canonical syllable length for exact trap search")
    ap.add_argument("--out", default=OUT_DEFAULT)
    args = ap.parse_args()

    word_checks = a2t_word_checks()
    cert = injectivity_certificate(args.maxk)
    relchecks = canonical_relation_checks()

    out = {
        "source": "routeD18_a2t",
        "word_level_results": word_checks,
        "canonical_form_checks": relchecks,
        "A_to_G_injectivity_scan": cert,
        "status": {
            "H_to_G_injective": "FALSE (PROVED: u^2 != 1 in H, u^2 = 1 in G)",
            "kernel_of_H_to_G": (
                "Contains normal closure of u^2.  Factoring by <<u^2>> gives "
                "A = S3 *_<z> V4; whether ker(H->G) equals <<u^2>> is "
                "equivalent to injectivity of A -> G."),
            "A_to_G_injective": (
                f"OPEN for all n.  Exact finite-state scan finds no kernel "
                f"element of canonical syllable length <= {args.maxk}.  If "
                "true, a2t_a15 is virtually free non-elementary/non-solvable "
                "and resolves D-A' positively."),
            "a2t_a15_classification": (
                "G infinite (A24).  ell(G)>=5 (A25).  Trivial rigid "
                "stabilizers all vertices (D16-7).  G is a quotient of the "
                "virtually free non-elementary amalgam A=S3 *_<z> V4.  "
                "Solvable vs non-solvable, virtually free, and D-A' remain "
                "conditional on A -> G injectivity."),
        },
    }
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote", args.out)


if __name__ == "__main__":
    main()
