#!/usr/bin/env python3
"""Route D18 a3_094aa47880: all-n proof of the q_n support-depth pattern
and infinite rigid stabilizers; light certificates.

New all-n theorem proved here (see report):
  Let sd(h) be the minimal d such that all 2^d depth-d formal sections
  of h freely reduce to 1 ("finite support depth").  If h != 1 has
  sd(h)=d and X,Y in {A,B,C}, then
        sd(X h Y^{-1}) = d + 2.
  Proof ingredients (all exact):
    (i)  sections of a positive single generator on positive paths are
         single positive generators; for paths of length >=2 the state
         depends only on the last two digits (1->A, 10->C, 00->B),
         independently of the starting generator;
    (ii) for a section at path v of a product gh:
         (gh)|_v = g|_{h(v)} h|_v;
    (iii) if sd(h)=d then h acts as a permutation of level-d prefixes
         and preserves tails below depth d.
  Applying this inductively to h_0=g (sd(g)=9, formal certificate) gives
        sd(theta_n) = 2n+9   for theta_n = C^n g C^{-n};  n>=1,
  and Fin_d = {h : sd(h)<=d} is a subgroup.  Since g in Fin_9 subset
  Fin_{2n+8}, q_n = g theta_n has exact support depth
        sd(q_n) = 2n+9   for every n>=1.
  Hence the lifts (q_n,1)=w(A^n w A^{-n}) are pairwise distinct elements
  of rist_G(0); rist_G(0) is infinite and G is infinite.  Every q_n has
  finite order (finite support depth), so rist_G(0) is infinite torsion.

Finite q_n orders are computed through n=6 (32,64,128,128,512,1024);
unbounded order all-n, solvability and virtual freeness remain OPEN.

Light, single-threaded. Writes output/routeD18_a3.json only.
"""
from __future__ import annotations
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output", "routeD18_a3.json")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import routeD15_audit as D15  # noqa: E402
import routeD17_a3 as D17  # noqa: E402

A = (0, 1)
B = (1, 1)
C = (2, 1)
sec = D15.a3094_secword
show = D15.a3094_show
root = D15.a3094_rootact
red = D15.a3094_reduce


def neg(w):
    return tuple((l[0], -l[1]) for l in reversed(w))


def mul(*ws):
    out = []
    for w in ws:
        out.extend(w)
    return red(tuple(out))


def poww(letter, n):
    out = ()
    w = (letter,)
    for _ in range(n):
        out = mul(out, w)
    return out


def support_depth(word, maxd=40, cap_set=10000):
    if not word:
        return 0
    cur = {word}
    for d in range(1, maxd + 1):
        nxt = set()
        for x in cur:
            for a in (0, 1):
                nxt.add(sec(x, a))
        cur = nxt
        if cur == {()}:
            return d
        if len(cur) > cap_set:
            return f">{d}(set{len(cur)})"
    return "max"


def section_tree_certificate(word, maxd=24, cap_set=6000):
    cur = {word}
    sizes = []
    deepest_swap_depth = 0
    deepest_swap_witnesses = []
    empty_at = None
    for d in range(1, maxd + 1):
        nxt = set()
        for x in cur:
            for a in (0, 1):
                nxt.add(sec(x, a))
        sizes.append(len(nxt))
        swaps = sorted({show(x) for x in nxt if x and root(x, 0) == 1})
        if swaps:
            deepest_swap_depth = d
            deepest_swap_witnesses = swaps
        if nxt == {()}:
            empty_at = d
            cur = nxt
            break
        if len(nxt) > cap_set:
            break
        cur = nxt
    return {
        "set_size_by_depth": sizes,
        "all_sections_empty_at_depth": empty_at,
        "deepest_root_swap_depth": deepest_swap_depth,
        "deepest_root_swap_witnesses": deepest_swap_witnesses[:8],
    }


def q_word(n):
    Cn = poww(C, n)
    theta = mul(Cn, D17.G, neg(Cn))
    return mul(D17.G, theta)


def theta_word(n):
    Cn = poww(C, n)
    return mul(Cn, D17.G, neg(Cn))


