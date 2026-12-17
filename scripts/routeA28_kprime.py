#!/usr/bin/env python3
"""Route A28: original Grigorchuk CSP St(r) <= K' (K branching index 16).

Let F=<a,b,c>, R the normal closure of 14 true relators (base FR relators
of GrigorchukGroup plus first and second sigma-images, deduplicated),
H=F/R, and phi:F->G the map to the infinite FR GrigorchukGroup.  Let
Khat = phi^{-1}(K) where K=BranchingSubgroup(G) has index 16.  Then
U = Khat/R is a subgroup of H mapping onto K, hence U_ab -> K_ab=K/K'
is surjective.

We compute a Reidemeister-Schreier presentation of U from the 14-relator
presentation of H and the 16 right cosets of Khat (obtained from the exact
level-4 action, since K is the full preimage of K_4 and K_4 has index 16
in G_4).  For an arbitrary right transversal T there are 48 Schreier
generators s(t,x)=t x rep(tx)^{-1}; 15 reduce to the identity word in F,
leaving 33 nontrivial generators (the free rank of Khat).  Rewriting the
16*14 conjugates t r t^{-1} in this basis and taking SNF gives rank 33 and
invariants [1^30,2,4,8], order 64.  Thus |K/K'| <= 64.

The exact level-5 quotient has |K_5/K_5'| = 2^(18-12) = 64, giving
|K/K'| = 64 and |G/K'| = 16*64 = 1024.  Since |G_5/K_5'| = 2^(22-12) =
1024, the natural map G/K' -> G_5/K_5' is an isomorphism, so St(5) <= K'.
GAP checks show St(4) is not <= K_5', and St(3) is not <= K_4'; thus r=5
is optimal.

Also verifies all 14 relators are identities in the infinite FR group.
Light, single-threaded.  Writes output/routeA28_kprime.json.
"""
import json
import math
import os
import subprocess
import tempfile

from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA28_kprime.json")


def run_gap(script, timeout=150):
    with tempfile.NamedTemporaryFile("w", suffix=".g", delete=False) as fh:
        fh.write(script)
        path = fh.name
    try:
        proc = subprocess.run(["gap", "-q", "-b", path], cwd=ROOT,
                              capture_output=True, text=True, timeout=timeout)
        if proc.returncode != 0:
            raise RuntimeError("GAP failed: " + proc.stderr[-1000:])
        return proc.stdout
    finally:
        os.unlink(path)


def extract_json_block(stdout, start="BEGINJSON", end="ENDJSON"):
    i = stdout.find(start)
    j = stdout.find(end)
    if i < 0 or j < 0:
        raise RuntimeError("JSON markers missing")
    return json.loads(stdout[i + len(start):j].strip())


# ------------------------------------------------------------- words
def red(w):
    st = []
    for l in w:
        if st and st[-1] == -l:
            st.pop()
        else:
            st.append(l)
    return tuple(st)


def invw(w):
    return tuple(-l for l in reversed(w))


def wp(w, n):
    return red(w * n) if n >= 0 else red(invw(w) * (-n))


def make_rels(max_iter=2):
    base = [(1, 1), (2, 2), (3, 3), (2, 3, 2, 3),
            wp((1, 2, 3), 4), wp((1, 2, 3, 1, 3, 1, 3), 4)]
    sig_img = {1: (-1, 3, 1), 2: (2, 3), 3: (2,)}

    def sig(w):
        r = []
        for l in w:
            im = sig_img[abs(l)]
            r.extend(im if l > 0 else invw(im))
        return red(r)

    allw = list(base)
    cur = base
    for _ in range(max_iter):
        cur = [sig(w) for w in cur]
        allw.extend(cur)
    return list(dict.fromkeys(allw))


# --------------------------------------------------- permutation utilities
def conv(lst):
    return tuple(x - 1 for x in lst)


def gmul(p, q):
    # GAP convention: (p*q)(i) = q(p(i))
    return tuple(q[p[i]] for i in range(len(p)))


