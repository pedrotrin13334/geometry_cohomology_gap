#!/usr/bin/env python3
"""Route B21 exact D4 surjectivity test via coboundary obstruction in A8.

Extracts stored GeneratorsOfGroup(Centralizer(W3,x)) from a bounded GAP query,
embeds each into W4 as base-identity lift, computes t = h^-1 c(h)^-1 h, and
tests t in im(s -> s X s^-1 X^-1) cycle-by-cycle in A8.

Writes output/routeB21_lift_D4.json. Single-threaded, bounded GAP timeout.
"""
from __future__ import annotations
import json
import re
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from routeB3_target_radii import build_gens


def compose(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def perminv(a):
    r = [0] * len(a)
    for i, v in enumerate(a):
        r[v] = i
    return tuple(r)


def cycles_of(p):
    n = len(p)
    seen = [False] * n
    out = []
    for i in range(n):
        if not seen[i]:
            cyc = []
            j = i
            while not seen[j]:
                seen[j] = True
                cyc.append(j)
                j = p[j]
            out.append(cyc)
    return out


def main():
    t0 = time.time()
    # 1. GAP query for cached centralizer generators of W3.
    D3 = 3
    ms3 = {d: d + 4 for d in range(1, D3 + 1)}
    gx3, gy3 = build_gens(D3, ms3)

    def gl(p):
        return "PermList([" + ",".join(str(int(x) + 1) for x in p) + "])"

    script = "\n".join([
        "SizeScreen([1000000,24]);;",
        "x:=" + gl(gx3) + ";;",
        "y:=" + gl(gy3) + ";;",
        "G:=Group(x,y);;",
        "C:=Centralizer(G,x);;",
        "ugs:=GeneratorsOfGroup(C);;",
        'Print("NUG=",Length(ugs),"\\n");',
        'for i in [1..Length(ugs)] do Print("UG",i,"=",ListPerm(ugs[i],210),"\\n"); od;',
        "QUIT;",
    ])
    proc = subprocess.run(["gap", "-q"], input=script, text=True,
                          capture_output=True, timeout=40)
    gaps = []
    nug = None
    for m in re.finditer(r"NUG=(\d+)", proc.stdout):
        nug = int(m.group(1))
    for m in re.finditer(r"UG(\d+)=\[(.*?)\]", proc.stdout, re.S):
        idx = int(m.group(1))
        body = m.group(2).replace("\n", " ").strip()
        nums = []
        for tok in body.split(","):
            tok = tok.strip()
            if not tok:
                continue
            if ".." in tok:
                a, b = [int(x.strip()) for x in tok.split("..")]
                nums.extend(range(a, b + 1))
            else:
                nums.append(int(tok))
        gaps.append((idx, tuple(n - 1 for n in nums)))
    gaps.sort()
    gens3 = [p for _, p in gaps]
    assert len(gens3) == nug, (len(gens3), nug)
    lens = Counter(len(p) for p in gens3)
    if any(len(p) != 210 for p in gens3):
        bad_i = next(i for i, p in enumerate(gens3) if len(p) != 210)
        mm = re.search(rf"UG{bad_i+1}=\[(.*?)\]", proc.stdout, re.S)
        body = mm.group(1) if mm else "NO MATCH"
        rng = [tok for tok in body.split(",") if ".." in tok]
        raise AssertionError(("bad perm lengths", lens,
                              "index", bad_i + 1,
                              "range_tokens", rng[:20],
                              "body_len", len(body)))
    assert all(len(p) == 210 for p in gens3)

    # 2. Build W4 X permutation (1680 points; blocks of size8).
    D4 = 4
    ms4 = {d: d + 4 for d in range(1, D4 + 1)}
    gx4, gy4 = build_gens(D4, ms4)
    X4 = np.array(gx4, dtype=np.uint32)
    X4i = np.argsort(X4).astype(np.uint32)
    Nblock = 210
    m = 8
    N4 = 1680

    def lift_base_identity(q):
        arr = np.empty(N4, dtype=np.uint32)
        for u in range(Nblock):
            qu = q[u]
            arr[u * m:(u + 1) * m] = qu * m + np.arange(m, dtype=np.uint32)
        return arr

    def block_sections(p):
        # p is base element (top identity): return list of local permutations
        secs = []
        for u in range(Nblock):
            block = p[u * m:(u + 1) * m]
            if any(int(v) // m != u for v in block):
                return None
            secs.append(tuple(int(v) - u * m for v in block))
        return secs

    # Precompute fix of X cycle structure: top q=X3 perm on 210 blocks.
    qX = tuple(int(v) for v in np.array(gx3, dtype=np.uint32))
    qXcycles = cycles_of(qX)
    # Local section f_u of X4 at block u relative to top qX.
    Xsec = []
    for u in range(Nblock):
        tb = qX[u]
        sec = tuple(int(X4[u * m + r]) - tb * m for r in range(m))
        assert all(0 <= x < m for x in sec)
        Xsec.append(sec)
    # base block containing nontrivial a8
    nz = [u for u, s in enumerate(Xsec) if s != tuple(range(m))]
    assert nz == [0], nz
    a8 = Xsec[0]

    # Precompute twisted base-cycle image solve map for F=a8 (or conjugate later).
    # Equation T = s F s^-1 F^-1 for s in A8. Precompute set of such T.
    A8 = []
    from itertools import permutations
    # Instead of all 8! filter even; use parity.
    def parity(p):
        inv = 0
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                if p[i] > p[j]:
                    inv ^= 1
        return inv
    for p in permutations(range(8)):
        if parity(p) == 0:
            A8.append(tuple(p))
    F = a8
    Fi = perminv(F)
    twisted_image = set()
    for s in A8:
        # [s,F] = s F s^-1 F^-1 in our composition convention
        val = compose(compose(compose(s, F), perminv(s)), Fi)
        twisted_image.add(val)

    # 3. Test each GAP generator lift.
    def test_t_in_image(tsec):
        # Cycle-by-cycle recurrence s_{next} = t_{next} f_v s_v f_v^{-1}.
        # For nonbase cycles (all f=id), consistency needs product t along cycle = id.
        # For base cycle containing block0, solve T = s F s^-1 F^-1.
        bad_cycles = 0
        for cyc in qXcycles:
            if 0 not in cyc:
                # recurrence s_next = t_next s; start id; product t along cycle
                prod = tuple(range(m))
                # Use cycle order from cycles_of(q): cyc[i+1]=q(cyc[i]).
                # Equation at u=cyc[i+1] with v=cyc[i]: t_u=s_u s_v^-1.
                # Iterate i=0..L-2 to get s at cyc[i]; final edge back.
                # Product condition: t_{v0}? Let's solve all s directly with s_v0=id.
                # For edge v=cyc[i] -> u=cyc[i+1], s_u = t_u s_v.
                s_val = {cyc[0]: tuple(range(m))}
                for i in range(len(cyc) - 1):
                    v = cyc[i]
                    u = cyc[i + 1]
                    s_val[u] = compose(tsec[u], s_val[v])
                # final edge v=last -> u=first requires s_first = t_first s_last
                rhs = compose(tsec[cyc[0]], s_val[cyc[-1]])
                if rhs != tuple(range(m)):
                    bad_cycles += 1
            else:
                # Base cycle contains block0 with one f nonzero (at block0).
                # Solve recurrence from cyc0 arbitrary; final equation yields
                # T = s F s^-1 F^-1 where T computed from t and F.
                # Derive by iterating recurrence symbolically affine s -> L s R.
                # Track map s_i = L_i * s_0 * R_i using group comp.
                L = tuple(range(m))
                R = tuple(range(m))
                # Let s0 symbol; start L=id,R=id.
                # For each edge v=cyc[i] -> u=cyc[(i+1)%L]:
                # s_u = t_u f_v s_v f_v^{-1}.
                # update L <- t_u f_v L ; R <- R f_v^{-1}
                # perform edges except last to get s_last, then final closure.
                sL = tuple(range(m))
                sR = tuple(range(m))
                Lcyc = len(cyc)
                for i in range(Lcyc):
                    v = cyc[i]
                    u = cyc[(i + 1) % Lcyc]
                    fv = Xsec[v]
                    fvi = perminv(fv)
                    # s_u = t_u * fv * (sL sR) * fvi
                    sL = compose(compose(tsec[u], fv), sL)
                    sR = compose(sR, fvi)
                # closure requires s0 = sL s0 sR for all? At i=L-1 u=cyc[0]=v0.
                # So sL s0 sR = s0  =>  sL = s0 sR^-1 s0^-1? Let's rearrange:
                # sL * s0 * sR = s0 => sL = s0 * sR^-1 * s0^-1.
                # This is conjugacy of sR^-1 to sL, check via s0 also appears RHS.
                # Easier brute solve s0 in A8.
                found = False
                sRi = perminv(sR)
                for s0 in A8:
                    lhs = compose(compose(sL, s0), sR)
                    if lhs == s0:
                        found = True
                        break
                if not found:
                    bad_cycles += 1
        return bad_cycles == 0

    results = []
    pass_count = 0
    fail_examples = []
    for gi, q in enumerate(gens3):
        h = lift_base_identity(q)
        hi = np.argsort(h).astype(np.uint32)
        # c(h)=h X h^-1 X^-1
        c = h[X4]
        c = c[hi]   # compose(c, h^-1)
        c = c[X4i]
        ci = np.argsort(c).astype(np.uint32)
        # t = h^-1 c^-1 h
        t_arr = hi[ci]
        t_arr = t_arr[h]
        tsec = block_sections(t_arr)
        if tsec is None:
            results.append(dict(index=gi, top_identity=False, pass_=False))
            pass_count += 0
            continue
        ok = test_t_in_image(tsec)
        if ok:
            pass_count += 1
        else:
            if len(fail_examples) < 5:
                fail_examples.append(gi)
        results.append(dict(index=gi, top_identity=True, pass_=ok))
    out = dict(
        source="routeB21_lift_D4",
        D_from=3, D_to=4,
        gap_generator_count=len(gens3),
        pass_count=pass_count,
        fail_count=len(gens3) - pass_count,
        fail_examples=fail_examples,
        surjective_D4=(pass_count == len(gens3)),
        seconds=round(time.time() - t0, 2),
    )
    p = ROOT / "output/routeB21_lift_D4.json"
    p.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
