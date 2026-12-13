# Standardized section and flow check, 2026-12-12

## 0. The requirement

For every point of the 3-axis manifold, one standardized procedure that
produces a finitely presented group whose computed axis is that point,
and a flow between points. The procedure must not be a different script
per family. This note records the implementation and the verification,
including held-out chart parameters.

## 1. The procedure

The manifold is the point cloud of complete axis triples in
`campaign_bits` at the time of the run. The section is one algorithm for
every query:

\[
\sigma(x) = \operatorname*{argmin}_{p\in R} d_g(x, p),
\]

with ties broken by presentation simplicity (smallest permutation
degree, then smallest horizon, then name, then level). The registry
\(R\) is the full atlas. The distance \(d_g\) is the local Fisher
metric at \(p\) from `local_fisher_metric`, with the global Mahalanobis
metric as the fallback when the local metric is missing.

The verification is the stored axis of \(\sigma(x)\), which is the axis
procedure evaluated on the chosen group. The output is the group, its
level, and the residual \(d_g(x,\sigma(x))\).

The flow is the chart path. Along the fixed tower chart the step
\(d\to d+1\) adds one wreath layer and moves the point \(x(d)\to
x(d+1)\). The discrete tangent is the step vector, and the cosine
between consecutive steps measures the stability of the flow direction.

## 2. The section on the manifold

The run covers 613 complete groups on 468 distinct axis points.

| quantity | value |
| --- | --- |
| groups | 613 |
| distinct points | 468 |
| largest fiber | 14 |
| mean fiber | 1.310 |
| multi-point fibers | 76 |
| singleton points | 392 |
| points shared by different group names | 68 |
| section verified, lexicographic | 468/468 |
| section verified, Occam | 468/468 |
| leave-one-out exact hits | 221/613, 36.1 percent |
| split-half exact hits | 76/306, 24.8 percent |
| leave-one-out residual median | 0.039 |
| leave-one-out residual p95 | 0.194 |
| split-half residual median | 0.084 |

The exact-hit structure is metric independent, since the distance is
zero exactly when the points coincide. The local metric changes the
residual scale (median 0.039 against 0.051 for the global Mahalanobis)
and the nearest choices for the inexact points, not the fibers.

The conclusion for the many-to-one question is quantitative. The axis
point does not determine the group. More than a third of the groups
share their exact triple with another group, and the largest fiber has
14 groups. The section picks one canonical group per point and verifies
it, and the fiber size is the information the point loses.

## 3. Held-out chart extension

The fixed towers \(V_d(A)\) and \(V_d(S)\) at \(d=11,12\) were held out
of the atlas, then constructed through the same pipeline: the level-2
wreath action, the class count, the Gibbs heat capacity.

| group | alpha2 | iota2 | q2 | alpha_inf |
| --- | --- | --- | --- | --- |
| V11_A_min | 0.114963 | 0.083333 | 0.073731 | 0.105748 |
| V12_A_min | 0.110754 | 0.076923 | 0.059016 | 0.103040 |
| V11_S_min | 0.138259 | 0.083333 | 0.087229 | 0.128852 |
| V12_S_min | 0.131608 | 0.076923 | 0.082453 | 0.123750 |

The residual to the old cloud is 0.149, 0.121, 0.071 and 0.128 in the
global Mahalanobis metric. The nearest old groups are V9_A_min,
V10_A_min and V10_S_min. The points are genuinely new.

The alpha2 extrapolation from \(d=4..10\) with the fit
\(a + b/d + c/d^2\) predicts 0.12393 and 0.12148 for A at \(d=11,12\)
against 0.11496 and 0.11075, errors 0.0090 and 0.0107. For S it
predicts 0.14067 and 0.13394 against 0.13826 and 0.13161, errors 0.0024
and 0.0023. Extrapolation alone is not enough on the A side. The exact
level count is needed, so the chart extension has to run the
construction, not interpolate the coordinates.

After insertion through the standardized pipeline the atlas has 613
complete points, and the section verifies the new points.

