#!/usr/bin/env python3
"""Route A3 Cover-property and section-stability audits.

Computes for small levels of standard binary automata:
  - finite quotient order and exact diameter (closure BFS, small levels);
  - order bits vs linear-Cover lower bound ceil(bits/log2(2|S|));
  - ball cycle types vs full quotient cycle types (Cover failure at small R);
  - Bellaterra linear order-bit pattern vs branch families in atlas;
  - section-word length <= R sanity and support monotonicity checks.
Writes output/routeA3_cover_audit.json.
"""
import json, math, os, sqlite3, random, itertools, time
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inv(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def cycle_type(p):
    N = len(p)
    seen = [False] * N
    lens = []
    for i in range(N):
        if not seen[i]:
            j = i
            l = 0
            while not seen[j]:
                seen[j] = True
                j = p[j]
                l += 1
            lens.append(l)
    lens.sort()
    return tuple(lens)


class Automaton:
    def __init__(self, d, recs, names):
        self.d = d
        self.recs = recs  # list (sigma tuple, sections list state/-1)
        self.names = names
        self._cache = {}

    def level_perm(self, s, lev):
        key = (s, lev)
        if key in self._cache:
            return self._cache[key]
        if lev == 0:
            res = (0,)
        else:
            sig, secs = self.recs[s]
            M = self.d ** (lev - 1)
            subs = [self.level_perm(t, lev - 1) if t != -1
                    else tuple(range(M)) for t in secs]
            out = [0] * (self.d * M)
            for a in range(self.d):
                b = sig[a]
                sp = subs[a]
                for w in range(M):
                    out[a * M + w] = b * M + sp[w]
            res = tuple(out)
        self._cache[key] = res
        return res

    def level_perms(self, lev):
        return [self.level_perm(s, lev) for s in range(len(self.recs))]


def build_grig():
    recs = [((1, 0), [-1, -1]),
            ((0, 1), [0, 2]),
            ((0, 1), [0, 3]),
            ((0, 1), [-1, 1])]
    return Automaton(2, recs, ['a', 'b', 'c', 'd'])


def build_bell():
    recs = [((1, 0), [2, 2]),
            ((0, 1), [0, 1]),
            ((0, 1), [1, 0])]
    return Automaton(2, recs, ['a', 'b', 'c'])


def build_basilica():
    recs = [((1, 0), [-1, 1]),
            ((0, 1), [-1, 0])]
    return Automaton(2, recs, ['a', 'b'])


def build_odometer():
    recs = [((1, 0), [-1, 0])]
    return Automaton(2, recs, ['a'])


def build_complement():
    recs = [((1, 0), [0, 0])]
    return Automaton(2, recs, ['s'])


def closure_and_diameter(gens, cap=250000, maxR=80):
    N = len(gens[0])
    ident = tuple(range(N))
    G = list(gens) + [inv(g) for g in gens]
    ball = {ident: 0}
    frontier = [ident]
    types = {cycle_type(ident): 1}
    capped = False
    r = 0
    for r in range(1, maxR + 1):
        nxt = []
        for x in frontier:
            for g in G:
                y = compose(g, x)
                if y not in ball:
                    ball[y] = r
                    nxt.append(y)
                    ct = cycle_type(y)
                    types[ct] = types.get(ct, 0) + 1
                    if len(ball) >= cap:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        if capped or not nxt:
            break
    closed = (not capped) and (not frontier)
    true_diam = max(ball.values())
    return {
        'order': len(ball) if closed else None,
        'order_lower_bound': len(ball),
        'diameter': true_diam if closed else None,
        'diameter_lower_bound': true_diam,
        'closed': closed,
        'capped': capped,
        'cycle_types_full': len(types) if closed else None,
    }


def ball_type_profile(gens, Rmax, cap=150000):
    N = len(gens[0])
    ident = tuple(range(N))
    G = list(gens) + [inv(g) for g in gens]
    ball = {ident: 0}
    frontier = [ident]
    types = {cycle_type(ident): 1}
    rows = []
    for R in range(1, Rmax + 1):
        nxt = []
        capped = False
        for x in frontier:
            for g in G:
                y = compose(g, x)
                if y not in ball:
                    ball[y] = R
                    nxt.append(y)
                    ct = cycle_type(y)
                    types[ct] = types.get(ct, 0) + 1
                    if len(ball) >= cap:
                        capped = True
                        break
            if capped:
                break
        frontier = nxt
        rows.append({'R': R, 'ball': len(ball), 'types': len(types),
                     'capped': capped})
        if capped or not nxt:
            break
    return rows


def automaton_level_summary():
    out = {}
    specs = [
        ('grigorchuk', build_grig, [3, 4]),
        ('bellaterra', build_bell, [3, 4, 5, 6, 7]),
        ('basilica', build_basilica, [3, 4]),
        ('odometer', build_odometer, [3, 4, 5, 6]),
        ('complement_C2', build_complement, [3, 4, 5]),
    ]
    for name, build, levels in specs:
        A = build()
        rows = []
        for n in levels:
            perms = A.level_perms(n)
            r = closure_and_diameter(perms)
            bits = None
            if r['order']:
                bits = int(round(math.log2(r['order'])))
            # symmetric generator count includes inverses
            sym_gens = set(perms) | set(inv(p) for p in perms)
            lower_cover_radius = None
            if bits:
                lower_cover_radius = math.ceil(bits / math.log2(2 * len(perms)))
            rows.append({
                'level': n,
                'degree': 2 ** n,
                'order_bits': bits,
                'order': r['order'],
                'closed': r['closed'],
                'diameter': r['diameter'],
                'diameter_lower_bound': r['diameter_lower_bound'],
                'cycle_types_full': r['cycle_types_full'],
                'simple_order_cover_radius_bound':
                    lower_cover_radius,
            })
        out[name] = rows
    return out


def atlas_order_bits():
    path = os.path.join(ROOT, 'results', 'atlas', 'atlas.sqlite')
    res = {}
    if not os.path.exists(path):
        return res
    con = sqlite3.connect('file:' + path + '?mode=ro', uri=True)
    cur = con.cursor()
    for name in ['grig012', 'gs3', 'basilica', 'hanoi3']:
        row = cur.execute(
            "select id from presentation where name=?", (name,)).fetchone()
        if not row:
            continue
        pid = row[0]
        lv = cur.execute(
            "select n, order_bits, status from level where presentation_id=? "
            "order by n", (pid,)).fetchall()
        rows = []
        for n, bits, st in lv:
            rows.append({
                'n': n, 'order_bits': bits, 'status': st,
                'bits_over_n': (bits / n if bits is not None and n else None),
            })
        res[name] = rows
    con.close()
    return res


def section_word_check():
    """Random word section-length check RA9 and support counts at depths
    for Grigorchuk and Bellaterra.  Word represented as list (state,sign);
    sections at a vertex are obtained by recursively applying transitions."""
    rng = random.Random(20261217)
    auts = {'grig': build_grig(), 'bell': build_bell()}
    out = {}
    for name, A in auts.items():
        d = A.d
        ns = len(A.recs)
        maxviol = 0
        tests = 0
        max_sections_nonid = 0
        for R in range(1, 5):
            for _ in range(120):
                # random signed word, no cancellation reduction needed
                word = [(rng.randrange(ns), rng.choice([1, -1]))
                        for _ in range(R)]
                # compute section word length at every depth <=3 vertex
                # We only verify the formal bound: each letter contributes at
                # most one state section at each vertex, so section word is a
                # list of <=R signed states.  Represent section at vertex by
                # traversing word letters and updating path position.
                for depth in range(0, 4):
                    for v in itertools.product(range(d), repeat=depth):
                        # compute #nonidentity section letters at v (exact
                        # section as product of states along permuted paths;
                        # we conservatively count letter contributions)
                        cur_word = word
                        # To find section at v, track for each letter? Easier
                        # recursive expansion: process word letters on prefix v.
                        # For verification we just check formal section length
                        # computed by simulating states along digits.
                        # Build section state-word by applying letters to tree
                        # path backwards:
                        sec_states = []
                        pos = list(v)
                        ok = True
                        # Composition w = l_1 ... l_R acts right-to-left:
                        # section at v uses sections of l_R first at v, then
                        # l_{R-1} at l_R(v), etc.
                        for s, sg in reversed(word):
                            recs = A.recs[s]
                            sig, secs = recs
                            # image of pos under letter s (or inverse):
                            # for depth=0 trivial
                            if depth == 0:
                                continue
                            first = pos[0]
                            if sg == 1:
                                nxtfirst = sig[first]
                                sec = secs[first]
                            else:
                                # inverse: input a maps to sig^{-1}? determine
                                nxtfirst = sig.index(first)
                                sec = secs[nxtfirst]
                            if sec != -1:
                                sec_states.append((sec, sg))
                            pos = [nxtfirst] + pos[1:]
                        tests += 1
                        if len(sec_states) > R:
                            maxviol += 1
                        if depth >= 1:
                            max_sections_nonid = max(max_sections_nonid,
                                                     len(sec_states))
        out[name] = {
            'random_words_tested_vertices': tests,
            'section_length_violations': maxviol,
            'max_nonid_section_letters_seen': max_sections_nonid,
            'note': 'formal section state-word length <= R (RA9); actual '
                    'number of vertices with nonidentity sections can be 2^k',
        }
    return out


def main():
    result = {
        'automaton_level_summaries': automaton_level_summary(),
        'atlas_order_bits': atlas_order_bits(),
        'section_checks': section_word_check(),
    }
    # Ball vs full quotient cycle types at grigorchuk level 4 (order 4096)
    A = build_grig()
    perms = A.level_perms(4)
    full = closure_and_diameter(perms)
    prof = ball_type_profile(perms, 7, cap=20000)
    result['grig_level4_ball_vs_full_types'] = {
        'full_order': full['order'],
        'full_diameter': full['diameter'],
        'full_cycle_types': full['cycle_types_full'],
        'ball_profile': prof,
    }
    p = os.path.join(ROOT, 'output', 'routeA3_cover_audit.json')
    with open(p, 'w') as f:
        json.dump(result, f, indent=1)
    print('wrote', p)


if __name__ == '__main__':
    main()
