# The Grigorchuk-alternating hybrid

This note records the first attempt to get both properties at once:
quotient subexponential class growth and infinite-group subexponential
conjugacy growth.  The orbit diagnostic is positive, but the
lamplighter structure of the full wreath product is a negative
obstruction.

## Construction

The finite level group is

    G_d = A_{m_d} wr Gamma_{d-1},

where `Gamma_{d-1}` is the standard Grigorchuk level group acting on
`N = 2^(d-1)` points and `m_d = d+4`.  The generators are the four
lifted Grigorchuk generators plus the two local alternating generators
of `A_{m_d}` in block 0.  The group is the full wreath product
`A_{m_d}^N x| Gamma_{d-1}` and is transitive on the `N m_d` points.

## Quotient side

The Burnside bound is

    p(m_d)^N / |Gamma_{d-1}|
      <= k(G_d) <=
    p(m_d)^N k(Gamma_{d-1}).

Since `N = 2^(d-1)` grows exponentially and `m_d` grows, the base term
dominates the Grigorchuk order for large `d`, and

    alpha_d ~ log p(m_d) / log|A_{m_d}| -> 0.

The small values are 0.475 at m=5, 0.407 at m=6, 0.346 at m=7, 0.312
at m=8, 0.281 at m=9 and 0.259 at m=10.  The quotient side is
plausible.

## Orbit growth

The orbit of the zero vertex in the finite-level hybrid was computed
for `d` up to 18 and word radius 120.  At `d = 18` the ball sizes are

| R | ball | ratio |
|---|---|---|
| 40 | 1,969 | 1.0347 |
| 50 | 2,629 | 1.0258 |
| 60 | 3,289 | 1.0205 |
| 80 | 4,609 | 1.0145 |
| 100 | 5,929 | 1.0113 |
| 120 | 7,249 | 1.0092 |

After `R = 50` the ball grows by about 660 vertices per 10 steps, so
the orbit growth is polynomial, not exponential.  Compare the
growing-alternating-base family, whose ratio stabilized near 1.199
and whose orbit growth was exponential.

## The lamplighter obstruction

The orbit is not the word growth.  The hybrid is the full wreath
product, so the base `A_{m_d}^N` is an independent lamplighter layer:
the top `Gamma_{d-1}` moves the local generators to every block, and
the base elements at different blocks can be set independently.  The
number of base configurations reachable with word length `R` grows
like

    (m_d!)^{B(R)},

where `B(R)` is the orbit ball.  Since `B(R)` is polynomial of
positive degree, `(m_d!)^{B(R)}` is exponential in `R`.  This is the
generalized lamplighter lower bound: the full wreath product of a
nontrivial finite base with an infinite transitive top has exponential
word growth.  Therefore the hybrid fails the infinite-group
subexponential conjugacy growth criterion, despite its polynomial
orbit growth.

## Diagonal tying

The lamplighter comes from the independent base `A_{m_d}^N`.  Tie the
base diagonally: let `A_{m_d}` act by the same element in every
Grigorchuk block.  The level group becomes

    G_d = A_{m_d} x Gamma_{d-1}

with a single diagonal copy of the alternating group.  The base is not
freely settable, so there is no lamplighter.  Choose `m_d = 2^d` so
that the alternating order dominates the Grigorchuk order.

The orbit growth is polynomial.  At `d = 11` the ball at radius 100 is
20,201 with ratio 1.020.  The ratios are 1.105 at R=20, 1.051 at
R=40, 1.034 at R=60, 1.025 at R=80 and 1.020 at R=100.  The increments
grow slowly, so the orbit growth is subexponential.

The quotient exponent decreases toward zero.  Using the exact
Grigorchuk level orders and class numbers,

| d | m | alpha |
|---|---|---|
| 2 | 4 | 0.72453 |
| 3 | 8 | 0.39200 |
| 4 | 16 | 0.24226 |
| 5 | 32 | 0.14735 |
| 6 | 64 | 0.09466 |
| 7 | 128 | 0.06329 |

The alternating factor dominates the order and `alpha_d -> 0`.

This is the first construction with both numerical signatures:
quotient exponent decreasing to zero and polynomial orbit growth
without a lamplighter layer.  The remaining open point is a proof that
the inverse-limit word growth is subexponential.  The finite-level
groups are direct products `A_{m_d} x Gamma_{d-1}`; the inverse limit
with projections `A_{m_d} -> 1` is an extension, and its word growth is
the next theorem to prove.

Files: `diagonal_tied_growth.py`, `.json`, `.tsv` and the logs.

## Consequence

The full hybrid fails because of the lamplighter base.  The diagonal
tying removes it and is the first candidate with both the quotient
decay and subexponential orbit growth.  The remaining task is the
word-growth proof for the inverse limit.  That is now the central open
problem for the both construction.

Files: `hybrid_orbit_growth.py`, `hybrid_orbit_growth.json`,
`hybrid_orbit_growth.tsv`, `diagonal_tied_growth.py`,
`diagonal_tied_growth.json`, `diagonal_tied_growth.tsv`, and the logs.
