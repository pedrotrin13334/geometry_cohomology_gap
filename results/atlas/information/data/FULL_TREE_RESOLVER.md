# A stronger resolver for the full ternary-tree tower

The channel follow-up left two walls: the level-3 class
number and the level-3 rigid stabilizer. Both fall here, and
a third result changes how the q axis should be read.

## 1. The exact class-number recursion

The full automorphism group of the ternary tree at level $n$
is the iterated wreath product $\mathrm{Aut}_n =
\mathrm{Aut}_{n-1}\wr S_3$, with $\mathrm{Aut}_1 = S_3$.
For a group $G$ with $k$ conjugacy classes, the wreath
product with $S_3$ has

$$k(G\wr S_3) = 3k + 2k(k-1) + \binom{k}{3}.
$$

GAP confirms the formula on $C_k\wr S_3$ for
$k=1,2,3,4,6$:

| $k$ | $|C_k\wr S_3|$ | classes (GAP) | classes (formula) |
|---|---|---|---|
| 1 | 6 | 3 | 3 |
| 2 | 48 | 10 | 10 |
| 3 | 162 | 22 | 22 |
| 4 | 384 | 40 | 40 |
| 6 | 1296 | 98 | 98 |

The direct check at level 3 also matches. The level-3 group
has order 13,060,694,016 and GAP `NrConjugacyClasses`
returns 2530, the recursion value.

Since the class number depends only on $k$, the full level
groups obey the exact recursion

$$k_{n+1} = (k_n^3 + 9k_n^2 + 8k_n)/6, \qquad k_1 = 3.
$$

The first class numbers are $3, 22, 2530, 2{,}708{,}650{,}890$.
The information exponent is $\alpha_n = \log_2 k_n /
\log_2 |\mathrm{Aut}_n|$ with $|\mathrm{Aut}_n| =
6^{(3^n-1)/2}$.

| $n$ | bits of $k_n$ | $\log_2 k_n$ | $\log_2|\mathrm{Aut}_n|$ | $\alpha_n$ |
|---|---|---|---|---|
| 1 | 2 | 1.5850 | 2.5850 | 0.61314719 |
| 2 | 5 | 4.4594 | 10.3399 | 0.43128591 |
| 3 | 12 | 11.3049 | 33.6045 | 0.33641082 |
| 4 | 32 | 31.3349 | 103.3985 | 0.30305011 |
| 5 | 92 | 91.4198 | 312.7805 | 0.29228111 |
| 6 | 272 | 271.6745 | 940.9264 | 0.28873088 |
| 7 | 813 | 812.4385 | 2825.3640 | 0.28755181 |
| 8 | 2435 | 2434.7306 | 8478.6770 | 0.28715926 |
| 9 | 7302 | 7301.6069 | 25438.6160 | 0.28702846 |
| 10 | 21903 | 21902.2357 | 76318.4329 | 0.28698487 |
| 11 | 65705 | 65704.1220 | 228957.8836 | 0.28697034 |
| 12 | 197110 | 197109.7811 | 686876.2357 | 0.28696550 |
| 13 | 591327 | 591326.7584 | 2060631.2920 | 0.28696388 |
| 14 | 1773978 | 1773977.6902 | 6181896.4611 | 0.28696335 |

The sequence decreases. The decrement at level $n$ is
$O(3^{-n})$ because

$$\alpha_{n+1} = \alpha_n -
\frac{(1+\alpha_n)\log_2 6}{3\log_2|\mathrm{Aut}_n|}(1+o(1)).
$$

The level-14 value is 0.28696335 and the tail is geometric
with ratio $1/3$, so the limit is

$$\alpha_\infty = 0.286963 \quad \text{(six decimals)}.$$

This is the first exact $\alpha$ sequence for a full level
tower in the atlas. The infinite full automorphism group is
profinite, not a finitely generated discrete group, so the
limit is a benchmark, not a group of the candidate class.
It is the maximal tower into which every ternary automaton
group embeds level by level.

## 2. Where the finitely generated dense group sits

`auto_002498` is the four-generator dense group. Its level
groups are full through level 3 and proper from level 4:

| level | order | classes | $\alpha$ | status |
|---|---|---|---|---|
| 1 | 6 | 3 | 0.613147 | $\mathrm{Aut}_1$ |
| 2 | 1,296 | 22 | 0.431286 | $\mathrm{Aut}_2$ |
| 3 | 13,060,694,016 | 2,530 | 0.336411 | $\mathrm{Aut}_3$ |
| 4 | 6,683,747,269,421,867,033,919,422,988,288 | open | open | index 2 in $\mathrm{Aut}_4$ |
| 5 | 8.9574e92 | open | open | index 16 in $\mathrm{Aut}_5$ |

The level-4 order is exactly half of
$|\mathrm{Aut}_4| = 6^{40} = 1.3367e31$. The level-5
order is 1/16 of $|\mathrm{Aut}_5| = 6^{121}$. One level-4
generator is odd, so the index-2 subgroup is not the even
subgroup of $\mathrm{Aut}_4$.

