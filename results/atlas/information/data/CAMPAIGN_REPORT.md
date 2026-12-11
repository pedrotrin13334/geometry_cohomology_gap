# Campaign report: three-axis profiles from simple to complex

## Scope

The campaign has 86 families and 280 level rows, with 85 complete three-axis
profiles, organized in tiers.

| tier | family class | families | rows |
|---|---|---:|---:|
| 1 | three-state and four-state binary automata | 65 | 195 |
| 2 | generalized Grigorchuk classes | 13 | 52 |
| 4 | growing rank \(A_5\wr S_n\) | 1 | 19 |
| 5 | branch groups (Grigorchuk, Basilica, Hanoi, GS3, FG) | 5 | 12 |
| 6 | fiber tower level 3 | 2 | 2 |

Tier 3, the alternating wreath towers, is not yet in the campaign table. The
cloud and Gibbs coordinates are computed, but the normalized extension
coordinate is effectively zero by the wreath formula and has not been added.

The campaign data is in `campaign_level` and `campaign_family`. The views are
`v_campaign`, `v_campaign_family`, and `v_campaign_index`.

## Tier means

Last complete level per family:

| tier | \(\alpha\) | \(\iota\) | \(q\) | \(\mathcal G\) |
|---|---:|---:|---:|---:|
| binary automata | 0.709 | 0.188 | 0.267 | 0.811 |
| generalized Grigorchuk | 0.546 | 0.363 | 0.309 | 0.760 |
| growing rank | 0.134 | 0.341 | 0.070 | 0.373 |
| branch groups | 0.465 | 0.575 | 0.296 | 0.812 |
| fiber tower | 0.390 | 0.481 | 0.141 | 0.635 |

The branch groups and the binary automata have almost the same mean index,
but for opposite reasons. The automata are class-rich and extension-poor.
The branch groups are class-poorer and extension-rich.

## The alpha-iota trade-off

The correlation matrix of the three coordinates over the 85 complete profiles is

\[
\operatorname{Corr}(\alpha,\iota)=-0.748,
\qquad
\operatorname{Corr}(\alpha,q)=0.125,
\qquad
\operatorname{Corr}(\iota,q)=-0.035.
\]

The cloud and extension axes are strongly negatively correlated. Class-rich
families have small action defects. Class-poor families have large action
defects. The Gibbs coordinate is nearly independent of both.

This is the first large-sample support for the extension-class trade-off.
It is exactly the pattern predicted by the extension-class bound: a larger
action image lowers the guaranteed class growth, so class-poor levels can
carry a large extension coordinate.

The Gibbs axis is independent. It is not a shadow of the cloud or extension
axes in this sample. That supports the three-axis reading.

## The Pareto frontier

The partial order has a Pareto-minimal frontier of 10 families. A family is on
the frontier if no other family is below it in all three coordinates.

| tier | family | \(\alpha\) | \(\iota\) | \(q\) |
|---|---|---:|---:|---:|
| binary automata | a4b_dd72c88e8a | 1.000 | 0.000 | 0.062 |
| binary automata | a3_262437bdc6 | 0.556 | 0.333 | 0.306 |
| generalized Grigorchuk | grig_112 | 0.516 | 0.333 | 0.309 |
| generalized Grigorchuk | grig_1122 | 0.516 | 0.333 | 0.309 |
| generalized Grigorchuk | grig_1123 | 0.516 | 0.333 | 0.309 |
| binary automata | a3_bbcd88b285 | 0.570 | 0.333 | 0.187 |
| generalized Grigorchuk | grig_122 | 0.570 | 0.111 | 0.309 |
| generalized Grigorchuk | grig_1222 | 0.570 | 0.111 | 0.309 |
| binary automata | a4b_3d21cab95a | 0.617 | 0.000 | 0.069 |
| growing rank | growing_rank_A5 | 0.134 | 0.341 | 0.070 |

The frontier has three corners. The abelian corner has \(\alpha=1\),
\(\iota=0\), and low \(q\). The balanced corner has \(\alpha\approx0.55\),
\(\iota\approx0.33\), and \(q\approx0.3\). The growing-rank corner has
\(\alpha=0.134\), \(\iota=0.341\), and \(q=0.070\).

The growing-rank family is Pareto-optimal despite having the lowest index,
because no other family is below it in all three coordinates. It is the
class-poorest family and the Gibbs-poorest family, but its extension
coordinate is larger than the abelian corner.

## Top and bottom non-abelian profiles

The top non-abelian index is the automaton `a4b_ad92c77790` at level 2, with
index 0.972, \(\alpha=0.774\), \(\iota=0.333\) and \(q=0.484\). The next
complete profile is the same automaton at levels 3 and 4, with
\(\alpha=0.831\), \(\iota=0\) and \(q=0.5\). The bottom is the growing-rank
family at 0.340.

