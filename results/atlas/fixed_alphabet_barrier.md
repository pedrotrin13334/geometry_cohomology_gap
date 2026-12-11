# The fixed-alphabet barrier

This note records the structural obstruction behind the negative
growing-rank census, the Aleshin test that confirms it in the free
case, and the growing-root construction that escapes it.

## Setup

Let `T_m` be the rooted `m`-ary tree, with level-`n` vertices the words
of length `n` in an alphabet of size `m`.  Let `G` be a group of
root-preserving automorphisms of `T_m` and let `G_n` be its level-`n`
quotient, the image in `Aut(T_n)`.  The rooted automorphism group of
the level-`n` tree is the `n`-fold iterated wreath product

    Aut(T_n) = S_m wr S_m wr ... wr S_m   (n factors).

A self-similar group on `T_m` is, in particular, a subgroup of
`Aut(T_m)`, so `G_n <= Aut(T_n)` for every `n`.

## Lemma 1: composition factors of a wreath product subgroup

If `H <= A wr B`, then every composition factor of `H` is a
composition factor of a subgroup of `A` or of a subgroup of `B`.

Proof.  Let `pi: A wr B -> B` be the projection.  The image `pi(H)` is
a subgroup of `B`.  The kernel `K = H cap A^B` is a subgroup of the
direct product of copies of `A`.  By Lemma 2 below, every composition
factor of `K` is a composition factor of a subgroup of `A`.  The
quotient `H/K` is isomorphic to `pi(H)`, so the composition factors of
`H` are the factors of `K` together with those of `pi(H)`.  This
proves the lemma.

## Lemma 2: composition factors of a direct product subgroup

If `K <= A_1 x ... x A_r`, then every composition factor of `K` is a
composition factor of a subgroup of some `A_i`.

Proof.  Induct on `r`.  For `r = 2`, Goursat's lemma writes `K` as a
fiber product of subgroups `K_A <= A` and `K_B <= B` over a common
quotient.  The factors of `K` are those of a normal subgroup of `K_A`
and those of the common quotient, which is a quotient of `K_A` and of
`K_B`.  Both are factors of subgroups of `A` or `B`.  For `r > 2`,
apply the `r = 2` case to `(A_1 x ... x A_{r-1}) x A_r` and then the
induction hypothesis to the first factor.

## Theorem: the alternating degree is bounded by the alphabet

Every composition factor of `G_n` is a composition factor of a
subgroup of `S_m`.  If `A_k` is a composition factor, then `A_k` is a
section of `S_m`, so `|A_k| = k!/2` divides `m!`, hence `k <= m`.
For `m <= 4` the group `S_m` is solvable, so every level group `G_n` is
solvable and no `A_k` with `k >= 5` occurs at any level.

The proof is immediate from the setup, Lemma 1 and induction on the
number of wreath factors.  The bound `k <= m` is independent of `n`,
the number of states of the automaton and the depth.

## Corollary: no fixed-alphabet growing-rank realization

The growing-rank wreath `A wr S_n` has an `A_n` composition factor.
Therefore it cannot be a section of a level group of an `m`-ary
self-similar group once `n > m`.  No self-similar group on a fixed
regular rooted tree can have unbounded alternating composition factor
degree at its level quotients, so it cannot realize the
`k(G_n) = |G_n|^{o(1)}` mechanism through growing alternating factors.

This is a structural statement, not a depth or order-cap limitation.
The negative census over the four small universes is the special case
`m = 2, 3`, and the A5, A6 and A7 towers are the maximal cases
`m = 5, 6, 7` with constant alternating degree and a positive alpha
limit.

## The atlas in the light of the theorem

The 1,458 factors of order 2 and 759 factors of order 3 found in the
census are the factors of subgroups of `S_2` and `S_3`, all solvable.
The `A4` tower is the `m = 4` case, solvable because `S_4` is
solvable.  The `A5`, `A6` and `A7` towers have the largest possible
alternating factor for their alphabets, at degrees 5, 6 and 7 fixed
for all levels.  Their level-4 exponents 0.18935, 0.15993 and 0.13646,
with shrinking drops, are the signature of the bounded-degree regime.

## The Aleshin test

The Aleshin automaton is the 3-state binary automaton generating the
free group `F3` (Vorobets and Vorobets, 2007).  Its transition and
output tables are

    trans = [[3,2],[2,3],[1,1]]
    outs  = [(1,2),(1,2),()]

with wreath recursion `a = (01)(c,b)`, `b = (01)(b,c)`, `c = (a,a)`.
The level groups at levels 1 to 8 are all 2-groups:

