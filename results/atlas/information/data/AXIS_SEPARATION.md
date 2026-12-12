# Axis separation across the channel family

The class-fusion comparison of C128 does not separate the
sibling from Hanoi3 or the dense group. The spectral and
mixing axes do. The table puts the axes side by side.

| axis | Hanoi3 | sibling | dense | sibling rank |
|---|---|---|---|---|
| alpha_3 (class information) | 0.2952 | 0.3194 | 0.3364 | 2/3 |
| eff_share (effective class support) | 0.269 | 0.167 | 0.116 | 2/3 |
| q_3 (heat capacity) | 0.3519 | 0.3747 | 0.3367 | 1/3 |
| gap_3 (spectral gap, lower is more mixing) | 0.0713 | 0.0256 | 0.1359 | 1/3 |
| g_3 (gap exponent, higher is more mixing) | 0.8010 | 1.1120 | 0.6060 | 1/3 |

## What this shows

The sibling is the extreme on all three spectral and mixing
axes at levels 2, 3 and 4: the largest $q$, the smallest
gap and the largest gap exponent. It is not the extreme on
the class axes. Its $\alpha_3$ is in the middle, and its
effective fusion share is in the middle.

The class information and the fusion share are shared
family properties. The spectral and mixing data are not.
The candidate's signal is geometric and dynamical, not
class-theoretic.

The consequence for the infinite bridge is direct. The
class-fusion channel is a constraint that all three groups
satisfy. It cannot by itself identify the counterexample
candidate. The distortion and mixing side, which is where
the sibling separates, is the side that must carry the
infinite passage.

This is a finite-level, three-group comparison. It does not
prove subexponential conjugacy growth. It locates the
candidate's signal on the atlas.

Tables: `axis_separation` and `axis_separation_summary`.
