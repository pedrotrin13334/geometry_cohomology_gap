# Decoupling word growth from conjugacy growth

The word growth and conjugacy growth of the simple alternating
tower were entangled for a proof-theoretic reason. The easy
word-growth proofs used a quotient, and a quotient with
exponential conjugacy growth forces the ambient group to have
exponential conjugacy growth. That is what killed the
Houghton-like group and the cyclic symmetric attachment.

The decoupling is to prove exponential word growth with a free
subsemigroup inside `Gamma_A`. A free subsemigroup is a subgroup
phenomenon. It does not force the ambient group to have
exponential conjugacy growth.

## The group stays the same

`Gamma_A = G_infinity^A rtimes_psi Z` with

    G_1 = A_5,   G_n = A_(n+4) wr G_(n-1).

Finite presentability is maintained by the finite
L-presentation of the alternating tower. The local groups are
simple non-abelian, so there is no finite shift-invariant
quotient.

## The subgroup route

Find two elements of `Gamma_A` that generate a free subsemigroup.
Natural candidates are conjugates of a local 3-cycle by different
powers of the shift:

    u = z x z^-1,   v = z^2 x z^-2,

with `x` a nontrivial element of `A_5`. The normal form in the
ascending HNN extension and the simplicity of the local groups
are the tools for a ping-pong or normal-form proof.

A free subsemigroup gives

    word growth of Gamma_A is exponential.

It does not give any information about conjugacy growth, which
is exactly the decoupling we want.

## The conjugacy side

The conjugacy classes of `Gamma_A` are the orbits of

    g -> h psi^m(g) h^-1,   h in G_infinity^A, m in Z.

The finite quotient class exponent gives

    k(G_n^A) = |G_n^A|^(alpha_n),   alpha_n -> 0.

This is a lower bound mechanism. The missing piece is the
orbit-counting lemma: the number of `psi`-orbits on the
conjugacy classes of `G_n^A` reachable by words of length at
most `R` is subexponential in `R`.

## Status

The decoupling keeps the simple alternating tower and its finite
presentation. The two remaining tasks are independent:

1. Prove a free subsemigroup in `Gamma_A`.
2. Prove the orbit-counting lemma for `psi` on the conjugacy
classes.

The table is `decoupling`.
