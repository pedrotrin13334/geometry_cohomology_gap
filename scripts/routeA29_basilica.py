#!/usr/bin/env python3
"""Route A29: Basilica WB-R rate ell_{n+3} >= ell_n + 2.

Light content:
  - exact symbolic verification of the C12 identities;
  - exact GAP derived series of Basilica level quotients B_n for n=1..8
    (degree <=256; level 8 is the new point; single-threaded, nice);
  - check of WB-R on n=1..5 (now including ell_8) and of the observed
    exact formula ell_n = ceil(2n/3) for n<=8 (COMPUTATIONAL only);
  - section projection P_n = pi_0(B_n') derived logs for n=4..7 and the
    exact sufficient reduction:
        if ell(P_n) >= ceil((2n-3)/3) for all n>=4,
        then ell_n = 1 + ell(B_n') >= 1 + ell(P_n) >= ceil(2n/3),
        hence WB-R holds for all n (and the linear formula is exact).
    The lower bound on ell(P_n) is NOT proved; WB-R remains GOAL.

Writes output/routeA29_basilica.json.
"""
import json
import math
import os
import subprocess
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA29_basilica.json")

# Basilica states: 1=a, 2=b, 3=1; section indices 1,2,3 (0-based 0,1,2)
# a=(1,b)sigma, b=(1,a)
RECS = [
    ((1, 0), (2, 1)),  # 0=a: sections (trivial=2, b=1), root swap
    ((0, 1), (2, 0)),  # 1=b: sections (trivial=2, a=0), no root swap
    ((0, 1), (2, 2)),  # 2=trivial
]
NAMES = {1: "a", -1: "A", 2: "b", -2: "B"}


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


def mul(*ws):
    r = []
    for w in ws:
        r.extend(w)
    return red(r)


def wstr(w):
    return "".join(NAMES[l] for l in w) or "1"


def decomp(word):
    def invp2(sig):
        r = [0, 0]
        for i in range(2):
            r[sig[i]] = i
        return tuple(r)

    def letter(l):
        if l > 0:
            sig, secs = RECS[l - 1]
            return sig, tuple(() if s == 2 else (s + 1,) for s in secs)
        sig, secs = RECS[-l - 1]
        invsig = invp2(sig)
        out = []
        for b in range(2):
            a = invsig[b]
            s = secs[a]
            out.append(() if s == 2 else (-(s + 1),))
        return invsig, tuple(out)

    def comp(g, h):
        gr, gs = g
        hr, hs = h
        nr = tuple(gr[hr[i]] for i in range(2))
        secs = tuple(red(gs[hr[i]] + hs[i]) for i in range(2))
        return nr, secs

    if not word:
        return ((0, 1), ((), ()))
    return comp(letter(word[0]), decomp(word[1:]))


def sections_str(w):
    root, ss = decomp(w)
    return {"word": wstr(w), "root_swap": root == (1, 0),
            "sections": [wstr(ss[0]), wstr(ss[1])]}


# ------------------------------------------------ exact finite perms
def level_perm(s, lev, cache):
    key = (s, lev)
    if key in cache:
        return cache[key]
    if s == 2 or lev == 0:
        r = tuple(range(1 << lev))
    else:
        sig, secs = RECS[s]
        M = 1 << (lev - 1)
        subs = [level_perm(t, lev - 1, cache) for t in secs]
        out = [0] * (2 * M)
        for a in range(2):
            b = sig[a]
            sp = subs[a]
            for w in range(M):
                out[a * M + w] = b * M + sp[w]
        r = tuple(out)
    cache[key] = r
    return r


def run_gap(script, timeout=90):
    with tempfile.NamedTemporaryFile("w", suffix=".g", delete=False) as fh:
        fh.write(script)
        path = fh.name
    try:
        proc = subprocess.run(["nice", "-n", "10", "gap", "-q", "-b", path],
                              cwd=ROOT, capture_output=True, text=True,
                              timeout=timeout)
        if proc.returncode != 0:
            raise RuntimeError("GAP failed: " + proc.stderr[-1000:])
        return proc.stdout
    finally:
        os.unlink(path)


