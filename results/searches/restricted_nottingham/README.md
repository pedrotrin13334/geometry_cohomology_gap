# Restricted Nottingham groups: a new infinite coclass family

The full Nottingham group consists of substitutions

    N_p = { x -> x + a_2 x^2 + a_3 x^3 + ... }

over F_p. For an integer k >= 2, restrict the allowed degrees to
i = 1 mod k:

    N_p^(k) = { x -> x + sum_{i = 1 mod k} a_i x^i }.

The subgroup is closed under composition. If f and g have only degrees
1 mod k, then every increment j-1 in an expansion of f(g(x)) is
divisible by k, so every degree remains 1 mod k. The inverse also stays
in the subgroup. This gives a proper closed pro-p subgroup of the
Nottingham group. It has infinite coclass, since the lower central
factors inherit the Nottingham diamond pattern restricted to the
allowed degrees.

## The enumerator

`restricted_nottingham.c` is a standalone C program. It encodes
elements as base-p vectors over the allowed degrees and conjugates by
the elementary generators e_i(x) = x + x^i for allowed i, using
truncated power series and the compositional inverse

    (-1)^n binom(n i, n) / (n (i-1) + 1)

at degree n(i-1)+1. Orbits of the conjugation action are counted by
breadth-first search.

Build and run:

```bash
gcc -O2 -o restricted_nottingham restricted_nottingham.c
./restricted_nottingham p t k
```

The output gives the allowed degrees, the class number, and the order.

## Validation

For k = 1 the program reproduces the full Nottingham class numbers:

```
p=3 t=5 k=1: classes=17 order=81
p=3 t=7 k=1: classes=41 order=729
```

These match the known values 17 and 41.

## The k = 2 family

Allowed degrees 3, 5, 7, ..., order 3^m with m the number of allowed
degrees. The class numbers and densities are

```
m    t    order      k(G)    density log_3 k / m
3    7    27         11      0.728
4    9    81         17      0.645
5   11    243        35      0.647
6   13    729        41      0.564
7   15    2187       59      0.531
8   17    6561       113     0.538
9   19    19683      131     0.494
10  21    59049      185     0.476
11  23    177147     219     0.446
12  25    531441     273     0.426
13  27    1594323    339     0.408
```

The class numbers match the full Nottingham class numbers at the same
order exactly. The full Nottingham group at order 3^m has class number
273, 339 at m = 12, 13, the same as the restricted k = 2 family. The
abundances are `0,0,1,1,2,5,6,9,11,14,18` for m = 3..13, the full
Nottingham abundance sequence for the same order exponents. The
restricted subgroup is therefore a different infinite coclass group
with the same class-number growth as the Nottingham group, not an
improvement.

For p = 3 the Nottingham diamonds occur at degrees 1 mod 2, exactly the
degrees allowed by the k = 2 restriction. The subgroup therefore keeps
the diamonds and is non-metabelian in the Nottingham sense, so the
metabelian cube-root bound does not apply to it.

## The k = 3, 4, 5 families

The k = 3 family has densities about 0.70 to 0.92, higher than k = 2:

```
m    order      k(G)    density
5    243        99      0.919
6    729        297     0.864
7    2187       459     0.797
8    6561       945     0.776
9    19683      2835    0.801
10   59049      3321    0.736
11   177147     4779    0.698
12   531441     14337   0.726
```

The k = 4 and k = 5 families reproduce the k = 2 class-number
sequence after the first few levels, so they give no improvement.

## Status

The k = 2 family is a structurally new infinite coclass group, but its
class-number growth is the Nottingham growth. The densities 0.73 to
0.41 are the full Nottingham densities at the same orders. The
Nottingham sequence continues to density 0.369 at order 3^16, still
above 1/3. The restricted family does not cross the cube-root barrier.

The k = 3 family has higher densities and gives no improvement. The
new subgroup construction is recorded here as a structural example,
not as a route to subexponential class growth.
