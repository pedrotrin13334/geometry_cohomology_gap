# Representation degree distributions and zeta data

For a finite group the number of conjugacy classes equals the
number of irreducible complex representations. The atlas alpha
uses the total count. This report uses the finer degree
distribution $r_n(d)$, which is an invariant of the abstract
group and does not depend on the generating set.

## Method

GAP computes `Irr(P)` for each level group and records the
degree of every irreducible character. The sum of squares
check $\sum_d d^2 r_n(d) = |G_n|$ is applied to every row.

## Results

| source | name | n | log2 order | classes | linear | max d | mean d | entropy | distribution |
|---|---|---|---|---|---|---|---|---|---|
| channel | auto_001223 | 2 | 10.34 | 22 | 4 | 16 | 6.18 | 2.659 | 1^4 2^2 3^4 6^4 8^2 12^5 16^1 |
| channel | auto_002498 | 2 | 10.34 | 22 | 4 | 16 | 6.18 | 2.659 | 1^4 2^2 3^4 6^4 8^2 12^5 16^1 |
| channel | auto_011953 | 2 | 9.34 | 17 | 2 | 12 | 5.29 | 2.676 | 1^2 2^1 3^2 4^4 6^4 8^2 12^2 |
| channel | auto_015357 | 2 | 10.34 | 22 | 4 | 16 | 6.18 | 2.659 | 1^4 2^2 3^4 6^4 8^2 12^5 16^1 |
| channel | auto_022118 | 2 | 10.34 | 22 | 4 | 16 | 6.18 | 2.659 | 1^4 2^2 3^4 6^4 8^2 12^5 16^1 |
| channel | auto_025434 | 2 | 9.34 | 14 | 2 | 12 | 5.86 | 2.468 | 1^2 2^1 3^2 6^4 8^3 12^2 |
| channel | auto_039152 | 2 | 10.34 | 22 | 4 | 16 | 6.18 | 2.659 | 1^4 2^2 3^4 6^4 8^2 12^5 16^1 |
| channel | auto_047678 | 2 | 10.34 | 22 | 4 | 16 | 6.18 | 2.659 | 1^4 2^2 3^4 6^4 8^2 12^5 16^1 |
| named | basilica | 1 | 1.00 | 2 | 2 | 1 | 1.00 | -0.000 | 1^2 |
| named | basilica | 2 | 3.00 | 5 | 4 | 2 | 1.20 | 0.722 | 1^4 2^1 |
| named | basilica | 3 | 6.00 | 13 | 8 | 4 | 1.85 | 1.335 | 1^8 2^2 4^3 |
| named | basilica | 4 | 12.00 | 64 | 16 | 32 | 5.62 | 2.349 | 1^16 2^12 4^12 8^16 16^7 32^1 |
| named | fg3 | 1 | 1.58 | 3 | 3 | 1 | 1.00 | -0.000 | 1^3 |
| named | fg3 | 2 | 6.34 | 17 | 9 | 3 | 1.94 | 0.998 | 1^9 3^8 |
| named | fg3 | 3 | 15.85 | 169 | 9 | 81 | 14.25 | 1.757 | 1^9 3^26 9^78 27^54 81^2 |
| named | grigorchuk | 1 | 1.00 | 2 | 2 | 1 | 1.00 | -0.000 | 1^2 |
| named | grigorchuk | 2 | 3.00 | 5 | 4 | 2 | 1.20 | 0.722 | 1^4 2^1 |
| named | grigorchuk | 3 | 7.00 | 20 | 8 | 4 | 2.20 | 1.571 | 1^8 2^6 4^6 |
| named | grigorchuk | 4 | 12.00 | 61 | 8 | 16 | 6.56 | 2.242 | 1^8 2^10 4^13 8^20 16^10 |
| named | gs3 | 1 | 1.58 | 3 | 3 | 1 | 1.00 | -0.000 | 1^3 |
| named | gs3 | 2 | 4.75 | 11 | 9 | 3 | 1.36 | 0.684 | 1^9 3^2 |
| named | gs3 | 3 | 11.09 | 59 | 9 | 9 | 5.14 | 1.463 | 1^9 3^26 9^24 |
| named | hanoi3 | 1 | 2.58 | 3 | 2 | 2 | 1.33 | 0.918 | 1^2 2^1 |
| named | hanoi3 | 2 | 9.34 | 14 | 2 | 12 | 5.86 | 2.468 | 1^2 2^1 3^2 6^4 8^3 12^2 |

The sum-of-squares check passes on 24 of 24
rows.

## The Grigorchuk comparison

Bartholdi's representation zeta function for the Grigorchuk
group begins

    zeta_G(s) = f(2^-s),
    f(q) = 8 + 10q + 29q^2 + 100q^3 + 413q^4 + 1990q^5 + ...

The coefficients count irreducible representations of
dimension $2^k$. At level 4 the degree distribution is
$1^8 2^{10} 4^{13} 8^{20} 16^{10}$. The degree-1 and degree-2
counts are exactly 8 and 10, matching the first two
coefficients. The degree-4 count is 13 against 29, and the
higher counts are much smaller than the infinite coefficients.

This is the expected pattern, and it is informative. The
low-degree representations of the infinite group factor
through level 4. The higher-degree ones do not. The question
is which coefficients stabilize as the level grows, and at
which level each degree first appears. That is a concrete
finite-to-infinite bridge, not a fit.

## The channel class

Hanoi3 `auto_025434` and the 648 sibling `auto_011953` have
the same order 648 and different degree distributions:

    Hanoi3:   1^2 2^1 3^2 6^4 8^3 12^2   (14 classes)
    sibling:  1^2 2^1 3^2 4^4 6^4 8^2 12^2 (17 classes)

The sibling has four degree-4 representations and one fewer
degree-8 representation. The class-count difference is refined
by the degree distribution. This is a structural distinction
between the two index-2 subgroups that alpha alone does not
see.

The six level-2 groups of order 1296 have the identical
distribution

    1^4 2^2 3^4 6^4 8^2 12^5 16^1,

even though their q values range from about 0.24 to 0.39.
Those six groups are the same abstract group at level 2 with
different generating sets. The degree distribution is
gauge-invariant. q is not. This is the concrete reason to
replace q by a gauge-invariant spectral object.

## What this changes

* alpha remains the total representation count. The degree
  distribution and its entropy are finer invariants.
* The manifold should carry the degree entropy, or the zeta
  polynomial, as a coordinate. It is an abstract-group
  invariant.
* q must be treated as a generating-set-dependent statistic.
  The KNS spectral type, not the finite-level variance, is the
  candidate for the structural coordinate.
* The channel class now has a representation-theoretic
  distinction between Hanoi3 and the sibling.

## Next

* Compute the degree distributions at higher levels for the
  named groups and locate where each Bartholdi coefficient
  first appears.
* Compute the representation zeta polynomial at each level and
  test the functional equation.
* Replace q by the KNS spectral type and test whether the
  six 1296 generating sets have the same spectral type.

Tables: `representation_zeta`, `representation_zeta_degrees`
and `representation_zeta_summary`.
