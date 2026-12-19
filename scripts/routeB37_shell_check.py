#!/usr/bin/env python3
"""Route B37 light check: diagonal shell class counts for small automata quotients.

Basilica group on binary rooted tree:
    a = (1, b) sigma,   b = (1, a).
For depth d we build exact permutations of 2^d leaves, enumerate the ball of
radius R by BFS, and count conjugacy classes intersecting that ball by BFS
under conjugation by the generators and their inverses.  No approximation.
"""
from collections import deque


def perms_for(depth, states):
    names = list(states)
    prev = {name: [0] for name in names}
    prev["1"] = [0]
    for lev in range(1, depth + 1):
        size = 1 << lev
        half = 1 << (lev - 1)
        cur = {"1": list(range(size))}
        for name in names:
            eps, s0, s1 = states[name]
            p0, p1 = prev[s0], prev[s1]
            arr = [0] * size
            for x in (0, 1):
                sec = p0 if x == 0 else p1
                out0 = (x ^ eps) * half
                in0 = x * half
                for w in range(half):
                    arr[in0 + w] = out0 + sec[w]
            cur[name] = arr
        prev = cur
    return {name: tuple(prev[name]) for name in names}


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p):
    inv = [0] * len(p)
    for i, j in enumerate(p):
        inv[j] = i
    return tuple(inv)


def ball(gens, radius, cap=50000):
    ident = tuple(range(len(gens[0])))
    steps = list(gens) + [inverse(g) for g in gens]
    dist = {ident: 0}
    frontier = [ident]
    for r in range(radius):
        nxt = []
        for x in frontier:
            for s in steps:
                y = compose(s, x)
                if y not in dist:
                    dist[y] = r + 1
                    nxt.append(y)
                    if len(dist) > cap:
                        raise RuntimeError("ball cap exceeded")
        frontier = nxt
    return dist


def class_count_in_ball(gens, radius, cap=150000):
    b = ball(gens, radius)
    conjugators = list(gens) + [inverse(g) for g in gens]
    inv_conj = [inverse(g) for g in conjugators]
    seen = set()
    classes = 0
    for x in b:
        if x in seen:
            continue
        q = deque([x])
        seen.add(x)
        while q:
            y = q.popleft()
            if len(seen) > cap:
                raise RuntimeError("class cap exceeded")
            for c, ci in zip(conjugators, inv_conj):
                z = compose(compose(c, y), ci)
                if z not in seen:
                    seen.add(z)
                    q.append(z)
        classes += 1
    return len(b), classes


def main():
    basilica = {"a": (1, "1", "b"), "b": (0, "1", "a")}
    print("Basilica quotients: depth d, ball sizes and conjugacy classes")
    for d in range(1, 5):
        gens = perms_for(d, basilica)
        glist = [gens["a"], gens["b"]]
        b0, c0 = class_count_in_ball(glist, 2 * d)
        b1, c1 = class_count_in_ball(glist, 2 * d + 2)
        print(f"d={d} |ball(2d)|={b0} f(2d)={c0} "
              f"|ball(2d+2)|={b1} f(2d+2)={c1} "
              f"ratio={c1}/{c0}={c1 / c0:.6f}")
    assert class_count_in_ball([perms_for(3, basilica)["a"],
                                perms_for(3, basilica)["b"]], 6)[1] == 11
    assert class_count_in_ball([perms_for(3, basilica)["a"],
                                perms_for(3, basilica)["b"]], 8)[1] == 13
    assert class_count_in_ball([perms_for(4, basilica)["a"],
                                perms_for(4, basilica)["b"]], 8)[1] == 45
    assert class_count_in_ball([perms_for(4, basilica)["a"],
                                perms_for(4, basilica)["b"]], 10)[1] == 51
    # Adding machine C_{2^d}: abelian, so f(R)=number of distinct powers in ball.
    print("Adding machine (cyclic C_{2^d}) diagonal counts for d>=5:")
    for d in (5, 6, 7, 8, 10, 20):
        f0, f1 = 4 * d + 1, 4 * d + 5  # 4d+1 <= 2^d, no wrap
        print(f"d={d} f(2d)={f0} f(2d+2)={f1} "
              f"ratio={f1 / f0:.6f}")
    print("all checks ok")


if __name__ == "__main__":
    main()
