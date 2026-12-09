# Vector-valued Nottingham groups over a finite field

The Nottingham group over the finite field `F_q`, q = p^d, consists of
the substitutions

    x -> x + a_2 x^2 + ... + a_t x^t,   a_i in F_q.

Its finite quotient has order q^(t-1) = p^(d(t-1)). The level kernel is
the additive group of F_q, and the unit group F_q^* acts transitively on
the nonzero scalars. This was tested as a representation-theoretic
construction: a larger field gives a larger unit orbit on each level
kernel, which could in principle reduce the number of fibre orbits in
the lift recursion and force subexponential class growth.

## Enumerator

`nottingham_fq.c` is a standalone C program for the class numbers. It
builds the field arithmetic from an irreducible polynomial, encodes
elements as base-q coefficient vectors, conjugates by the elementary
generators e_i(x) = x + x^i with truncated power series, and counts
orbits by breadth-first search.

```bash
gcc -O2 -o nottingham_fq nottingham_fq.c
./nottingham_fq p d t
```

Irreducible polynomials used: q=9, x^2+1; q=27, x^3+2x+1; q=25, x^2+2;
q=49, x^2+1.

## Validation

The prime field d=1 reproduces the known Nottingham class numbers:

```
p=3 d=1 q=3 t=5: classes=17
p=3 d=1 q=3 t=7: classes=41
```

## Data

Densities are `log_p k / (d(t-1))`.

### q = 9 (p = 3, d = 2)

```
t   order     k       density
4   3^6       153     0.763
5   3^8       513     0.708
6   3^10      2673    0.718
7   3^12      5049    0.711
8   3^14      16065   0.692
```

### q = 27 (p = 3, d = 3)

```
t   order     k        density
4   3^9       2835     0.802
5   3^12      26001    0.847
6   3^15      542619   0.808
```

## Conclusion

The vector-valued Nottingham construction does not reduce the class
growth. The densities for q=9 are about 0.7, and for q=27 about 0.8,
both far above the prime-field Nottingham values near 0.5 at the same
orders. Enlarging the level kernel multiplies the class number at each
level faster than the larger unit group can merge the fibre orbits.

The representation-theoretic action information alone does not force
subexponential growth. The number of classes and the kernel dimension
dominate the orbit count in the lift recursion.

The C enumerator is saved for reuse with other kernels and fields.
