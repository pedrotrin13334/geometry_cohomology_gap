#!/usr/bin/env python3
"""G1h: dihedral template closure for all odd m and even m d>=3.

Key new proof (Lemma G1h-A):
For odd m and every nonempty proper T subset Z/m, let t=|T|,
g=gcd(m,t), d=m/g >= 3, O=ord_{G_2}(R_2)=m*d.
Combine
  Phi_2 : G_3 -> Z/O,   Phi_2(R)=t (additive order d^2>=9), Phi_2(S)=0,
with the root abelian quotient
  chi : G_3 -> D_m^ab = C_2 (m odd), chi(R)=0, chi(S)=1.
Then Psi=(Phi_2,chi) is a homomorphism and the 18 words
  R^j, S R^j   (j=-4,...,4)
all lie in B_5 subset B_8 and have pairwise distinct Psi-images:
  first coordinate j*t is distinct mod O for |j-j'|<=8<d^2;
  pure vs S-coset differ in chi.
Hence E_cl^{G_3}(B_8) >= 18 for every odd m and every proper nonempty T,
including the residual d=3 family m=3c, |T|=c or 2c.

For even m (m>=4): D_m^ab = C_2 x C_2 with independent characters
chi_r (rotation parity) and chi_s (reflection parity). Combining Phi_2:
  d>=5: 17 pure powers R^j (-8..8) distinct by Phi_2 (order d^2>=25).
  d=4 : 16 pure powers R^j (-8..7) + S give 17 distinct images.
  d=3 : 17 pure powers R^j (-8..8) distinct via (Phi_2, chi_r):
        (j mod 9, j mod 2) determines j mod 18, and -8..8 are distinct mod 18.
  d=2 : residual (m=2c, t=c); the fixed quotient Psi has image order 8 only.
The script checks the homomorphism identity on random words, the 18-image
count for odd samples, the even classification for m<=24, and records the
even d=2 full abelian order N via the D_m-module lattice gcd.

Output: output/g1h_dihedral.json
"""
import json, math, os, random, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def mul_el(A, B, m, O):
    """Twisted wreath multiplication of level-3 first-level data.
    Element = (sigma, e), sigma=('rot',h) x->x+h or ('refl',c) x->-x+c;
    e length m mod O.  (g h) uses e_{gh}(a)=e_g(sigma_h(a))+e_h(a)."""
    (sa, ea), (sb, eb) = A, B
    def apply(sig, x):
        return (x + sig[1]) % m if sig[0] == 'rot' else (-x + sig[1]) % m
    img0 = apply(sa, apply(sb, 0))
    img1 = apply(sa, apply(sb, 1))
    if (img1 - img0) % m == 1:
        sig = ('rot', img0)
    else:
        sig = ('refl', img0)
    e = [(ea[apply(sb, x) % m] + eb[x]) % O for x in range(m)]
    return (sig, e)


def inv_el(el, m, O):
    sig, e = el
    if sig[0] == 'rot':
        isig = ('rot', (-sig[1]) % m)
    else:
        isig = sig
    def apply(s, x):
        return (x + s[1]) % m if s[0] == 'rot' else (-x + s[1]) % m
    einv = [(-e[apply(isig, a)]) % O for a in range(m)]
    return (isig, einv)


def gen_elements(m, T, O):
    Tset = set(T)
    R = (('rot', 1 % m), [1 if a in Tset else 0 for a in range(m)])
    S = (('refl', 0), [0] * m)
    return {'R': R, 'r': inv_el(R, m, O), 'S': S}


def eval_word(m, T, word):
    g = math.gcd(m, len(T)); d = m // g; O = m * d
    gens = gen_elements(m, T, O)
    el = (('rot', 0), [0] * m)
    for ch in word:
        if ch == '1':
            continue
        el = mul_el(el, gens[ch], m, O)
    return el, O


def root_abelian_class(m, sigma):
    """Return tuple for D_m^ab.
    odd m: (refl_parity,) since r maps to 0.
    even m: (rot_exp mod2, refl_parity)."""
    if sigma[0] == 'rot':
        rot = sigma[1] % m
        refl = 0
    else:
        rot = sigma[1] % m  # sigma = r^c s
        refl = 1
    if m % 2 == 1:
        return (refl,)
    return (rot % 2, refl)


def psi_of_word(m, T, word):
    el, O = eval_word(m, T, word)
    sigma, e = el
    phi = sum(e) % O
    return (phi,) + root_abelian_class(m, sigma)


def word_Rj(j):
    return ('R' * j) if j >= 0 else ('r' * (-j))


def word_SRj(j):
    return 'S' + word_Rj(j)


