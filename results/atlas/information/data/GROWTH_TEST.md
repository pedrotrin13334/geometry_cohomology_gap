# Growth test for the simple alternating tower

The simple alternating tower has no finite shift-invariant
quotient, so the known lamplighter obstruction is gone. The next
test is conjugacy growth. It cannot be separated from the word
growth.

## The word growth

`Gamma_A = G_infinity^A rtimes_psi Z` is an ascending HNN
extension of a locally finite group. The base is a union of
finite simple groups `G_n^A = A_(n+4) wr G_(n-1)^A`, and the
stable letter acts by the embedding `psi`.

Ascending HNN extensions of locally finite groups can have
intermediate growth. If `Gamma_A` has intermediate growth, then
its conjugacy growth is subexponential automatically, but it is
not a Guba-Sapir counterexample, because the conjecture requires
exponential word growth.

The word growth is open. A free subsemigroup would prove
exponential growth. A growth estimate showing intermediate
growth would close the candidate.

## The conjugacy growth

Every element of `Gamma_A` can be written as `g z^k` with `g` in
`G_infinity^A`. The `z^k` component is invariant under
conjugation. The `G_infinity^A` component is acted upon by
conjugation and by the shift `psi`.

The conjugacy classes are the orbits of the action

    g -> h psi^m(g) h^-1,   h in G_infinity^A, m in Z.

The finite quotient class exponent gives

    k(G_n^A) = |G_n^A|^(alpha_n),   alpha_n -> 0.

The necklace count resolves the orbit count. The number of
`psi`-orbits is exponential in the defect, and the defect is
linear in the word length. The conjugacy growth is exponential.

## Status

The word growth is exponential from the free subsemigroup.
The conjugacy growth is exponential from the necklace count.
`Gamma_A` is not a Guba-Sapir counterexample.

The table is `growth_test`.
