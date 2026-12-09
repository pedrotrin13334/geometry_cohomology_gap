# Nottingham quotient class numbers

The finite Nottingham quotient of order `p^(t-1)` consists of the
substitutions

    x -> x + a_2 x^2 + ... + a_t x^t

over `F_p`. The package function `NottinghamClassNumber(p,t)` calls the C
kernel `src/nottingham_classes.c`, which encodes elements as base-`p`
coefficient vectors, conjugates by the elementary generators
`e_i(x) = x + x^i`, and counts orbits by breadth-first search.

The class numbers satisfy P. Hall's formula

    k(G) = (p^2-1) n + p^e + (p^2-1)(p-1) a,

where `|G| = p^(2n+e)` and `a` is the abundance. For `p = 3` and order
exponent `T`, the computed values are in `abundance.csv`. Palfy's
published abundance formula covers `T <= 3p+1 = 10`. The values for
`T = 11` through `T = 17` are new.

## Reproduce

From the package root:

```bash
make
gap -q -A results/searches/nottingham/export_nottingham.g
```

The export script prints the class number and abundance for each order
exponent and can be redirected to a CSV file.

The standalone OpenMP enumerator is faster:

```bash
cd results/searches/nottingham/standalone
make
OMP_NUM_THREADS=8 ./nottingham_omp 3 18    # order 3^17
```

The argument `T` gives the quotient of order `3^(T-1)`. Reference times
on eight threads: `T=14` 22 seconds, `T=15` 51 seconds.

## Growth of the level-quotient class numbers

The table now reaches order exponent 18. For `p=3` the class numbers at
order exponents 2 to 18 are

    9, 11, 17, 35, 41, 59, 113, 131, 185, 219, 273, 339, 441, 459, 657, 963, 1161

and the abundances are

    0, 0, 0, 1, 1, 2, 5, 6, 9, 11, 14, 18, 24, 25, 37, 56, 68.

The density log k/(n log 3) falls from 0.4459 at n = 11 to 0.3691 at
n = 16, 0.3678 at n = 17 and 0.3569 at n = 18. The last decrement is
0.0109, so the density is not monotonically flattening. The ratio
`k/n^3` falls to 0.136 at n = 15, then rises through 0.160 at n = 16 to
0.196 at n = 17 and 0.199 at n = 18. The `T=18` value rejected the
cubic prediction of 755 and the period-3 prediction of 819. The
exponential fit predicted 1123 and is closest at n = 17. No clean limit
has emerged. The split counts oscillate (`S_17 = 153`, `S_18 = 99`), so
the density fluctuates with them. The natural tower remains far ahead
of the base-12 cloud tower at the same order, 1161 against 3465 at
`3^18`.

For `p=5` the small table is in `p5_abundance.csv`:

| order exponent `n` | classes | abundance | density |
|---|---|---|---|
| 3 | 29 | 0 | 0.6974 |
| 4 | 49 | 0 | 0.6045 |
| 5 | 53 | 0 | 0.4934 |
| 6 | 73 | 0 | 0.4443 |
| 7 | 173 | 1 | 0.4574 |
| 8 | 193 | 1 | 0.4087 |
| 9 | 293 | 2 | 0.3921 |
| 10 | 313 | 2 | 0.3570 |
| 11 | 413 | 3 | 0.3402 |

The `p=5` abundance follows `max(0, floor((n-5)/2))` on all nine
computed points, so the class numbers grow linearly in the order
exponent, with density falling to 0.34. The whole computed range is
inside Palfy's proven range `T <= 3p+1 = 16`, so these values test the
enumerator against the published formula rather than extending it.
The `p=3` values beyond `T = 10` are the new ones.

## Palfy's formula and the deviation beyond it

Palfy proves the abundance for order exponent `n <= 3p+1`:

    a(n) = 0                                     n <= p+1
    a(n) = floor((n-p)/2)                        p+2 <= n <= 2p+1
    a(n) = p floor((n-2p)/2) + floor((n-p)/2)    2p+2 <= n <= 3p+1

The computed values reproduce this exactly on the whole proven range,
for `p=3` at `n = 2..10` and for `p=5` at `n = 3..11`. This is an
independent correctness check of the enumerator against the theorem.
The script `palfy_check.py` prints the comparison and the deviation
table, with output in `palfy_check.out`.

Beyond `n = 3p+1` define the deviation from the continuation of
Palfy's third branch, `d(n) = a(n) - A(n)`. For `p=3`:

| n | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|
| a | 11 | 14 | 18 | 24 | 25 | 37 | 56 | 68 |
| A | 10 | 13 | 14 | 17 | 18 | 21 | 22 | 25 |
| d | 1 | 1 | 4 | 7 | 7 | 16 | 34 | 43 |