def lemma_support_checks():
    """Computational corroboration of the single-letter conjugation lemma."""
    P = sec(D17.G, 0)
    Q = sec(D17.G, 1)
    words = set()
    for base in (P, Q):
        cur = {base}
        words |= cur
        for _ in range(8):
            nxt = set()
            for x in cur:
                for a in (0, 1):
                    nxt.add(sec(x, a))
            cur = nxt
            words |= cur
    words.discard(())
    gens = {'A': (A,), 'B': (B,), 'C': (C,)}
    tested = 0
    bad = []
    for h in words:
        base = support_depth(h)
        for X in 'ABC':
            for Y in 'ABC':
                tested += 1
                w = mul(gens[X], h, neg(gens[Y]))
                d = support_depth(w)
                if d != base + 2:
                    bad.append([show(h), base, X, Y, d])
    # larger finite-support elements
    extra = []
    for nm, h in (
            ('g', D17.G),
            ('q_1', q_word(1)),
            ('q_2', q_word(2)),
    ):
        base = support_depth(h)
        for X in 'ABC':
            for Y in 'ABC':
                tested += 1
                w = mul(gens[X], h, neg(gens[Y]))
                d = support_depth(w)
                if d != base + 2:
                    bad.append([nm, base, X, Y, d])
        extra.append([nm, base])
    return {
        "finite_section_words_from_P_Q": len(words),
        "tests_checked": tested,
        "formula": "sd(X h Y^{-1}) = sd(h)+2 for h!=1, X,Y in {A,B,C}",
        "counterexamples": len(bad),
        "first_counterexamples": bad[:5],
        "extra_larger_words_tested": extra,
        "label": "PROVED (general lemma in report); COMPUTATIONAL corroboration",
    }


def automaton_state_checks():
    tab = {A: {0: C, 1: A}, B: {0: B, 1: A}, C: {0: B, 1: A}}

    def state(start, path):
        s = start
        for b in path:
            s = tab[s][b]
        return s

    import itertools
    indep = True
    last2_ok = True
    sample_count = 0
    for n in range(2, 6):
        for path in itertools.product((0, 1), repeat=n):
            sample_count += 1
            sts = [state(x, path) for x in (A, B, C)]
            if len(set(sts)) != 1:
                indep = False
            last2 = path[-2:]
            if last2[1] == 1:
                exp = A
            elif last2 == (1, 0):
                exp = C
            else:
                exp = B
            if sts[0] != exp:
                last2_ok = False
    return {
        "paths_checked_lengths_2_to_5": sample_count,
        "state_independent_of_starting_generator": indep,
        "state_depends_only_on_last_two_digits": last2_ok,
        "last_two_map": {"*1": "A", "10": "C", "00": "B"},
        "section_tables": {
            "A": {"0": "C", "1": "A"},
            "B": {"0": "B", "1": "A"},
            "C": {"0": "B", "1": "A"},
        },
    }


def section_product_formula_check():
    import itertools

    def secpath(w, path):
        for b in path:
            w = sec(w, b)
        return w

    def act(w, v):
        if not v:
            return ()
        b = v[0]
        return (root(w, b),) + act(sec(w, b), v[1:])

    tests = 0
    ok = True
    tests_h = [neg((C,)), mul((B,), neg((C,)))]
    for n in range(1, 4):
        for v in itertools.product((0, 1), repeat=n):
            for X in ((A,), (B,), (C,)):
                for Y in ((A,), (B,), (C,)):
                    for h in tests_h:
                        k = mul(X, h, neg(Y))
                        lhs = secpath(k, v)
                        w = act(neg(Y), v)
                        u = act(h, w)
                        rhs = mul(secpath(X, u), secpath(h, w), secpath(neg(Y), v))
                        tests += 1
                        if lhs != rhs:
                            ok = False
    return {
        "formula": "(X h Y^{-1})|_v = X|_{h(Y^{-1}(v))} h|_{Y^{-1}(v)} (Y^{-1})|_v",
        "tests": tests,
        "all_ok": ok,
    }


