# Full spectral measures, free energy and spectral dimension

The q coordinate is the variance of the generating-set
Laplacian eigenvalues. This report keeps the whole eigenvalue
list and computes the free energy, the heat capacity, the
entropy and the finite-size spectral dimension.

## Method

For each level group, GAP exports the generator images. The
normalized Laplacian is

$$L = I - \frac{1}{2k}\sum_s (P_s + P_s^{-1}).$$

The free energy is $F(\beta)=\log\operatorname{Tr}(e^{-\beta L})$.
The heat capacity is $C(\beta)=\beta^2\operatorname{Var}_\beta(L)$.
The entropy is $S=\beta U+F$. The finite-size spectral
dimension is estimated from the peak of
$d_s(t)=2t\langle L\rangle_t$. It is a peak value on a finite
graph, not the thermodynamic spectral dimension.

## Results

| source | name | n | degree | q | gap | g | d_s peak | C peak | beta peak |
|---|---|---|---|---|---|---|---|---|---|
| channel | auto_001223 | 2 | 9 | 0.2702 | 0.3425 | 0.4877 | 1.690 | 0.1384 | 3.16 |
| channel | auto_002498 | 2 | 9 | 0.3858 | 0.2292 | 0.6705 | 1.418 | 0.1001 | 4.64 |
| channel | auto_011953 | 2 | 9 | 0.4275 | 0.1376 | 0.9026 | 1.298 | 0.0900 | 3.16 |
| channel | auto_015357 | 2 | 9 | 0.3889 | 0.2324 | 0.6641 | 1.427 | 0.1012 | 3.16 |
| channel | auto_022118 | 2 | 9 | 0.2802 | 0.2112 | 0.7076 | 1.535 | 0.1217 | 3.16 |
| channel | auto_025434 | 2 | 9 | 0.3889 | 0.2168 | 0.6957 | 1.460 | 0.1088 | 3.16 |
| channel | auto_039152 | 2 | 9 | 0.3417 | 0.1701 | 0.8061 | 1.357 | 0.0980 | 2.61 |
| channel | auto_047678 | 2 | 9 | 0.2431 | 0.1232 | 0.9530 | 1.207 | 0.0895 | 12.12 |
| fr | basilica | 1 | 2 | 0.2500 | 1.0000 | -0.0000 | 0.557 | 0.2173 | 2.61 |
| fr | basilica | 2 | 4 | 0.4375 | 0.2929 | 0.8858 | 0.839 | 0.1244 | 2.61 |
| fr | basilica | 3 | 8 | 0.3750 | 0.0990 | 1.1120 | 1.082 | 0.0766 | 4.64 |
| fr | basilica | 4 | 16 | 0.3438 | 0.0364 | 1.1949 | 1.204 | 0.0427 | 12.12 |
| fr | fg3 | 1 | 3 | 0.1250 | 0.7500 | 0.2619 | 0.926 | 0.2511 | 3.83 |
| fr | fg3 | 2 | 9 | 0.2222 | 0.1376 | 0.9026 | 1.203 | 0.0838 | 17.78 |
| fr | fg3 | 3 | 27 | 0.2423 | 0.0233 | 1.1406 | 1.308 | 0.0280 | 121.15 |
| fr | grigorchuk | 1 | 2 | 0.0625 | 0.5000 | 1.0000 | 0.557 | 0.2193 | 4.64 |
| fr | grigorchuk | 2 | 4 | 0.2500 | 0.1910 | 1.1942 | 0.816 | 0.1359 | 8.25 |
| fr | grigorchuk | 3 | 8 | 0.2969 | 0.0505 | 1.4357 | 0.925 | 0.0652 | 8.25 |
| fr | grigorchuk | 4 | 16 | 0.3086 | 0.0128 | 1.5720 | 1.004 | 0.0338 | 8.25 |
| fr | gs3 | 1 | 3 | 0.1250 | 0.7500 | 0.2619 | 0.926 | 0.2511 | 3.83 |
| fr | gs3 | 2 | 9 | 0.2639 | 0.3170 | 0.5229 | 1.503 | 0.1084 | 4.64 |
| fr | gs3 | 3 | 27 | 0.2608 | 0.0712 | 0.8017 | 1.784 | 0.0412 | 3.83 |
| fr | hanoi3 | 1 | 3 | 0.2222 | 1.0000 | -0.0000 | 0.922 | 0.2538 | 2.61 |
| fr | hanoi3 | 2 | 9 | 0.3210 | 0.2324 | 0.6641 | 1.310 | 0.0890 | 2.61 |
| random | auto_14715 | 6 | 64 | 0.3329 | 0.0032 | 1.3805 | 1.694 | 0.0170 | 3.83 |
| random | auto_15354 | 5 | 32 | 0.0200 | 0.0038 | 1.6047 | 1.216 | 0.0240 | 681.29 |
| random | auto_2183 | 3 | 27 | 0.2229 | 0 | n/a | 0.929 | 0.0256 | 3.83 |
| random | auto_3062 | 3 | 27 | 0.3256 | 0 | n/a | 1.438 | 0.0388 | 3.83 |
| random | auto_3580 | 4 | 81 | 0.2249 | 0 | n/a | 2.150 | 0.0178 | 4.64 |
| random | auto_3943 | 4 | 16 | 0.1975 | 0.0102 | 1.6525 | 1.004 | 0.0339 | 12.12 |
| random | auto_4321 | 4 | 81 | 0.4225 | 0 | n/a | 0.829 | 0.0069 | 2.61 |
| random | auto_4431 | 5 | 32 | 0.1084 | 0.2483 | 0.4020 | 2.754 | 0.0696 | 8.25 |
| random | auto_4820 | 4 | 81 | 0.4672 | 0 | n/a | 0.879 | 0.0066 | 2.61 |
| random | auto_5176 | 4 | 81 | 0.3194 | 0 | n/a | 1.716 | 0.0163 | 3.83 |
| random | auto_5556 | 6 | 64 | 0.2648 | 0.0963 | 0.5627 | 2.409 | 0.0249 | 12.12 |
| random | auto_8740 | 2 | 16 | 0.2100 | 0.3151 | 0.4166 | 2.179 | 0.1032 | 4.64 |