The deviation increments are `1, 0, 3, 3, 0, 9, 18, 9`. The splitting
counts `S_n = (K_n - K_{n-1})/2` are `17, 27, 33, 51, 9, 99, 153, 99`.
Hall's formula forces the extra split classes beyond Palfy's baseline,
which is 9 for odd `n` and 27 for even `n`, to equal `8 d'(n)`. The
deviation is therefore exactly the count of classes that split beyond
Palfy's count, and the ramification dumps confirm it: at `t = 13, 14,
16` the extra split classes number 24, 24, 72, which is `8` times the
increments 3, 3, 9. At `n = 17` the extra split count is 144, which is
`8` times the increment 18, and at `n = 18` it is 72, which is `8`
times the increment 9. `splits/ram_analysis.py` regenerates the
per-depth table in `splits/ram_analysis.out` from the split dumps.

The equal pairs (13, 14) and (16, 17) suggested the pattern `3, 3, 9,
9, 27, 27, ...`, which predicted `d(17) = 25`, `S_17 = 81` and
`K(17) = 819`. The computed value is `K(17) = 963`, with the increment
continuing as 18 rather than 9. The pair pattern is rejected. The cubic
fit predicted 755 classes and is also rejected. At `n = 18` the
increment drops back to 9, so the increments oscillate rather than
follow a monotone pattern.

The density is not monotonically flattening. It is 0.3691 at `n = 16`,
0.3678 at `n = 17` and 0.3569 at `n = 18`, a decrement of 0.0109 over
the last step. Over the whole range `n = 11..18` it falls from 0.4459
to 0.3569. That is still more consistent with a positive limit than
with decay to zero, but no clean limit has emerged, because the split
counts oscillate from level to level. Both readings, `K ~ q^alpha` with
a positive `alpha` and the polylogarithmic cubic fit, remain
subexponential. The absolute comparison is decisive in favor of the
natural Nottingham tower at these orders: 1161 against 3465 for the
base-12 cloud tower at `3^18`.

## The p=2 level quotients as a cheap probe

Palfy's range for `p=2` is only `n <= 7`, while the order stays tiny:
order `2^21` has 2,097,152 elements. The `p=2` level quotients are
therefore a cheap probe of the deviation beyond the proven range. The
C enumerator accepts `p=2`, and it reproduces Palfy's formula exactly
at `n <= 7`. The table is in `p2_abundance.csv`, built by
`p2_abundance.py` from `standalone/nottingham_p2_small.out`,
`standalone/nottingham_p2_ext.out` and `standalone/nottingham_p2_ext2.out`.
For `n = 7..29`:

| n | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|
| K | 23 | 37 | 38 | 64 | 65 | 97 | 98 | 160 |
| a | 4 | 8 | 8 | 16 | 16 | 26 | 26 | 46 |

| n | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
|---|---|---|---|---|---|---|---|
| K | 161 | 229 | 230 | 364 | 365 | 457 | 458 |
| a | 46 | 68 | 68 | 112 | 112 | 142 | 142 |

| n | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 |
|---|---|---|---|---|---|---|---|---|
| K | 754 | 755 | 991 | 992 | 1432 | 1433 | 1621 | 1622 |
| a | 240 | 240 | 318 | 318 | 464 | 464 | 526 | 526 |

The abundance is constant on the pairs `(2m, 2m+1)`, and at odd `n`
exactly one class splits. The deviation from Palfy's third branch is
`0` through `n = 7`, then

    1, 1, 6, 6, 13, 13, 30, 30, 49, 49, 90, 90, 117, 117,
    212, 212, 287, 287, 430, 430, 489, 489

at `n = 8..29`. The ratio `a/n^3` is about `0.024` at `n = 28` and
`a/n^2` rises to `0.671`. A cubic fit has `R^2 = 0.983` against
`0.855` for an exponential fit over `n = 8..29`. The fits are not the
main point, because the density falls steadily: it is `0.4418` at
`n = 20`, `0.4147` at `24`, `0.3808` at `28` and `0.3677` at `29`.
That is close to the p=3 density `0.3569` at `n = 18`. The data
therefore favor a common positive exponent near `0.36` to `0.37` for
both primes, that is, polynomial class growth in the group order,
rather than the cubic-in-`n` (polylogarithmic in `q`) reading.

The last levels used the specialized bitmask enumerator
`standalone/nottingham_p2`, which is about `30` times faster than the
generic code. The run at `T=29` took 302 seconds and the run at `T=30`
took 814 seconds on eight threads. A simple alternating recurrence
visible in the early split counts, `S -> 2S - 2` then `S -> S + 6` at
even `n`, fails at `n = 20`, so short-range patterns remain
unreliable. The p=2 sequence is now the longest computed deviation
sequence beyond Palfy's range.

One caveat matters. Jaikin-Zapirain's conjugacy growth function `r_n` is the
maximum over all quotients of index `n`, not only the level quotients.
The level quotients are a subsequence, so their slow growth does
not settle the pro-`p` question for `r_n`. It is a concrete slow-growth
tower and the natural test case for the abundance growth beyond
Palfy's range.
