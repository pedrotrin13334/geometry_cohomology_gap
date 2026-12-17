#!/usr/bin/env python3
"""Shared lightweight exact finite-permutation helpers for Route C4.

Only small finite-level quotients (degree <= 81, group order <= 6000) are
handled with plain tuples.  Heavier lamplighter BFS lives in the scripts.
"""
from collections import deque


def compose(p, q):
    """p after q: (p o q)[i] = p[q[i]]."""
    return tuple(p[q[i]] for i in range(len(q)))


def inv(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return tuple(r)


def identity(n):
    return tuple(range(n))


def parse_cycle(s, A):
    """Parse cycle string such as '(1,3,2)' or '(2,3)' into a perm of 0..A-1."""
    s = s.strip()
    if s in ("", "()", "-", "identity", "1"):
        return identity(A)
    cycles = []
    cur = []
    for ch in s:
        if ch == '(':
            cur = []
        elif ch == ')':
            if cur:
                cycles.append(cur)
                cur = []
        elif ch.isdigit():
            # only single-digit alphabet sizes occur in the families used
            cur.append(int(ch) - 1)
        elif ch == ',':
            pass
    p = list(range(A))
    for cyc in cycles:
        k = len(cyc)
        for i in range(k):
            p[cyc[i]] = cyc[(i + 1) % k]
    return tuple(p)


class MealyAutomaton:
    """Finite Mealy automaton with states 0..S-1, alphabet 0..A-1.

    trans[s][a] = section state; outs[s][a] = output letter.
    """
    def __init__(self, A, trans, outs):
        self.A = A
        self.trans = trans
        self.outs = outs
        self.S = len(trans)
        self._cache = {}

    @classmethod
    def from_a2t_rep(cls, rep):
        """Build from an automata2t_sweep representative dict."""
        trans = [[int(x) - 1 for x in row] for row in rep["trans"]]
        A = len(trans[0])
        outs = [list(parse_cycle(o, A)) for o in rep["outs"]]
        return cls(A, trans, outs)

    def level_perm(self, s, lev):
        key = (s, lev)
        if key in self._cache:
            return self._cache[key]
        if lev == 0:
            res = (0,)
        else:
            A = self.A
            M = A ** (lev - 1)
            sub = [self.level_perm(self.trans[s][a], lev - 1)
                   for a in range(A)]
            out = [0] * (A * M)
            for a in range(A):
                b = self.outs[s][a]
                sp = sub[a]
                base = a * M
                obase = b * M
                for w in range(M):
                    out[base + w] = obase + sp[w]
            res = tuple(out)
        self._cache[key] = res
        return res

    def level_gens(self, lev, unique=True):
        gens = []
        seen = set()
        for s in range(self.S):
            p = self.level_perm(s, lev)
            if not unique or p not in seen:
                seen.add(p)
                gens.append(p)
        return gens


def build_named_automaton(name):
    """Build basilica, grig012 (first Grigorchuk), or gs3 (a,t states)."""
    if name == "basilica":
        # a = (1,b) sigma, b = (1,a)
        # recs: (root image tuple, section state list; -1 identity)
        recs = [((1, 0), [-1, 1]),
                ((0, 1), [-1, 0])]
        return _from_recs(2, recs)
    if name == "grig012":
        # standard first Grigorchuk group a,b,c,d (binary)
        recs = [((1, 0), [-1, -1]),
                ((0, 1), [0, 2]),
                ((0, 1), [0, 3]),
                ((0, 1), [-1, 1])]
        return _from_recs(2, recs)
    if name == "gs3":
        # Gupta-Sidki 3: a=(1,1,1)sigma, t=(a,a^-1,t)
        recs = [((1, 2, 0), [-1, -1, -1]),
                ((2, 0, 1), [-1, -1, -1]),
                ((0, 1, 2), [0, 1, 2]),
                ((0, 1, 2), [1, 0, 3])]
        return _from_recs(3, recs)
    raise ValueError("unknown named automaton " + name)


def _from_recs(d, recs):
    # reinterpret as a Mealy automaton: on letter a, output = sig[a],
    # section = secs[a] (matched to routeA5_common.Automaton.level_perm).
    # We reuse MealyAutomaton by constructing level perms directly through a
    # tiny subclass object with level_perm using sig/secs.
    class RecAutomaton:
        def __init__(self):
            self.A = d
            self.recs = recs
            self.S = len(recs)
            self._cache = {}

        def level_perm(self, s, lev):
            key = (s, lev)
            if key in self._cache:
                return self._cache[key]
            if lev == 0:
                res = (0,)
            else:
                sig, secs = self.recs[s]
                M = d ** (lev - 1)
                subs = []
                for t in secs:
                    if t == -1:
                        subs.append(tuple(range(M)))
                    else:
                        subs.append(self.level_perm(t, lev - 1))
                out = [0] * (d * M)
                for a in range(d):
                    b = sig[a]
                    sp = subs[a]
                    for w in range(M):
                        out[a * M + w] = b * M + sp[w]
                res = tuple(out)
            self._cache[key] = res
            return res

        def level_gens(self, lev, unique=True):
            gens = []
            seen = set()
            for s in range(self.S):
                p = self.level_perm(s, lev)
                if not unique or p not in seen:
                    seen.add(p)
                    gens.append(p)
            return gens

    return RecAutomaton()


def group_closure(gens, cap=6000):
    """Symmetric closure. Returns (elements list, complete flag)."""
    if not gens:
        return [(0,)], True
    n = len(gens[0])
    e = identity(n)
    allg = list(gens)
    for g in list(gens):
        gi = inv(g)
        if gi not in allg:
            allg.append(gi)
    seen = {e}
    order = [e]
    q = deque([e])
    complete = True
    while q:
        x = q.popleft()
        for g in allg:
            y = compose(g, x)
            if y not in seen:
                seen.add(y)
                order.append(y)
                if len(seen) > cap:
                    return order, False
                q.append(y)
    return order, complete


def commutator(g, h):
    return compose(compose(g, h), compose(inv(g), inv(h)))


def derived_subgroup(elements, gens, cap=6000):
    """Normal closure of commutators of gens; assumes elements is the group.

    Returns (N_elements_list, N_generating_list, N_set, complete).
    """
    e = identity(len(gens[0]))
    comms = []
    for i in range(len(gens)):
        for j in range(i + 1, len(gens)):
            c = commutator(gens[i], gens[j])
            if c != e:
                comms.append(c)
    if not comms:
        return [e], [e], {e}, True
    # normal closure of comms under gens
    seeds = set()
    frontier = deque(comms)
    genN = []
    for c in comms:
        if c not in seeds:
            seeds.add(c)
            genN.append(c)
    # conjugate seeds by gens repeatedly
    while frontier:
        x = frontier.popleft()
        for g in gens:
            y = compose(compose(g, x), inv(g))
            if y not in seeds:
                seeds.add(y)
                frontier.append(y)
    gensN = list(seeds)
    N, ok = group_closure(gensN, cap=cap)
    return N, gensN, set(N), ok


def ball_distances(gens, maxR, cap=6000):
    """Symmetric word ball in group generated by gens; returns dict perm->dist,
    complete flag (False if cap hit)."""
    e = identity(len(gens[0]))
    allg = list(gens)
    for g in list(gens):
        gi = inv(g)
        if gi not in allg:
            allg.append(gi)
    dist = {e: 0}
    frontier = [e]
    complete = True
    for R in range(1, maxR + 1):
        nxt = []
        for x in frontier:
            for g in allg:
                y = compose(g, x)
                if y not in dist:
                    dist[y] = R
                    nxt.append(y)
                    if len(dist) > cap:
                        return dist, False
        frontier = nxt
        if not frontier:
            break
    return dist, complete


def action_orbits(seed_elements, all_domain_set, action_gens):
    """Return list of orbits (each a set) of the conjugation action generated
    by action_gens, starting from seed_elements inside all_domain_set.
    action_gens: iterable of permutations p acting x -> p x p^{-1}.
    """
    gen_pairs = [(g, inv(g)) for g in action_gens]
    visited = set()
    orbits = []
    for x0 in seed_elements:
        if x0 in visited:
            continue
        orb = {x0}
        visited.add(x0)
        q = deque([x0])
        while q:
            x = q.popleft()
            for g, gi in gen_pairs:
                y = compose(compose(g, x), gi)
                if y in all_domain_set and y not in orb:
                    orb.add(y)
                    visited.add(y)
                    q.append(y)
        orbits.append(orb)
    return orbits


def full_conjugacy_partition(elements, gens):
    """Partition group elements into conjugacy classes under gens."""
    gen_pairs = [(g, inv(g)) for g in gens]
    all_set = set(elements)
    unassigned = set(elements)
    classes = []
    cls_id = {}
    while unassigned:
        x0 = next(iter(unassigned))
        orb = {x0}
        unassigned.discard(x0)
        q = deque([x0])
        while q:
            x = q.popleft()
            for g, gi in gen_pairs:
                y = compose(compose(g, x), gi)
                if y not in orb:
                    orb.add(y)
                    unassigned.discard(y)
                    q.append(y)
        cid = len(classes)
        for z in orb:
            cls_id[z] = cid
        classes.append(orb)
    return classes, cls_id


def fusion_layer_stats(G, gens, N_info, Rmax, cap=6000):
    """Compute ball, layer mass, d_N, c_N, F_N and optional class collisions
    for a small exact group G generated by gens.

    N_info: (N_list, N_gens, N_set, is_abelian).
    """
    N_list, N_gens, N_set, N_abelian = N_info
    dist, complete = ball_distances(gens, Rmax, cap=cap)
    if not complete and len(dist) >= cap:
        # still report truncated rows carefully flagged
        pass
    G_set = set(dist.keys())
    # if ball completed before maxR, group may be full; use dist as ball only
    # (for small levels we cap at Rmax, so compute orbits inside full G only
    # when full closure provided separately).
    by_radius = {R: [] for R in range(Rmax + 1)}
    for x, d in dist.items():
        if d <= Rmax:
            by_radius[d].append(x)
    L_by_R = {}
    cur = []
    for R in range(Rmax + 1):
        cur = cur + by_radius[R]
        L_by_R[R] = [x for x in cur if x in N_set]
    # N- and Q-action generators
    Q_gens = gens
    N_action_gens = N_gens if not N_abelian else [identity(len(gens[0]))]
    rows = []
    for R in range(Rmax + 1):
        L = L_by_R[R]
        Qorbs = action_orbits(L, N_set, Q_gens)
        cN = len(Qorbs)
        if N_abelian:
            dN = len(L)
            Norbs = None
        else:
            Norbs = action_orbits(L, N_set, N_action_gens)
            dN = len(Norbs)
        FN = (dN / cN) if cN else None
        rows.append({
            "R": R,
            "ball_size": len(cur) if R == Rmax else sum(
                1 for x, d in dist.items() if d <= R),
            "layer_mass": len(L),
            "d_N": dN,
            "c_N": cN,
            "F_N": FN,
            "N_abelian": N_abelian,
        })
    return {
        "ball_complete": complete and len(dist) < cap,
        "ball_size_final": len(dist),
        "rows": rows,
        "dist": dist,
        "G_size": len(dist),
    }


def subset_leq_count(n, s):
    """sum_{j=0}^s C(n,j)."""
    import math
    return sum(math.comb(n, j) for j in range(0, min(s, n) + 1))
