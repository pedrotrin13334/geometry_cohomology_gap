# Counterexample candidates: the sieve

The goal is to filter the atlas for groups that could have exponential
word growth but subexponential conjugacy growth.  The funnel has four
stages.

## The funnel

1. **Exponential word growth:** the ball grows with ratio \(>1.5\)
   and \(\beta>0.6\).
2. **Type-poor ball:** the type entropy
   \(h_{\text{type}}=\log(\text{types})/R\) is small.
3. **Small or decaying level class budget:** `class_rate` is small,
   or `alpha_trend` is negative in the atlas growth table.
4. **Exact classes:** the final filter; the cycle-type sieve can
   produce false positives (see `a2t_ef03468c01`).

## The candidates

Sorted by type entropy among the exponential-ratio groups:

| name | family | \(h_{\text{type}}\) | ratio | \(\beta\) | class_rate | trend |
|---|---|---|---|---|---|---|
| a2t_ef03468c01 | a2t | 0.224 | 2.10 | 0.985 | 1.188 | - |
| a3_cf9be944d3 | a3 | 0.260 | 1.69 | 0.909 | 0.640 | - |
| a2t_79bbe62a34 | a2t | 0.260 | 2.11 | 0.967 | 1.147 | +0.034 |
| a3_cafed8347d | a3 | 0.275 | 1.54 | 0.660 | 0.807 | - |
| a4b_3d21cab95a | a4b | 0.275 | 2.02 | 0.947 | 0.640 | - |
| a2t_78170470ab | a2t | 0.311 | 1.91 | 0.852 | 1.748 | - |
| a3t_f8b0e37818 | a3t | 0.311 | 1.95 | 0.824 | 1.151 | -0.381 |
| a3t_cc348c382f | a3t | 0.339 | 2.36 | 1.105 | 0.733 | -0.416 |
| a3_51cf03e065 | a3 | 0.354 | 2.84 | 1.353 | 1.022 | - |
| a3t_4065336a61 | a3t | 0.354 | 1.58 | 0.735 | 0.996 | -0.323 |

The strongest combination of the three criteria is
**a3t_cc348c382f**: exponential ball (ratio \(2.36\)), type-poor
(\(h_{\text{type}}=0.339\)), low class rate \(0.733\), and decaying
class rate (trend \(-0.416\)).

The strongest type-poor case remains **a2t_ef03468c01**
(\(h_{\text{type}}=0.224\)), but its class rate \(1.188\) is positive
and not decaying, so it is likely class-rich.  Its exact classes are
still unresolved because the level-6 GAP computation timed out.

## Status and next steps

- The candidates are now a short list, not a family.
- The next filter is exact: compute the level class counts and the
  class-rate trend for each candidate, then the exact classes in the
  ball where the group is small enough.
- The ball sieve has not yet covered the generalized Grigorchuk and
  wreath-tower families; their `class_rate` and `alpha_trend` data
  already exist in the atlas and can add candidates once ball-level
  actions are available.

Data: `sweep_fiber` and `growth` tables of `atlas.sqlite`;
`sweep_fiber` filter query in `automata_fiber_sweep.py` output.

## Named families versus the paper's tower

The paper's growing tower is obstinate for a different reason: it has
no finitely presented realization (direct limit not f.g., dense
subgroup not f.p.).  That is a finite-presentability obstruction, not
a conjugacy-growth one.  The measured conjugacy growth of the
alternating tower has a positive gap.

