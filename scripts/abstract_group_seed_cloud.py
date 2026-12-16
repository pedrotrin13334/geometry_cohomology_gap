#!/usr/bin/env python3
"""Abstract-group seed cloud for monolithic affine counterexample search.

Enumerates cyclic fixed-point-free affine groups G = F_p^d semidirect C_q
with M an irreducible F_p[C_q] module generated from an irreducible factor
of Phi_q(x) over F_p, generators h=(alpha,0) and one translation m=(1,1).
Computes group-level stage-1 ball metrics and E_cl(B8) via the fixed-free
formula, independent of Mealy realization.
"""
import itertools, json, math, os, sys, time
import sympy as sp
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'output')


def factor_poly_coeffs(q, p):
    x = sp.symbols('x')
    phi = sp.cyclotomic_poly(q, x)
    facs = sp.factor_list(phi, modulus=p)[1]
    for fac, mult in facs:
        deg = int(sp.degree(fac, x))
        if deg >= 1:
            poly = sp.Poly(fac, x, modulus=p)
            coeffs = [int(poly.coeff_monomial(x**i)) % p for i in range(deg + 1)]
            # monic
            inv = pow(coeffs[-1], p - 2, p)
            coeffs = [(c * inv) % p for c in coeffs]
            return deg, coeffs
    raise RuntimeError('no factor')


def mulx(v, coeffs, p):
    # coeffs monic degree d: x^d + c_{d-1}x^{d-1}+...+c0
    d = len(v)
    hi = v[-1]
    out = [0] * d
    for i in range(1, d):
        out[i] = v[i - 1]
    if hi:
        for i in range(d):
            out[i] = (out[i] - hi * coeffs[i]) % p
    return tuple(out)


def analyze(q, p, d, coeffs, max_order=150000, ball_cap=30000):
    order = q * (p ** d)
    if order > max_order:
        return None
    identv = tuple([0] * d)
    # precompute apply alpha^j on basis vectors? use repeated mulx
    def apply_alpha(j, v):
        for _ in range(j % q):
            v = mulx(v, coeffs, p)
        return v
    def vadd(a, b): return tuple((x + y) % p for x, y in zip(a, b))
    def vneg(a): return tuple((-x) % p for x in a)
    def comp(g, h):
        j, v = g; k, w = h
        return ((j + k) % q, vadd(v, apply_alpha(j, w)))
    def inv(g):
        j, v = g; ji = (-j) % q
        return (ji, vneg(apply_alpha(ji, v)))
    e0 = tuple([1] + [0] * (d - 1))
    states = [(1 % q, identv), (0, e0)]
    gens = []
    for s in states:
        for g in (s, inv(s)):
            if g not in gens:
                gens.append(g)
    ident = (0, identv)
    ball = {ident}; fr = [ident]; sizes = {}
    for R in range(1, 9):
        nxt = []
        for x in fr:
            for g in gens:
                y = comp(g, x)
                if y not in ball:
                    ball.add(y); nxt.append(y)
                    if len(ball) > ball_cap:
                        return {'q': q, 'p': p, 'd': d, 'order': order,
                                'status': 'BALL_CAP'}
        fr = nxt; sizes[R] = len(ball)
    lin = set(j for j, v in ball)
    mid = [v for j, v in ball if j == 0]
    # identity-coset orbits under scalar alpha
    orbs = set()
    for v in mid:
        if all(x == 0 for x in v):
            orbs.add('zero'); continue
        orb = frozenset(apply_alpha(k, v) for k in range(q))
        orbs.add(orb)
    # fixed-free check: no nonzero fixed vector of alpha^k for k=1..q-1
    # (holds for roots of Phi_q irreducible factor if order q)
    E = (len(lin) - 1) + len(orbs)
    b8 = sizes[8]; b7 = sizes[7]
    beta = math.log(b8) / 8; ratio = b8 / b7; sat = b8 / order
    # Shannon entropy of class distribution from counts (nonid each coset class? fixed-free => each coset one class; count ball elements per j + identity orbit masses)
    counts_nonid = {}
    for j, v in ball:
        if j != 0: counts_nonid[j] = counts_nonid.get(j, 0) + 1
    orbit_counts = {}
    for v in mid:
        if all(x == 0 for x in v):
            key = ('zero',)
        else:
            key = min(tuple(apply_alpha(k, v)) for k in range(q))
        orbit_counts[key] = orbit_counts.get(key, 0) + 1
    class_counts = list(counts_nonid.values()) + list(orbit_counts.values())
    N = len(ball)
    H = -sum((c / N) * math.log(c / N) for c in class_counts if c > 0)
    return {
        'q': q, 'p': p, 'd': d, 'order': order,
        'ball_sizes': sizes, 'B8': b8,
        'beta': beta, 'last_ratio': ratio, 'saturation': sat,
        'lin_met': len(lin), 'nonzero_orbits_hit': len(orbs) - 1,
        'E_cl_B8': E, 'H_class': H,
        'stage1_ball': bool(beta > 0.6 and ratio > 1.5 and sat < 0.5),
        'E_le_16': E <= 16,
        'H_ge_log17': H >= math.log(17),
    }


def main():
    t0 = time.time()
    seeds = []
    for q in range(3, 16):
        for p in [2, 3, 5, 7, 11, 13]:
            if math.gcd(p, q) != 1:
                continue
            # degree ord_q(p)
            d = 1
            while pow(p, d, q) != 1:
                d += 1
                if d > 20:
                    break
            # only consider irreducible factor degree equal to d (or full Phi_q factor)
            try:
                deg, coeffs = factor_poly_coeffs(q, p)
            except Exception:
                continue
            # factor chosen is irreducible factor; roots may have order dividing q,
            # Phi_q ensures order q over field if factor is from Phi_q
            r = analyze(q, p, deg, coeffs)
            if r is not None:
                r['phi_degree'] = d
                seeds.append(r)
                print(q, p, deg, r.get('B8'), r.get('beta'), r.get('last_ratio'),
                      r.get('E_cl_B8'), r.get('stage1_ball'), r.get('E_le_16'), flush=True)
    out = {'generated_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
           'elapsed_seconds': round(time.time() - t0, 2),
           'n_seeds': len(seeds),
           'positive_group_seeds': [s for s in seeds if s.get('stage1_ball') and s.get('E_le_16')],
           'seeds': seeds}
    json.dump(out, open(os.path.join(OUT, 'abstract_group_seed_cloud.json'), 'w'), indent=1)
    print('wrote abstract_group_seed_cloud.json n=', len(seeds),
          'positive=', len(out['positive_group_seeds']))


if __name__ == '__main__':
    main()
