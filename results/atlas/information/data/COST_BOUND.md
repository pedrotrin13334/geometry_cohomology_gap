# Cost bound from fixed-set measures of the boundary action

The natural replacement for iota is the cost of the boundary
action, which is an orbit equivalence invariant. The first
test is the fixed-set measure bound.

## Method

For a Mealy automorphism $g$ with root permutation $\pi$ and
sections $g|_a$, a boundary word $a v$ is fixed iff $a$ is
fixed by $\pi$ and $v$ is fixed by $g|_a$. With the uniform
Bernoulli measure,

$$\mu_i=\frac{1}{d}\sum_{a:\ a^{\pi_i}=a}
\mu_{\mathrm{trans}(i,a)}.$$

The moved set has measure $1-\mu_i$, and the cost of the
natural generating set is at most
$\sum_i(1-\mu_i)$.

## Results

| name | generators | degree | fixed measures | unit eigenvalue | cost bound | cost-1 |
|---|---|---|---|---|---|---|
| auto_025434 | 2 | 3 | 0.0000 0.0000 | no | 2.000 | 1.000 |
| auto_011953 | 2 | 3 | 0.0000 0.0000 | no | 2.000 | 1.000 |
| auto_015357 | 3 | 3 | 0.0000 0.0000 0.0000 | no | 3.000 | 2.000 |
| auto_002498 | 4 | 3 | 0.0000 0.0000 0.0000 0.0000 | no | 4.000 | 3.000 |
| auto_039152 | 5 | 3 | 0.0000 0.0000 0.0000 0.0000 0.0000 | no | 5.000 | 4.000 |
| auto_022118 | 5 | 3 | 0.0000 0.0000 0.0000 0.0000 0.0000 | no | 5.000 | 4.000 |
| auto_001223 | 3 | 3 | 0.0000 0.0000 0.0000 | no | 3.000 | 2.000 |
| auto_047678 | 4 | 3 | 0.0000 0.0000 0.0000 0.0000 | no | 4.000 | 3.000 |

## The comparison with iota

The 648 groups give cost-1 = 1.0, which coincides with their
atlas iota 1.0. The 1296 groups give cost-1 = 2 to 4, while
their atlas iota is 0.9033. The sibling match is a
coincidence of the two-generator set.

All channel generators have measure-zero fixed sets. They
move almost every boundary point. The natural cost bound is
therefore just the number of generators, not the action image
information that the atlas iota measures.

## What this means

* The naive fixed-set cost bound is not the atlas iota.
* The cost is still a distinct orbit equivalence invariant,
  but the bound needs the infimum over generating sets, or the
  rank gradient of the level stabilizer chain
  (Abért-Nikolov: cost = 1 + rank gradient under the chain
  conditions).
* The outer iota remains the invariant extension datum. The
  q-margin and the maximal-merging correction of C119 stand.
* The cost replacement is open. It requires the rank gradient
  or a minimal generating set of the infinite group, not the
  natural automaton set.

Tables: `cost_bound` and `cost_bound_summary`.
