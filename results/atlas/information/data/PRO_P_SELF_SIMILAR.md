# Pro-p self-similar families

Two pro-p self-similar families are compared.

**Route UT.** `UT_n(Z_p)` is the pro-p unitriangular group. It acts
on the p-adic flag tree, so it is pro-p self-similar. The finite
quotients `UT_n(Z/p^m)` are the p-groups in the table.

**Route CONG.** The principal congruence subgroup `Gamma(p)` of
`SL_n(Z_p)` is pro-p and acts on the p-adic lattice tree. Its finite
quotients `K_{n,m} = ker(SL_n(Z/p^m) -> SL_n(F_p))` are the p-groups
in the table.

The finite field case `UT_n(F_p)` is included as the baseline for
the unipotent mechanism.

## UT_n(Z/p^m), p = 2

| n | m | order | classes | alpha |
|---:|---:|---:|---:|---:|
| 3 | 2 | 64 | 22 | 0.7432 |
| 4 | 2 | 4096 | 196 | 0.6346 |
| 5 | 2 | 1048576 | 2440 | 0.5626 |
| 3 | 3 | 512 | 92 | 0.7248 |
| 4 | 3 | 262144 | 2128 | 0.6142 |

## UT_n(Z/p^m), p = 3

| n | m | order | classes | alpha |
|---:|---:|---:|---:|---:|
| 3 | 2 | 729 | 105 | 0.7060 |
| 3 | 3 | 19683 | 963 | 0.6948 |

## UT_n(F_p), p = 2

| n | m | order | classes | alpha |
|---:|---:|---:|---:|---:|
| 3 | 1 | 8 | 5 | 0.7740 |
| 4 | 1 | 64 | 16 | 0.6667 |
| 5 | 1 | 1024 | 61 | 0.5931 |
| 6 | 1 | 32768 | 275 | 0.5402 |

## UT_n(F_p), p = 3

| n | m | order | classes | alpha |
|---:|---:|---:|---:|---:|
| 3 | 1 | 27 | 11 | 0.7276 |
| 4 | 1 | 729 | 57 | 0.6134 |
| 5 | 1 | 59049 | 361 | 0.5360 |

## K_{n,m}, p = 2

| n | m | order | classes | alpha |
|---:|---:|---:|---:|---:|
| 2 | 2 | 8 | 8 | 1.0000 |
| 3 | 2 | 256 | 256 | 1.0000 |
| 4 | 2 | 32768 | 32768 | 1.0000 |
| 2 | 3 | 64 | 40 | 0.8870 |
| 3 | 3 | 65536 | 1864 | 0.6790 |

## K_{n,m}, p = 3

| n | m | order | classes | alpha |
|---:|---:|---:|---:|---:|
| 2 | 2 | 27 | 27 | 1.0000 |
| 3 | 2 | 6561 | 6561 | 1.0000 |
| 2 | 3 | 729 | 105 | 0.7060 |

## Reading

The p-adic unitriangular family is class-poorer than its finite
field baseline at the same n. For p=2 the exponent falls from 0.743
at n=3 to 0.563 at n=5 for m=2, and from 0.725 at n=3 to 0.614 at
n=4 for m=3. The field baseline falls from 0.774 at n=3 to 0.540 at
n=6.

The congruence family is class-rich at m=2 because that quotient is
abelian. At m=3 it becomes nonabelian and the exponent falls from
0.887 at n=2 to 0.679 at n=3 for p=2. The p=3, n=2, m=3 value is
0.706.

Both routes are genuine pro-p self-similar families and both show a
decreasing exponent. The decrease is slower than in `A5 wr S_n`, and
the data do not yet show whether the limit is zero. They are the
right testbed for a pro-p class-growth conjecture because they are
self-similar and pro-p without being wreath products of finite
groups.

The next test is to extend the UT table to larger n or m, where the
class number can still be computed by the pc presentation, and to
fit the decay of the exponent.
