#!/usr/bin/env python3
"""Route A10: tame tower classification and branch recurrence obstructions.

Light, single-threaded:
  - atlas survey of slow-order automata2t/3t/3/4b records with derived2>1;
  - recorded tiny exact derived lengths for selected slow-order records;
  - a2t_a15 return-word sequence (2-cycle return products of y) through
    length 128, verifying the alternating transposition root permutations
    and documenting the infinite-order obstruction;
  - a2t_a15 exact derived-length pattern table through n=8 (from Route A9)
    and delta 1,2,4,8;
  - RA34 infinite-abelianization obstruction: if [G:G']=infinity then no
    subgroup of G' contains any finite-index level stabilizer; applies to
    Basilica (B/B'~Z^2) and isolates the weak-branch obstruction.
Writes output/routeA10_tame_and_branch.json.
"""
import json
import os
import sqlite3

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeA10_tame_and_branch.json")


def parse_cycle3(s):
    s = s.strip()
    if s in ("()", ""):
        return (0, 1, 2)
    cyc = [int(x) - 1 for x in s.strip("()").split(",")]
    p = list(range(3))
    for i in range(len(cyc)):
        p[cyc[i]] = cyc[(i + 1) % len(cyc)]
    return tuple(p)


def load_recs(path, name, D=3):
    d = json.load(open(os.path.join(ROOT, path)))
    rep = d["representatives"][name]
    def parse(s):
        s = s.strip()
        if s in ("()", ""):
            return tuple(range(D))
        cyc = [int(x) - 1 for x in s.strip("()").split(",")]
        p = list(range(D))
        for i in range(len(cyc)):
            p[cyc[i]] = cyc[(i + 1) % len(cyc)]
        return tuple(p)
    sigs = [parse(o) for o in rep["outs"]]
    recs = []
    for s in range(len(rep["outs"])):
        secs = []
        for a in range(D):
            t = rep["trans"][s][a]
            secs.append(-1 if t == 0 else t - 1)
        recs.append((sigs[s], tuple(secs)))
    return recs