Consequences:

* $\alpha$ is exact for `auto_002498` through level 3, with
  classes $3, 22, 2530$.
* The order at level 4 is exact (index 2), but the class
  number is not. The recursion does not transfer to the
  proper subgroup.
* The limit 0.286963 is the benchmark of the ambient full
  tower, not the limit of the finitely generated group.

## 3. The maximal branch property at levels 3 and 4

The generic GAP `Stabilizer` of 18 points timed out. The
block action and section group succeed. Take the three
top-level blocks, act on them, and restrict the preimage of
a point stabilizer to one block. The order of the section
group is the order of the rigid stabilizer of that block.

| name | level | group order | kernel | stabilizer | rigid | base | ratio |
|---|---|---|---|---|---|---|---|
| auto_011953 | 3 | 816293376 | 136048896 | 272097792 | 648 | 648 | 1.00 |
| auto_025434 | 3 | 816293376 | 136048896 | 272097792 | 648 | 648 | 1.00 |
| auto_002498 | 3 | 13060694016 | 2176782336 | 4353564672 | 1296 | 1296 | 1.00 |
| auto_011953 | 4 | 1.6318e+27 | huge | huge | 816293376 | 816293376 | 1.00 |
| auto_025434 | 4 | 1.6318e+27 | huge | huge | 816293376 | 816293376 | 1.00 |
| auto_002498 | 4 | 6.6837e+30 | huge | huge | 13060694016 | 13060694016 | 1.00 |

The section group is the full level-$(n-1)$ group in every
row. The rigid stabilizer of a level-1 vertex is maximal:
for the two 648 groups it is all of $G_2$ at level 3 and all
of $G_3$ at level 4, and for `auto_002498` it is all of
$\mathrm{Aut}_2$ and $\mathrm{Aut}_3$. The groups are
level-transitive on the three top blocks, so the same order
holds at all three vertices.

This is the strongest possible branch check. The previous
report could only verify the level-2 condition with rigid
orders $3,3,3$ and $6,6,6$. The wall is now gone two levels
further.

## 4. The spectral profile and the q coincidence

| level | q | gap | g | $\alpha$ actual | $\alpha$ full | q-$\alpha$ | q<=g |
|---|---|---|---|---|---|---|---|
| 2 | 0.3858 | 0.2292 | 0.6705 | 0.431286 | 0.431286 | -0.04548 | yes |
| 3 | 0.3367 | 0.1359 | 0.6056 | 0.336411 | 0.336411 | +0.00029 | yes |
| 4 | 0.3059 | 0.0823 | 0.5683 | open | 0.303050 | open | yes |
| 5 | 0.2761 | 0.0556 | 0.5260 | open | 0.292281 | open | yes |
| 6 | 0.2572 | 0.0378 | 0.4969 | open | 0.288731 | open | yes |

The q-alpha comparison is exact only at levels 2 and 3,
where the level group is the full group. At level 2 the
difference is $-0.0455$. At level 3 it is $+0.0003$. The
near equality at level 3 is a coincidence of that level,
not a law. At levels 4 to 6 the actual $\alpha$ is open,
so the benchmark column is shown for reference only.

The strong condition $q\le g$ holds at all five measured
levels. The gap exponent decreases from 0.671 to 0.497. The
exact level-2 margins are $\delta = 0.8578$ and $\delta_g
= 1.1425$ with $\iota = 0.9033$. The extension information
beyond level 2 is not computed because the extension action
enumerates the kernel, whose order is already 2.18e9 at
level 3.

## 5. What is resolved and what remains

Resolved:

* Exact class numbers and $\alpha$ for the full ternary
  level tower at every level, with limit 0.286963.
* Exact classes and $\alpha$ for `auto_002498` through
  level 3, and its exact index 2 at level 4.
* Maximal rigid stabilizers at levels 3 and 4 for all
  three channel groups.
* q and gap for `auto_002498` to level 6, with $q\le g$
  at every level.

Open:

* The class number of the level-4 index-2 subgroup.
* The level-3 and level-4 class numbers of the 648 sibling
  and Hanoi3.
* The extension information $\iota$ beyond level 2.
* Finite presentability of the 648 sibling and the dense
  subgroup.
* Conjugacy growth of all three.

## 6. What this changes for the theory

* The class-number wall is broken for the maximal tower
  and for the dense subgroup through level 3. It is not
  broken for the 648 sibling.
* The branch wall is fully broken at levels 3 and 4. The
  branch axis is no longer a constraint on the channel
  class.
* The q-$\alpha$ coincidence is demoted. q is not a proxy
  for $\alpha$, and the level-3 agreement should not be
  used as evidence for a law.
* The resolver now has one exact tower on the class axis
  and one maximal branch check on the structure axis. The
  finitely generated group remains class-open beyond level
  3, and the 648 sibling remains the best finite-presentation
  target.

Tables: `full_tree_resolver_levels`,
`full_tree_resolver_rigid`, `full_tree_resolver_spectral`,
`full_tree_resolver_validation` and
`full_tree_resolver_summary`.
