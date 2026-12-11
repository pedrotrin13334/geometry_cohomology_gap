# The ping-pong status for the Bishop-Schesler group

This note records the first test of the free-subgroup question for the
Bishop-Schesler group with the Grigorchuk base.

## The question

If the group contains a free group on two generators, its word growth is
exponential. Combined with the H-norm and base-growth recursion, the
group would be a finitely generated residually finite branch group of
exponential word growth and subexponential conjugacy growth. That would
answer the residually finite branch form of Guba-Sapir negatively.

If the group does not contain a free subgroup, it is probably of
intermediate growth, like the Grigorchuk group and the
Bartholdi-Erschler groups. The construction would then be an
intermediate-growth branch group with class-poor level quotients. That
is still a new combination, but it does not touch Guba-Sapir.

## The single-spine idea and its failure

A first look suggests that the recursion is confined to the x-ray. Each
H-generator has section H at x, rooted sections at y and z, and identity
elsewhere. The rooted sections have trivial sections below. So a single
generator has one recursive spine.

The top group B_0 moves the x-ray. A word can therefore carry recursive
sections at several first-level vertices. A symbolic section search in
a one-level model with H, B and B inverse gives:

| word | recursive sections |
|---|---|
| H | one |
| HBH | two |
| HBHBH | three |

The search enumerates words of length at most 8. The ball sizes are
4, 9, 20, 41, 84, 169, 340, 681, and the maximum number of H-sections
is 1, 1, 2, 2, 3, 3, 3, 3. The script is `pingpong_sections.py`, and
the data are in `pingpong_sections.json` and `.tsv`.

The single-spine obstruction is false. The group can have several
active spines.

## What the search does not show

The number of H-sections does not prove a free subgroup. A ping-pong
pair needs two words u, v and disjoint nonempty vertex sets A, B such
that

    u(B) is contained in A,    u^{-1}(A) is contained in B,
    v(A) is contained in B,    v^{-1}(B) is contained in A,

with the sections at the active vertices again satisfying the same
pattern. The symbolic model ignores the rooted sections, the relations,
and the deeper recursion. It only rules out the simplest obstruction.

## The competing mechanisms

In favor of exponential word growth:

- the alternating degrees \(|X_\ell|\) are unbounded,
- multi-spine words exist,
- B_0 acts transitively on the first level,
- the Neumann-Segal theorem gives F_2 for the full wreath-product
  branch group with unbounded degrees.

Against:

- the activity is bounded, with nontrivial sections only at x, y, z,
- the H-norm contracts by \(1/2\),
- the base is the Grigorchuk group, which is amenable and of
  intermediate growth,
- Bartholdi-Erschler show that a finite nonabelian group added to a
  Grigorchuk base still gives intermediate growth,
- the growing local block \(A_{m_d}\) has quadratic diameter, so its
  contribution is only \(e^{O(\sqrt R\log R)}\).

The Neumann-Segal theorem is for the full wreath product. The
Bishop-Schesler group is a bounded-activity subgroup, and a subgroup of
a group with F_2 need not contain F_2.

## Next test

Find an explicit pair u, v with the ping-pong sets at the first level,
and check whether the sections at the active vertices give the same
pattern one level deeper. If the pattern closes, the pair generates a
free subgroup. If the sections collapse to rooted permutations, the
pattern fails.

A finite search can look for the first-level pattern among short words.
The multiplicative structure of the rooted sections is finite at each
level, so the search is feasible. What is not yet known is whether the
pattern can be made to close at every level.

## The pair search

`pingpong_pair.py` searches the symbolic ball to length 7 for pairs
with disjoint recursive supports and top-level separation. It finds 794
candidates. The first is

    u = H,   v = HB.

The sections are H at vertex 0 for u and H at vertex 2 for v. The top
permutation of HB moves the support from 2 to 1, disjoint from 0.

The candidate is not a free witness. Since HB = H B, the pair (H, HB)
generates the same subgroup as (H, B), the whole symbolic group. The
finite conditions cannot distinguish a free pair from a generating
pair. The exact ping-pong lemma needs boundary sets. On a finite level,
bijectivity forces the sets to be complementary, so the finite search
is degenerate.

## Status

The free subgroup is settled by `free_subgroup_theorem.md`.  The
Bishop-Schesler group contains the Neumann-Segal group of its
alternating level groups as a subgroup.  The degrees are unbounded, so
the Neumann-Segal theorem gives `F_2`.  The free subgroup does not come
from a finite ping-pong pair.  The finite search records the route and
its limits.  The intermediate-growth outcome for the word growth is
excluded.  The subexponential conjugacy growth side is separate and is
not proved; see `formal_conjugacy_growth_proof.md`.
