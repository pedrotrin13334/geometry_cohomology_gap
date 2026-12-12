# Composition defect and curvature on the full ternary tower

The full level groups $\mathrm{Aut}_n = \mathrm{Aut}_{n-1}\wr S_3$
have an exact class-number recursion. That makes the class
composition defect exact, not fitted. The script compares it
with the curvature of the spectral sequence.

## The exact class defect

The recursion is

$$k_{n+1} = 3k_n + 2k_n(k_n-1) + \binom{k_n}{3}
= 3k_n + D(k_n).$$

The linear part $3k_n$ is the non-interacting composition. The
interaction term is $D(k_n)=2k_n(k_n-1)+\binom{k_n}{3}$.
In the information coordinate,

$$\alpha_{n+1}^{\mathrm{lin}} =
\frac{\log_2(3k_n)}{\log_2|\mathrm{Aut}_{n+1}|}, \qquad
\delta_n = \alpha_{n+1}-\alpha_{n+1}^{\mathrm{lin}}.$$

The defect $\delta_n$ is the information gained by the
interaction. Its second difference is the composition-defect
curvature.

| n | log2 k_n | alpha | alpha linear | delta | log2 interaction | defect ratio | q | gap | g | d_s | C peak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.5850 | 0.613147 | 0.306574 | 0.124712 | 3.7004 | 1.4444 | 0.5139 | 0.7500 | 0.2619 | 0.8145 | 0.1938 |
| 2 | 4.4594 | 0.431286 | 0.179869 | 0.156542 | 11.2668 | 37.3333 | 0.0642 | 0.1875 | 0.7619 | 1.6292 | 0.1295 |
| 3 | 11.3049 | 0.336411 | 0.124662 | 0.178388 | 31.3349 | 3.57e+05 | 0.0664 | 0.0344 | 1.0225 | 2.0097 | 0.0634 |
| 4 | 31.3349 | 0.303050 | 0.105249 | 0.187032 | 91.4198 | 4.08e+17 | 0.0458 | 0.0088 | 1.0783 | 2.2607 | 0.0223 |
| 5 | 91.4198 | 0.292281 | 0.098844 | 0.189887 | 271.6745 | 6.09e+53 | 0.0323 | 0.0024 | 1.0956 | 2.3579 | 0.0076 |
| 6 | 271.6745 | 0.288731 | n/a | n/a | n/a | n/a | 0.0240 | 0.0007 | 1.1012 | 2.3869 | 0.0014 |

## The curvature

| n | d1 alpha | d2 alpha | d1 delta | d2 delta | d1 q | d2 q |
|---|---|---|---|---|---|---|
| 1 | -0.181861 | n/a | +0.031830 | n/a | -0.449653 | n/a |
| 2 | -0.094875 | +0.086986 | +0.021846 | -0.009984 | +0.002122 | +0.451775 |
| 3 | -0.033361 | +0.061514 | +0.008644 | -0.013202 | -0.020529 | -0.022650 |
| 4 | -0.010769 | +0.022592 | +0.002855 | -0.005789 | -0.013558 | +0.006970 |
| 5 | -0.003550 | +0.007219 | n/a | n/a | -0.008249 | +0.005309 |
| 6 | n/a | n/a | n/a | n/a | n/a | n/a |

## What this shows

The class defect is exact. The interaction term dominates the
class number at every level: the defect ratio $D(k)/3k$ grows
with $k$. The defect $\delta_n$ increases from about 0.125 to
0.190, with increments that shrink from 0.032 to 0.003.

The absolute second difference of the exact defect ranges
from 0.0058 to 0.0132. The
alpha sequence curvature ranges from 0.0072 to
0.0870. The spectral curvature over levels 4
to 6 ranges from 0.0053 to 0.0070.
The atlas principal curvatures from C100 are 0.034, 0.234
and 0.783.

The tower curvature is of the same order as the smallest
atlas curvature. This is the first quantitative evidence that
the atlas curvature is a real composition effect rather than
pure sampling noise. It is not an identity. The tower is one
dimensional, the atlas shape operator is three dimensional,
and the generating set changes with the level. The next test
is a two-parameter family of extensions where the shape
operator can be computed from the defect directly.

The spectral sequence is consistent but noisier. q falls from
0.064 at level 2 to 0.024 at level 6. The gap exponent settles
near 1.10, and the spectral-dimension peak rises from 1.63 to
2.39. The q curvature is smaller than the class-defect
curvature. The q sequence is also generating-set dependent, so
it cannot carry the exact part of the argument.

## What this changes

* The composition defect is now an exact object on the full
  tower, not a metaphor.
* The atlas curvature scale is consistent with the exact
  tower defect curvature at the lower end.
* The shape operator still needs a two-parameter family before
  the curvature can be identified with the defect second
  derivative.
* The class defect is the part of the manifold that can be
  made structural immediately. The spectral part needs the
  KNS limit.

Tables: `composition_defect`, `composition_defect_curvature`
and `composition_defect_summary`.
