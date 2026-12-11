# Bounded-activity growing-degree tower

The target was a single finitely presented group with a growing
local degree, bounded activity, and level class exponent tending
to zero. Two routes were tested. Both are closed.

## Route 1: finite germ extensions

Belk, Matucci and Zaremsky prove that for a bounded automata
group `G <= Aut(T_d)`, the Rover-Nekrashevych group `V_(d,r)G`
has type `F_infinity`. The theorem is for a fixed `d`-ary tree.
The local group at a rational point is virtually cyclic.

The growing-degree tower has local groups `S_(n+1)` along a path.
The inverse limit of these local groups is infinite and is not
virtually cyclic. The tree also has unbounded branching, so it is
not `T_d` for a fixed `d`. The theorem does not apply.

The activity filtration `G_i` allows polynomial activity growth,
but it still acts on a fixed `d`-ary tree. The local group at a
vertex is a subgroup of `S_d`, hence bounded. Unbounded activity
is allowed. Unbounded local degree is not.

## Route 2: Houghton-type ambient group

Houghton's group `H_3` is finitely presented. It fits in

    1 -> FSym(X_3) -> H_3 -> Z^2 -> 1,

where `FSym(X_3)` is the finitary symmetric group on the three
rays. The finitary subgroup has class-poor finite quotients
`S_(3m)`, with

    alpha_m = log p(3m) / log((3m)!),

which tends to zero.

The problem is normality. The normal subgroups of `FSym(X_3)` are
trivial, `FAlt(X_3)`, and `FSym(X_3)`. A finite-index normal
subgroup of `H_3` therefore meets `FSym(X_3)` in `FAlt(X_3)` or
`FSym(X_3)`. In the first case the quotient is a metabelian
extension of `Z^2` by `C_2`. In the second case the quotient is
a quotient of `Z^2`. Every finite quotient of `H_3` is solvable.

The groups `S_(3m)` are non-solvable for `3m >= 5`. They are
quotients of the non-normal finitary subgroup, not of `H_3`.
The Houghton group cannot see them as normal quotients.

This is the normality obstruction. The class-poor finite groups
that come from growing symmetric groups are not normal quotients
of the finitely presented ambient group. The normal quotients
are solvable and class-rich.

## Route status

| route | status | obstruction |
|---|---|---|
| finite germ extensions | closed | infinite germ group, unbounded alphabet |
| activity filtration | closed | fixed alphabet, bounded local group |
| Houghton ambient group | closed | class-poor quotients are not normal |
| growing-degree cloning | closed | variable clone count, sparse degrees |
| fixed large alternating | partial | small alpha, not a single group |

The single-group problem `alpha_n -> 0` remains open. The
growing-degree tower is still the only known construction that
reaches it, and it is not finitely presented.

The tables are `bounded_activity_obstruction` and
`houghton_normal_quotients`.
