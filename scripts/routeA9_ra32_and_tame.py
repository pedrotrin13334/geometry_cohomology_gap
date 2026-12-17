#!/usr/bin/env python3
"""Route A9: RA32/RA33 branch mechanism and tame a2t tower classification.

Light, single-threaded computations only:
  - exact finite-state word identity checker (finite section-word BFS)
    for the 2-state ternary automaton a2t_0a03c6c6c6, certifying
    x^3=1, [z,w]=1 and the four conjugation identities that make
    St(1)=<z,w> abelian (infinite group solvable of derived length 3);
  - exact element orders on finite levels for a2t_0a03 and
    a2t_a15d2e5ada (pure Python permutations, degree <= 3^8);
  - recorded exact finite-level derived series for a2t_a15d2e5ada
    through level 8 (levels 1-7 from Route A8/Route D3; level 8 from
    one strict short-timeout GAP run) and delta(k) tables;
  - RA33/R32 hypothesis status for the named branch families and
    delta subsequence/all-k rate check.
Writes output/routeA9_ra32_and_tame.json.
"""
import json
import math
import os
from collections import Counter, deque

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA9_ra32_and_tame.json")


# ----------------------------------------------------- generic permutation
def parse_cycle3(s):
    s = s.strip()
    if s in ("()", ""):
        return (0, 1, 2)
    cyc = [int(x) - 1 for x in s.strip("()").split(",")]
    p = list(range(3))
    for i in range(len(cyc)):
        p[cyc[i]] = cyc[(i + 1) % len(cyc)]
    return tuple(p)


def load_recs(path, name):
    d = json.load(open(os.path.join(ROOT, path)))
    rep = d["representatives"][name]
    sigs = [parse_cycle3(o) for o in rep["outs"]]
    recs = []
    for s in range(len(rep["outs"])):
        secs = []
        for a in range(3):
            t = rep["trans"][s][a]
            secs.append(-1 if t == 0 else t - 1)
        recs.append((sigs[s], tuple(secs)))
    return recs


def level_perm(recs, s, lev, cache):
    key = (s, lev)
    if key in cache:
        return cache[key]
    if lev == 0:
        res = (0,)
    else:
        sig, secs = recs[s]
        M = 3 ** (lev - 1)
        subs = [level_perm(recs, t, lev - 1, cache) if t >= 0
                else tuple(range(M)) for t in secs]
        out = [0] * (3 * M)
        for a in range(3):
            b = sig[a]
            sp = subs[a]
            for w in range(M):
                out[a * M + w] = b * M + sp[w]
        res = tuple(out)
    cache[key] = res
    return res


def comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def perm_order(p):
    N = len(p)
    seen = [False] * N
    order = 1
    counts = Counter()
    for i in range(N):
        if not seen[i]:
            j = i
            c = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                c += 1
            counts[c] += 1
            order = math.lcm(order, c)
    return order, dict(counts)