The insertion exposed one pipeline hazard. Rerunning
`build_family_expansion.py` overwrites the level-3 rows, whose Gibbs
coordinate was inserted separately by `build_l3_update.py`. The fix is
to rerun the level-3 update after the family expansion. The row diff
against the backup shows no other loss.

## 4. The flow

The fixed tower chart at level 2, \(d=4..12\):

| d | A alpha2 | A q2 | S alpha2 | S q2 |
| --- | --- | --- | --- | --- |
| 4 | 0.350654 | 0.100586 | 0.330204 | 0.186523 |
| 5 | 0.236916 | 0.109600 | 0.255669 | 0.156100 |
| 6 | 0.192152 | 0.083140 | 0.223242 | 0.135224 |
| 7 | 0.159651 | 0.093607 | 0.191656 | 0.120158 |
| 8 | 0.150574 | 0.071716 | 0.174819 | 0.108826 |
| 9 | 0.134158 | 0.081962 | 0.158855 | 0.100013 |
| 10 | 0.123946 | 0.064225 | 0.148344 | 0.092975 |
| 11 | 0.114963 | 0.073731 | 0.138259 | 0.087229 |
| 12 | 0.110754 | 0.059016 | 0.131608 | 0.082453 |

The step cosines for A are 0.83, 0.73, 0.30, 0.13, 0.17, -0.02 and
-0.21. The direction rotates. The q coordinate oscillates with the
parity of \(d\), even values below odd values. For S the cosines are
0.974, 0.991, 0.984, 0.996, 0.995, 0.997 and 0.993, so the direction is
stable and q decreases smoothly.

The gap \(\alpha_2-\alpha_\infty\) decreases from 0.084 to 0.0077 on the A
side and from 0.083 to 0.0079 on the S side.

The reading is that the flow is controlled by the local group. The
symmetric towers have a straight tangent in the axis space. The
alternating towers have a parity oscillation in the Gibbs coordinate
that turns the tangent. This is the first geometric signal from the
chart layer, and it says the local group is part of the connection.

## 5. Walls and the next approximations

1. The section is a nearest-neighbor lookup, not a generative map from
   coordinates to presentations. The generative part is the chart
   template at new parameters, which works at \(d=11,12\) when the
   exact construction is run.
2. The relator-level flow is not implemented. The `presentation` table
   stores metadata only, degree, horizon and level count, not relator
   lists. The approximation is the chart parameter path.
3. The gauge dimension is not computable from the stored data. The
   proxies are the presentation degree and horizon, covering 242 of 613
   points, against the 3-dimensional axis.
4. The local Fisher metric covers 250 of 613 points. The rest use the
   global Mahalanobis fallback.
5. Cross-family paths at the presentation level are open. The
   approximation is the nearest-neighbor graph of the section, whose
   edges are the point transitions.

## 6. Conclusion

The standardized procedure works on the attainable set. Every distinct
point of the 3-axis manifold has a canonical group, verified by the
axis computation, under both tie-breaks. The many-to-one ambiguity is
large and quantified, with fibers up to 14 groups and a 36 percent
exact-point redundancy. The chart extension works at new parameters,
and it needs the exact construction rather than coordinate
extrapolation. The chart flow is stable on the symmetric towers and
oscillatory on the alternating towers, which is a real geometric signal
about the connection. The remaining wall is the relator-level flow,
which requires the actual presentation relators.

## 7. Files

- `expansion/solve_manifold.py`, `solver_check.json`
- `expansion/heldout_check.py`, `heldout_check.json`
- `expansion/chart_flow.py`, `chart_flow.json`
- `expansion/heldout_{A11,S11,A12,S12}.tsv`
- `expansion/heldout_gibbs.tsv`, `heldout_actions.txt`
- `expansion/export_heldout_wreath_actions.g`
- `expansion/run_heldout_gibbs.py`
- atlas update: `wreath_classes.tsv` and `family_gibbs.tsv` appended,
  `build_family_expansion.py` then `build_l3_update.py` rerun