The index ranks the abelian automata at the top because \(\alpha=1\). This is
the main caveat: the index measures information magnitude, not algebraic
complexity. An abelian group has maximal class information because every
element is its own class. It has zero extension information. The partial
order is the correct classification. The index is a summary.

## The fiber tower

The level-3 fiber tower is the largest construction in the campaign. It has
order 103,680,000, class number 1,325, and kernel order 3,600 over the
four-generator diagonal subgroup. Its profile is

\[
\alpha=0.390,\qquad \iota=0.038,\qquad q=0.141,\qquad \mathcal G=0.416.
\]

The full lift defect is \(I_\alpha=12.8138\) bits, but 11.8138 of those bits
are inner automorphisms of the kernel. The outer action is \(C_2\), so the
honest extension information is one bit. After the correction the fiber tower
is above the growing-rank family in \(\alpha\) and \(q\) but far below it in
\(\iota\), so the two profiles are incomparable in the product order. It
remains strictly below the branch groups in all three coordinates.

This is the first clear separation between **normalized information density**
and **total information**. The fiber tower has a larger raw log order than
the Grigorchuk level 5 (26.6 bits against 22 bits), but its normalized class
exponent, extension fraction, and heat capacity are all lower. The index is a
density. A large construction can have a lower density than a small branch
group. The theory should report both the normalized profile and the raw
scale. The campaign stores both `log2_order` and the normalized coordinates.

## Patterns

1. **The alpha-iota trade-off is an automaton effect.** The row-level
   correlation is \(-0.50\), but the balanced stratified sample gives
   \(0.04\). Within the automata it is \(-0.82\), within the infinite
   families it is \(0.48\). The sign depends on the stratum, so there is
   no universal trade-off.
2. **The Gibbs axis is not independent.** On the balanced sample the
   alpha-q correlation is \(0.53\) and the iota-q correlation is
   \(0.27\). The axes are distinct invariants, but they are statistically
   coupled.
3. **The branch groups and the automata occupy different faces of the cube.**
   The automata are cloud-rich and extension-poor. The branch groups are
   cloud-poorer and extension-rich. Their mean indices are almost equal.
4. **The generalized Grigorchuk family has a narrow cloud range and a wide
   extension range.** The alpha values are 0.516 to 0.774, while iota ranges
   from 0 to 0.583. The extension axis separates the family classes.
5. **The growing-rank family is the Pareto-optimal class-poor corner.**
   It has the lowest alpha and the lowest q, but a moderate iota. It is the
   proof of concept for information conservation.
6. **The abelian automata dominate the index top.** This is a feature of the
   cloud coordinate, not a sign of algebraic complexity. The theory needs a
   separate treatment of the abelian case, or the index should be reported
   with the partial order.
7. **Normalized density and total information are different.** The fiber
   tower is above the growing rank in \(\alpha\) and \(q\), below it in
   \(\iota\), and below the branch groups in all three normalized
   coordinates. Its raw log order is the largest in the campaign. The index
   measures density, not total information.

## Open questions

1. The alpha-iota correlation is not universal. The next question is which
   structural classes carry which sign, and whether the within-infinite
   positive correlation is stable.
2. Does the frontier persist with more families and deeper levels?
3. The extension coordinate is now the outer action defect. The full action
   image is recovered as \((|K_n|/|Z(K_n)|)2^{I_\alpha(n)}\). The remaining
   question is how often the inner part dominates, as it does for the fiber
   tower and the Hanoi level-2 kernel.
4. Tier 3, the alternating wreath towers, is missing. Add them with the
   wreath formula \(I_\alpha(n)=\log_2|G_{n-1}|\) and a fixed generating set
   for the Gibbs coordinate.
5. The Bishop-Schesler group is not yet in the campaign. The fiber tower is
   present at level 3. The next step is level 4 and the Bishop-Schesler
   level groups.

## Reproduce

The campaign scripts are in `scripts/`:

- `make_campaign_export.py` generates `campaign_export.g`.
- `campaign_export.g` writes `campaign_level_actions.txt`.
- `campaign_gibbs.py` writes `campaign_gibbs.tsv`.
- `make_campaign_extension.py` generates `campaign_extension.g`.
- `campaign_extension.g` writes `campaign_extension_raw.log`.
- `build_campaign_atlas.py` builds `campaign_level` and `campaign_family`.

The rebuild from cached logs is `python3 scripts/build_all.py`.

## Queries

```sql
select * from v_campaign_index limit 20;
select tier, tier_label, count(distinct name) families, count(*) rows
from campaign_level group by tier;
select * from v_campaign_family where tier = 5;
```