| level | order | factorization |
|---|---|---|
| 1 | 2 | 2^1 |
| 2 | 4 | 2^2 |
| 3 | 16 | 2^4 |
| 4 | 128 | 2^7 |
| 5 | 1,024 | 2^10 |
| 6 | 16,384 | 2^14 |
| 7 | 2,097,152 | 2^21 |
| 8 | 17,179,869,184 | 2^34 |

Every level group is solvable, so the free candidate produces no
alternating factor at these levels.  This is the binary case `m = 2`
of the theorem, and it rules out the most natural automaton outside
the screened candidate set.  The computation takes about 1.4 seconds
and 143 MB.  The files are `aleshin/aleshin_levels.g`,
`aleshin/aleshin_levels.json`, `aleshin/aleshin_levels.tsv` and
`aleshin/run_aleshin_levels.sh`.

## The escape: grow the root

The theorem requires the alphabet size to grow with the level.  The
cleanest construction is a spherically homogeneous tree with root
degree `n` and a fixed binary self-similar group `A` in every subtree.
Let `G_n` be generated by the root symmetric group `S_n` together with
the fixed automaton for `A` in the subtrees.  The level-2 quotient is
exactly the growing-rank wreath

    G_{n,2} = A wr S_n,

with

    k(G_{n,2}) = p_{c_A}(n),
    |G_{n,2}| = |A|^n n!,

so

    alpha_n = log p_{c_A}(n) / (n log|A| + log n!)
            = O(1 / (sqrt(n) log n)) -> 0.

The level-1 quotient is already `S_n`, with `k = p(n)`.  The deeper
levels are the iterated `A`-wreath over `S_n`, with the same growing
top over the depth-`d` base.  This is a family of automata with `n` root
letters and a fixed binary automaton below, not a single fixed-alphabet
automaton.  The theorem says that price is unavoidable.

A single-group version uses a spherically homogeneous tree with level
degrees `m_d -> infinity`.  The level-`d` quotient is the iterated
wreath of the first `d-1` levels with the growing top `S_{m_d}`, so the
top grows at every level.  The alpha sequence can be computed with the
existing profile engine, using the partition and Burnside formula for
the top `S_{m_d}`.  That is the next computational target and a
genuine growing-rank family rather than a finite sequence.

## The family at the first levels

Choose the level degrees by self-reference:

    m_1 = 2,    m_d = k_{d-1},

with `W_0` trivial and `W_d = W_{d-1} wr S_{m_d}`.  Then

    k_d = p_{k_{d-1}}(m_d),
    |W_d| = |W_{d-1}|^{m_d} m_d!,

and `alpha_d = log k_d / log|W_d|`.  The exact levels 1 to 4 give

| d | m_d | k_d | alpha_d |
|---|---|---|---|
| 1 | 2 | 2 | 1 |
| 2 | 2 | 5 | 0.773976 |
| 3 | 5 | 506 | 0.410053 |
| 4 | 506 | p_506(506), 367 digits | 0.0817292 |
| 5 | k_4 | p_{k_4}(k_4) | 1.50113e-4 |
| 6 | k_5 | p_{k_5}(k_5) | 10^-370.56 |
| 7 | k_6 | p_{k_6}(k_6) | 10^{-10^366.60} |

The saddle point of `prod_l (1-x^l)^(-c)` at `n=c` solves
`sum_l l/(e^(lt)-1) = 1` at `t = 1.0749844` and gives

    log p_c(c) = kappa c + o(c),    kappa = 1.6776014.

The exact ratio at `c = 506` is `log p_506(506)/506 = 1.6688457`,
already close.  The decay comes from

    alpha_d ~ kappa / (log|W_{d-1}| + log k_{d-1} - 1) -> 0.

The exact level-4 value `k_4 = p_506(506)` is saved in
`growing_root_family.json` together with `kappa` and the table.  The
next exact value `p_{k_4}(k_4)` is far beyond exact enumeration, so
levels 5 to 7 use the saved saddle-point asymptotic instead.  The
computation takes 0.08 seconds and 11 MB.
The files are `growing_root_family.py`, `growing_root_family.json`,
`growing_root_family.tsv` and `run_growing_root.sh`.

## The level-dependent automata

The construction is realised at levels 2 and 3 by explicit
permutations.  The tree has root degree `n` and block degree `d`.  On
the `n` root blocks the generators are

* `sigma`, the `n`-cycle of the blocks,
* `tau`, the transposition of blocks 1 and 2,
* `e1(g)`, the local lift of `g` into block 1, fixing the other blocks.