## The gauge test

The six level-2 groups of order 1296 have the same
representation degree distribution and different spectra.
Their q values, gaps and spectral-dimension peaks are:

| name | q | gap | d_s peak |
|---|---|---|---|
| auto_015357 | 0.3889 | 0.2324 | 1.427 |
| auto_002498 | 0.3858 | 0.2292 | 1.418 |
| auto_039152 | 0.3417 | 0.1701 | 1.357 |
| auto_022118 | 0.2802 | 0.2112 | 1.535 |
| auto_001223 | 0.2702 | 0.3425 | 1.690 |
| auto_047678 | 0.2431 | 0.1232 | 1.207 |

Six random actions are disconnected. Their `gap` is reported
as zero and their `g` as n/a. They are excluded from the
spectral-gap comparison. Their heat capacity and spectral
dimension are still computed from the full Laplacian, but the
mixing interpretation does not apply.

The representation distribution is the same. The spectra are
not. The finite-level spectral data depend on the generating
set. This is the same lesson as C115, now on the full
spectrum. The KNS limit and the spectral type are the
candidate gauge-invariant replacements.

## What this changes

* q is one moment of a much richer finite-level measure. The
  full measure, the free energy and the heat capacity are
  computable on the existing sample.
* The finite-level spectrum is not gauge-invariant. The six
  1296 groups prove it.
* The spectral dimension is a candidate geometric coordinate.
  It must be compared with the boundary Dirichlet form before
  it can be called structural.
* The next steps are the KNS limit, the spectral type, and the
  KMS states of the self-similar groupoid.

Tables: `spectral_measures`, `spectral_measure_thermo` and
`spectral_measure_summary`.
