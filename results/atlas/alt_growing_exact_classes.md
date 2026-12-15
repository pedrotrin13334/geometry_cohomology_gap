# Exact-class sampling in the 6-ball of W_3

This note records the first exact-class measurement for the growing
alternating tower, at the diagonal level.  It upgrades the cycle-type
census by resolving the split classes of the local factors.

## Model

\(W_3=A_7\wr A_6\wr A_5\) acting on \(210\) points, with the
compatible two-generator recursion
\(x_d=(a_d,1,\dots,1)x_{d-1}\),
\(y_d=(b_d,\dots,b_d)y_{d-1}\).

## Invariant

For \(g\in W_3\) with top block permutation \(\sigma\) on \(30\) points,
the pair

- the class of \(\sigma\) in \(A_6\wr S_5\), and
- the wreath class data of \(g\) over \(A_7\wr S_{30}\),

is a conjugacy invariant of \(W_3\).  Conjugacy in \(W_3\) implies
conjugacy in both larger wreath products, so distinct values give
distinct \(W_3\)-classes.  The local products are classified exactly,
including the split classes: \((5)\) in \(A_5\), \((5,1)\) in \(A_6\),
and \((7)\) in \(A_7\).  The split class is distinguished by the sign
of a conjugator to a canonical representative.

This is a lower bound for the class count, not the exact \(W_3\)
class count, because the top groups are enlarged to symmetric groups.

## Data

| R | ball | exact invariants | cycle types |
|---|---|---|---|
| 0 | 1 | 1 | 1 |
| 1 | 5 | 4 | 3 |
| 2 | 17 | 10 | 5 |
| 3 | 53 | 17 | 9 |
| 4 | 161 | 37 | 18 |
| 5 | 485 | 75 | 36 |
| 6 | 1457 | 174 | 79 |

The exact refinement roughly doubles the cycle-type count at every
radius.

## Sampling fraction

The full class number follows from the atlas level computation:
\[
\log|W_3|=268.485,\qquad
\log k(W_3)=0.194067\cdot268.485=52.104,
\]
so the class rate is \(17.368\) nats per level.  The type rate in the
6-ball is \(\log 174/6=0.860\) nats per radius.  The sampling
fraction is
\[
\kappa=\frac{\log 174}{\log k(W_3)}=0.099.
\]
The cycle-type version gave \(\kappa=0.084\).  Both are positive at
this level.

## The exact diagonal

The generalised script `alt_growing_exact_classes_d.py` computes the
same invariant at any depth, with the split classes of \(A_8\) added:
\((7,1)\) and \((5,3)\).  The exact lower bounds on the diagonal
\(R=2D\) are:

| D | model | R | cycle types | exact classes | rate |
|---|---|---|---|---|---|
| 2 | \(A_6\wr A_5\) | 4 | 13 | 16 | 0.693 |
| 3 | \(A_7\wr A_6\wr A_5\) | 6 | 79 | 174 | 0.860 |
| 4 | \(A_8\wr A_7\wr A_6\wr A_5\) | 8 | 535 | 1,107 | 0.879 |

The exact rate rises and stabilises near \(0.88\) per unit radius.
The refinement factors over cycle types are \(1.23\), \(2.20\),
\(2.07\).

The sampling fraction \(\kappa=\log(\text{exact})/\log k(W_D)\)
decays along the tower: \(0.322\), \(0.099\), \(0.017\).  That is
expected: the full class number grows super-exponentially, while the
ball classes grow exponentially.  \(\kappa\) is therefore not the
right universal invariant.  The stable quantity is the class entropy
rate \(\log(\text{exact})/R\).  Equivalently, with the near-free ball
entropy \(h_{\text{ball}}\approx\log3=1.099\), the entropy gap at
\(D=4\) is
\[
h_{\text{fibre}}=h_{\text{ball}}-h_{\text{type}}\approx0.22>0.
\]

## Status

The exact diagonal is measured through \(D=4\).  The next steps are
the same measurement across the atlas families, normalised by the
class entropy rate rather than by \(\kappa\), and the proof of the
class-production lemma.  Scripts: `alt_growing_exact_classes.py`
(the original \(W_3\) run) and `alt_growing_exact_classes_d.py`
(the general run).  Data: the `ball_census` table of
`atlas.sqlite`, and the JSON/TSV files
`alt_growing_exact_classes*.{json,tsv}`.
