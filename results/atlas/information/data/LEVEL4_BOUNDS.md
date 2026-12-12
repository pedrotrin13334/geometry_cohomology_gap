# Level-4 kernel bounds and sandwich floors

The direct conjugacy class counts of the level-4 kernels are
out of reach. `NrConjugacyClasses` timed out at 300 seconds
for both the dense and the sibling kernel.

The level-4 kernel is a subgroup of $S_3^{27}$. The index is
2 for the dense group and 512 for the sibling. The
abelianization gives the number of linear characters, hence
a lower bound on $k(N_4)$. The index gives an upper bound,
because each $S_3^{27}$ class splits into at most index
classes. Therefore

$$k(N_4)\in[2^d,\ \mathrm{index}\cdot 3^{27}],$$
$$\alpha(N_4)\in\left[
\frac{d}{\log_2|N_4|},
\frac{\log_2(\mathrm{index}\cdot3^{27})}{\log_2|N_4|}
\right].$$

The sandwich floor is $\alpha(N_4)-\iota_{\max}$, with
$\iota_{\max}=\log_2|G_3|/\log_2|G_4|$.

## Results

| name | |N_4| | index | rank | alpha lower | alpha upper | iota max | floor lower | floor upper |
|---|---|---|---|---|---|---|---|---|
| auto_002498 | 5.117e+20 | 2 | 26 | 0.3779 | 0.6366 | 0.3282 | +0.0498 | 0.3084 |
| auto_011953 | 1.999e+18 | 512 | 18 | 0.2961 | 0.8520 | 0.3275 | -0.0314 | 0.5245 |

The dense group has a positive floor from the rank alone:
$0.0498$. The exact class number would raise it. The sibling's
rank floor is negative, $-0.0314$, so its level-4 sandwich
floor is vacuous without the exact class count.

## Relation to the class-growth analysis

The level-4 kernel class number is the sandwich input at
level 4. The direct count is out of reach, so the bounds are
the honest substitute. For the dense group the rank bound
already gives a positive floor. For the sibling the exact
class number is needed, exactly as at level 3, where the
exact count 3375 turned a vacuous rank bound into a positive
floor.

The class-growth analysis at level 4 is correspondingly
limited. The dense case has a positive sandwich floor and a
class-information bracket. The sibling has a bracket but no
positive lower floor from the rank.

The infinite rank gradient remains the open step. The finite
kernel rank densities continue to decay: $1.9\times10^{-9}$
for the dense group and $2.1\times10^{-8}$ for the sibling at
level 4. That is consistent with cost near 1 and
subexponential orbit growth, but the true rank gradient of
the infinite level stabilizers is not computed.

Tables: `level4_bounds` and `level4_bounds_summary`.
