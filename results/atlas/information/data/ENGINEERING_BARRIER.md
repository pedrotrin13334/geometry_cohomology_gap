# Engineering barrier for a necklace-passing family

The target is a family that keeps finite presentation, exponential
word growth and class-poor local data, and also collapses the
level-position necklace.

## 1. The level-position lower bound

In a level-preserving tower, choose `L` levels from `1..I` and put
a 3-cycle at each. The nested word has word length `2I+L`.
Distinct subsets give distinct classes, so there are at least
`C(I,L)` classes. This is the necklace obstruction.

## 2. Quotient monotonicity

A quotient has at most the class growth of the ambient group.
If `Gamma` surjects onto `H`, the classes of `H` lift to distinct
classes of `Gamma`. So `Gamma` has at least the class growth of
`H`.

## 3. The head-group requirement

In a semidirect or wreath construction the head is a quotient.
The head must therefore be class-poor. The known finitely
generated class-poor groups are finite, virtually nilpotent with
polynomial growth, or not finitely generated. None gives an
infinite finitely generated head of exponential growth.

## 4. Why the tower escape fails

The tower avoids the head obstruction by using finite heads at
each level. The limit then has independent level positions, and
the level-position lower bound applies. The escape fails.

## 5. The just-infinite requirement

A counterexample must have no infinite class-rich quotient. This
forces a just-infinite or nearly just-infinite group. The known
finitely presented just-infinite groups are Thompson-like or
branch-like, and the known ones have exponential conjugacy
growth.

## 6. The remaining target

A new finitely presented just-infinite group with a highly
homogeneous action and no symmetric or alternating local
structure. That is a different construction, not another choice
of local group in the tower.

## 7. The finite-presentation and homogeneity trade-off

The Burger-Mozes construction sharpens the barrier. A finite
square complex gives finite vertex groups, so the local action
is only `k`-transitive for a bounded `k`. Defect configurations
larger than `k` are not collapsed by the local group.

Unbounded local homogeneity needs an infinite local group, which
needs an infinite link. Then the tree is not locally finite and
the square complex is infinite. Finite presentability is lost,
or the construction becomes a tower and the level-position
necklace returns.

So in the product-of-trees lattice construction, finite
presentation and unbounded local homogeneity cannot both hold.
The modification that would force subexponential class growth
breaks the finite presentation.

## Conclusion

The family search reduces to the open Guba-Sapir problem. No
known family passes the necklace. The honest current result is
the barrier itself.

The table is `engineering_barrier`.
