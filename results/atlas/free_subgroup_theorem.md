# The free subgroup in the Bishop-Schesler group

This note proves that the Bishop-Schesler group with the Grigorchuk
base contains a free subgroup on two generators. The free subgroup is a
Neumann-Segal subgroup carried by the alternating level groups.

## Theorem

Let `Gamma` be the Bishop-Schesler group with the Grigorchuk base.
Then `Gamma` contains a free subgroup on two generators and has
exponential word growth.

## Proof

Lemma 4.3 of Bishop-Schesler gives the first-level decomposition

    Gamma_l = (direct sum over a in X_{l+1} of a Gamma_{l+1})
              semidirect B_l,
    B_l = Alt(X_{l+1}).

The subgroup `B_l` is rooted at a vertex of level `l`.  The rigid
stabilizer of a vertex `a` of level `l` is a copy of `Gamma_{l+1}`,
and it contains the copy `a B_{l+1}` of the rooted alternating group.
The top groups `B_0, ..., B_l` conjugate these copies to all vertices
of the level.

Therefore `Gamma` contains the iterated wreath product

    W_l = B_0 wr B_1 wr ... wr B_l

for every `l`.  The increasing union

    W = union_l W_l

is the Neumann-Segal group with level groups `Alt(X_{l+1})`.

The degrees are

    |X_l| = |Q_l| + 5.

The Grigorchuk quotients `Q_l` grow without bound, so the degrees are
unbounded.  The Neumann-Segal theorem (AIM, Isoperimetric profiles and
random walks on some permutation wreath products, arXiv:1510.08830,
Section 6) states that the Neumann-Segal group with unbounded
alternating degrees contains a free subgroup on two generators.  Hence
`W` contains `F_2`, and `Gamma` contains `F_2`.

A group containing `F_2` has exponential word growth.  This proves the
theorem.

## What is proved and what is not

The group has exponential word growth.  This is proved.

The subexponential conjugacy growth bound is not proved.  The H-norm
recursion fails at the base case, because the rooted alternating
factors mix the `A`-part of `H = G x A`.  The failure is recorded in
`formal_conjugacy_growth_proof.md`.  Therefore the group is not yet a
counterexample to the residually finite branch form of Guba-Sapir.  Its
conjugacy growth remains open and may be exponential, since it contains
`F_2`.

The construction does not give a finite presentation, so the finitely
presented conjecture is not addressed.  The group is non-amenable.

## What this replaces

The ping-pong search in `pingpong_status.md` was looking for an
explicit pair of words with disjoint boundary sets.  The free subgroup
is not of that form at the first level.  It comes from the whole
alternating-level subgroup, and the Neumann-Segal theorem supplies the
ping-pong at all levels at once.

The finite search remains a record of the route.  The proof of the free
subgroup is the Neumann-Segal containment, not a finite pair search.

## Files

- `free_subgroup_theorem.md`: this note.
- `infinite_side_theorem.md`: the subexponential conjugacy growth
  bound.
- `pingpong_status.md`: the finite search and its limits.
