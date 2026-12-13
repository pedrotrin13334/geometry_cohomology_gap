# Overnight run log, 2026-12-12

Autonomous run. Focus: infinite self-similar-like groups, the three-axis
data, the property map, the reverse map, and the theory laws. Finite-group
census and its Monte Carlo stopped by user request. The finite runs kept
are the level quotients already inserted: the fixed towers, the V(H)
census, the level-3 completion, and the growing-rank families.

## State at start

- Level-3 axes complete for 139 families: 19 fixed towers and 120 V(H)
  transitive groups. Campaign table 603 of 620 strict.
- Aleshin axes filled from the raw logs: alpha 1, 0.8305, 0.7143, 0.6459
  and iota 0, 0.25, 0.2857, 0.20 at levels 1 to 5; q already 1 to 10.
- Infinite map note: 23 entries. Deepest complete vectors:
  Grigorchuk (0.4215, 0.5455, 0.3115) index 0.756,
  Basilica (0.5000, 0.5000, 0.3437) 0.786,
  GS3 (0.5302, 0.4286, 0.2608) 0.730,
  Hanoi (0.4076, 0.2768, 0.3210) 0.588,
  FG (0.4669, 0.4000, 0.2423) 0.661,
  Aleshin (0.6459, 0.2000, 0.1667) 0.696,
  sibling (0.4376, 0.2768, 0.4275) 0.671,
  fiber tower (0.3895, 0.0376, 0.1408) 0.416,
  growing alternating (0.2071, 0.1221, 0.1010) 0.261,
  V4(A4) (0.2865, 0.2381, 0.0512) 0.376,
  V10(A10) (0.1138, 0.0991, 0.0296) 0.154.
- Sibling q3 = 0.3747 against alpha3 = 0.3194. The only observed q > alpha.

## Hypotheses

H1 Local-group law. The fixed-tower limit
alpha_inf = ((d^2-1) alpha2 - 1)/d^2 is positive for every fixed d with
k(H)^{d-1} > |H|. The V(H) census should show alpha_inf increasing with
the class richness of H at fixed d, and alpha_inf tending to 0 only when
the local class exponent does.

H2 Class-poor versus finitely presented. Class-poor level towers need
growing local groups or non-finite presentability. The fixed towers are
finitely presented and have a positive alpha floor. The alternating
tower and the fiber/pro-p families are class-poor at the level and are
not finitely presented.

H3 Axis ordering. The index G = sqrt(alpha^2 + iota^2 + q^2) should rank
the branch groups above the class-poor growing towers. The ranking is
coordinate dependent and not a theorem.

H4 Violations. q > alpha is rare. The sibling is a genuine counterexample
to cloud-Gibbs domination. The finite and V(H) censuses should show no
further violations at the sampled levels.

H5 Word-group separation. Finitely presented and non-finitely presented
word groups will overlap in a single profile point. The separation, if
any, will come from the alpha trend or limit and the level-order growth.

## Stages

S0 Audit and backup. Check the Aleshin values, fixed limits, q ranges,
sibling violation, V(H) monotonicity. Backup the database.

S1 Infinite completion. Alternating tower level-3 q on 210 points.
Aleshin level-6 alpha from the stored class log and level-6 extension if
feasible. Houghton-like level-2 axes. Pro-p self-similar finite quotient
axes. Bishop-Schesler class exponent. Sibling level-3 iota time-boxed.

S2 Word-group sweep. Curated families with known FP, FG, and growth
labels. Automata and L-presentation sample from the existing scans, with
unknown statuses recorded as unknown, not guessed.

S3 Theory. Laws, predictions, property map, reverse map. Complete the
expert critique and law ledgers.

S4 Final audit and report.

## Findings

### S0 audit
Complete axes at the start: 603 of 620 campaign rows. Aleshin axes
recovered from the raw class and extension logs. Fixed-tower limits
verified against the exact recursion. The sibling remains the only
q > alpha witness.

### S1 infinite completion

Alternating tower level 3. The 210-point action gives q3 = 0.0482,
down from q2 = 0.1010. The level-3 alpha is not computed. The exact
values are unknown, the upper bound from the weighted-average argument
is 0.2877. The level-3 iota is 1.18e-14, effectively zero. Stored as a
partial-alpha row with the bounds table `alternating_tower_bounds`.

Aleshin. The class log gives level-6 alpha 0.5891 from order 16384 and
304 classes. The extension script gives iota = 2/14 = 0.1429 at level 6
and 4/21 = 0.1905 at level 7. Level 6 is now the deepest complete
Aleshin vector, (0.5891, 0.1429, 0.1667), index 0.6287. Level 7 has
iota and q, with alpha open.

### The two exceptions that matter for the bridge

