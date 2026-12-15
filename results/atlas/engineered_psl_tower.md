# An engineered tower: PSL2(q) local factors

The design attempt for a group that defeats the sieve, built from
local factors chosen to minimize the local class and cycle-type
variety.

## Rationale

The cycle-type sieve's stage 2 is bounded by the number of cycle
types of the local factors.  Alternating groups have \(p(d)\sim
e^{c\sqrt d}\) cycle types.  The groups \(\mathrm{PSL}_2(q)\), acting
on the projective line of \(q+1\) points, have only \(O(q)\) classes
and very few cycle types:

| \(q\) | 5 | 7 | 8 | 9 | 11 | 13 |
|---|---|---|---|---|---|---|
| classes of PSL2(q) | 5 | 6 | 9 | 7 | 8 | 9 |
| degree | 6 | 8 | 9 | 10 | 12 | 14 |

At the same degree, \(\mathrm{PSL}_2(q)\) is much more class-poor
than \(A_{q+1}\): 9 classes against 135 for degree 14.  A tower
\(G_n=\mathrm{PSL}_2(q_n)\wr G_{n-1}\) with growing \(q_n\) is
therefore a principled design for a type-poor ball.

## First test

The tower \(\mathrm{PSL}_2(7)\wr\mathrm{PSL}_2(5)\) on 48 points, with
the compatible two-generator recursion (generators of the projective
line actions exported from GAP via the Borel subgroup):

| R | 6 | 8 | 10 |
|---|---|---|---|
| ball | 1,234 | 9,517 | 71,124 |
| types | 37 | 79 | 146 |
| \(\beta\) | 1.186 | 1.145 | 1.117 |
| \(h_{\text{type}}\) | 0.602 | 0.546 | 0.498 |
| margin | 0.300 | 0.244 | 0.228 |

The margin is positive, \(0.228\) at \(R=10\).  The design did not
produce a type-poor ball at this size; it is a positive instance.

## The growing-\(q\) trend: the design fails

The GAP coset construction is slow at \(q\ge 9\), so the
projective-line action was rebuilt directly in
`psl_action_export.py`: \(\mathbb{F}_q\) arithmetic, the standard
generators, and \(w=\mathrm{diag}(g,g^{-1})\) with \(g\) a
multiplicative generator.  The third generator is necessary for
\(q=p^e\) with \(e>1\): \(x\) and \(y\) alone have entries in the
prime subfield and generate only \(\mathrm{PSL}_2(p)\) (at \(q=9\)
this is \(A_4\) of order 12, visibly preserving
\(\mathbb{P}^1(\mathbb{F}_3)\subset\mathbb{P}^1(\mathbb{F}_9)\)).
Group orders verified by closure: 60, 168, 360, 660, 1092.

To keep the generator count uniform at three, the \(q=7\) tower was
rerun with the same three-generator recursion.  Complete balls at
\(R=7\):

| top \(q\) | N | ball | types | \(h_{\text{type}}\) | margin |
|---|---|---|---|---|---|
| 7 | 48 | 50,232 | 92 | 0.646 | 0.323 |
| 9 | 60 | 46,706 | 80 | 0.626 | 0.269 |
| 11 | 72 | 59,908 | 111 | 0.673 | 0.329 |
| 13 | 84 | 55,348 | 115 | 0.678 | 0.257 |

There is no downward trend in \(h_{\text{type}}\) with \(q\).  The
local class-poorness is swamped by the growth of the permutation
degree: the ball's type variety is dominated by the combinatorics of
composing generators, not by the local class number.  All margins are
positive, so the type sieve proves exponential classes at every
\(q\) tested.

The hypothesis that growing \(\mathrm{PSL}_2(q)\) local factors give a
type-poor ball is not supported by the data.  The design fails at the
radii and degrees accessible here.

Data: `ball_census` under `engineered_psl57_L2` and
`engineered_psl_l2_q{7,9,11,13}_g3`; generator export
`psl_action_export.py`.