def invp(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


class WordTool:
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
    def red(w):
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
            new = [None] * D
            for a in range(D):
                sa = rl[a]
                new[a] = sec[sa] + self.sec_single(l, a)
            sec = new
        return root, [self.red(tuple(s)) for s in sec]


def fmt(w):
    return "".join(("x" if s == 0 else "y") +
                   ("" if e == 1 else "^-1") for s, e in w) or "1"


def root_perm_of_word(w, sig):
    D = len(sig[0])
    root = tuple(range(D))
    for l in w:
        p = sig[l[0]] if l[1] == 1 else invp(sig[l[0]])
        root = tuple(root[p[i]] for i in range(D))
    return root


def return_word_sequence(tool, sig, start, steps=7):
    """Follow the length-2-cycle return product of words."""
    w = start
    rows = []
    for k in range(steps):
        root, secs = tool.sections_word(w)
        # find a 2-cycle
        seen = [False] * tool.D
        cyc = None
        for i in range(tool.D):
            if not seen[i]:
                cc = []
                j = i
                while not seen[j]:
                    seen[j] = True
                    cc.append(j)
                    j = root[j]
                if len(cc) == 2:
                    cyc = cc
        if cyc is None:
            rows.append({"k": k, "length": len(w), "root": list(root),
                         "two_cycle": None, "next_length": None})
            break
        w2 = w + w
        _, secs2 = tool.sections_word(w2)
        nw = secs2[cyc[0]]
        rows.append({
            "k": k, "length": len(w), "root": list(root),
            "root_is_transposition": root != tuple(range(tool.D)) and
            sorted(root) == list(range(tool.D)) and
            sum(1 for i in range(tool.D) if root[i] != i) == 2,
            "two_cycle": cyc, "next_length": len(nw),
            "next_root": list(root_perm_of_word(nw, sig)),
            "word_prefix": fmt(w)[:40],
        })
        w = nw
    return rows


def atlas_survey():
    db = os.path.join(ROOT, "results", "atlas", "atlas.sqlite")
    con = sqlite3.connect("file:" + db + "?mode=ro", uri=True)
    cur = con.cursor()
    rows = []
    for fam in ("automata2t", "automata3t", "automata3", "automata4b"):
        plist = cur.execute(
            "select id,name from presentation where family=?", (fam,)).fetchall()
        for pid, name in plist:
            lv = cur.execute(
                "select n,order_text,order_bits,derived2,abelian_order,status "
                "from level where presentation_id=? order by n",
                (pid,)).fetchall()
            if not lv:
                continue
            pts = [(r[0], r[2]) for r in lv if r[2] is not None]
            slope = None
            if len(pts) >= 2:
                (n1, b1), (n2, b2) = pts[-2], pts[-1]
                if n2 > n1:
                    slope = (b2 - b1) / (n2 - n1)
            maxd2 = max([int(r[3]) for r in lv
                         if r[3] not in (None, "")], default=1)
            g = cur.execute(
                "select finite,heuristic_label from growth "
                "where presentation_id=?", (pid,)).fetchone()
            rows.append({
                "family": fam, "name": name,
                "levels": [r[0] for r in lv],
                "order_bits": [r[2] for r in lv],
                "derived2": [r[3] for r in lv],
                "statuses": [r[5] for r in lv],
                "max_derived2": maxd2,
                "last_slope": slope,
                "finite": None if not g else g[0],
                "growth_label": None if not g else g[1],
            })
    con.close()
    linear = [r for r in rows
              if r["last_slope"] is not None and r["last_slope"] <= 8
              and len(r["levels"]) >= 2 and r["max_derived2"] > 1]
    return {
        "total_automata_records": len(rows),
        "slow_order_derived2_gt1": len(linear),
        "slow_order_records": sorted(
            linear, key=lambda x: (x["family"], x["last_slope"], x["name"])),
    }


# Selected exact tiny derived lengths computed in Route A10 GAP runs.
SELECTED_TINY = {
    "a3_cafed8347d": {
        "family": "automata3 (binary 3-state)", "levels": [1, 2, 3, 4],
        "orders": [2, 8, 64, 128], "ell": [1, 2, 2, 3],
        "derived_sizes": [[2, 1], [8, 2, 1], [64, 8, 1],
                          [128, 16, 2, 1]],
        "pattern_1_plus_floor_log2_n": True,
    },
    "a3_b6433869c4": {
        "family": "automata3 (binary 3-state)", "levels": [1, 2, 3, 4],
        "orders": [2, 8, 32, 256], "ell": [1, 2, 2, 3],
        "derived_sizes": [[2, 1], [8, 2, 1], [32, 4, 1],
                          [256, 32, 2, 1]],
        "pattern_1_plus_floor_log2_n": True,
    },
    "a3_cc0577ec6c": {
        "family": "automata3 (binary 3-state)", "levels": [1, 2, 3, 4],
        "orders": [2, 8, 32, 512], "ell": [1, 2, 2, 3],
        "derived_sizes": [[2, 1], [8, 2, 1], [32, 4, 1],
                          [512, 32, 2, 1]],
        "pattern_1_plus_floor_log2_n": True,
    },
    "a3t_d50e0cd179": {
        "family": "automata3t (ternary 3-state)", "levels": [1, 2, 3],
        "orders": [6, 24, 96], "ell": [2, 3, 3],
        "derived_sizes": [[6, 3, 1], [24, 12, 4, 1], [96, 48, 16, 1]],
    },
    "a3t_22a0fb4116": {
        "family": "automata3t (ternary 3-state)", "levels": [1, 2, 3],
        "orders": [6, 24, 48], "ell": [2, 3, 3],
        "derived_sizes": [[6, 3, 1], [24, 12, 4, 1], [48, 12, 4, 1]],
    },
    "a2t_d9454a4d19": {
        "family": "automata2t (ternary 2-state)", "levels": [1, 2, 3],
        "orders": [6, 54, 486], "ell": [2, 2, 2],
        "derived_sizes": [[6, 3, 1], [54, 9, 1], [486, 27, 1]],
    },
}


def main():
    res = {"generated_by": "scripts/routeA10_tame_and_branch.py"}
    res["atlas_survey"] = atlas_survey()
    res["selected_tiny_derived_tables"] = {
        "provenance": ("tiny GAP permutation-group runs 2026-12-17; "
                       "orders <= 512"),
        "records": SELECTED_TINY,
    }

    # a2t_a15: derived table from A9 and return-word sequence
    a9 = json.load(open(os.path.join(ROOT, "output",
                                     "routeA9_ra32_and_tame.json")))
    res["a2t_a15_derived_table"] = a9["a2t_a15_derived_table"]
    recs = load_recs("results/atlas/automata2t_sweep.json",
                     "a2t_a15d2e5ada", 3)
    sig = [r[0] for r in recs]
    secs = [r[1] for r in recs]
    tool = WordTool(sig, secs, 3)
    start = ((1, 1),)  # y
    seq = return_word_sequence(tool, sig, start, steps=7)
    res["a2t_a15_return_word_sequence"] = {
        "description": ("w_0=y; w_{k+1} is the return product of w_k "
                        "around its transposition root cycle. If every "
                        "w_k has root order 2, then ord_n(y)>=2^n on "
                        "level n (one factor 2 per step); hence showing "
                        "all w_k have nontrivial root permutation proves "
                        "y has infinite order."),
        "rows": seq,
        "all_root_permutations_nontrivial_observed": all(
            r.get("root_is_transposition", False) for r in seq),
        "lengths_double_observed": all(
            r.get("next_length") == 2 * r["length"] for r in seq
            if r.get("next_length") is not None),
    }

    # RA34 infinite-abelianization obstruction
    res["RA34_infinite_abelianization_obstruction"] = {
        "statement": ("PROVED: if [G:G'] is infinite, then no subgroup "
                      "H<=G' contains any finite-index subgroup of G; in "
                      "particular H cannot contain St_G(r) for any r. "
                      "Proof: St_G(r) has finite index; if St_G(r)<=H<=G' "
                      "then [G:H]<=[G:St(r)]<infinity, contradiction."),
        "consequence_RA32": ("H1 St(m0)<=G' already requires finite index; "
                             "RA33's condition St(r)<=K' with K<=G' is "
                             "impossible whenever [G:G']=infinity."),
        "basilica_application": ("B/B' ~ Z^2 is infinite (standard; "
                                 "atlas structural ledger: weakly branch "
                                 "only over B'). Hence no K'<=B'' or any "
                                 "subgroup of B' can contain St_B(r); "
                                 "RA32/RA33 are structurally obstructed, "
                                 "not merely unverified."),
        "grigorchuk_gs3_fg": ("[G:G'] is finite (order 8 for Grigorchuk, "
                              "9 for GS3, 9 for FG from level data/"
                              "literature), so this obstruction does not "
                              "apply; their remaining hypothesis is CSP / "
                              "explicit St(r)<=K' containment."),
    }
    res["CSP_status_after_A10"] = {
        "grigorchuk": "K' finite index (just infinite); St(r)<=K' remains CSP/open, explicit r unknown",
        "gs3": "G'' finite index (just infinite); St(r)<=G'' remains CSP/open",
        "fabrykowski_gupta": "G'' finite index (just infinite); St(r)<=G'' remains CSP/open",
        "hanoi3": "K not identified; G not just infinite (maps to D_inf); open",
        "basilica": "obstructed by RA34 since [B:B']=infinity; needs genuine weak-branch recurrence",
    }

    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    print("wrote", OUT)
    print("slow-order derived2>1 records:",
          res["atlas_survey"]["slow_order_derived2_gt1"])
    print("a2t_a15 return root all nontrivial:",
          res["a2t_a15_return_word_sequence"][
              "all_root_permutations_nontrivial_observed"],
          "lengths double:",
          res["a2t_a15_return_word_sequence"]["lengths_double_observed"])


if __name__ == "__main__":
    main()