Aleshin is the free group F3. Its level class exponents fall, 1.0000,
0.8305, 0.7143, 0.6459, 0.5891, while the infinite group has
exponential conjugacy growth. The Houghton-like group H_3(G_infinity)
is finitely presented, its finite quotients are class-poor, and its
conjugacy growth is exponential. Together they show that the level
three-axis data do not control the infinite conjugacy growth. The
transport from the level to the infinite group is the missing theorem.
This is the main negative lesson for the Guba-Sapir route: class-poor
quotients are not enough.

### Theory draft

`notes/THEORY_MAP_DRAFT.md` records the laws L1 to L6, the property
map schema, the reverse map, the predictions, and the ledger updates.
The key laws are the fixed-tower limit (theorem under the dominance
condition), the local-group law, the class-poor versus finitely
presented trade-off, and the cloud-Gibbs counterexample.

### Ledger

The law ledger now has L19, the fixed-tower limit, and L20, the
cloud-Gibbs failure. The information laws table has both. The critique
ledger updates are drafted in the theory map, section 6. The campaign
table is at 609 of 624 strict three-axis rows.

### S1 pro-p and S2 property map

The pro-p finite quotients give 14 axis rows in `pro_p_axes`. The class
exponents run 0.59 to 1.0, the heat capacities 0.06 to 0.33, and the
outer defects are 0 or 0.48. The pattern is class-rich, small q, and
low iota. The infinite pro-p families are the UT_n(Z_p) and congruence
subgroups, with the finite quotients at levels (n,m).

`notes/PROPERTY_MAP.md` is the synthesis. It contains the family table,
the reverse map, and the two empty regions. The first empty region is
finitely presented, exponential word growth, subexponential conjugacy
growth. That is the Guba-Sapir target. The second is finitely presented
intermediate word growth. No atlas family lies in either region. The
class-poor level towers are not finitely presented or not finitely
generated. The finitely presented groups with class-poor levels,
Aleshin and the Houghton-like group, have exponential conjugacy growth.
The reverse map is the lookup from a property profile to the
constructions and axis regions.

Ledger/audit flag: the `growth_bridge` row for the Fabrykowski-Gupta
group says exponential, while `structural_ledger` says intermediate.
The literature status is intermediate. The growth_bridge row should be
corrected.

### Next stages

S1 continues with the Houghton-like level-2 axes, the pro-p
self-similar finite quotients, and the Bishop-Schesler class exponent.
S2 is the word-group sweep with the curated FP, non-FP, FG and open
families and an automata sample from the existing scans. S3 completes
the property map, the reverse map, and the ledger rows.

### S4. Standardized section and flow (second block)

The standardized section was implemented and verified. One algorithm,
the nearest point in the local Fisher metric with an Occam tie-break,
applied to all 613 complete axis points. The 613 groups sit on 468
distinct points. The largest fiber has 14 groups, 76 fibers are
multi-point, and 68 points are shared by different group names. The
section verifies on all 468 distinct points under both tie-breaks. The
leave-one-out exact-hit rate is 221/613, 36.1 percent, and the
split-half exact-hit rate is 76/306, 24.8 percent. The residual median
is 0.039 in the local Fisher metric and 0.051 in the global
Mahalanobis metric. The exact-hit structure is metric independent.

The fixed towers V_d(A) and V_d(S) at d=11,12 were held out and then
constructed through the same pipeline. The held-out points are
(0.114963, 0.083333, 0.073731) for A11, (0.110754, 0.076923, 0.059016)
for A12, (0.138259, 0.083333, 0.087229) for S11, and (0.131608,
0.076923, 0.082453) for S12. Their residuals to the old cloud are
0.149, 0.121, 0.071 and 0.128. The alpha2 extrapolation from d=4..10
with a+b/d+c/d^2 misses A by 0.0090 and 0.0107 and S by 0.0024 and
0.0023, so the chart extension needs the exact level count, not
coordinate extrapolation.

Pipeline hazard found and fixed: rerunning `build_family_expansion.py`
overwrites the level-3 rows, whose Gibbs coordinate was inserted by
`build_l3_update.py`. Rerunning the level-3 update restores them. The
row diff against the backup shows no other loss. The atlas now has 613
complete points, 631 campaign rows and 18 fixed tower limits.

The chart flow was measured along d=4..12 at level 2. The symmetric
towers have stable step cosines, 0.974 to 0.997, and q decreases
smoothly from 0.1865 to 0.0825. The alternating towers have decaying
cosines, 0.83 to -0.21, and q oscillates with the parity of d. The
local group controls the flow direction, so it is part of the
connection.

The remaining walls are the relator-level flow, since the presentation
table stores only degree, horizon and level count, the gauge dimension,
which needs the relator count, and the cross-family paths at the
presentation level.