The atlas `tw_{d,i}` towers are a different group source: iterated
wreath products \(A\wr G_{n-1}\) with a fixed transitive group \(A\),
scanned over all transitive groups of degrees 2--8.  The fixed towers
\(V_d(H)\) are a third source (finitely presented, never class-poor),
and the generalized Grigorchuk family a fourth (all non-dihedral
members have intermediate word growth by FR's documentation).

The named-family test of Gupta--Sidki \(G(3)\) at level 6 gives
\(\beta=0.866\), \(h_{\text{type}}=0.368\), margin \(0.220\), with
ball ratio about 2.  The named exponential families tested so far
(alternating tower, Bishop--Schesler, Gupta--Sidki) all have positive
margins.  The data are in `ball_census` under `named_gs3_l6`.

## Update: the class-poor tower winners survive

The compatible recursion for \(G_n=A\wr G_{n-1}\) with a fixed
transitive base \(A\) was built and the four stage-3 winners were
censused at the ball level.  At \(R=8\):

| tower | base | ball | types | margin |
|---|---|---|---|---|
| tw_3_2 | S3 | 3,336 | 58 | 0.182 |
| tw_4_4 | A4 | 4,673 | 63 | 0.280 |
| tw_5_2 | D5 | 11,936 | 72 | 0.173 |
| tw_6_2 | order 6 | 10,641 | 102 | 0.358 |

All positive.  The class-poor level data, including the decaying
class-rate flags on tw_3_2 and tw_4_4, do not produce type-poor
balls.  The tower family survives the sieve at the measured levels.
Recorded in `tw_tower_census.md`.

## Stage 4: the type-poor a2t candidate is rejected

`a2t_ef03468c01` at level 4 has group order 2,187 and 107 total
conjugacy classes.  The exact class census of the ball:

| R | ball | exact classes | \(h_{\text{exact}}\) |
|---|---|---|---|
| 4 | 115 | 31 | 0.858 |
| 6 | 583 | 49 | 0.649 |
| 8 | 1,341 | 63 | 0.518 |
| 10 | 1,701 | 85 | 0.444 |

The cycle-type proxy saw 8 types at level 8, but the exact classes
reach 63 at \(R=8\) and 85 at \(R=10\), out of 107.  The group is
class-rich; the type-poor flag was an artifact of the coarse
conjugacy invariant.  Stage 4 rejects the candidate.

The engineering lesson: to survive stage 4 a group needs
subexponential exact class growth in the diagonal ball, not just few
cycle types.  The exact classes are governed by the level class
number, which for every atlas candidate grows exponentially.

## The engineered PSL2(q) tower fails stage 2

The designed tower \(G_n=\mathrm{PSL}_2(q_n)\wr G_{n-1}\) was built to
make the local factors as class-poor as possible: 9 classes at degree
14 for \(\mathrm{PSL}_2(13)\), against 135 for \(A_{14}\).  Complete
balls at \(R=7\) for the level-2 towers
\(\mathrm{PSL}_2(q)\wr\mathrm{PSL}_2(5)\), three generators:

| top \(q\) | N | types | \(h_{\text{type}}\) | margin |
|---|---|---|---|---|
| 7 | 48 | 92 | 0.646 | 0.323 |
| 9 | 60 | 80 | 0.626 | 0.269 |
| 11 | 72 | 111 | 0.673 | 0.329 |
| 13 | 84 | 115 | 0.678 | 0.257 |

The type entropy does not fall as the local factor becomes
class-poorer and larger, and every margin is positive.  The design
does not enter the candidate band (0.22--0.35 type entropy) and the
type sieve proves exponential classes throughout.  The engineering
route through class-poor simple local factors is closed at these
sizes.

A structural remark: a margin-positive ball cannot be a counterexample
by the conditional theorem, so any surviving candidate must be a
margin-negative ball.  No group in the atlas has produced one.  The
class-poor local-factor design was the natural attempt, and it gives
positive margins at every measured \(q\).  See
`engineered_psl_tower.md`.

## Stage 4 resolution: the survivor is the lamplighter

The one presentation that survived the funnel is `a3_cf9be944d3`.
Decoding it shows that its third state duplicates the second, so it is
a 2-state automaton over the binary alphabet with
\(a=\sigma(b,a)\), \(b=(b,a)\), \(\sigma=ab^{-1}\) the root swap.
By the Grigorchuk--\.Zuk classification, a 2-state binary automaton
generates one of six groups: \(1\), \(C_2\), \(C_2\times C_2\),
\(\mathbb{Z}\), \(D_\infty\), \(\mathbb{Z}\wr C_2\).  Only the
lamplighter has exponential word growth, and the measured growth is
exponential, so \(G\cong\mathbb{Z}\wr C_2\).  Direct invariants at
level 8 match: metabelian of derived length 2, abelianization
\(C_2\times C_8\), generators of orders \(16,8\).

### Why it passed and the others did not

- **Stage 1 excludes the rest of its class.**  The other five groups
  of the classification are finite or virtually cyclic, so they fail
  exponential growth and never enter the funnel.  The candidate is the
  unique exponential member of its class.
- **Stage 2: the smallest level action in the atlas.**  The level
  orders are \(2^{n+O(1)}\) (2, 8, 32, 64, 256, ...), and the
  level-8 ball meets only 8 cycle types.  The other exponential
  presentations act with much larger level quotients and meet hundreds
  to thousands of types.
- **Stage 4: the plateau is an artifact.**  The level quotients are
  2-groups of order \(2^{n+4}\) with at most 352 classes at level 12,
  so the exact-class count in the quotient ball saturates at about
  100.  The lamplighter's conjugators act at unbounded depth, exactly
  the directions truncated by the level-\(n\) quotient.  Its true
  conjugacy growth is exponential: the conjugacy and word growth rates
  coincide for standard generators (Parry; Mercier), and the conjugacy
  ratio is \(\Theta(\log r/r)\) (Ciobanu--Cox--Martino; Guo).
- The earlier rejected candidates (`a2t_ef03468c01`,
  `a3t_cc348c382f`) have level class numbers that keep growing with
  the level, so their rejection was not a saturation artifact.

The sieve found a classical amenable group with exponential conjugacy
growth, not a counterexample.  Quotient-based exact-class counting is
blind to this group by construction.  Details:
`sieve_survivor_lamplighter.md`.

### Finite presentability

The lamplighter group is **not finitely presentable**.  Baumslag's
criterion (1961): \(G\wr H\) is finitely presentable iff \(G\) is
trivial or \(H\) is finite.  With \(G=C_2\) and \(H=\mathbb{Z}\) the
criterion fails, and the standard presentation
\(\langle a,t\mid a^2,\ (a t^n a t^{-n})^2\ (n\in\mathbb{Z})\rangle\)
has no finite equivalent.
