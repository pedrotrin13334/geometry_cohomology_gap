# Maximal class towers and the abundance obstruction

A pro-p group is of maximal class if its lower central series has
`|gamma_i : gamma_{i+1}| = p` for all `i >= 2`. Its finite quotients
`G_n` of order `p^n` are the extremal p-groups for few conjugacy
classes: the centre has order `p` and the abelianisation has order
`p^2`, the smallest possible values. This is the natural testbed for
the question of subexponential conjugacy class growth.

## Palfy abundance formula

For a p-group `G` of order `p^(2m+e)`, with `e` in `{0,1}`,

    k(G) = (p^2 - 1) m + p^e + (p^2 - 1)(p - 1) a(G),

where `a(G) >= 0` is the abundance.

Poland's theorem: if `a(G) = 0`, then `G` has maximal class and order at
most `p^(p+2)`. Hence along any infinite tower the abundance must
become positive after level `n = p + 2`. The question is how fast it
must then grow.

## The p = 3 main line has an exact formula

The coherent tower is defined by the pc presentation

    G_n = < F_1, ..., F_n |
      F_1^3 = 1,
      F_j^3 = F_{j+2}^2 F_{j+3}       for 2 <= j <= n-3,
      F_{n-2}^3 = F_n^2,
      F_{n-1}^3 = F_n^3 = 1,
      [F_j, F_1] = F_{j+1}            for 2 <= j <= n-1,
      [F_n, F_1] = 1,
      [F_j, F_i] = 1                  for 2 <= i < j <= n >.

The quotient `G_n / <F_n>` is `G_{n-1}`, so the groups form an inverse
system. Their class numbers are

    k(G_n) = 3^(n-2) + 8,     n >= 3.

This was verified exactly for `n = 3, ..., 12` by direct GAP
computation (order 3^12 = 531441 at the last level). The script is
`mainline3.g`. The formula means the main line has asymptotically
maximal class growth: `k(G_n) ~ |G_n| / 9`.

## SmallGroups tree for p = 3

All groups of maximal class of order `3^n`, `n <= 7`, with their class
numbers and the parent `G/Z(G)` (the parent id refers to the same level
`n-1`). The children of the main line are the only groups that extend
to the next level.

```
level 3:  id 3,4        k=11
level 4:  id 7-10       k=17        parent 3
level 5:  id 25-27      k=35        parent 9
          id 28-30      k=19        parent 9
level 6:  id 95-98      k=89        parent 26
          id 99-101     k=41        parent 26
level 7:  id 386-388    k=251       parent 95
          id 389-391    k=107       parent 95
```

The minimal class numbers at each level are `11, 17, 19, 41, 107`.
They are attained by different groups and do not form a coherent
sequence. The groups with `k = 19` at level 5 have no maximal class
descendant at level 6. The unique infinite path is the main line
`11, 17, 35, 89, 251`, with `k = 3^(n-2) + 8`.

## p = 5 and p = 7: the abundance-zero chain

For p = 5 (Poland threshold `p + 2 = 7`):

```
n   groups   maximal class   class number values        minimum
4      15          4         49                         49
5      77          9         53, 149                    53
6     684         39         73, 169, 649               73
7   34297         99         77, 173, 269, 653, 749, 3149   77
```

The minimum is attained by `a = 0` groups at every level through
`n = 7`. The `a = 0` groups at level 7 (ids 1361-1384, 24 groups)
descend from the `a = 0` groups at level 6 (parent class number 73).
At level 8, Poland's theorem forces `a >= 1`, so the minimal possible
class number is at least

    k = 24*4 + 1 + 96 = 193.

For p = 7 (Poland threshold 9):

```
n   groups   maximal class   class number values        minimum
4      15          4         97                         97
5      83         11         103, 391                   103
6     860         43         145, 433, 2449             145
```

Again the minimum has `a = 0` and the chain is coherent through the
computed range.

The pattern is exactly Poland's bound: abundance zero survives to
level `p + 2` and must die at the next level. It does not give a
subexponential tower, because after the death of `a = 0` the abundance
has to grow, and in the p = 3 case the growth is exponential
(`0, 0, 0, 1, 4, 14, 44, 135, 408` for `n = 3, ..., 11`).

## Affine unitriangular extensions

The split extension of `UT_d(F_p)` by its natural module is
`UT_{d+1}(F_p)`. Its class numbers grow exponentially with density
about `1/2`:

```
p=2:  UT_3 2^3 k=5;   UT_4 2^6 k=16;  UT_5 2^10 k=61;
      UT_6 2^15 k=275; UT_7 2^21 k=1430
p=3:  UT_3 3^3 k=11;  UT_4 3^6 k=57;  UT_5 3^10 k=361
```

Non-split extensions of `UT_3(F_p)` by its natural module (order
`p^6`) were enumerated over all groups in the SmallGroups library with
a faithful action:

```
p=2:  8 extensions, k in {13, 16}, minimum 13 (SmallGroup(64,32-35))
p=3:  8 extensions, k in {41, 57}, minimum 41 (SmallGroup(729,411-414))
```

The minimum equals the global minimum class number at these orders.
This is a genuine lowering, but the construction needs about `d`
generators at dimension `d`, so it does not give a finitely generated
pro-p tower. The congruence-subgroup quotients of `SL_2(Z_p)` behave
the same way: for p = 3 the Sylow p-subgroups of `SL_2(Z/3^n)` have
orders `3^4, 3^7, 3^10` and class numbers `17, 59, 185`, i.e. density
approaching `1/3`.

## Reproduce

* `mainline3.g`: builds the p = 3 main line and verifies
  `k(G_n) = 3^(n-2) + 8` for `n = 3..12`.
* `smallgroups_stats.g`: prints the maximal class tree statistics for
  p = 3, 5, 7 using the SmallGroups library.
* `affine_search.g`: enumerates the affine extensions of `UT_3`.
* `ut_sl.g`: class numbers of `UT_n(F_p)` and congruence subgroups.

The p = 5 and p = 7 tables use `AllSmallGroups(5^n)` and
`AllSmallGroups(7^n)`, which are available through `5^7` and `7^6`
(identification is not available for orders 5^6 and 7^5).
