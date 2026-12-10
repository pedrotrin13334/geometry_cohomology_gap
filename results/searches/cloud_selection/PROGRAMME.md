# Programme: continuous optimization of class growth on self-similar towers

This directory contains the runnable pipeline that combines the exact
Nottingham tower, the cloud/arrangement geometry, continuous
optimization, the variational layer, the extrapolation, and the
weighted self-similar family.

## Layers

1. Inner exact layer: the arrangement of a node, the continuous split
   relaxation, the lift formula, and the resulting class numbers.
2. Compatibility layer: the exact natural split set from the true N11
   and N12 groups, the Jaccard distance, and the Fisher/transport
   coordinates.
3. Variational layer: the Bellman recursion with the cloud action
   (Fisher plus class growth plus compatibility), and its log/max-plus
   asymptotic form.
4. Extrapolation layer: a backtested rolling exponential fit of the
   class numbers with prediction bands.
5. Outer well-posed layer: the weighted filtration family, where every
   parameter point is a self-similar filtration and the objective is the
   polynomial exponent c(theta).

## Stage commands

True quotients and arrangements:

    python3 -I make_nott_perms.py DEG nott_perms_DEG.g
    gap -q -b export_729_arrangement.g          # 729_arrangement.txt
    gap -q -b export_n12_arrangement.g          # n12_arrangement.txt
    gap -q -b natural_n11_split.g               # n11_arrangement.txt, n11_natural.txt

Inner continuous solver:

    python3 -I continuous_opt.py n12_arrangement.txt 6
    python3 -I continuous_opt.py 729_arrangement.txt 6

Compatibility metric and Pareto sweep:

    python3 -I metric_opt.py n11_arrangement.txt n11_natural.txt 0,0.5,2,10,100

Variational layer:

    python3 -I variational.py n11_arrangement.txt n11_natural.txt

Extrapolation:

    python3 -I extrapolate.py [abundance.csv] [window] [horizon]

Weighted self-similar family:

    python3 -I weighted_family.py 7 subsets
    python3 -I weighted_family.py 7 weights 2,3,4,5,6,7

Asymptotic layer and growth evidence:

    python3 -I asymptotic.py          # log-split density, finite rates, bounds
    python3 -I growth_evidence.py     # model comparison and rate scaling
    python3 -I extrapolate.py         # backtested rolling forecast

Continuous automaton family (dual numbers):

    python3 -I dual_numbers.py 4      # full deformation and special fiber
    python3 -I dual_scan.py 4         # tangent-direction scan

Lookahead and dynamic program:

    gap -q -b true_n11_lookahead.g
    shard_n12_s8_*.g, shard_n12_s32_*.g         # parallel N12 sweeps

## Data files

- `true_quotients.csv`: levels 6 to 12, class numbers, spectra, minima,
  natural splits, strata.
- `729_arrangement.txt`, `n11_arrangement.txt`, `n12_arrangement.txt`:
  the arrangements (constraint vectors per class).
- `n11_natural.txt`: the exact natural split set at N11 (26 of 218).
- `extrapolation.csv`, `weighted_family.csv`: forecast and family scans.

## Current status

- The inner solver finds the exact minimum split 8 at N12 in 12 s and
  the exact minimum 0 at 729.
- The natural split reference at N11 is 26, validated by the truncation
  homomorphism, and the Pareto front has anchors (2, 0.923) and (26, 0).
- The variational layer reproduces the transport identity W1 = dk and
  ranks the natural and minimal paths with an explicit action.
- The toy prediction chain gives 43 and 81 exactly; the one-step minimum
  is degenerate, so the dynamic program is required for the path.
- The weighted-family scan at N6 shows the full natural group has the
  smallest exponent, 2.073; the proper subgroups are worse.
- The local exponential extrapolation is backtested to about 10 percent
  over one to three steps.

## Caveats

The continuous split space maps to central-extension towers, not
directly to self-similar groups. The compatibility coordinate is a
certified necessary condition at the natural node, not a full feasible
set. The outer weighted family is the layer where the map back to a
self-similar group is structural. The asymptotic rate requires the
log/max-plus form and a stationary family; the finite data cannot
determine it.
