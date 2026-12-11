# Construction inventory, 2026-12-11

This note collects the constructions developed in the recent session,
what is proved for each, what was killed, and what the surviving
objects are meaningful for.

## Constructions that survive

### 1. The five-generator fiber tower

    G_1 = D_8,
    G_d = G_{d-1} x_{C_2} (A_{m_d} wr C_2),   m_d = |G_{d-1}|.

The four fixed lifts form a graph and miss the new kernel.  A fifth
compatible sequence `W`, whose new top section is a kernel element,
breaks the graph.  The conjugates of the kernel element generate
`A_{m_d}^2`, so the five sequences generate the full level groups.

Proved:

- the full level groups are generated, not just the graph subgroup,
- GAP verifies level 3: order 103,680,000 against 28,800 for the four
  lifts,
- the class exponent decays: 0.773976, 0.324092, 2.15185e-6,
  exp(-6.796e10),
- hence `k(G_d) = |G_d|^{o(1)}`.

Meaning: it is the first finitely generated realization of the full
fiber tower, and it answers the level-quotient side of
Jaikin-Zapirain's question in the self-similar, non-pro-p setting.  It
is also a counterpoint to the cube-root behavior.

Files: `kernel_generator_tower.md`,
`grigorchuk_kernel_generator_to_gap.py`,
`grigorchuk_kernel_level3.g`, `grigorchuk_fiber_recursive_class.py`.

### 2. The Bishop-Schesler group with the Grigorchuk base

The group `Gamma` from arXiv:2509.12161 with `G` equal to the
Grigorchuk group.

Proved:

- `Gamma` is finitely generated, residually finite, and branch,
- its level groups are class-poor, by the normal-series weighted-average
  argument,
- it contains the Neumann-Segal group of its alternating level groups,
- the degrees are unbounded, so it contains `F_2`,
- hence its word growth is exponential.

Meaning: it is a finitely generated residually finite branch group with
class-poor level groups and exponential word growth.  It is a candidate
for the residually finite branch form of Guba-Sapir.

Not proved: subexponential conjugacy growth.  The H-norm recursion
fails at the base case because the rooted alternating group mixes the
`A`-part of `G x A`.

Files: `free_subgroup_theorem.md`, `infinite_side_theorem.md`,
`formal_conjugacy_growth_proof.md`, `bishop_schesler_tower.md`,
`bishop_schesler_class.py`.

### 3. The Bishop-Schesler wreath class exponent

For the iterated wreath tower `B_0 wr B_1 wr ...`, with the top degree
fixed and the deeper degrees growing, the class exponent decays.  The
fast sequence gives

    0.201112, 0.0482411, 0.011602, ..., 5.34504e-5.

Meaning: class-poor level groups do not require a growing top degree.
The decay comes from the deeper degrees, and the normal-series weighted
average is the proof.  It is relevant to the level-quotient question
and to the cube-root counterpoint.

Files: `bishop_schesler_class.py`, `bishop_schesler_tower.md`.

### 4. The local block growth correction

The block `A_m` with a 3-cycle and an `m`-cycle has ball sizes that
grow with ratio about 2.1.  The diameters for `m=5` to `9` are

    7, 11, 13, 18, 19,

roughly linear in `m`.

Meaning: the earlier quadratic-diameter fit was wrong.  The fiber tower
has exponential word growth.  The subexponential word-growth route for
the fiber tower is dead.  This is a useful negative result because it
closes a natural hope.

Files: `alt_block_growth.md`, `alt_block_growth.py`, its JSON and TSV.

## Constructions that were killed

- Imprimitive diagonal product: nearly free word balls.
- Fiber product over `A_5`: nearly free word balls.
- Contracting alternating-top family: class exponent stalls or decays,
  but direct balls stay nearly free.
- H-norm subexponential bound: the base case fails.
- `G=1` finite-base case: the level-3 cycle-type count grows with ratio
  about 2.5, a negative diagnostic for subexponential conjugacy growth.

## What all of this is meaningful for

The project has produced three things:

1. A genuine level-quotient construction.  The five-generator fiber
   tower is finitely generated, residually finite, and its level groups
   satisfy `k(G_d) = |G_d|^{o(1)}`.  This is the clean positive result.
2. A genuine structural result.  The Bishop-Schesler group contains the
   Neumann-Segal group and therefore `F_2`.  It is a finitely generated
   residually finite branch group with class-poor level groups and
   exponential word growth.
3. A precise obstruction.  The level class numbers do not control the
   infinite conjugacy growth.  The rooted alternating factors at each
   level are the obstructions.  The H-norm counts the wrong thing.

The Guba-Sapir counterexample is not established.  The current
constructions all have exponential word growth, and their conjugacy
growth is either open or leans exponential.  The positive results are
the level side and the free subgroup.  The negative results are the
barriers and the corrected local block growth.