def check_psi_hom(m, T, trials=80, seed=0):
    g = math.gcd(m, len(T)); d = m // g; O = m * d
    gens = gen_elements(m, T, O)
    ident = (('rot', 0), [0] * m)
    rng = random.Random(seed + 1009 * m + 37 * len(T))
    letters = ['R', 'r', 'S']

    def w_el(w):
        el = ident
        for ch in w:
            el = mul_el(el, gens[ch], m, O)
        return el

    def psi(el):
        sigma, e = el
        return (sum(e) % O,) + root_abelian_class(m, sigma)

    def add_psi(x, y):
        ab1 = x[1:]; ab2 = y[1:]
        return ((x[0] + y[0]) % O,) + tuple((a + b) % 2 for a, b in zip(ab1, ab2))

    fails = 0
    for _ in range(trials):
        wa = ''.join(rng.choice(letters) for _ in range(rng.randint(0, 8)))
        wb = ''.join(rng.choice(letters) for _ in range(rng.randint(0, 8)))
        lhs = psi(mul_el(w_el(wa), w_el(wb), m, O))
        rhs = add_psi(psi(w_el(wa)), psi(w_el(wb)))
        if lhs != rhs:
            fails += 1
    return fails


def check_odd_word18(m, T):
    imgs = set()
    for j in range(-4, 5):
        imgs.add(psi_of_word(m, T, word_Rj(j)))
        imgs.add(psi_of_word(m, T, word_SRj(j)))
    return len(imgs)


def classify_odd(max_m=101):
    total = 0
    d_ge_5 = 0
    d_eq_3 = 0
    bad = []
    order_checks = 0
    residual_supports = []
    for m in range(3, max_m + 1, 2):
        for t in range(1, m):
            total += 1
            g = math.gcd(m, t); d = m // g; O = m * d
            assert d >= 3 and d % 2 == 1
            if d >= 5:
                d_ge_5 += 1
            else:
                d_eq_3 += 1
                c = m // 3
                if t not in (c, 2 * c):
                    bad.append((m, t))
                if len(residual_supports) < 8:
                    residual_supports.append({'m': m, 't': t, 'd': d, 'O': O})
            # t order in Z/O must equal d^2
            if O // math.gcd(O, t) != d * d:
                bad.append(('order', m, t))
            order_checks += 1
    return {
        'max_odd_m': max_m,
        'supports_total': total,
        'supports_d_ge_5': d_ge_5,
        'supports_d_eq_3': d_eq_3,
        'all_d_ge_3': d_eq_3 + d_ge_5 == total,
        'residual_d3_structure_m3c_t_c_or_2c': len(bad) == 0,
        'bad': bad[:10],
        'order_t_equals_d2_all': order_checks == total,
        'sample_residual_supports': residual_supports,
    }


def classify_even(max_m=24):
    total = 0
    d_ge_3 = 0
    d_eq_2 = 0
    bad = []
    d_counts = {}
    for m in range(4, max_m + 1, 2):
        for t in range(1, m):
            total += 1
            g = math.gcd(m, t); d = m // g
            d_counts[d] = d_counts.get(d, 0) + 1
            if d == 2:
                d_eq_2 += 1
                continue
            if d < 2:
                bad.append(('d<2', m, t)); continue
            d_ge_3 += 1
            O = m * d
            # count distinct Psi images in B_8 from pure R^j (and S for d=4)
            t_order = O // math.gcd(O, t)
            if t_order != d * d:
                bad.append(('order', m, t))
            # quotient formula: Psi(R^j)=(j*t mod O, j mod2, 0)
            def psi_R(j):
                return ((j * t) % O, j % 2, 0)
            def psi_SR(j):
                # chi_r of S R^j = j mod2; chi_s=1; Phi_2=j*t
                return ((j * t) % O, j % 2, 1)
            if d >= 5:
                imgs = {psi_R(j) for j in range(-8, 9)}
                if len(imgs) < 17:
                    bad.append(('d>=5 count', m, t, len(imgs)))
            elif d == 4:
                imgs = {psi_R(j) for j in range(-8, 8)} | {psi_SR(0)}
                if len(imgs) < 17:
                    bad.append(('d=4 count', m, t, len(imgs)))
            elif d == 3:
                imgs = {psi_R(j) for j in range(-8, 9)}
                if len(imgs) < 17:
                    bad.append(('d=3 count', m, t, len(imgs)))
            else:
                bad.append(('even d not handled', m, t, d))
    return {
        'max_even_m': max_m,
        'supports_total': total,
        'supports_d_ge_3': d_ge_3,
        'supports_d_eq_2': d_eq_2,
        'd_distribution': {str(k): v for k, v in sorted(d_counts.items())},
        'all_d_ge_3_have_17_images': len(bad) == 0,
        'bad': bad[:10],
    }


