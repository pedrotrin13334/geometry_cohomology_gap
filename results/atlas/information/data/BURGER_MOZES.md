# Burger-Mozes / Rattaggi candidate

The next family outside the tower paradigm is the finitely
presented torsion-free simple group of Rattaggi, an index-4
subgroup of a 10-generator, 24-relator group.

## Presentation

Generators:

    a1, a2, a3, a4, a5, a6, b1, b2, b3, b4

Relators (each equal to 1):

    a1 b1 a2^-1 b2^-1
    a1 b2 a1^-1 b1^-1
    a1 b3 a2^-1 b3^-1
    a1 b3^-1 a2^-1 b2
    a1 b1^-1 a2^-1 b3
    a2 b2 a2^-1 b1^-1
    a3 b1 a4^-1 b2^-1
    a3 b2 a3^-1 b1^-1
    a3 b3 a4^-1 b3^-1
    a3 b3^-1 a4^-1 b2
    a3 b1^-1 a4^-1 b3
    a4 b2 a4^-1 b1^-1
    a1 b4 a3 b4
    a1 b4^-1 a2 b4^-1
    a2 b4 a5 b4
    a3 b4^-1 a4^-1 b4^-1
    a4 b4^-1 a5 b4^-1
    a5 b1 a6^-1 b2
    a5 b2 a6^-1 b2^-1
    a5 b3 a5^-1 b3^-1
    a5 b2^-1 a6^-1 b1^-1
    a5 b1^-1 a6^-1 b1
    a6 b3 a6^-1 b4^-1
    a6 b4 a6^-1 b3

## Why it clears the barriers

* **Simple.** There is no infinite class-rich quotient, so the
  quotient obstruction does not apply.
* **Not a tower.** The group is a lattice in a product of trees,
  not a level-preserving self-similar tower. The level-position
  necklace lower bound does not apply.
* **Exponential word growth.** It is a cocompact lattice in
  `Aut(T_12) x Aut(T_8)`.
* **Highly homogeneous local action.** The local groups are
  `M_12` and `M_8`-like, which could merge finite defect data the
  way `S_infinity` does.

## The open question

The conjugacy growth of Burger-Mozes lattices is not known. The
tree-action conjecture predicts exponential conjugacy growth for
non-trivial faithful actions on trees, but it is not proved for
these lattices.

## Computational test

KBMAG computed a shortlex automatic structure with 21
word-acceptor states. The reduced-word counts by exact length
are

    20, 284, 3572, 42428, 488660, 5528924

for lengths 1 to 6. The ratio is about 11.3, so the ball grows
fast and the conjugacy count is limited to small radii.

The group is identified with the vertices of `T_12 x T_8`. A
normal form is a pair `(h,v)` of reduced tree paths, and the
word length is `len(h)+len(v)`. The square-relation rewriting
reduces all 24 defining relators to the identity, and the
sphere counts match the convolution of the tree spheres.

The graph joins `g` to `s g s^-1` for the 20 single-direction
generators, restricted to the ball. Its connected components
are subsets of conjugacy classes, so the component count is an
upper bound on the number of classes represented in the ball.

| n | ball elements | components | new components |
|---|---|---|---|
| 0 | 1 | 1 | 1 |
| 1 | 21 | 10 | 9 |
| 2 | 305 | 65 | 55 |
| 3 | 3877 | 501 | 436 |
| 4 | 46305 | 3073 | 2572 |
| 5 | 534965 | 25945 | 22872 |

The component count grows by a factor of about 8.4 from `n=4`
to `n=5`, while the ball grows by a factor of about 11.5. The
upper bound is exponential. The true class count lies between
the polynomial translation-length lower bound and this
exponential upper bound, so the data is consistent with
exponential conjugacy growth but does not prove it.

The table is `burger_mozes`.