# ------------------------------------------- finite-state word certificate
def invp(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


class SectionWordTool:
    """Exact section-word recursion for a Mealy automaton with d=3.

    A word is a tuple of (state_index, exponent +1/-1).  Identity is
    decided by BFS: an element is the identity iff every section state
    reached has trivial root permutation.  The reachable set is finite
    for a finite-state group and bounded word length; a cap guards
    against runaway inputs.
    """

    def __init__(self, sig, secs, D=3):
        self.sig = sig
        self.secs = secs
        self.D = D
        self.sinv = [invp(p) for p in sig]

    def root_single(self, l):
        s, e = l
        return self.sig[s] if e == 1 else self.sinv[s]

    def sec_single(self, l, a):
        s, e = l
        if e == 1:
            t = self.secs[s][a]
            return [] if t == -1 else [(t, 1)]
        b = self.sinv[s][a]
        t = self.secs[s][b]
        return [] if t == -1 else [(t, -1)]

    @staticmethod
    def reduce_word(w):
        st = []
        for l in w:
            if st and st[-1][0] == l[0] and st[-1][1] == -l[1]:
                st.pop()
            else:
                st.append(l)
        return tuple(st)

    def sections_word(self, w):
        D = self.D
        root = tuple(range(D))
        sec = [[] for _ in range(D)]
        for l in w:
            rl = self.root_single(l)
            root = tuple(root[rl[i]] for i in range(D))
            newsec = [None] * D
            for a in range(D):
                sa = rl[a]
                newsec[a] = sec[sa] + self.sec_single(l, a)
            sec = newsec
        return root, [self.reduce_word(tuple(s)) for s in sec]

    def is_identity(self, w, cap=200000):
        w = self.reduce_word(tuple(w))
        ident = tuple(range(self.D))
        seen = {w}
        q = deque([w])
        while q:
            x = q.popleft()
            root, secs = self.sections_word(x)
            if root != ident:
                return {"identity": False, "reachable_section_words": len(seen),
                        "witness_root_perm": list(root),
                        "witness_word": list(x)}
            for sx in secs:
                if sx not in seen:
                    seen.add(sx)
                    q.append(sx)
                    if len(seen) > cap:
                        return {"identity": None,
                                "reachable_section_words": len(seen),
                                "reason": "cap exceeded"}
        return {"identity": True, "reachable_section_words": len(seen)}


def fmtd(w):
    return "".join(("x" if s == 0 else "y") +
                   ("" if e == 1 else "^-1") for s, e in w) or "1"


# --------------------------------------------------------- exact tables
A2T_0A03_DERIVED = {
    "levels": list(range(1, 8)),
    "ell": [2, 3, 3, 3, 3, 3, 3],
    "orders": [6, 24, 96, 384, 1536, 6144, 24576],
    "derived_sizes": [
        [6, 3, 1], [24, 12, 4, 1], [96, 48, 16, 1], [384, 192, 64, 1],
        [1536, 768, 256, 1], [6144, 3072, 1024, 1],
        [24576, 12288, 4096, 1],
    ],
    "provenance": ("GAP permutation groups, exact through level 7 "
                   "(Route A8 + Route A9); proof below gives ell_n=3 for "
                   "all n>=2 in the infinite group"),
}

A2T_A15_DERIVED = {
    "levels": list(range(1, 9)),
    "ell": [2, 3, 3, 4, 4, 4, 4, 5],
    "orders": [6, 48, 192, 1536, 12288, 98304, 786432, 6291456],
    "derived_sizes": [
        [6, 3, 1],
        [48, 12, 4, 1],
        [192, 48, 16, 1],
        [1536, 384, 128, 2, 1],
        [12288, 3072, 1024, 16, 1],
        [98304, 24576, 8192, 128, 1],
        [786432, 196608, 65536, 1024, 1],
        [6291456, 1572864, 524288, 8192, 4, 1],
    ],
    "provenance": ("levels 1-7 exact GAP runs (Route A8/D3); level 8 "
                   "exact GAP run 2026-12-17 (order 6291456, ell 5, "
                   "derived sizes [6291456,1572864,524288,8192,4,1])"),
}


def delta_table(levels, ell):
    out = {}
    maxe = max(ell)
    for k in range(1, maxe + 1):
        hit = None
        for n, e in zip(levels, ell):
            if e > k:
                hit = n
                break
        if hit is not None:
            out[str(k)] = hit
    return out


def main():
    res = {"generated_by": "scripts/routeA9_ra32_and_tame.py"}

    # --- a2t_0a03 exact identities (infinite group proof certificate)
    recs = load_recs("results/atlas/automata2t_sweep.json",
                     "a2t_0a03c6c6c6")
    sig = [r[0] for r in recs]
    secs = [r[1] for r in recs]
    tool = SectionWordTool(sig, secs)
    X = ((0, 1),)
    Y = ((1, 1),)
    XI = ((0, -1),)
    YI = ((1, -1),)
    Z = Y + Y
    W = X + Y + X + Y

    def neg(w):
        return tuple((s, -e) for s, e in reversed(w))

    def cat(*ws):
        out = []
        for w in ws:
            out.extend(w)
        return tuple(out)

    ZI, WI = neg(Z), neg(W)
    id_tests = {
        "x^3=1": cat(X, X, X),
        "[z,w]=1": cat(Z, W, ZI, WI),
        "x w x^-1 = z^-1": cat(X, W, XI, Z),
        "x z x^-1 = z^-1 w": cat(X, Z, XI, WI, Z),
        "y w y^-1 = z w^-1": cat(Y, W, YI, W, ZI),
        "y z y^-1 = z": cat(Y, Z, YI, ZI),
        "x x^-1 = 1": cat(X, XI),
        "y y^-1 = 1": cat(Y, YI),
    }
    cert = {"signature_permutations": [list(p) for p in sig],
            "section_tables": [list(s) for s in secs],
            "tests": {}}
    for name, w in id_tests.items():
        cert["tests"][name] = tool.is_identity(w)
    cert["all_identities_verified"] = all(
        v.get("identity") is True for v in cert["tests"].values())
    cert["interpretation"] = (
        "z=y^2, w=(xy)^2; x^3=1 and [z,w]=1 make N=<z,w> abelian; "
        "the four conjugation identities (including y z y^-1=z) normalize N "
        "by x and y; quotient G/N is a quotient of S3 and N<=St(1), while "
        "root action gives |G/St(1)|=6, hence N=St(1) and G is solvable "
        "with ell(G)<=3; level2 quotient ell=3 gives ell(G)=3.")
    res["a2t_0a03_identity_certificate"] = cert

    # --- element orders from exact permutations, levels 1..8
    order_data = {}
    for name, path in [("a2t_0a03c6c6c6",
                        "results/atlas/automata2t_sweep.json"),
                       ("a2t_a15d2e5ada",
                        "results/atlas/automata2t_sweep.json")]:
        recs = load_recs(path, name)
        rows = []
        for n in range(1, 9):
            cache = {}
            xp = level_perm(recs, 0, n, cache)
            yp = level_perm(recs, 1, n, cache)
            y2 = comp(yp, yp)
            x3 = comp(comp(xp, xp), xp)
            oy, _ = perm_order(yp)
            oy2, _ = perm_order(y2)
            ox3, _ = perm_order(x3)
            rows.append({"n": n, "degree": 3 ** n,
                         "ord_y": oy, "ord_y2": oy2, "ord_x3": ox3})
        order_data[name] = rows
    res["finite_level_element_orders"] = order_data

    # verify recurrence predictions for a2t_0a03 z order 2^{n-1}
    z_rows = order_data["a2t_0a03c6c6c6"]
    res["a2t_0a03_z_order_check"] = {
        "observed": [r["ord_y2"] for r in z_rows],
        "predicted_2_pow_n_minus_1": [2 ** (r["n"] - 1) for r in z_rows],
        "matches": all(r["ord_y2"] == 2 ** (r["n"] - 1) for r in z_rows),
    }
    y_rows = order_data["a2t_a15d2e5ada"]
    res["a2t_a15_order_pattern_check"] = {
        "ord_y_observed": [r["ord_y"] for r in y_rows],
        "predicted_2_pow_n": [2 ** r["n"] for r in y_rows],
        "matches": all(r["ord_y"] == 2 ** r["n"] for r in y_rows),
        "ord_x3_observed": [r["ord_x3"] for r in y_rows],
    }

    # --- exact derived tables and delta
    res["a2t_0a03_derived_table"] = {
        **A2T_0A03_DERIVED,
        "delta_observed": delta_table(A2T_0A03_DERIVED["levels"],
                                      A2T_0A03_DERIVED["ell"]),
        "delta_all_n_from_proof": {"1": 1, "2": 2,
                                   "k>=3": "not attained (ell_n=3)"},
    }
    res["a2t_a15_derived_table"] = {
        **A2T_A15_DERIVED,
        "delta_observed": delta_table(A2T_A15_DERIVED["levels"],
                                      A2T_A15_DERIVED["ell"]),
        "ell_pattern_check_2_plus_floor_log2_n": all(
            e == 2 + int(math.floor(math.log2(n)))
            for n, e in zip(A2T_A15_DERIVED["levels"],
                            A2T_A15_DERIVED["ell"])),
        "order_formula_3_times_2_pow_3n_minus_3_for_n_ge_3": all(
            o == 3 * 2 ** (3 * n - 3)
            for n, o in zip(A2T_A15_DERIVED["levels"],
                            A2T_A15_DERIVED["orders"]) if n >= 3),
        "derived_layer_2_exponents": [
            {"n": n, "exponent": int(math.log2(ds[2])) if ds[2] > 0 else 0}
            for n, ds in zip(A2T_A15_DERIVED["levels"],
                             A2T_A15_DERIVED["derived_sizes"])
            if len(ds) > 2],
    }

    # --- RA33/R32 named branch hypothesis status
    res["RA32_RA33_status"] = [
        {"group": "grigorchuk",
         "regular_branch_K": "K=< (ab)^2>^G, index 16 (literature/atlas)",
         "K_prime_nontrivial": "yes, K_4' order 16 in G_4",
         "just_infinite": "yes (literature)",
         "RA33_needed_hypothesis": "St(r)<=K' for some r (CSP/density)",
         "status": "PROVED UNDER HYPOTHESES (congruence density)"},
        {"group": "gs3",
         "regular_branch_K": "G' (index 9)",
         "K_prime_nontrivial": "yes, G_3'' order 3",
         "just_infinite": "yes (literature)",
         "RA33_needed_hypothesis": "St(r)<=G'' for some r (CSP/density)",
         "status": "PROVED UNDER HYPOTHESES"},
        {"group": "fabrykowski_gupta",
         "regular_branch_K": "[G,G]",
         "K_prime_nontrivial": "yes, G_3'' order 81",
         "just_infinite": "yes (literature)",
         "RA33_needed_hypothesis": "St(r)<=G'' for some r (CSP/density)",
         "status": "PROVED UNDER HYPOTHESES"},
        {"group": "hanoi3",
         "regular_branch_K": "regular branch (K not stored in atlas/ledger)",
         "K_prime_nontrivial": "unknown K; G_2 derived series [648,324,108,27,1]",
         "just_infinite": "no; maps onto D_infinity",
         "RA33_needed_hypothesis": "identify K and prove K' congruence-dense",
         "status": "GOAL / exact obstruction: K unidentified, not just infinite"},
        {"group": "basilica",
         "regular_branch_K": "weakly regular branch over B' only",
         "K_prime_nontrivial": "B'/B'' not finite-index; B/B'~Z^2",
         "just_infinite": "no",
         "RA33_needed_hypothesis": "H1 G'>=St(m0) impossible (G/G' infinite)",
         "status": "RA32 H1 OBSTRUCTED; needs different weak-branch recurrence"},
    ]

    # --- subsequence vs all-k and rate data
    def delta_ratios(delta):
        ks = sorted(int(x) for x in delta if str(x).isdigit())
        out = []
        for a, b in zip(ks, ks[1:]):
            if a in delta and b in delta and delta[str(a)] > 0 \
                    and delta[str(b)] > 0:
                out.append({"k": a, "k_next": b,
                            "ratio_delta": delta[str(b)] / delta[str(a)]})
        return out

    res["delta_rate_and_gap_checks"] = {
        "grigorchuk_delta": {"1": 2, "2": 3, "3": 5, "4": 7},
        "basilica_delta": {"1": 2, "2": 4, "3": 5, "4": 7, "5": 8},
        "gs3_delta": {"1": 2, "2": 3, "3": 4},
        "a2t_0a03_delta": {"1": 1, "2": 2},
        "a2t_a15_delta": delta_table(A2T_A15_DERIVED["levels"],
                                      A2T_A15_DERIVED["ell"]),
        "bellaterra_observed_delta_through_15": {"1": 2, "2": 5, "3": 10,
                                                 "4": ">=16"},
        "ratio_lemma": ("if delta(k_j)<=C k_j^2 on a subsequence with "
                        "bounded k_{j+1}/k_j and delta nondecreasing, then "
                        "delta(k)<=C' k^2 for all large k; without gap "
                        "ratio control the subsequence bound does not give "
                        "the all-k bound. Subsequence is enough for the "
                        "Route A RA5 contradiction at the levels n_j."),
    }

    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", OUT)
    print("identity all verified:", cert["all_identities_verified"])
    print("a2t_0a03 z orders:", res["a2t_0a03_z_order_check"]["observed"])
    print("a2t_a15 ell:", A2T_A15_DERIVED["ell"],
          "delta:", res["a2t_a15_derived_table"]["delta_observed"],
          "pattern:", res["a2t_a15_derived_table"][
              "ell_pattern_check_2_plus_floor_log2_n"])


if __name__ == "__main__":
    main()