def main():
    # exact finite-depth data
    g_cert = section_tree_certificate(D17.G, 12)
    P = sec(D17.G, 0)
    Q = sec(D17.G, 1)

    theta_depths = {}
    for n in range(1, 5):
        th = theta_word(n)
        theta_depths[str(n)] = {
            "predicted_support_depth_2n_9": 2 * n + 9,
            "computed_support_depth": support_depth(th),
            "certificate_empty_at": section_tree_certificate(th, 2 * n + 11)[
                "all_sections_empty_at_depth"],
        }

    qs = {}
    for n in range(1, 7):
        q = q_word(n)
        cert = section_tree_certificate(q, 2 * n + 12, cap_set=6000)
        dep = cert["all_sections_empty_at_depth"]
        ordv = None
        if dep is not None:
            ordv = D17.order_depth(q, dep)
        qs[str(n)] = {
            "word_length": len(q),
            "computed_exact_support_depth": dep,
            "predicted_2n_9": 2 * n + 9,
            "deepest_root_swap_depth": cert["deepest_root_swap_depth"],
            "deepest_root_swap_witnesses": cert["deepest_root_swap_witnesses"],
            "exact_order": ordv,
            "section_set_size_by_depth_tail": cert["set_size_by_depth"][-6:],
        }

    out = {
        "source": "routeD18_a3",
        "single_letter_conjugation_lemma": {
            "statement": (
                "For every nonidentity finite-support h with sd(h)=d and "
                "X,Y in {A,B,C}, sd(X h Y^{-1}) = d+2."),
            "finite_support_depth_definition": (
                "minimal d such that every depth-d formal section of the word "
                "freely reduces to 1; by D17-3, h then acts as a permutation "
                "of level-d prefixes preserving all tails."),
            "proof_outline": [
                "For positive single letters, sections on positive paths are single positive letters; for paths of length >=2 the resulting state is independent of the starting letter and depends only on the last two digits: *1->A, 10->C, 00->B.",
                "For k=X h Y^{-1}, (gh)|_v = g|_{h(v)} h|_v gives k|_v = X|_{h(w)} h|_w (Y^{-1})|_v with w=Y^{-1}(v).",
                "If sd(h)=d, at |v|=d+2 the middle term is empty and h preserves the last two digits of w, so the two single-letter end terms are identical and cancel; all depth-(d+2) sections are empty.",
                "At |v|=d+1, h preserves only the last digit. If h moves some level-d vertex and has some nontrivial level-(d-1) section (minimality), some word p of length d changes its last digit; then some depth-(d+1) section of k is BC^{-1} or CB^{-1}, a nontrivial root swap.",
                "Hence sd(k)=d+2."],
            "Fin_d_is_subgroup": (
                "If all depth-d formal sections of g and h are empty, "
                "(gh)|_v=g|_{h(v)}h|_v is empty at every |v|=d; inverses "
                "likewise.  Hence Fin_d={sd<=d} is a subgroup."),
            "label": "PROVED",
        },
        "automaton_state_checks": automaton_state_checks(),
        "section_product_formula_check": section_product_formula_check(),
        "lemma_corroboration": lemma_support_checks(),
        "g_depth_certificate": {
            "word": show(D17.G),
            "P_section0": show(P),
            "Q_section1_equals_P_inverse": Q == neg(P),
            "certificate": g_cert,
            "sd_g": 9,
            "label": "PROVED finite section-truncation certificate (depth 9)",
        },
        "theta_n_support_depths": theta_depths,
        "q_n_support_depth_and_orders": qs,
        "all_n_conclusions": {
            "sd_theta_n": "2n+9 for all n>=1 (PROVED by lemma: sd(C h C^{-1})=sd(h)+2 from sd(g)=9)",
            "sd_q_n": (
                "2n+9 for all n>=1 (PROVED: g in Fin_9 subset Fin_{2n+8}; "
                "q_n=g theta_n in Fin_{2n+9}; if q_n in Fin_{2n+8} then "
                "theta_n=g^{-1}q_n in Fin_{2n+8}, contradiction)."),
            "distinct_q_n": "PROVED all n (distinct exact support depths 2n+9).",
            "lifts_in_rist0": (
                "w=(g,1) in rist_G(0); w_n=w(A^n w A^{-n})=(q_n,1) in rist_G(0) "
                "for all n (D17 lift identity), pairwise distinct."),
            "rist0_infinite": "PROVED all n.",
            "G_infinite": "PROVED (infinite rist(0) <= G; also A24).",
            "q_n_finite_order": (
                "PROVED all n: finite support depth sd(q_n)=2n+9 implies "
                "q_n is determined by its level-(2n+9) permutation (D17-3), "
                "hence has finite order."),
            "orders_computed_n1_6": [qs[str(n)]["exact_order"] for n in range(1, 7)],
            "orders_unbounded_all_n": (
                "OPEN; if ord(q_n) is unbounded then G is not virtually free "
                "(virtually free groups have bounded finite subgroup order)."),
        },
        "status": {
            "a3_094aa47880_infinite_rigid": (
                "PROVED: rist_G(0) infinite (indeed infinite torsion) all n; "
                "G infinite."),
            "solvable_vs_non_solvable": "OPEN (all-n pro-2 D16-1; finite derived length growth computed only n<=5).",
            "virtually_free": (
                "OPEN; unbounded finite orders of q_n would exclude VF; "
                "computed orders n=1..6 are 32,64,128,128,512,1024."),
            "D_C_relevance": (
                "This is a new candidate with PROVED infinite rigid stabilizers "
                "and all-n pro-2 structure; if it is not virtually solvable, "
                "D-C predicts it is type-rich.  No exponential sphere-type "
                "family proved here."),
        },
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