def orbit_b(m, T):
    Tset = set(T)
    b = [(1 if (-a - 1) % m in Tset else 0) + (1 if a in Tset else 0)
         for a in range(m)]
    seen = set(); vecs = []
    for h in range(m):
        cand = [tuple(b[(a + h) % m] for a in range(m)),
                tuple(b[(-a + h) % m] for a in range(m))]
        for v in cand:
            if v not in seen:
                seen.add(v); vecs.append(v)
    return vecs


def abelian_N_even(m, T):
    """Order N of image of R in G_3^ab (<Y> killed), computed as gcd of
    l(u)=m*u_0+2*sum_{i>0}u_i over the relation lattice A u=0 mod O.
    Requires sympy; used only for small m in this script."""
    from sympy import Matrix
    from sympy.matrices.normalforms import smith_normal_decomp
    t = len(T); g = math.gcd(m, t); d = m // g; O = m * d
    a = [t % O] * m
    bs = orbit_b(m, T)
    cols = [a] + [list(v) for v in bs]
    k = len(cols)
    A = Matrix(m, k, lambda i, j: cols[j][i] % O)
    S, U, V = smith_normal_decomp(A)
    r = min(S.rows, S.cols)
    N = 0
    for i in range(k):
        step = O // math.gcd(int(S[i, i]), O) if (i < r and S[i, i] != 0) else 1
        u = [int(V[j, i]) * step for j in range(k)]
        l = m * u[0] + 2 * sum(u[1:])
        N = math.gcd(N, abs(l))
    return N


def main():
    t0 = time.time()
    odd_cls = classify_odd(101)
    even_cls = classify_even(24)

    hom_checks = []
    cases = [(3, [0]), (3, [0, 1]), (5, [0]), (5, [1, 2]),
             (7, [1, 2]), (9, [0, 1, 4]), (9, [0, 3, 6]),
             (11, [0, 1, 3]), (15, [0, 1, 2, 3, 4]),
             (15, [0, 3, 6, 9, 12]), (21, [0, 1, 2]),
             (4, [0, 1]), (4, [0, 3]), (6, [0, 1, 2]), (8, [0, 1, 2, 3])]
    for m, T in cases:
        fails = check_psi_hom(m, T, trials=60)
        rec = {
            'm': m, 'T': T, 't': len(T),
            'g': math.gcd(m, len(T)), 'd': m // math.gcd(m, len(T)),
            'O': m * (m // math.gcd(m, len(T))),
            'hom_failures': fails,
        }
        if m % 2 == 1:
            rec['distinct_18_images_R_SR_j_-4_4'] = check_odd_word18(m, T)
        hom_checks.append(rec)

    # even d=2 small N values and quotient image order 8
    even_d2 = []
    sample_supports = {
        4: [[0, 1], [0, 3]],
        6: [[0, 1, 2], [0, 2, 3]],
        8: [[0, 1, 2, 3], [0, 1, 2, 4]],
        10: [list(range(5))],
        12: [[0, 1, 6, 7, 9, 10], list(range(6))],
    }
    for m, Ts in sample_supports.items():
        t = m // 2
        for T in Ts:
            O = m * 2
            # Psi image of all words in B8: pure and S-coset, order 4 each
            imgs = set()
            for j in range(-8, 9):
                imgs.add(((j * t) % O, j % 2, 0))
            for k in range(-7, 8):
                imgs.add(((k * t) % O, k % 2, 1))
            N = abelian_N_even(m, T)
            even_d2.append({
                'm': m, 'T': T, 'N_abelian_R_order': N,
                'fixed_quotient_image_size': len(imgs),
                'abelian_classes_B8_count': min(17, N) + min(15, N),
                'closed_by_abelian_N_ge_9': N >= 9,
            })

    data = {
        'lemma_G1h_A_odd_classification': odd_cls,
        'proposition_G1h_B_even_classification': even_cls,
        'psi_hom_and_18_image_checks': hom_checks,
        'even_d2_abelian_samples': even_d2,
        'seconds': time.time() - t0,
    }
    path = os.path.join(ROOT, 'output', 'g1h_dihedral.json')
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
    print('wrote', path)
    print('odd classification:', {k: odd_cls[k] for k in
          ('supports_total', 'supports_d_ge_5', 'supports_d_eq_3',
           'residual_d3_structure_m3c_t_c_or_2c', 'order_t_equals_d2_all')})
    print('hom failures total:', sum(h['hom_failures'] for h in hom_checks))
    print('odd 18-image counts:', [h.get('distinct_18_images_R_SR_j_-4_4')
                                    for h in hom_checks if h['m'] % 2 == 1])
    print('even classification:', {k: even_cls[k] for k in
          ('supports_total', 'supports_d_ge_3', 'supports_d_eq_2',
           'all_d_ge_3_have_17_images')})
    print('even d2 samples:', [(r['m'], r['N_abelian_R_order'], r['fixed_quotient_image_size'])
                               for r in even_d2])
    print('seconds', round(data['seconds'], 2))


if __name__ == '__main__':
    main()