At level 2 the block group is a finite group `A` acting on `d`
points, and `<sigma, tau, e1(A)>` is `A wr S_n`.  At level 3 the block
group is the level-2 tower `A wr A`, acting on `d^2` points, and the
generated group is `(A wr A) wr S_n`.  The order check is `|B|^n n!`.

The GAP verification, with `A = C2, A4, A5`, gives

| level | block | n | order | order check | GAP classes | predicted |
|---|---|---|---|---|---|---|
| 2 | C2 | 3 | 48 | pass | 10 | 10 |
| 2 | C2 | 4 | 384 | pass | 20 | 20 |
| 2 | C2 | 5 | 3840 | pass | 36 | 36 |
| 2 | A4 | 3 | 10,368 | pass | 40 | 40 |
| 2 | A4 | 4 | 497,664 | pass |  | 105 |
| 2 | A5 | 3 | 1,296,000 | pass |  | 65 |
| 3 | C2 wr C2 | 3 | 3,072 | pass | 65 | 65 |
| 3 | C2 wr C2 | 4 | 98,304 | pass |  | 190 |
| 3 | A4 wr A4 | 3 | 92,442,129,447,518,208 | pass |  | 88,322 |
| 3 | A5 wr A5 | 3 | 6.0936e32 | pass |  | 6,549,595 |

The predicted class number is `p_{c_B}(n)`, with `c_B` the class number
of the block group: `c_C2 = 2`, `c_A4 = 4`, `c_A5 = 5`,
`c_{C2 wr C2} = 5`, `c_{A4 wr A4} = 78` and `c_{A5 wr A5} = 337`.  The
five GAP class numbers that are cheap to compute all match.  The
remaining class numbers would need the full class profile of the
order `9.2e16` and `6.1e32` groups, so they are predicted from the
Burnside formula rather than enumerated.  The verification takes about
1.2 seconds and 143 MB.  The files are `growing_root_automata.g`,
`growing_root_automata_analyze.py`, `growing_root_automata.json` and
`growing_root_automata.tsv`, with the raw log and the timing log.

## Validation of the decay

The level-2 table uses `k(A wr S_n) = p_{c_A}(n)` exactly, with
`c_C2 = 2`, `c_A4 = 4` and `c_A5 = 5`:

| n | C2 | A4 | A5 |
|---|---|---|---|
| 5 | 0.434196 | 0.321254 | 0.246506 |
| 10 | 0.280264 | 0.230795 | 0.184532 |
| 20 | 0.180081 | 0.161217 | 0.133692 |
| 50 | 0.100782 | 0.097779 | 0.084395 |
| 100 | 0.065218 | 0.066202 | 0.058572 |
| 200 | 0.042343 | 0.044555 | 0.040250 |

All three sequences are decreasing and still above zero, consistent
with the `O(1/(sqrt(n) log n))` decay.

The saddle constant is checked by exact `p_c(c)`:

| c | digits | log p_c(c)/c | kappa - ratio |
|---|---|---|---|
| 100 | 72 | 1.6413896 | 0.036212 |
| 200 | 144 | 1.6577673 | 0.019834 |
| 500 | 363 | 1.6687526 | 0.008849 |
| 506 | 367 | 1.6688457 | 0.008756 |
| 1000 | 727 | 1.6728306 | 0.004771 |
| 2000 | 1455 | 1.6750427 | 0.002559 |

The gap roughly halves as `c` doubles, so the saddle asymptotic used
for levels 5 to 7 is confirmed.

The level-4 binary automata take `B = C2 wr C2 wr C2` of order 128 and
the root group `B wr S_n` for `n = 3, 4`.  The orders are 12,582,912
and 6,442,450,944, both equal to `|B|^n n!`, and the predicted class
numbers are `p_20(3) = 1,960` and `p_20(4) = 13,685`.  The class
numbers are not enumerated because the group orders are beyond the
cheap threshold.  The validation takes 0.61 seconds and 12 MB.  The
files are `growing_root_validation.py`, `growing_root_validation.json`
and `growing_root_validation.tsv`.

## Consequence for the paper

The theorem converts the computational negative into a clean
structural result.  The fixed-alphabet atlas is the
bounded-alternating-degree regime, and the tower plateau is its exact
signature.  The growing-rank mechanism `k(G_n) = |G_n|^{o(1)}` can only
live on a tree with unbounded branching, generated by a family of
automata whose alphabet grows with the level.  The open problem is
precise: does a finitely generated group of automorphisms of a
spherically homogeneous tree with unbounded branching have
`k(G_n) = |G_n|^{o(1)}`?  The fixed-alphabet answer is no.
