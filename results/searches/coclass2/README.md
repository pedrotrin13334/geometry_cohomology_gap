# Coclass-two towers and high derived length

The maximal class mainline is metabelian, so it cannot supply growing
derived length. Shalev's proof of the coclass conjectures gives the
structural constraint:

> For fixed p and fixed coclass r, the derived length of finite p-groups
> of coclass r is bounded by a function g(p,r).

So growing derived length in a fixed-p pro-p tower requires infinite
coclass, not finite coclass. The finite coclass groups are still
interesting for the class-number question, because they are
non-maximal-class and can have much smaller class numbers.

## Coclass-two census

The table records the number of groups of order p^n and nilpotency class
n-2 (coclass two), the derived lengths, and the range of class numbers.

```
p  n   groups   coclass2   dl values   min k   max k
3  5      67        26      2           35      51
3  6     504        71      2           41     105
3  7    9310       173      2, 3        43     267
5  5      77        31      2          149     245
5  6     684        99      2          169     745
```

At order 3^7 the coclass-two groups of derived length three appear.
There are 60 of them, and 13 have the minimal class number k = 43. For
comparison, the maximal class mainline at order 3^7 has k = 251, and the
smallest maximal class group has k = 107. This is the
Kovacs--Leedham-Green phenomenon at a computable order: derived length
three with a class number far below the metabelian extremals.

For p = 5 at order 5^6 there are 16 groups of derived length three,
with class numbers from 73 to 169. The maximal class minimum at this
order is 73, so the non-metabelian groups reach the same minimum.

## The k = 43 branch is terminal

The 13 groups with k = 43 at order 3^7 have derived length three. The
first one, id 232, has 54 coclass-two descendants at order 3^8, and all
of them have k = 49 and derived length three. The class number grows
from 43 to 49 while the order multiplies by three, so the density drops
from 0.54 to 0.49.

However, all 54 isomorphism types with k = 49 are terminal at level 9:
none has a coclass-two descendant. The minimal branch dies, exactly as
in the maximal class case. The coclass-two mainline must pass through a
higher class number.

The group id 247 with k = 123 has 162 coclass-two descendants at order
3^8, with class numbers 129, 177 and 321 and derived lengths two and
three. All 108 types with k = 129 are terminal at level 9.

The k = 177 types include a capable one. Its level-9 children have
k = 195 and k = 339. The k = 195 child has derived length three and is
terminal at level 10. The k = 339 child is the surviving mainline
candidate. The k = 321 types also include a capable one, with level-9
children k = 339, 483 and 915.

The pattern is the same at every level: the minimal class numbers belong
to terminal non-metabelian branches, and the surviving mainline settles
at a higher class number. At level 9 the surviving value is 339, with
density log_3(339)/9 = 0.589, not decreasing toward zero.

## Conclusion for finite coclass

The surviving coclass-two mainline has positive density near 0.6. The
metabelian cube-root bound gives density at least 1/3 for every
metabelian tower, and Shalev's coclass theorem bounds the derived length
for fixed p and coclass. Growing derived length therefore requires
infinite coclass. The known infinite coclass groups, the Nottingham
group and the binary branch groups, have densities between 1/3 and 0.5
in the computed range. Finite coclass does not give subexponential class
growth.

## Infinite coclass alternative

The other route to growing derived length is infinite coclass. The
Grigorchuk level-7 quotient has kernel of order 2^40 over 61,216 classes
at level 6. Its class number cannot be enumerated, because the cube-root
law predicts about 6 x 10^8 classes. Counting the affine orbits of the
kernel action is the open computational problem noted in the paper.

## Reproduce

The scripts used are the GAP one-liners in the logbook entries. The
coclass-two census uses `AllSmallGroups(p^n)` and filters
`NilpotencyClassOfGroup(G) = n-2`. The descendant searches use GAP's
`Extensions` function with the trivial one-dimensional module over
`GF(p)`.