GAP_SEC = r'''
secpair := function(p, M)
  local im, q0, q1, i;
  im := ListPerm(p, 2*M); q0 := []; q1 := [];
  for i in [1..M] do Add(q0, im[i]); Add(q1, im[M+i]-M); od;
  return [q0, q1];
end;;
pairperm := function(q0, q1, M)
  local im, i; im := [];
  for i in [1..M] do Add(im, q0[i]); od;
  for i in [1..M] do Add(im, M + q1[i]); od;
  return PermList(im);
end;;
secgroup := function(K, M)
  local kg, hgens, g, sp; kg := GeneratorsOfGroup(K); hgens := [];
  for g in kg do sp := secpair(g, M); Add(hgens, pairperm(sp[1], sp[2], M)); od;
  if Length(hgens)=0 then return Group(()); fi;
  return Group(hgens);
end;;
proj0 := function(K, M)
  local kg, gs, g, sp; kg := GeneratorsOfGroup(K); gs := [];
  for g in kg do sp := secpair(g, M); Add(gs, PermList(sp[1])); od;
  if Length(gs)=0 then return Group(()); fi;
  return Group(gs);
end;;
derived_logs := function(H, maxd)
  local res, k; res := [LogInt(Size(H),2)];
  for k in [1..maxd] do
    H := DerivedSubgroup(H);
    Add(res, LogInt(Size(H),2));
    if Size(H)=1 then break; fi;
  od;
  return res;
end;;
'''


def gap_derived_levels(levels, timeout=90):
    cache = {}
    lines = ["SizeScreen([100000,24]);;"]
    for lev in levels:
        for i, nm in enumerate("AB"):
            p = level_perm(i, lev, cache)
            lines.append(f"{nm}{lev} := PermList({[x + 1 for x in p]});;")
        lines.append(f"G := Group(A{lev},B{lev});;")
        lines.append(f'Print("LEV {lev} ", LogInt(Size(G),2));')
        lines.append("for k in [1..8] do G := DerivedSubgroup(G); "
                     'Print(" ", LogInt(Size(G),2)); od;')
        lines.append('Print("\\n");')
    lines.append("QUIT;")
    out = run_gap("\n".join(lines), timeout=timeout)
    res = {}
    for line in out.splitlines():
        if line.startswith("LEV "):
            parts = line.split()
            lev = int(parts[1])
            logs = [int(x) for x in parts[2:]]
            # logs[0]=log|G|, logs[i]=log|G^(i)|; first zero at i => ell=i
            ell = None
            for i, x in enumerate(logs):
                if x == 0:
                    ell = i
                    break
            res[str(lev)] = {"order_and_derived_logs": logs,
                             "derived_length_ell": ell}
    return res


def gap_projection_levels(levels, timeout=60):
    cache = {}
    lines = ["SizeScreen([100000,24]);;", GAP_SEC]
    for lev in levels:
        for i, nm in enumerate("AB"):
            p = level_perm(i, lev, cache)
            lines.append(f"{nm}{lev} := PermList({[x + 1 for x in p]});;")
        M = 1 << (lev - 1)
        lines.append(f"G := Group(A{lev},B{lev});;")
        lines.append("D := DerivedSubgroup(G);;")
        lines.append(f"P := proj0(D, {M});;")
        lines.append(f'Print("PROJ {lev} ", derived_logs(P,7), "\\n");')
    lines.append("QUIT;")
    out = run_gap("\n".join(lines), timeout=timeout)
    res = {}
    for line in out.splitlines():
        if line.startswith("PROJ "):
            parts = line.split(None, 2)
            lev = int(parts[1])
            arr = [int(x) for x in parts[2].strip().strip("[]").split(",")]
            ell = len(arr) - 1
            for i, x in enumerate(arr):
                if x == 0:
                    ell = i
                    break
            res[str(lev)] = {"projection_derived_logs": arr,
                             "derived_length": ell}
    return res