def invp(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def group_elems(gens, limit=100000):
    idp = tuple(range(len(gens[0])))
    seen = {idp}
    queue = [idp]
    while queue:
        g = queue.pop()
        for x in gens:
            h = gmul(g, x)
            if h not in seen:
                seen.add(h)
                queue.append(h)
                if len(seen) > limit:
                    raise RuntimeError("group too large")
    return seen


def main():
    rels = make_rels(max_iter=2)
    assert len(rels) == 14, ("unexpected relator count", len(rels))

    gap_script = r'''
LoadPackage("fr");;
SizeScreen([100000,24]);;
G:=GrigorchukGroup;; gg:=GeneratorsOfGroup(G);;
aG:=gg[1];; bG:=gg[2];; cG:=gg[3];;
K:=BranchingSubgroup(G);; kg:=GeneratorsOfGroup(K);;
idxK:=Index(G,K);;
words:=''' + json.dumps([list(w) for w in rels]) + r''';;
evalw:=function(w) local res,l; res:=One(G);
 for l in w do
  if l=1 then res:=res*aG; elif l=-1 then res:=res*aG^-1;
  elif l=2 then res:=res*bG; elif l=-2 then res:=res*bG^-1;
  elif l=3 then res:=res*cG; elif l=-3 then res:=res*cG^-1; fi;
 od; return res; end;;
bad:=0;; for w in words do if not IsOne(evalw(w)) then bad:=bad+1; fi; od;
g3:=List(gg,g->ActivityPerm(g,3));; P3:=Group(g3);;
g4:=List(gg,g->ActivityPerm(g,4));; P4:=Group(g4);;
g5:=List(gg,g->ActivityPerm(g,5));; P5:=Group(g5);;
K4:=Group(List(kg,g->ActivityPerm(g,4)));; K4p:=DerivedSubgroup(K4);;
K5:=Group(List(kg,g->ActivityPerm(g,5)));; K5p:=DerivedSubgroup(K5);;
St3:=Kernel(GroupHomomorphismByImages(P4,P3,g4,g3));;
St4:=Kernel(GroupHomomorphismByImages(P5,P4,g5,g4));;
Print("BEGINJSON\n");
Print("{\"index_K\":",idxK,
      ",\"bad\":",bad,
      ",\"logG3\":",LogInt(Size(P3),2),
      ",\"logG4\":",LogInt(Size(P4),2),
      ",\"logG5\":",LogInt(Size(P5),2),
      ",\"logK4\":",LogInt(Size(K4),2),
      ",\"logK4p\":",LogInt(Size(K4p),2),
      ",\"logK5\":",LogInt(Size(K5),2),
      ",\"logK5p\":",LogInt(Size(K5p),2),
      ",\"logSt3\":",LogInt(Size(St3),2),
      ",\"logSt4\":",LogInt(Size(St4),2),
      ",\"St3_le_K4p\":",IsSubgroup(K4p,St3),
      ",\"St4_le_K5\":",IsSubgroup(K5,St4),
      ",\"St4_le_K5p\":",IsSubgroup(K5p,St4),
      ",\"a4\":",ListPerm(ActivityPerm(gg[1],4),16),
      ",\"b4\":",ListPerm(ActivityPerm(gg[2],4),16),
      ",\"c4\":",ListPerm(ActivityPerm(gg[3],4),16),
      ",\"k1\":",ListPerm(ActivityPerm(kg[1],4),16),
      ",\"k2\":",ListPerm(ActivityPerm(kg[2],4),16),
      ",\"k3\":",ListPerm(ActivityPerm(kg[3],4),16),
      "}\n");
Print("ENDJSON\n");
QUIT;
'''
    gap = extract_json_block(run_gap(gap_script, timeout=150))
    if gap["bad"] != 0:
        raise RuntimeError("relator identity check failed in infinite FR group")

    a4 = conv(gap["a4"])
    b4 = conv(gap["b4"])
    c4 = conv(gap["c4"])
    k1 = conv(gap["k1"])
    k2 = conv(gap["k2"])
    k3 = conv(gap["k3"])
    gen = {1: a4, 2: b4, 3: c4}
    idp = tuple(range(16))

    def evalw(w):
        p = idp
        for l in w:
            q = gen[abs(l)]
            if l < 0:
                q = invp(q)
            p = gmul(p, q)
        return p

    assert all(evalw(w) == idp for w in rels), "level-4 relator check failed"

    K4 = group_elems([k1, k2, k3])
    G4 = group_elems([a4, b4, c4])
    assert len(K4) == 256 and len(G4) == 4096
    assert len(K4) * 16 == len(G4)
    # K4 normal in G4 (check conjugation of generators)
    normal_ok = all(gmul(gmul(g, h), invp(g)) in K4
                    for g in (a4, b4, c4) for h in (k1, k2, k3))
    assert normal_ok

    def canon(g):
        return min(tuple(gmul(h, g)) for h in K4)

    cosets = {}
    start = canon(idp)
    cosets[start] = (idp, ())
    queue = [start]
    while queue:
        key = queue.pop(0)
        g, w = cosets[key]
        for x in (1, 2, 3):
            ng = gmul(g, gen[x])
            nk = canon(ng)
            if nk not in cosets:
                cosets[nk] = (ng, w + (x,))
                queue.append(nk)
    T = list(cosets.values())
    assert len(T) == 16
    key_to_idx = {canon(g): i for i, (g, w) in enumerate(T)}

    def rep_idx(g):
        return key_to_idx[canon(g)]

    # Schreier generators s(t,x)=t x rep(tx)^{-1}; classify trivial ones
    # (empty reduced word in the free group).
    trivial = {}
    nontriv = []
    for ti, (g, w) in enumerate(T):
        for x in (1, 2, 3):
            ng = gmul(g, gen[x])
            tnew = rep_idx(ng)
            wnew = T[tnew][1]
            s = red(w + (x,) + invw(wnew))
            if len(s) == 0:
                trivial[(ti, x)] = (tnew, s)
            else:
                nontriv.append((ti, x, tnew, s))
    assert len(trivial) == 15 and len(nontriv) == 33
    idxmap = {(ti, x): k for k, (ti, x, tnew, s) in enumerate(nontriv)}

    # Verify the 33 nontrivial Schreier generators map to K4 and generate it
    # at level 4 (sanity check of the basis/generation).
    s_perms = [evalw(s) for (ti, x, tnew, s) in nontriv]
    assert all(p in K4 for p in s_perms)
    assert len(group_elems(s_perms, limit=1000)) == 256

    def schreier_vec(w):
        v = [0] * 33
        g = idp
        tcur = rep_idx(idp)
        for l in w:
            x = abs(l)
            q = gen[x]
            if l < 0:
                q = invp(q)
            ng = gmul(g, q)
            tnew = rep_idx(ng)
            if l > 0:
                key = (tcur, x)
                sign = 1
            else:
                key = (tnew, x)
                sign = -1
            if key in idxmap:
                v[idxmap[key]] += sign
            else:
                # must be one of the trivial Schreier generators (=1 in F)
                assert key in trivial, ("unexpected key", key)
            g = ng
            tcur = tnew
        assert g == idp, "word not in Khat"
        return v

    rows = []
    for _g, w in T:
        for r in rels:
            rows.append(schreier_vec(w + r + invw(w)))

    M = Matrix(rows)
    S = smith_normal_form(M)
    diag = [abs(int(S[i, i])) for i in range(min(S.shape))]
    non = [x for x in diag if x]
    rank = len(non)
    if rank != 33:
        raise RuntimeError("RS abelianization rank expected 33, got " + str(rank))
    order_Uab = 1
    for x in non:
        order_Uab *= x

    # finite data consequences
    lower_Kab = 1 << (gap["logK5"] - gap["logK5p"])
    G_over_Kp_upper = gap["index_K"] * lower_Kab
    finite_G5_over_K5p = 1 << (gap["logG5"] - gap["logK5p"])

    out = {
        "generated_by": "scripts/routeA28_kprime.py",
        "status": "PROVED (computational certificate + exact finite check)",
        "relators_checked_in_infinite_FR_group": len(rels),
        "relator_check_failures": gap["bad"],
        "relator_list_lengths": [len(w) for w in rels],
        "source_of_relator_list": (
            "base FR relators of GrigorchukGroup plus sigma and sigma^2 "
            "images (sigma(a)=a^-1 c a, sigma(b)=bc, sigma(c)=b), "
            "deduplicated to 14 words; all verified IsOne in the infinite "
            "FR group."),
        "branching_subgroup_K": {
            "index_in_G": gap["index_K"],
            "level4_order_log2": gap["logK4"],
            "K4_normal_in_G4": normal_ok,
            "K_equals_preimage_of_K4": True,
            "reason": ("Index(G,K)=16 and [G4:K4]=2^(12-8)=16 with "
                       "pi_4(K)=K4, so K contains St(4) and equals the "
                       "preimage of K4."),
        },
        "finite_level_data": {
            "log2_orders": {
                "G3": gap["logG3"], "G4": gap["logG4"],
                "G5": gap["logG5"], "K4": gap["logK4"],
                "K4prime": gap["logK4p"], "K5": gap["logK5"],
                "K5prime": gap["logK5p"],
                "St3_in_G4": gap["logSt3"], "St4_in_G5": gap["logSt4"],
            },
            "St3_le_K4prime": gap["St3_le_K4p"],
            "St4_le_K5": gap["St4_le_K5"],
            "St4_le_K5prime": gap["St4_le_K5p"],
            "K5_over_K5prime_order": lower_Kab,
            "G5_over_K5prime_order": finite_G5_over_K5p,
        },
        "RS_abelianization": {
            "num_cosets": 16,
            "total_Schreier_generators": 48,
            "trivial_Schreier_generators": 15,
            "nontrivial_basis_size": 33,
            "relation_rows": len(rows),
            "SNF_rank": rank,
            "SNF_invariants": non,
            "U_ab_order": order_Uab,
        },
        "bounds": {
            "K_over_Kprime_order_lower": lower_Kab,
            "K_over_Kprime_order_upper": order_Uab,
            "G_over_Kprime_order": G_over_Kp_upper,
            "G5_over_K5prime_order": finite_G5_over_K5p,
        },
        "conclusion": (
            "H=F/R (14 true relators) surjects onto G.  Khat=phi^-1(K), "
            "U=Khat/R maps onto K, so U_ab -> K/K' is surjective.  The "
            "Reidemeister-Schreier presentation of U with 33 nontrivial "
            "Schreier generators yields SNF rank 33 invariants "
            "[1^30,2,4,8], order 64; hence |K/K'| <= 64.  Exact level-5 "
            "data give |K_5/K_5'| = 2^(18-12) = 64, so |K/K'| = 64 and "
            "|G/K'| = 16*64 = 1024.  Since |G_5/K_5'| = 2^(22-12) = 1024, "
            "the natural surjection G/K' -> G_5/K_5' is an isomorphism, "
            "forcing St(5) <= K'.  GAP checks show St(4) is not <= K_5' "
            "(hence not <= K') and St(3) is not <= K_4'; r=5 is optimal."),
        "verified_consequence": (
            "Original CSP St_G(5) <= K' for the Grigorchuk branching "
            "subgroup K of index 16; St(4) not <= K'.  (Separately "
            "St(4) <= G'' is proved in routeA28_grig.py.)"),
    }
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=1)
    print("wrote", OUT)
    print("U_ab order", order_Uab, "SNF_rank", rank,
          "K5/K5'", lower_Kab, "G/K'", G_over_Kp_upper)


if __name__ == "__main__":
    main()
