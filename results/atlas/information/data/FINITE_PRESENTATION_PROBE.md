# Finite-presentation probe for the 648 sibling (L6)

The 648 sibling `auto_011953` is the best finite-presentation
target produced by the channel class. It is finitely generated,
branch at levels 3 and 4 with maximal rigid stabilizers, and
not known to be finitely presented.

## The automaton

The sibling is a constant two-state automaton on the ternary
tree. Both states have the same transition table

    trans = [[1,2,2],[1,2,2]]

and the output permutations are

    a = (1 3 2),  b = (1 2).

The root group is $S_3$ of order 6. The level orders are
6, 648, 816293376 and 1.631774235698698e27. The level-2
group has order 648 and 17 classes, against 14 for Hanoi3.

## Activity growth

| level | degree | log2 order | classes | activity a | activity b |
|---|---|---|---|---|---|
| 1 | 3 | 2.5850 | 3 | 3 | 2 |
| 2 | 9 | 9.3399 | 17 | 9 | 8 |
| 3 | 27 | 29.6045 | open | 27 | 26 |
| 4 | 81 | 90.3985 | open | 81 | 80 |

Generator $a$ moves every point of the level, and generator
$b$ moves all but one, through level 10. The group is fully
active at every measured level. Full activity also holds for
Hanoi3, so it does not separate the two groups.

## The contracting test

The FR package `IsContracting` returns true for the Grigorchuk
group and for Hanoi3. It does not terminate on the sibling
within 900 seconds. The test searches for a finite nucleus, and
a slow or absent nucleus is consistent with a large or infinite
section set. This is evidence against quick contractibility, not
a proof of non-contraction.

## The level-2 seed presentation

The level-2 group is a two-generator group of order 648 with
17 classes and abelianization $C_2$. GAP gives the seed
relations

* `$(a*b^-1)^2$`
* `$b^4$`
* `$(a*b)^4$`
* `$a^9$`
* `$a^-2*b*a*b^-1*a^-1*(b*a*b)^2$`
* `$(a*b*a^2)^4$`
* `$(a^-1*b^-1*a^-1)^6$`

These seven relators present the level-2 group. They are the
natural seed for an L-presentation of the infinite group.

## Why the naive L-presentation collapses

Both generators have the same sections $(a,b,b)$ at the first
level. The naive section endomorphism is therefore

$$\sigma(a)=\sigma(b)=a b^2.$$

With the level-1 seed $a^3$, $b^2$, $(ba)^2$, the level-2
truncation contains $(ab^2)^2$ and $(ab^2)^3$, hence
$ab^2=1$. The level-1 relations then force $a=b$ and the
quotient collapses to $C_2$.

The collapse is a failure of the naive level-1 seed, not of the
group. The section map is a cocycle, not a homomorphism. A
correct L-presentation needs an endomorphism that carries the
root permutation action, as the Hanoi3 construction does with
its conjugates $b^c$ and $c^b$. The level-2 seed above is the
input for that construction.

## What remains

* A cocycle endomorphism on the two generators, with the root
  permutation action encoded.
* A check that the $\sigma$-iterates of the level-2 relators
  generate the level-3 and level-4 kernels.
* A finite presentation, or an obstruction. Neither is known.

Finite presentability remains open. The probe removes the
naive route and records the level-2 seed for the correct one.

Tables: `finite_presentation_probe`,
`finite_presentation_levels` and
`finite_presentation_checks`.