def main():
    res = {"generated_by": "scripts/routeA29_basilica.py"}

    # ---------------- symbolic C12 identities
    a, b = (1,), (2,)
    c = mul(a, b, invw(a), invw(b))
    d = mul(a, a, b, invw(a), invw(a), invw(b))  # [a^2,b]
    identities = {
        "c=[a,b]": sections_str(c),
        "d=[a^2,b]": sections_str(d),
        "a^-1 d a": sections_str(mul(invw(a), d, a)),
        "a^-1 c a": sections_str(mul(invw(a), c, a)),
        "a^2": sections_str(mul(a, a)),
        "b": sections_str(b),
    }
    assert identities["c=[a,b]"]["sections"] == ["baB", "A"]
    assert identities["d=[a^2,b]"]["sections"] == ["1", "baBA"]
    assert identities["a^-1 d a"]["sections"] == ["baBA", "1"]
    assert identities["a^-1 c a"]["sections"] == ["A", "a"]
    assert identities["a^2"]["sections"] == ["b", "b"]
    assert identities["b"]["sections"] == ["1", "a"]
    res["c12_identities_verified"] = identities

    # ---------------- derived series n=1..8 (level8 ~27s nice)
    der = gap_derived_levels([1, 2, 3, 4, 5, 6, 7, 8], timeout=100)
    ells = {n: der[str(n)]["derived_length_ell"] for n in range(1, 9)}
    formula = {n: int(math.ceil(2 * n / 3)) for n in range(1, 9)}
    wbr_checks = {}
    for n in range(1, 6):
        wbr_checks[f"{n}->{n+3}"] = {
            "ell_n": ells[n], "ell_n3": ells[n + 3],
            "holds": ells[n + 3] >= ells[n] + 2,
        }
    res["derived_series_level_quotients"] = der
    res["ell_n_n1_8"] = ells
    res["observed_formula_ceil_2n_over_3"] = formula
    res["formula_matches_n1_8_computational"] = all(
        ells[n] == formula[n] for n in range(1, 9))
    res["WB_R_checks_n1_5"] = wbr_checks

    # ---------------- projection P_n = pi_0(B_n') for n=4..7
    proj = gap_projection_levels([4, 5, 6, 7], timeout=60)
    proj_obs = {}
    for n in range(4, 8):
        got = proj[str(n)]["derived_length"]
        target = int(math.ceil((2 * n - 3) / 3))
        proj_obs[str(n)] = {
            "derived_length": got,
            "ceil_2n_minus_3_over_3": target,
            "matches": got == target,
        }
    res["projection_P_n_derived_lengths"] = proj
    res["projection_observation"] = proj_obs

    res["reduction"] = {
        "labels": "PROVED implication; lower bound on ell(P_n) is GOAL",
        "statement": (
            "Let P_n = pi_0(B_n') be the first-branch section projection of "
            "the commutator subgroup of B_n. Since G' <= St_G(1), the section "
            "map is a homomorphism on B_n'; P_n is a quotient of B_n', so "
            "ell(B_n') >= ell(P_n). For finite solvable nonabelian B_n "
            "(n>=2), ell_n = ell(B_n') + 1. Therefore proving "
            "ell(P_n) >= ceil((2n-3)/3) for all n>=4 would give "
            "ell_n >= ceil(2n/3) (in fact equality, matching the finite data "
            "n<=8) and hence WB-R ell_{n+3} >= ell_n + 2 for all n. "
            "The bound on ell(P_n) is not proved here."),
        "verified_projection_values_n4_7": proj_obs,
        "WB_R_status": "GOAL (open); finite confirmation n<=8 "
                       "(ell=1,2,2,3,4,4,5,6,8-point gives WB-R n<=5).",
    }

    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
