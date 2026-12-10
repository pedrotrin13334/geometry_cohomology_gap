# Cloud-guided lifts and the custom tower

This directory records the reverse-engineering experiment. The aim was
not to find a naturally occurring self-similar group but to define a
pro-p group level by level from the lifting recursion, using the
conjugation cloud to choose each extension so that the class growth
stays as small as possible.

The experiment produced an exact lift calculus, a fast algorithm that
turns the choice of extension into linear algebra over the cohomology
space, and a tower of finite 3-groups that is optimal at every level
within the central C_p family. It also produced a clear negative
conclusion. The optimal tower is exponential, with a stable per-level
class factor near 1.45, and the cloud explains why.

**Headline result.** The slowest exponential tower found here is the
base-12 Fisher tower, with k_n asymptotic to k_0 |G_n|^0.30. That is
the smallest growth exponent among all computed towers, whose exponents
are 0.456, 0.497 and 0.578. At order 3^6 the tower reaches k = 41, the
absolute minimum class number among all 504 groups of that order. The
exponential is robust, not borderline. The minimum growth factor over
any window of r levels increases with r, from 1.013 at r = 1 to 34 at
r = 11, so no long window is flat. The construction therefore gives a
quantified slow exponential, not a subexponential group.

The strongest challenge came from the order-729 minimal-class base.
`SmallGroup(729,35)` with a fibre offset reached k = 657 at order 3^16,
against 1377 for base-12, then paid a full split at 3^17, all 656
classes splitting, and ended at 1971 against 1395. The first-code rule
from the same base reached 801 at 3^16 and 2403 at 3^17. Every sampled
fibre-choice rule hit a full split by the target level. The sawtooth is
robust: the best path dominated for ten levels and was erased at the
last one.

## The exact lift calculus

Let Q be a finite p-group and let alpha be a class in H^2(Q, F_p).
Let E be the corresponding central extension with kernel M = C_p. For
q in Q let C_Q(q) be its centralizer and let c_C be the centralizer
order of the class C of q.

Write b_alpha(q,r) = [x,y] for lifts x, y of q, r. This is an
alternating pairing Q x Q -> M. For a class C of Q, the classes of E
over C are the orbits of the affine action of the preimage of C_Q(q)
on the fibre. The linear part is trivial because M is central, and the
translations form the image of r -> b_alpha(q,r) on C_Q(q). Hence the
fibre contributes one class when the pairing is nonzero on C_Q(q), and
p classes otherwise.

Define the splitting set

    S(alpha) = { C != 1 : b_alpha(q_C, C_Q(q_C)) = 0 }.

Then

    k(E) = k(Q) + (p-1) (1 + |S(alpha)|).

The identity class is the extra 1, and it always contributes p
classes. The whole cloud is parametrized. For a nonidentity class C of
Q with class size s_C = |Q| / c_C:

- if C is not in S, then E has one class over C, with centralizer c_C
  and p s_C elements,
- if C is in S, then E has p classes over C, each with centralizer
  p c_C and s_C elements.

The identity class contributes p central classes. Equivalently, each
class outside S keeps its absolute centralizer size and its element
fraction, and each class inside S moves its element fraction from c_C
to p c_C.

## Fisher information as the mass of the splitting set

Let P_G(c) = m_G(c) / |G| be the normalized centralizer cloud. The
Bhattacharyya coefficient between the clouds of Q and E is

    BC = sum_c sqrt(P_Q(c) P_E(c)),

and the Fisher-Rao distance is 2 arccos(BC), with Hellinger square
1 - BC. By the parametrization, a class outside S contributes its full
element fraction to BC, while a class inside S contributes only through
a collision at p c_C. Hence

    1 - BC = (1 + sum_{C in S} |C|) / |Q| - collision terms.

The class number cost (p-1)(1+|S|) is the cardinality of S. The Fisher
deficit 1-BC is its element mass. The two are distinct. The selection
uses the cardinality first, because k controls conjugacy growth, and
the Fisher deficit as the diagnostic of how far the cloud moves.

The Fisher weight of an element of E over a class C is
w = 1 - c_E / |E|. For C outside S this is 1 - c_C/(p|Q|), which is
larger than the parent weight. For C in S it is 1 - c_C/|Q|, the parent
weight. The splitting set is exactly the part of the cloud whose
Fisher weight is frozen by the lift.

## The linear scan

The code does not build the extension to compute |S|. The collected
cocycle tails are linear in the cocycle vector, so for a basis
alpha_1,...,alpha_D of H^2(Q,F_p) and a class C with representative q
and centralizer generators r we precompute the vectors

    w(C,r) = ( b_{alpha_j}(q,r) )_{j=1..D} in F_p^D.

For a cocycle with coefficient vector a in F_p^D, the class C is in
S(a) exactly when a . w(C,r) = 0 for every centralizer generator r.
The scan over all p^D cocycles is therefore a linear-algebra pass with
no class computation. The implementation uses CollectorSQ and
CollectedWordSQ, and it was validated against ConjugacyLiftProfile on
all 26 cocycles of the order-81 quotient.

The code also excludes the zero cocycle. The split extension has
S = k(Q) - 1, the worst possible set, and it raises the generator
rank by one. Excluding it never loses the minimum of |S|.

## The custom tower

The construction starts from Q_0 = PcGroup(GuptaSidkiGroup, 2), of
order 3^4 and class number 17. At each level:

1. Enumerate all nonzero central extensions by C_3 with the linear
   scan.
2. Keep the cocycles with minimal |S|.
3. Among the minimizers use the Bhattacharyya overlap with the parent
   cloud as a tie-break, preferring the most cloud-preserving lift.
4. Build the chosen extension. If it raises the generator rank, try
   other minimizers, up to eight, and keep the first rank-preserving
   one.

Files:

- `cloud_tower_fast.g`: the linear-scan tower with the Fisher and rank
  selection.
- `cloud_tower.g`: the original slow tower, kept for comparison.
- `explore_level3.g`: one-step lookahead at the order-729 branch.
- `module_dim3_order243.g`: the dimension-3 module lift experiment.
- `parse_fast.py`, `parse_tower.py`: parsers for the outputs.

## Data for the rank-aware Fisher tower

Each row is a parent group Q. The column S is the splitting set of the
lift out of that level, and BC is the Bhattacharyya overlap with the
child cloud.

| s | order | k | eta | forced | D | S | S/k | BC | child k |
|---|-------|---|-----|--------|---|-----|-----|----|---------|
| 4 | 3^4 | 17 | 0.645 | 4 | 3 | 8 | 0.471 | 0.534 | 35 |
| 5 | 3^5 | 35 | 0.647 | 0 | 4 | 2 | 0.057 | 0.960 | 41 |
| 6 | 3^6 | 41 | 0.563 | 0 | 5 | 0 | 0.000 | 0.9992 | 43 |
| 7 | 3^7 | 43 | 0.489 | 12 | 4 | 18 | 0.419 | 0.855 | 81 |
| 8 | 3^8 | 81 | 0.500 | 0 | 4 | 8 | 0.099 | 0.982 | 99 |
| 9 | 3^9 | 99 | 0.465 | 0 | 3 | 98 | 0.990 | 0.693 | 297 |
| 10 | 3^10 | 297 | 0.518 | 0 | 4 | 128 | 0.431 | 0.906 | 555 |
| 11 | 3^11 | 555 | 0.523 | 0 | 5 | 122 | 0.220 | 0.874 | 801 |
| 12 | 3^12 | 801 | 0.507 | 0 | 6 | 8 | 0.010 | 0.99999 | 819 |
| 13 | 3^13 | 819 | 0.470 | 0 | 5 | 314 | 0.383 | 0.952 | 1449 |
| 14 | 3^14 | 1449 | 0.473 | 0 | 5 | 368 | 0.254 | 0.993 | 2187 |
| 15 | 3^15 | 2187 | 0.467 | 0 | 5 | 530 | 0.242 | 0.880 | 3249 |
| 16 | 3^16 | 3249 | 0.460 | 0 | 5 | 728 | 0.224 | 0.998 | 4707 |
| 17 | 3^17 | 4707 | 0.453 | 0 | 5 | 890 | 0.189 | 0.992 | 6489 |
| 18 | 3^18 | 6489 | 0.444 | 0 | 5 | 3536 | 0.545 | 0.747 | 13563 |
| 19 | 3^19 | 13563 | 0.456 | 0 | | | | | |

The generator rank stays 2 through level 19.

## Growth analysis

The class numbers are

    17, 35, 41, 43, 81, 99, 297, 555, 801, 819, 1449, 2187, 3249,
    4707, 6489, 13563

at s = 4,...,19. The per-level factors after level 13 are 1.77, 1.51,
1.49, 1.45, 1.38, and 2.09. They obey the recursion

    k(E)/k(Q) = 1 + (p-1)(1+|S|)/k(Q).

The splitting fraction over levels 13 to 18 is

    S/k = 0.383, 0.254, 0.242, 0.224, 0.189, 0.545.

The last value ends the apparent monotone decline. The exponential
reading is the better fit. The local log-log slope grows with s, as
exponential growth requires, the exponential fit
log k = 0.440 s has a smaller residual than the power fit, and the
splitting fraction fluctuates around a positive value rather than
systematically approaching zero.

The near-perfect lift at s = 12 -> 13, with S = 8 and
BC = 0.9999956, is a transient. The selection finds it, and the Fisher
overlap detects it, but it does not persist. The same is true of the
five-level decline that ended at level 18.

The density over levels 13 to 19 is

    eta = 0.470, 0.473, 0.467, 0.460, 0.453, 0.444, 0.456.

It fluctuates with the splitting fraction and does not approach zero
over the computed range.

The one-step lookahead at the order-729 branch confirms that the
spikes are not tie-break artifacts. All 72 minimizers of that level
have the same H^2 dimension 4, the same 12 forced classes, and rank 2.

## The module lift experiments

A central extension by a trivial module M = F_p^d has lift cost

    k(E) = p^d + sum_{C != 1} p^{d - dim T_C},

where T_C is the translation image on the fibre over C, a subspace of
M. The identity class costs p^d, so the module dimension is bounded by
the class number budget. Every class with cyclic self-centralizer has
T_C = 0 and costs the full p^d.

- d = 2 on the order-81 quotient: the minimum over all 728 cocycles is
  k = 105 at order 729. Forced classes cost 4 * 8 of this. The best
  d = 1 lift at the same stage gives k = 35 at order 243.
- d = 3 on the order-243 quotient: random sampling of the 3^12
  cocycles followed by coordinate descent gives k = 273 at order 6561,
  with lift counts 3, 9, and 27 and no transitive fibre. The d = 1
  tower reaches k = 81 at order 3^8.

The module lifts are worse because the identity class costs p^d and
the translation spans do not reach full rank. The failure of
surjectivity is the central obstruction.

## Option A: cohomological capacity

Option A asks for quotient groups with enough H^2 that the splitting
set can be made small or empty at every level. The capacity is not a
free parameter. It is a cohomological dimension that can be measured,
selected and, within limits, carried from one level to the next.

### The capacity landscape

`base_scan.g` computes, for every group of order 3^4, 3^5 and 3^6, the
class number k, the dimension D = dim H^2(Q,F_3) with trivial
coefficients, the number of classes with cyclic self-centralizer, and
the generator rank. Selected forced-free groups are:

| group | k | D | rank | class | eta | D - log_3 k |
|-------|---|---|------|-------|-----|-------------|
| 81,9 | 17 | 4 | 2 | 3 | 0.645 | 1.42 |
| 81,12 | 33 | 7 | 3 | 2 | 0.796 | 3.82 |
| 243,58 | 35 | 7 | 3 | 3 | 0.647 | 3.76 |
| 243,37 | 51 | 9 | 3 | 2 | 0.716 | 5.42 |
| 729,297 | 57 | 9 | 3 | 3 | 0.613 | 5.32 |
| 729,469 | 89 | 12 | 4 | 2 | 0.680 | 7.92 |
| 729,122 | 105 | 11 | 3 | 2 | 0.707 | 6.76 |
| 729,425 | 153 | 13 | 4 | 2 | 0.763 | 8.42 |

The capacity exists in abundance. The best rank-2 forced-free group is
`SmallGroup(729,34)` with k = 41, D = 5 and eta = 0.563. The best
capacity margin at low class number is `SmallGroup(729,469)` with
D - log_3 k = 7.92, at the price of rank 4 and k = 89.

### The splitting scanner

`scan_splitting.c` enumerates all p^D cocycles and returns the minimum
|S| together with evenly spread minimisers. It also returns near
minimisers at excesses e = 1, 2, ..., which is how a class budget can
be traded for capacity. The scanner was validated against
`ConjugacyLiftProfile` on the order-729 level: minimum 0, 486
minimisers, same minimising cocycle. The GAP side exports the
constraint vectors and parses the scanner output. Compile it with
`gcc -O3 -march=native -o scan_splitting scan_splitting.c`.

### The capacity-guided protocol

At each level:

1. Run the scanner to get the minimisers of |S|.
2. Build the corresponding extensions and keep those whose generator
   rank does not exceed the rank of Q.
3. Among them choose the child maximising dim H^2(child, F_3), with
   the Bhattacharyya overlap as a tie-break.
4. Carry the chosen child to the next level.

The splitting set depends only on the antisymmetric part of the
cocycle. The symmetric part does not change S, and it is the part that
carries the child cohomology. The protocol exploits this separation:
the scanner fixes the class-optimal antisymmetric part, and the
capacity tie-break uses the remaining freedom.

### Data

The plain Fisher tower from the capacity-rich base `SmallGroup(81,12)`
is the best long-run tower so far:

| s | k | D | S | S/k | eta |
|---|---|---|-----|-----|-----|
| 4 | 33 | 7 | 0 | 0.000 | 0.796 |
| 5 | 35 | 6 | 2 | 0.057 | 0.647 |
| 6 | 41 | 7 | 0 | 0.000 | 0.563 |
| 7 | 43 | 6 | 26 | 0.605 | 0.489 |
| 8 | 97 | 5 | 96 | 0.990 | 0.521 |
| 9 | 291 | 7 | 10 | 0.034 | 0.574 |
| 10 | 313 | 6 | 144 | 0.460 | 0.523 |
| 11 | 603 | 8 | 26 | 0.043 | 0.530 |
| 12 | 657 | 7 | 152 | 0.231 | 0.492 |
| 13 | 963 | 7 | 122 | 0.127 | 0.481 |
| 14 | 1209 | 8 | 8 | 0.007 | 0.462 |
| 15 | 1227 | 7 | 74 | 0.060 | 0.432 |
| 16 | 1377 | 7 | 8 | 0.006 | 0.411 |
| 17 | 1395 | 6 | 1034 | 0.741 | 0.388 |
| 18 | 3465 | 8 | 656 | 0.189 | 0.412 |
| 19 | 4779 | | | | 0.405 |

The density declines monotonically from 0.492 at s = 10 to 0.388 at
s = 17. At s = 17 the class number is 1395, against 4707 for the
Gupta-Sidki path. The repeated small lifts S = 8 at s = 14 and s = 16
are genuine cloud-preserving events, with overlap above 0.998. The
level s = 17 to 18 is a strong split, S = 1034. The density returns to
0.412 at s = 18 and 0.405 at s = 19. The decline pauses after the
split but stays below the Gupta-Sidki value.

The fixed capacity-guided run from `SmallGroup(729,469)` gives:

| s | k | D | S | S/k | child D | eta |
|---|---|---|-----|-----|---------|-----|
| 6 | 89 | 12 | 0 | 0.000 | 11 | 0.681 |
| 7 | 91 | 11 | 2 | 0.022 | 10 | 0.587 |
| 8 | 97 | 10 | 16 | 0.165 | 9 | 0.521 |
| 9 | 131 | 9 | 98 | 0.748 | 8 | 0.493 |
| 10 | 329 | 8 | 328 | 0.997 | 10 | 0.528 |
| 11 | 987 | 10 | 26 | 0.026 | 9 | 0.571 |
| 12 | 1041 | 9 | 80 | 0.077 | 9 | 0.527 |
| 13 | 1203 | 9 | 2 | 0.002 | 8 | 0.497 |
| 14 | 1209 | 8 | 464 | 0.384 | 7 | 0.462 |
| 15 | 2139 | 7 | 2138 | 0.999 | 11 | 0.468 |
| 16 | 6417 | 11 | | | | 0.501 |

The capacity oscillates between 7 and 12 and the class number grows
slowly in the good phases. The S = 2 lift at s = 13, with k = 1203 to
1209 while the order triples, is the best single lift of the capacity
series. It is followed by a collapse: S = 464 at s = 14 and an
all-split S = 2138 at s = 15. The run continues, but by s = 16 its
class number is 6417 against 1377 for the base-81,12 Fisher tower.

The earlier two-argument scanner produced contaminated levels after
the interface change. The clean capacity run from `SmallGroup(81,12)`
also exists. Its max-D tie-break diverged and is worse than the plain
Fisher path: it reaches k = 2649 at s = 14 against 1209 for the Fisher
tower. This is an important negative selection result.

### Mathematics of the capacity

For a central extension by C_p the Lyndon-Hochschild-Serre spectral
sequence has E_2^{p,q} = H^p(Q,F_p) in every row q. Only the terms of
total degree 2 contribute to H^2(E), and the differentials give the
exact formula

    dim H^2(E) = D(Q) - 1 + dim ker( cup: H^1(Q) -> H^3(Q) ) + e,

where the cup product is with the extension class alpha and
e is in {0,1}, the survival of the transgression class. Equivalently,
the correction c = D(E) - D(Q) + 1 is

    c = dim ker(alpha cup -) + e.

The two terms have different origins. The kernel part is commutator
capacity. The e term is power capacity. The total correction is at
most d(Q)+1.

The formula is visible on small groups. For Q = C_3^2, D = 3 and
d(Q) = 2. The 26 nonzero cocycles split into 16 with c = 0, 8 with
c = 1, and 2 with c = 2. The 2 maximal ones are the multiples of the
alternating class, the Heisenberg extension, where the cup product
vanishes and the kernel has dimension 2. The 8 with c = 1 are the
power classes, where the cup product is injective and e = 1. For
Q = SmallGroup(27,3), D = 4 and the corrections are 0 and 1. For
Q = SmallGroup(81,12), D = 7 and the corrections are 0, 1 and 3,
with 8 of 300 sampled cocycles reaching the maximum 3.

A direct test on `SmallGroup(81,12)` confirms the decomposition. Every
sampled cocycle with c = 3 has vanishing power coordinates. The
c = 1 corrections occur on both pure alternating and mixed cocycles.
The maximal correction is therefore pure commutator capacity.

The sawtooth theorem is then immediate. If c(alpha) = 0 at a level,
then D decreases by one. A run of D levels with zero correction ends
at D = 0. At D = 0 the only central extension by C_p is split, so
S = k(Q) - 1 and k(E) = p k(Q). A tower whose corrections vanish at a
positive density therefore has exponential class growth. Subexponential
growth requires positive corrections at a positive density and, at the
same time, splitting sets that stay small.

The joint distribution of (|S|, c) shows that this combination is
possible but rare. On `SmallGroup(81,12)`, out of 400 random cocycles,
225 have (S,c) = (0,0), 10 have (0,1), 154 have (8,0), 2 have (8,1),
2 have (8,3), and 7 have (32,1). The maximal correction c = 3 was
never seen with S = 0, only with S = 8. On `SmallGroup(27,3)`, out of
80 cocycles, 61 have (2,0), 7 have (2,1), and 12 have (10,1).

The capacity-floor experiment tests the maintenance directly. The
selection allows excess e = 1,2 and keeps D if any candidate does,
with the Fisher overlap as tie-break. On base 81,12 it maintains
D = 7 at s = 4 and s = 5 with excess 0, then no candidate maintains D
at s = 6, and the capacity erodes to 6 and then 5. The floor cannot
always be held, even with a class budget. The full floor run then
follows the same trajectory as the max-D capacity run: k = 1971 at
s = 13, 2649 at s = 14, 6651 at s = 15, against 963, 1209, 1227 for
the Fisher tower. Maintaining the floor does not rescue the capacity
path.

A general negative proof of the subexponential question cannot come
from a universal split-capacity trade-off. The Heisenberg extension of
C_3^2 has S = 0 and maximal correction c = 2 at the same time. So
capacity and class-minimality are compatible in general. A proof must
use the specific tower structure, or a lower bound on the density of
positive-correction cocycles along every path. The computed towers
show corrections concentrated after collapses and zero in the good
phases, which is exactly the sawtooth regime that forces exponential
growth.

### Selection lesson

Maximising child H^2 among the class-optimal lifts is not reliable on
its own. In the base-81,12 comparison it chose children with high D
that later split heavily: S = 624 at s = 12 and S = 2000 at s = 14.
The Fisher overlap is the better tie-break because it keeps the cloud
geometry stable. The two criteria agree often but not always. The
capacity is a resource, not a sufficient target.

### What the capacity does

For a central extension by C_p, the Lyndon-Hochschild-Serre spectral
sequence gives

    dim H^2(E,F_p) = D(Q) - 1 + correction,

where the correction comes from the cup product with the extension
class and the transgression. In the fixed 729,469 run the corrections
are 0, 0, 0, 0, +3, 0, +1, 0 at s = 6,...,13. The good phase erodes
the capacity by one dimension per level. When D falls to its low end
for the group, every class can split, the class number triples, and
the next correction is positive, which recharges the capacity. The
cycle of erosion and recharge is the visible mechanism of the capacity
towers.

The correction is not always controllable. At `SmallGroup(729,469)`
every sampled cocycle, with S = 0, S = 8, and S = 40, gives child
D = 11. The excess strata at that level take only the values S = 0 and
S = 8, and both give D = 11. Paying classes does not buy capacity
there. At the order-6561 level of the 729,297 tower the correction was
controllable: minimisers with child D = 6 and D = 7 both occur, and
the capacity choice selects D = 7. That single choice reduced the next
splitting set from S = 194 to S = 74.

The capacity-rich base 81,12 is the best evidence for option A. It
carries D between 5 and 8, repeatedly produces S = 8 lifts, and
reaches density 0.388 at s = 17. Whether the capacity can be kept
above the floor for all levels, or must be periodically recharged by a
tripling level, is the decisive open question of this construction.

### Lookahead selection

The one-level criteria are local. The two-level class cost of a lift
with splitting set S0 and child E is

    k(Q) + (p-1)(1+S0) + (p-1)(1+S1),

where S1 is the minimum splitting set of E. As S0 is fixed among the
optimal lifts, the choice reduces to minimizing S1. The lookahead
tower builds every candidate child, runs the full splitting scan on
it, and selects the child with the smallest S1. Capacity is the first
tie-break among equal S1, the Fisher overlap the second.

The narrow run, with 4 candidates at s = 11, gives:

| s | k | D | S0 | S1 | next k | eta |
|---|---|---|-----|-----|--------|-----|
| 4 | 33 | 7 | 0 | 2 | 41 | 0.796 |
| 5 | 35 | 7 | 2 | 0 | 43 | 0.647 |
| 6 | 41 | 7 | 0 | 26 | 97 | 0.563 |
| 7 | 43 | 6 | 26 | 96 | 291 | 0.489 |
| 8 | 97 | 5 | 96 | 2 | 297 | 0.521 |
| 9 | 291 | 8 | 2 | 112 | 523 | 0.574 |
| 10 | 297 | 7 | 112 | 26 | 577 | 0.518 |
| 11 | 523 | 7 | 26 | 432 | 1443 | 0.518 |
| 12 | 577 | 6 | 432 | | | 0.482 |

It beats the Fisher benchmark at s = 10, 11 and 12: k = 297 against
313, 523 against 603, 577 against 657. It then chooses a child with
S1 = 432 at s = 11 and jumps to 1443 at s = 13, against 963 for the
Fisher path. The cause is sampling. Only 4 of the 256 optimal lifts
were tried at s = 11, and the child with S1 = 152 was not among them.

The stride-sampled run samples across the full returned set and finds
a much better path at the same class numbers:

| s | k | D | S0 | S1 | next k | eta |
|---|---|---|-----|-----|--------|-----|
| 4 | 33 | 7 | 0 | 2 | 41 | 0.796 |
| 5 | 35 | 6 | 2 | 0 | 43 | 0.647 |
| 6 | 41 | 7 | 0 | 26 | 97 | 0.563 |
| 7 | 43 | 6 | 26 | 8 | 115 | 0.489 |
| 8 | 97 | 6 | 8 | 114 | 345 | 0.521 |
| 9 | 115 | 5 | 114 | 8 | 363 | 0.480 |
| 10 | 345 | 7 | 8 | 122 | 609 | 0.532 |
| 11 | 363 | 6 | 122 | 464 | 1539 | 0.488 |
| 12 | 609 | 5 | 464 | 26 | 1593 | 0.486 |
| 13 | 1539 | 6 | 26 | 512 | 2619 | 0.514 |
| 14 | 1593 | 5 | 512 | | | 0.479 |

At s = 7 it chooses a different child with the same class number 97 at
s = 8, but whose own minimum splitting set is 8 instead of 96. That
single choice cuts k at s = 9 from 291 to 115. The density at s = 9 is
0.480 against 0.574 for the Fisher path. The group at s = 10 has
S = 8, so the next lift reaches k = 363 at s = 11, against 603 for
Fisher.

The advantage does not persist. At s = 12 the avoided split reappears
as S = 464, and k = 1539 at s = 13. At s = 14 the splitting set is
again S = 512, so k = 2619 is predicted at s = 15. The Fisher tower
has k = 963, 1209 and 1227 at s = 13, 14 and 15. The one-step
lookahead delays the splitting cost by a few levels but does not
remove it.

The densities oscillate around the Fisher values:

    0.480 vs 0.574 at s = 9,
    0.532 vs 0.523 at s = 10,
    0.488 vs 0.530 at s = 11,
    0.486 vs 0.492 at s = 12,
    0.514 vs 0.470 at s = 13,
    0.479 vs 0.462 at s = 14.

The lookahead wins at s = 9, 11 and 12, and loses at s = 10, 13 and
14. The long-run density is not improved over the Fisher tower.

The lesson is positive for the method but not for the growth. Groups
with the same class number can have next-level splitting sets that
differ by a factor of twelve, and the two-level cost sees the
difference. That is real exploitable structure. But the splitting is
conserved over the horizon that matters. The next lever is a two-step
lookahead on S2 or a beam search, which would test whether the split
can be delayed indefinitely or must reappear at a fixed density. The
one-step data favor reappearance.

### Beam search

The one-step lookahead is myopic. The beam keeps B = 3 distinct group
paths at every level. Each path expands its best candidate children,
every child is scored by the predicted next-level class number

    score = k(E) + (p-1)(1+S1),

and the three best distinct groups survive. Deduplication uses
IdGroup when available and a pc group key otherwise. The beam therefore
keeps a path with a worse current k when its next-level splitting set
is much smaller, and it keeps the low-k path as an alternative.

| level | beam best k | Fisher k | beam eta | Fisher eta | verdict |
|-------|-------------|----------|----------|------------|---------|
| 5 | 35 | 35 | 0.647 | 0.647 | tie |
| 6 | 41 | 41 | 0.563 | 0.563 | tie |
| 7 | 43 | 43 | 0.489 | 0.489 | tie |
| 8 | 65 | 97 | 0.475 | 0.521 | win |
| 9 | 195 | 291 | 0.533 | 0.574 | win |
| 10 | 201 | 313 | 0.483 | 0.523 | win |
| 11 | 475 | 603 | 0.510 | 0.530 | win |
| 12 | 657 | 657 | 0.492 | 0.492 | tie |
| 13 | 1251 | 963 | 0.499 | 0.481 | loss |
| 14 | 2025 | 1209 | 0.495 | 0.462 | loss |
| 15 | 2619 | 1227 | 0.478 | 0.432 | loss |
| 16 | 4401 | 1377 | 0.477 | 0.411 | loss |

The beam ties through s = 7, wins at s = 8 to 11, ties at s = 12, and
loses at s = 13 to 16. The delay is bounded by about four levels. The
paths that win at s = 8 to 11 pay with large splitting sets at
s = 12 to 15. The beam carries the Fisher-like path as a fallback, but
even the best current class number in the beam is behind the Fisher
tower from s = 13 on.

This is the strongest negative evidence of the search. Future-oriented
selection, even with a beam of three paths, cannot convert the split
delay into a persistent gain. The sawtooth is robust. The simple
greedy Fisher tower remains the best long-run tower, with density
0.388 at s = 17.

A subexponential construction would have to prevent the splits while
keeping the capacity, not delay them. The capacity-floor experiment
showed that this is not possible with the available bases and the
central C_p extension class, and the beam shows that delaying is also
bounded. Both directions now point to the same conclusion for this
family.

### Forced jumps and the design conditions

The design question is whether a chain can keep the splitting bounded
by construction. Bounded splitting is enough: if S_n <= C for all n,
then k_n = O(n) while the order is p^{s_0+n}, so eta -> 0. Two
exhaustive probes measure the forced minimum.

- From `SmallGroup(81,12)`, all 256 returned optimal lifts have
  child minimum splitting exactly 2. There is no zero-splitting child
  at all.
- At the order-729 group of the Fisher path, all 256 returned optimal
  lifts have child minimum splitting exactly 26. The jump from 2 to 26
  is forced by the group geometry, not by the candidate sampling.

The splitting set is the set of classes whose centralizer lies in the
hyperplane q-perp of the commutator pairing. The probe says that for
this group every achievable pairing puts exactly 26 classes into those
hyperplanes. The cloud at that level cannot be lifted without moving
that mass.

A by-design subexponential group would need:

1. no cyclic self-centralizer at any level,
2. a pairing that avoids every centralizer hyperplane, or all but a
   bounded number,
3. a child whose own centralizer arrangement stays in the good
   region.

The probes show that condition 3 is the hard one. The child geometry
is determined by the lift, and along the explored paths the forced
minimum grows: 2 at order 243, 26 at order 729, then 96, 144, 530 and
890.

The full trade-off map over all 2186 cocycles at the order-729 level
has exactly three values:

| current split S0 | cocycles | next-level minimum S1 |
|------------------|----------|------------------------|
| 0 | 486 | 26 |
| 8 | 1458 | 18 |
| 40 | 242 | 2 |

The two-level sum S0 + S1 is 26 for the first two rows and 42 for the
third. The minimum over all cocycles is 26, achieved both by the
class-minimal lift (0,26) and by the capacity-investing lift (8,18).
The apparent reset (40,2) is worse over two levels, because it pays 40
classes now to save 24 next.

This is a two-level conservation law. The split cannot be reduced
below 26 over two levels. It can only be moved between the current
level and the next. The 0-to-8 exchange is exactly neutral: paying 8
classes now saves 8 next, for the same total of 56 class increments
over the two levels.

The design question therefore has a precise answer at this group. A
by-design construction would need a group where the minimum two-level
sum is small and stays small. At the critical level of the Fisher
path, the geometry fixes that sum at 26. The conservation is the
mechanism behind the sawtooth, and it is stronger than the one-step
analysis: it rules out any redistribution of the split between two
consecutive levels as a way around the forced jump.

The constructive program that remains is a search over group space,
not lift space, for a family whose forced minimum splitting is
uniformly bounded. The base scan and the exact minimum-S scanner are
the tools. The probes show that the natural bases fail at the third or
fourth level. Whether any finitely generated family in this class
satisfies all three conditions is the remaining open question.

## Transport geometry of the clouds

The element cloud of G is the probability measure

    P_G = sum over classes C of (1/|C|) delta_{c_C},

equivalently P_G(c) = m_G(c)/|G| at each centralizer shell c. Its first
moment is the class number,

    sum_c c P_G(c) = sum_C 1 = k(G).

The exact lift is a transport map. A class C of Q carries the mass
1/c_C. If C is in S+ it moves to p c_C, otherwise it stays at c_C.
Hence

    P_E = (T_alpha)_# P_Q,     T_alpha(x) = p x on S+, x otherwise.

The map is monotone and T(x) >= x, so P_E stochastically dominates P_Q
and the Wasserstein-1 distance is the mean increment:

    W1(P_Q, P_E) = k(E) - k(Q) = (p-1)(1+|S|).

The class increment that the tower minimizes is therefore exactly the
L1 transport cost of the cloud. The greedy minimum-|S| policy is the
greedy Wasserstein policy, and the Fisher tie-break is the information
geometric tie-break among the W1-minimal lifts.

Every moment transforms by the same rule. For m >= 1,

    M_m(E) = M_m(Q) + (p^m - 1) sum_{C in S+} c_C^{m-1}.

The m-th moment sees the centralizer capacity sum K_{m-1} of the split
set. The first two are

    K_0 = 1 + |S|,              the class cost,
    K_1 = sum_{C in S+} c_C,    the variance load,

and the variance obeys

    Var(E) = Var(Q) + (p^2 - 1) K_1 - (k(E)^2 - k(Q)^2).

The moved Fisher mass is m_alpha = sum_{C in S+} 1/c_C. The mean
transport distance per unit of moved mass is (p-1) K_0 / m_alpha, which
is (p-1) times the harmonic mean of the split centralizers. The Fisher
deficit satisfies 1 - BC = m_alpha - collision gain, where the collision
gain is the affinity created when different parent shells land on the
same child shell.

A lift is therefore parametrized by the triple (K_0, m_alpha, K_1):
class cost, information cost and variance load. The cohomological
capacity is a fourth functional on the same splitting set. The
algorithm controls the first, the Fisher tie-break controls the second
up to the collision gain, and the third is induced.

### Exact verification

`cloud_transport.py` reconstructs the split classes from the parent and
child clouds alone, by the descending mass recurrence

    s_c = c P_E(p c) - (n_{p c} - s_{p c}) / p,

where n_c = P_Q(c) c is the number of classes at shell c. It then
checks the identities on every lift. On the base-12 Fisher tower all 15
lifts pass exactly:

- the reconstructed split counts are integers, error 0,
- W1 = k(E) - k(Q) = (p-1)(1+|S|), error below 1e-15,
- the second moment recursion holds, error below 1e-13,
- the split count equals 1 + S, error 0.

The independent Wasserstein column of `cloud_stats.py` also equals
k(E) - k(Q) on all 15 levels. The data are in
`tower_base12_fisher_transport.csv`. Selected rows, with the moved mass
including the identity class:

| order | k | S | 1+S | W1 | moved mass | K_1 | (1+S)/k | BC |
|-------|---|----|-----|----|------------|-----|---------|----|
| 81 | 33 | 0 | 1 | 2 | 0.01235 | 81 | 0.030 | 0.99365 |
| 729 | 41 | 0 | 1 | 2 | 0.00137 | 729 | 0.024 | 0.99929 |
| 2187 | 43 | 26 | 27 | 54 | 0.55007 | 10449 | 0.628 | 0.84856 |
| 6561 | 97 | 96 | 97 | 194 | 1.00000 | 97281 | 1.000 | 0.68547 |
| 59049 | 313 | 144 | 145 | 290 | 0.47691 | 844425 | 0.463 | 0.70974 |
| 4782969 | 1209 | 8 | 9 | 18 | 0.00001 | 17537553 | 0.007 | 1.00000 |
| 129140163 | 1395 | 1034 | 1035 | 2070 | 0.74293 | 1573255629 | 0.742 | 0.78702 |
| 387420489 | 3465 | 656 | 657 | 1314 | 0.02624 | 3576066489 | 0.190 | 0.99825 |

The profile shows the two regimes of the tower. Cloud-preserving lifts
move a microscopic mass, as at order 4782969 where 9 split classes move
one part in 10^5 of the elements and BC is 1 to five places. Splitting
lifts move a macroscopic mass, as at order 6561 where every class
splits, the moved mass is 1 and BC drops to 0.685. The class cost is
large exactly when the moved mass is large, but the relation is not
linear. The K_1 column shows why. At order 129140163 the split includes
central classes, so 0.74 of the mass moves and K_1 is 1.6 billion. The
variance load is carried by a few large centralizers.

### Entropy and information

The same data read as information geometry. The entropy of the element
cloud is H = -sum_c P(c) log P(c), in nats. Along the base-12 tower the
sequence of parent entropies is

    0.349, 0.388, 0.388, 0.392, 1.016, 1.016, 1.004, 0.397, 0.653,
    1.017, 0.922, 0.922, 0.947, 0.948, 1.006, 1.028.

The cloud alternates between a concentrated state near H = 0.39 and a
spread state near H = 1.0. The jumps coincide with the splitting lifts.

| s | H parent | H child | JSD | TV | W1/|G| |
|---|----------|---------|-----|----|--------|
| 6 | 0.388 | 0.392 | 0.00050 | 0.0014 | 9.1e-4 |
| 7 | 0.392 | 1.016 | 0.13307 | 0.4499 | 8.2e-3 |
| 8 | 1.016 | 1.016 | 0.24004 | 0.4444 | 9.9e-3 |
| 10 | 1.004 | 0.397 | 0.21414 | 0.4691 | 1.6e-3 |
| 14 | 0.922 | 0.922 | 0.00000 | 0.0000 | 1.2e-6 |
| 17 | 0.948 | 1.006 | 0.17362 | 0.4444 | 5.3e-6 |

Raw Kullback-Leibler divergence is infinite on every splitting lift,
because mass moves to shells that did not exist in the parent. The
finite symmetrized divergence is the Jensen-Shannon divergence used in
the table. On the Hellinger sphere, BC is the inner product of the
square-root clouds and Fisher-Rao is 2 arccos BC. The W1/|G| column
uses centralizer fractions c/|G|. It decays by orders of magnitude, but
the JSD does not. The shape of the cloud does not converge to a fixed
point. It oscillates between the two states. At s = 14 the two clouds
coincide exactly in the absolute centralizer coordinate, with JSD = 0,
TV = 0 and W1 = 18 = k(E) - k(Q).

### The two-level conservation as a transport budget

At the critical group of order 729, with k = 41 and D = 7, the full
candidate set splits into exactly three two-level profiles:

| S0 | S1 | cocycles | 1+S0 | 1+S1 | W1 budget | moved mass sum | C1 sum |
|----|----|----------|------|------|-----------|----------------|--------|
| 0 | 26 | 486 | 1 | 27 | 56 | 0.549611 | 11178 |
| 8 | 18 | 1458 | 9 | 19 | 56 | 0.549611 | 11178 |
| 40 | 2 | 242 | 41 | 3 | 88 | 0.999543 | 14418 |

The moved mass is summed over the two levels and excludes the identity
class, matching `mass_tradeoff.g`. Including both identity classes the
common value is 0.551440. The C1 sum is the total centralizer load over
the two splits.

The class budget has a simple explanation. Telescoping the lift formula
over two levels gives

    k(F) = k(Q) + (p-1)(2 + S0 + S1),

so S0 + S1 = (k(F) - k(Q))/(p-1) - 2. Minimizing the two-level split
sum is the same as minimizing the final class number k(F). Every
class-optimal pair has k(F) = 97 at Q2, hence S0 + S1 = 26. The
conservation of the class budget is the additivity of the lift formula,
not an independent invariant. The nontrivial content is in the geometry
of the minimizing set, not in the sum.

The identity generalizes to a central kernel C_p^r. After r levels,

    k(F) = k(Q) + (p-1)(r + S_0 + ... + S_{r-1}),

so the r-level class budget is the class number of the final extension
F. Minimizing over r-level chains is minimizing k(F) over the central
extensions of Q with an order-p^r abelian kernel and a flag. The split
schedule is a factorization of the chosen extension, and the class cost
does not depend on the factorization. This is the parametrized form of
the conservation: the parameter is the kernel rank r, and the bound is
the minimum final class number at that rank.

The endpoint is unique as well. Both class-optimal profiles produce the
same cloud at order 6561,

    27:2916, 81:2916, 243:648, 729:36, 2187:36, 6561:9,

with k = 97. The 242 cocycles of the (40,2) profile produce a different
cloud at the same order. The two-step composition is a monotone
transport, so its W1 equals k(6561) - k(729) = 56, fixed by the endpoint
mean. The moved mass and C1 sums are additional invariants of the
factorization, not functions of the endpoint alone. The two-step
class-optimal lift is therefore cloud-deterministic at the critical
group. Every optimal two-level choice lands on the same cloud, and only
the timing of the transport differs.

The two class-optimal rows, 1944 of the 2186 cocycles, have the same
total W1 budget 56 and the same total moved mass. The W1 budget is the
class budget and is fixed by the endpoint. The moved mass is the
additional invariant. Over two levels the split can be moved between
the levels, but neither the endpoint class number nor the total moved
mass can be reduced. The 486
cocycles with S0 = 0 spend nothing now and everything next. The 1458
cocycles with S0 = 8 split the budget differently. The 242 cocycles
with S0 = 40 pay 88 over two levels, so they are not competitive.

The base group gives the contrast. The same enumeration over its 2186
cocycles, with a run time of 109 seconds, produces three profiles:

| S0 | S1 | cocycles | first cloud | final cloud | budgets (M0,M1,C10,C11) |
|----|----|----------|-------------|-------------|--------------------------|
| 0 | 2 | 1296 | 27:216, 81:24, 243:3 | 27:648, 81:72, 729:9 | 1, 3, 81, 729 |
| 8 | 2 | 864 | 27:162, 81:72, 243:9 | 27:486, 81:216, 243:18, 729:9 | 21, 3, 405, 729 |
| 32 | 2 | 26 | 81:216, 243:27 | 81:648, 243:72, 729:9 | 81, 3, 1377, 729 |

At the base the first-level minimum S0 = 0 also has the minimum second
level S1 = 2, so the greedy profile is the two-level optimum. Each
profile has a unique first and final cloud, and the profiles have
different endpoints and different budgets. The Q2 conservation is a tie
phenomenon. At Q2 two different first-level strata reach the same
two-level class cost and then share the endpoint. At the base there is
no tie, so there is nothing to conserve.

### Parametrized paths and the envelope

A path of the tower is a sequence of split counts a_s = 1 + |S_s|. The
class number is the exact cumulative transport,

    k_s = k_0 + (p-1) sum_{t<s} a_t.

A parametrized target path is a bound a_s <= A k_s^theta. If theta < 1,
the class growth is subexponential in the level. If theta = 1 with
A < 1, the density is rho = log(1 + (p-1) A) / log p. The observed
paths give the empirical envelope. Pooled over the 76 lifts of all full
tower runs:

| theta | A_min |
|-------|-------|
| 0.60 | 25.8 |
| 0.70 | 10.6 |
| 0.80 | 4.64 |
| 0.90 | 2.15 |
| 0.95 | 1.47 |
| 1.00 | 1.00 |

The per-path log-log slopes of a against k lie between 0.90 and 1.36,
so every computed path is in the linear transport regime. The best path
has mean a/k = 0.245 and density 0.406. No computed path has theta < 1.
The design target is therefore explicit: a path with a_s / k_s -> 0.
The two-level conservation is the first obstruction. At k = 41 it
forces 56 units of Wasserstein budget over two levels, hence k = 97 at
the next level.

### r-step growth along the best path

`rstep_growth.py` computes the ratio k(s+r)/k(s) for every window of r
consecutive levels of the base-12 Fisher tower, and the implied density
log(ratio)/(r log p). The result:

| r | windows | min density | mean density | max density | min ratio | max ratio |
|---|---------|-------------|--------------|-------------|-----------|-----------|
| 1 | 15 | 0.0118 | 0.3019 | 1.0000 | 1.0131 | 3.0000 |
| 2 | 14 | 0.0584 | 0.3111 | 0.8702 | 1.1369 | 6.7674 |
| 4 | 12 | 0.0843 | 0.3141 | 0.6009 | 1.4486 | 14.0233 |
| 6 | 10 | 0.1272 | 0.3114 | 0.4716 | 2.3134 | 22.3953 |
| 8 | 8 | 0.1783 | 0.3091 | 0.3850 | 4.7938 | 29.4878 |
| 11 | 5 | 0.2919 | 0.3161 | 0.3632 | 34.0244 | 80.5814 |

The mean density is stable at 0.31 for every window length. The minimum
density over windows of length r increases with r, from 0.012 at r = 1
to 0.29 at r = 11, and the minimum growth factor from 1.013 to 34. The
sawtooth is bounded in a precise sense. A single level can be almost
flat, but no long window is. Along this path k_s is asymptotic to
k_0 |G_s|^0.30.

The first two-level block ratio is 1.242, exactly the minimum two-level
growth ratio in the order-81 landscape. The global two-level optimum at
the base is realized by the greedy tower. This is the achieved growth
along the best path, not a lower bound over all paths. The landscape
scan supplies the global two-level minimum at order 81. The r-step
global minimum is not computed.

### Kernel lift

The square-root map Phi(P) = sqrt(P) sends clouds into the unit sphere
of a Hilbert space, with inner product BC and chordal distance the
Fisher-Rao distance. The lift acts on this feature space as a
permutation when it is collision free. If no two parent shells land on
the same child shell, sqrt(P_E) is the same permutation of sqrt(P_Q),
and the transport is linear in the lifted space. Collisions, which are
exactly the source of the collision gain in 1 - BC, are the only
nonlinearity. The transport functionals are linear in P itself, that is
in the degree-two Veronese feature of Phi. There are therefore two
nested kernels on the same cloud family:

    K_H(P,Q) = <sqrt(P), sqrt(Q)>     information kernel,
    K_T(P,Q) = <P, Q>                 transport kernel.

`candidate_clouds.g` computes the child cloud and the two-level
transport profile for all 2186 cocycles of the critical group. The
enumeration took 257 seconds. `kernel_geometry.py` builds the Gram
matrices, the kernel PCA of the candidate clouds, and a kernel ridge
regression of the next-level minimum split from the child cloud alone.

The candidate set collapses to four cloud states:

| S0 | cocycles | M0 | C1 first | next minimum S1 | child cloud |
|----|----------|----|----------|-----------------|-------------|
| 0 | 486 | 1 | 729 | 26 | 27:1944, 81:216, 729:24, 2187:3 |
| 8 | 972 | 165 | 2349 | 18 | 27:1458, 81:702, 729:18, 2187:9 |
| 8 | 486 | 73 | 1377 | 18 | 27:1944, 243:216, 729:24, 2187:3 |
| 40 | 242 | 729 | 7857 | 2 | 81:1944, 243:216, 2187:27 |

The S0=8 stratum has two geometric realizations with the same class
cost. The first splits six classes at centralizer 27 and two central
classes. The second splits all eight classes at centralizer 81. Both
have next-level minimum 18 and both lie on the same two-level
conservation level set, with total moved mass 0.551440 and total C1
load 11178, yet their Fisher-Rao distance is 1.347. The same class
cost can therefore be realized by two geometrically distinct transport
plans.

The four cloud states are four non-isomorphic child groups. In the
probe order S0 = 40, then S0 = 0, then the two S0 = 8 realizations, the
center orders are 27, 3, 3, 9, the derived subgroup orders are 27, 81,
81, 81, and the abelian invariants are [3,3,9] and [3,3,3]. The two
S0=8 realizations differ in the center, 3 against 9. The conservation
therefore relates non-isomorphic groups: the three class-optimal child
types all lead to the same final cloud.

The four states sit on the Hellinger sphere with pairwise Fisher-Rao
distances

    0.570   (S0=0, S0=8 first realization)
    0.896   (S0=0, S0=8 second realization)
    2.531   (S0=0, S0=40)
    1.347   (the two S0=8 realizations)
    1.998   (S0=8 first, S0=40)
    2.935   (S0=8 second, S0=40).

The centered feature Gram matrix has rank 3, so the four clouds are
affinely independent and span a tetrahedron. The full 2186-candidate
geometry is a four-vertex simplex.

The kernel results follow.

- Linear reconstruction of S0 from the child cloud: R^2 = 1.000000.
  The split count is an affine linear functional of the cloud, as the
  transport recurrence predicts.
- Kernel ridge regression of S1 from the cloud, Hellinger kernel:
  leave-one-out and five-fold test R^2 both 1.0000. With the linear
  transport kernel the five-fold test R^2 is 0.948. The information
  kernel linearizes the next-level minimum on the four states, the
  linear measure kernel does not.
- The next-level minimum is constant on each cloud state (26, 18, 18,
  2). At this group the lookahead is redundant. Reading the cloud and
  the stratum gives the next minimum without a second cohomology scan.
- Counting the distinct child clouds among all minimum-split ties
  along the four computed paths gives only 1 or 2 at every level.
  Base 12 has 1 at s = 4 to 11 and s = 13, and 2 at s = 12 and s = 14.
  Gupta-Sidki has 1 everywhere except s = 12. Base 9 has 1 everywhere
  except s = 8. Base 297 has 1 everywhere except s = 7, up to s = 12.
  The cloud state space along the optimal path is a binary-branching
  line, not a growing set. `cloud_tower_states.g` and its base
  variants produce these counts.

The perfect fit is interpolation on four points, not a general law. It
shows that the information geometry of the current lift carries the
next cohomological minimum at this group. The state count measurement
answers the question of whether the number of cloud states stays small
along a tower. It does. Along all four computed paths the number of
distinct child clouds among the minimum-split ties is at most two, and
the count is one at almost every level.

The tower therefore admits a finite-state description on clouds, with a
binary branch at rare levels. The clean setting for the self-similar
action is now explicit. States are cloud states. Transitions are the
minimum-split lifts. The fibre of a state, the hundreds of cocycles
that produce the same cloud, supplies the action. The moments and the
split count are linear coordinates on the state. The four-state
computation at the critical group is the first transition table of this
cloud automaton.

### The cloud automaton

Fix a group Q and its H^2(Q,F_p). The tree of cocycles has as vertices
the groups reached by successive central C_p lifts, and as edges the
nonzero cocycles. The cloud map sends a vertex to its element cloud.
The fibre of a cloud state P is the set of cocycle edges at the parent
that produce P. The cloud automaton has the distinct clouds as states
and the minimum-split lifts as transitions, labelled by the fibre size
and the transport data.

At Q2, of order 729 with k = 41 and D = 7, the parent cloud is
27:648, 81:72, 729:9. The four child states are:

| state | fibre | S0 | M0 | C10 | S1 | M1 | C11 | child cloud | final cloud |
|-------|-------|----|----|-----|----|----|-----|-------------|-------------|
| 1 | 242 | 40 | 729 | 7857 | 2 | 3 | 6561 | 81:1944, 243:216, 2187:27 | 81:5832, 243:648, 2187:72, 6561:9 |
| 2 | 486 | 0 | 1 | 729 | 26 | 1203 | 10449 | 27:1944, 81:216, 729:24, 2187:3 | 27:2916, 81:2916, 243:648, 729:36, 2187:36, 6561:9 |
| 3 | 486 | 8 | 73 | 1377 | 18 | 987 | 9801 | 27:1944, 243:216, 729:24, 2187:3 | 27:2916, 81:2916, 243:648, 729:36, 2187:36, 6561:9 |
| 4 | 972 | 8 | 165 | 2349 | 18 | 711 | 8829 | 27:1458, 81:702, 729:18, 2187:9 | 27:2916, 81:2916, 243:648, 729:36, 2187:36, 6561:9 |

The fibres sum to 2186. States 2, 3 and 4 all have two-level sum 26 and
transition to the same final cloud. State 1 has sum 42 and a different
final cloud. The automaton is deterministic at the optimum. The
minimum-split transition from the parent is state 2, with S0 = 0 and
fibre 486, and its next optimum is S1 = 26. The capacity-investing
states 3 and 4 reach the same endpoint.

At the base, of order 81 with k = 33 and D = 7, the parent cloud is
27:72, 81:9. The three child states are:

| state | fibre | S0 | M0 | C10 | S1 | M1 | C11 | child cloud | final cloud |
|-------|-------|----|----|-----|----|----|-----|-------------|-------------|
| 1 | 26 | 32 | 81 | 1377 | 2 | 3 | 729 | 81:216, 243:27 | 81:648, 243:72, 729:9 |
| 2 | 864 | 8 | 21 | 405 | 2 | 3 | 729 | 27:162, 81:72, 243:9 | 27:486, 81:216, 243:18, 729:9 |
| 3 | 1296 | 0 | 1 | 81 | 2 | 3 | 729 | 27:216, 81:24, 243:3 | 27:648, 81:72, 729:9 |

The two-level sums are 34, 10 and 2. Each state transitions to a
different final cloud, and the optimal state is the greedy one, state 3.

The fibres are the sets on which a self-similar action has to act. The
stabiliser of a state in Aut(Q) x GL(D,p) permutes its fibre and
preserves the cloud. The next computation is the orbit decomposition
of each fibre under Aut(Q). If the orbits are few, the states can be
refined to orbit states, and the self-similar group is generated by the
fibre permutations. The endpoint cloud is constant on each state in
the data, so the tables do not depend on which optimal second lift is
chosen. The two tables above are the first two levels of this
automaton.

### The shared-endpoint law on the order-81 landscape

`tie_scan.g` enumerates the full two-level trade-off for every group of
order 81 with D <= 7. That is 14 groups and 3724 cocycles, in 227
seconds. `tie_analysis.py` separates the groups where the two-level
minimum is attained by more than one profile. Exactly two groups have
such a tie.

| group | k | D | minimum S0+S1 | profiles | final cloud | moved mass | C1 sum |
|-------|---|----|---------------|----------|-------------|------------|--------|
| 4 | 33 | 3 | 34 | (0,34):18, (32,2):8 | 81:648, 243:72, 729:9 | 1.012345679 | 2106 |
| 10 | 17 | 3 | 18 | (8,10):6, (16,2):2 | 27:486, 81:216, 243:18, 729:9 | 1.012345679 | 1242 |

In both ties the two profiles share the final cloud, the total moved
mass and the total C1 load. The two profiles are complementary in the
transport. In group 4 the (0,34) profile moves the whole cloud at the
second level and the (32,2) profile moves the whole cloud at the first
level. The endpoint is the same.

The two endpoints are not new states. They are exactly the base
group's S0=32 and S0=8 endpoints. Cloud states recur across different
groups, which supports a small universal state set for the automaton.

The law is not universal at the next order. The full order-243 scan
covers 59 groups and 21,904 cocycles, in three balanced shards of about
5,580 cocycles with wall times 725, 692 and 1118 seconds. Five groups
have a two-level minimum tie.

| group | minimum | tied profiles | endpoint sharing |
|-------|---------|---------------|------------------|
| 2 | 34 | (2,32):162, (26,8):72 | common endpoint, 8 of 72 codes in the second profile have a second endpoint |
| 11 | 106 | (2,104):18, (98,8):8 | single shared endpoint |
| 16 | 58 | (26,32):6, (50,8):8 | common endpoint, 2 of 8 codes in the second profile have a second endpoint |
| 40 | 10 | (2,8):12, (10,0):24 | different endpoints, no common endpoint |
| 60 | 10 | (2,8):18, (10,0):4 | different endpoints, no common endpoint |

Endpoint uniqueness within a state fails already at group 2, where 8 of
the 72 codes of the (26,8) profile have two distinct endpoints.
`endpoint_probe.g` verifies this over all 242 codes. The strong
endpoint law, one endpoint for the whole tied set, holds at only 1 of
the 5 ties. The weak common-endpoint law holds at 3 of the 5. The
class-budget identity holds at all 5. The order-243 minimum at order
2187 is k(F) = 43, achieved by groups 3, 4, 56, 57 and 58. That matches
the base-12 value 43 at the same order, so no order-243 base improves
on it.

The order-243 landscape also contains a base with the smallest local
ratio in the whole scan, group 21 at 1.081, but its absolute endpoint
is 107, so the ratio is not a useful ranking.

The other 12 groups have a unique two-level minimum, so the law has no
tie to act on there. At several of those groups the budgets vary
within the optimal profile, so the budget constancy is not automatic.
The content of the table is that at every two-level minimum tie in the
order-81 landscape, the tied profiles share the endpoint and both
geometric budget sums. This is the shared-endpoint law, and it is the
mechanism behind the sawtooth. Retiming the split between the two
levels does not change the endpoint or its transport budget.

The scan also gives a local diagnostic. The two-level growth ratio
k(F)/k ranges from 1.242 at `SmallGroup(81,12)` to 9.000 at the
elementary abelian group. The base group has the smallest ratio in the
order-81 landscape. The order-243 landscape has groups with slightly
smaller ratios, 1.229 at `SmallGroup(243,3)` and `SmallGroup(243,4)`,
and 1.157 at groups 51, 52 and 53. The local ratio is not a sufficient
base-selection criterion. A tower from `SmallGroup(243,3)` reaches
k = 2331 at order 3^15 against 1227 for the base-12 tower, and
k = 3987 at 3^17 against 1395. The run was stopped after s = 17 once
the comparison was conclusive.

The correct local comparison is the absolute class number at a common
target order. The order-81 landscape targets order 729, where the
minimum is k(F) = 41. That minimum is achieved not only by
`SmallGroup(81,12)` but also by the k = 17 groups 7, 8 and 9, which
have a much larger split sum. The order-243 landscape targets order
2187. Among the completed groups the minimum is k(F) = 43, which
matches the base-12 path at order 2187. Groups 3, 4, 56 and 58 reach
43, and groups 51, 52, 53 and 59 reach 59. No completed order-243 base
improves on the base-12 absolute class number at the common order
2187, but several match it. Group 57, with k = 35, is the only
remaining group that could go below 43, since its two-level final class
number is 39 + 2S. Shard 1 was still running when this was written.

Matching at one order does not determine the long run. The Gupta-Sidki
base is one of the k = 17 groups, so it also reaches 41 at order 729,
yet its long-run density is 0.456 against 0.406 for base-12. The
`SmallGroup(243,3)` tower matches base-12 through order 2187, both at
k = 43, is better at orders 6561 and 19683 with 81 and 99 against 97
and 291, and is worse from order 531441 onward with 801 against 657.
It ends at 3987 against 1395 at order 3^17. Local two-level data is
necessary but not sufficient. The ratio is a one-step diagnostic.

### The next layer: order 729

The promising object is the minimum class number at each order, not the
best path. The order-729 landscape has 504 groups. Their class numbers
are quantized, with values 41, 57, 73, 89, 105 and larger. Forty-one
groups have the minimum k = 41. Eight of them have D = 3 and five have
D = 4, so those sectors are cheap to scan completely.

The D=3, k=41 sector is groups 36, 39, 46, 47, 56, 99, 100 and 101. It
gives endpoints 97 for groups 36 and 39, and 129 for the rest. The D=4,
k=41 sector contains the breakthrough. Group 35 has two-level minimum
2, with the profile (0,2) on 36 codes, and endpoint k(F) = 49 at order
6561. The base-12 path has k = 97 at the same order. Group 44
reproduces the Q2 conservation, with tied profiles (0,26) and (8,18),
a shared endpoint and endpoint 97. Group 38 gives 97, and groups 45 and
57 give 113.

The path from `SmallGroup(729,35)` is

    41, 43, 49, 67, 185, 267, 369, 1107

at orders 3^6 to 3^13. The base-12 path at the same orders is

    41, 43, 97, 291, 313, 603, 657, 963.

The new path is ahead through order 3^12, by factors up to 4.3, and is
overtaken at 3^13 when it pays a full split, 369 to 1107, against 657
to 963. It continues 2313 at 3^14 and 4347 at 3^15, against 1209 and
1227 for base-12. The run was stopped after s = 15 once the comparison
was conclusive. The two-level winner at 3^8 loses by 3^15.

This is the sawtooth again, and it is the decisive lesson of this
layer. The per-order minimum must be optimized over longer blocks, r =
3 or 4, not just two levels. The two-level optimum at 3^8 is a mirage.
It dominates for six consecutive levels and then pays a forced full
split. The class-number minimum at 3^8 over these bases is at most 49,
not 97, so the base-12 path was far from optimal at that order. The
long-run comparison at 3^15 still favours base-12, 1227 against 4347.

The three-level landscape from the tower's second state confirms the
path. The second state has order 2187, k = 43 and D = 4. All 80
second-level choices were scanned, and each child at order 6561 was
scanned for its true third-level minimum. The minimum of S1+S2 is 10,
achieved by 18 of the 80 choices, and equal to the tower's 2+8. The
alternatives with a smaller third split pay a much larger second split,
(34,0) against (2,8). The final class number at order 3^9 is 67, the
tower value. The greedy path is r=3 optimal from this state.

The D=5 sector of the order-729 landscape is complete: 12 groups,
2,904 cocycles, 455 seconds. The best endpoint remains 49, at groups 34
and 35, both with profile (0,2). Group 37 has the shared-endpoint tie
(0,18) against (8,10) at endpoint 81. All other groups give 129 or 145.
No group reaches 45 or 47. The two-level floor at 3^8 over the k=41
sector with D <= 5 is therefore 49. The D=6 and D=7 sectors remain, but
the floor of the two-level sum appears to be 2, which gives 49 for
k=41 and at least 61 for the next class number 57.

The second 49-endpoint base, group 34, follows a better path than 35:

    99, 153, 171, 273, 819, 1737

at orders 3^9 to 3^14, against 291, 313, 603, 657, 963, 1209 for
base-12. It beats base-12 at 3^13, 819 against 963. At 3^14 it is at
1737, already above base-12's final value 1395 at 3^17. Since the class
number is nondecreasing, it cannot win the long-run comparison. The
same early-stopping argument applies to the 35 path, which is at 2313
by 3^14. This is a useful pruning rule: a candidate is dead as soon as
its class number at some level exceeds the base's class number at the
target order.

The tie-breaking policy inside the minimum-split fibre decides the
outcome. From the same base and the same two-level endpoint 49, the
four policies diverge.

- Mode 2, Fisher overlap, and mode 4, minimum variance load, follow
  369, 1107, 2313 at orders 3^12 to 3^14.
- Mode 1, first code, and mode 5, minimum moved mass, follow
  321, 387, 585, 747, 801 at orders 3^12 to 3^16.

The first-code policy avoids the full split at 3^13. At 3^16 it is at
801, against 1377 for base-12, and its growth slope from the base is
about 0.27, below the base-12 value 0.30. The two policies choose
different groups from the same minimum-split fibre. The cloud overlap
does not distinguish them, because the fibre has a single cloud at
those levels. At 3^17 the first-code path pays a full split, 801 to
2403, all classes splitting. It ends at 2403 against 1395 and loses at
the target order. The sawtooth catches the path at the last level.

### The fibre-choice rule and full splits

A full split is a lift with k(E) = p k(Q), equivalently S = k(Q)-1. The
sharp question is whether every fibre-choice rule hits a full split
within a bounded number of levels. The offset experiment samples the
minimum-split fibre of `SmallGroup(729,35)` by choosing the code at
position off mod n in the fibre list, then applying the rank guard.

| policy | first full split | k at 3^15 | k at 3^16 | k at 3^17 | outcome |
|--------|------------------|-----------|-----------|-----------|---------|
| offset 0, mode 1 | s=16, 801 to 2403 | 747 | 801 | 2403 | loses |
| offset 1 | s=10, 89 to 267 | 1323 | 2529 | | pruned |
| offset 2 | s=16, 657 to 1971 | 603 | 657 | 1971 | loses |
| offset 3 | none to s=15 | 1611 | | | pruned |
| offset 5 | none to s=15 | 1611 | | | pruned |
| Fisher, mode 2 | s=12, 369 to 1107 | | | | pruned at s=14 |
| mode 4 | s=12, same | | | | pruned at s=14 |
| base-12 Fisher | s=8, 97 to 291 | 1227 | 1377 | 1395 | best |

The offsets 3 and 5 never hit a full split before being pruned by
monotonicity, because 1611 at s=15 already exceeds the base target
1395. Every policy that survived to s=16 hit a full split at the s=16
lift. The delay is policy-dependent, from s=8 to s=16, but no sampled
rule avoided a full split through the target.

The winning base-12 path had the earliest full split, at s=8, and
recovered. So a full split is not fatal by itself. The outcome is
decided by the recovery after the split, not by the split count. The
negative proof must bound the post-split recovery, not merely count
full splits.

The full sample of 16 offsets confirms the picture. No policy beats
1395. The best is offset 14321 at 1587, without a full split. The
first-full-split levels are 9 for six policies, 10 for one, 13 for
one and 16 for three. Five policies avoid a full split to s = 16, and
all five still lose, ending between 1587 and 4563. The strongest
challenge, offset 458807, is at 1017 at 3^14 and 1179 at 3^15, ahead
of base-12 at both levels, then jumps to 4563 at 3^17. Avoiding the
full split is neither necessary nor sufficient. The recovery after a
split and the sizes of the non-full splits decide the result.

### Function-space geometry and flows

Two intrinsic embeddings turn the clouds into vectors of a Hilbert
space without choosing arbitrary Euclidean coordinates.

- Hellinger: u = sqrt(P) lies in L^2, and ||u_P - u_Q||^2 = 2(1-BC).
  This is the Fisher-Rao geometry.
- Wasserstein: the quantile function q_P lies in L^2([0,1]), and
  ||q_P - q_Q||^2 = W2(P,Q)^2. This is the McCann isometry. The space
  of quantile functions is infinite-dimensional, the clouds are
  vectors, and the straight line (1-t)q_P + t q_Q is the displacement
  interpolation, whose induced measures are the W2 geodesic.

`hilbert_flow.py` builds both. The quantile W2 matches the discrete
W2 to 3e-3 on a 2000-point grid. The displacement interpolation from
the first cloud to the last has W2 distances t d and (1-t) d to the
endpoints, so the flow is exactly linear in the vector space. The
statistics along the flow are computed from the interpolated measure.
The combined kernel BC + exp(-W2^2/(2 sigma^2)) has rank 16 on the
tower clouds, and a kernel ridge regression of the class number on it
gives leave-one-out R^2 = 0.88. This is the kernel-space
parametrization used for optimization.

`cloud_geometry.py` adds the metric zoo and the statistics. The
metrics are Fisher-Rao, Jensen-Shannon, total variation, W1 and W2 in
log coordinates, and an energy/MMD distance. The statistics are the
mean, variance, skewness, entropy, quantiles and support size. The
combined kernel PCA has spectrum 0.63, 0.19, 0.10, 0.04, so the tower
trajectory has an effective dimension near 2.2 in the glued geometry.
A softmax parametrization of a cloud, with a finite-difference
gradient descent on the combined distance to a target, reduces the
loss from 0.0189 to 0.0039. This is the differentiable flow on the
parametrized cloud.

`lie_geometry.py` tests the Lie-theoretic approximations. The
Gaussian (mean, sd) half-plane is only a coarse model and was dropped
as a metric choice. The intrinsic comparison angles are computed with
the Fisher-Rao and W2 distances through the law of cosines. The FR
angles spike at the sawtooth transitions, with values 2.59 at s = 8,
2.53 at s = 10, 3.00 at s = 12 and 2.92 at s = 13. The W2 angles
saturate near pi/2 and do not discriminate. The Grassmannian principal
angles between consecutive windows also saturate near pi/2, and the
raw KL divergence is corrupted by disjoint supports, with values near
8.7 where the JSD is 0.24. Those two constructions do not fit this
data. The intrinsic FR angles and the quantile-space flow do.

The policy gradient on the candidate features gives the same verdict.
`policy_gradient.py` learns the weights of the score
phi = (S1, 1-BC, mass, C1, D, 1) on the dumped candidate features.
The learned weights are S1 = -5.22, D = +2.45, C1 = +0.19,
1-BC = +0.02 and mass = -0.04. The induced policy agrees with the
min-S1 rule at all 8 levels, and its surrogate loss -0.5108 is
essentially the min-S1 value -0.5102, against 0.0547 for min-BC.
The cohomological feature S1 dominates. The geometric and kernel
features are secondary on this data, so the continuous optimization
validates the lookahead rather than replacing it.

The intrinsic chart localizes the problem in space. With the 16 tower
clouds and the four critical-group child states, the combined kernel
has participation dimension 1.94, with spectrum 0.688, 0.186, 0.071.
A linear regression of log k on the first chart coordinate gives
R^2 = 0.939, on two coordinates 0.966, on three 0.979, on four 0.990.
The chart traces the tower from +1.01 to -0.87 and places the four
critical states at +0.29 to +0.96, at the low-k end. So the class
number lives on a two-dimensional chart of the cloud manifold, and the
parametric softmax family on the chart is the differentiable shrink
toward a target region. The chart does not distinguish candidates
inside a fibre, because they share a cloud. The localization is a
state-space reduction, not a solution of the fibre-choice problem.

## Conclusion

The central C_p construction is optimal at each level in the strong
sense that it minimizes |S| over the full cohomology space. Its
splitting fraction fluctuates around a positive value, with recent
values 0.383, 0.254, 0.242, 0.224, 0.189, and 0.545. The last value
rules out a systematic decline over the computed range. The
cloud-guided selection and the Fisher tie-break find the
cloud-preserving transients, and the geometric capture of those
transients is exact, but they do not persist.

The structural obstruction is now explicit. Classes with cyclic
self-centralizer always split. More generally, a class splits whenever
its centralizer lies in the hyperplane q-perp defined by the
commutator pairing. The low dimension of H^2(Q,F_p), between 3 and 6
in the computed tower, leaves too little room to avoid all centralizer
hyperplanes.

A subexponential construction needs one of two things. Either a tower
whose quotient groups have no cyclic self-centralizer and enough
cohomology to make the splitting set vanish at almost every level, or
a module lift whose translation images generate the module on every
fibre. The first condition is a cohomological capacity condition on
the quotient. The second is a surjectivity condition on the cocycle
restrictions. Neither holds in the computed families.

The experiment does not produce a subexponential group over the
computed range. It produces the exact calculus that reduces the
construction to the splitting set, the transport form of the lift that
makes the class increment a Wasserstein cost, the two-level identity
that makes the class budget the final class number, and the cloud
automaton that collapses the candidate sets to one or two states per
level. The next decisive test is a proof that the minimum final class
number grows at a positive linear rate in k along every tower, or a
construction of a base where the cloud automaton has bounded state
space and the split fraction tends to zero.

## Reproduction

Dependencies: GAP with the `geometry_cohomology_gap` package and the
FR package visible, gcc, and python3.

Build the scanner:

    gcc -O3 -march=native -o scan_splitting scan_splitting.c

Validation:

    gap -q validate_collector.g    # collector scan vs ConjugacyLiftProfile
    gap -q validate_c_scan.g       # C scanner vs GAP enumeration
    gap -q validate_frattini.g     # generator-rank criterion
    gap -q validate_tail_format.g  # collected-tail matrix format

Landscape:

    gap -q base_scan.g > base_scan.out

Towers:

    gap -q cloud_tower.g > tower_slow_greedy.out
    gap -q cloud_tower_fast.g > tower_fast_fisher_rank.out
    gap -q cloud_tower_base12.g > tower_base12_fisher.out
    gap -q cloud_tower_base243_3.g > tower_base243_3.out
    gap -q cloud_tower_base729_35.g > tower_base729_35.out
    gap -q cloud_tower_capacity.g > tower_capacity_297_fixed.out
    gap -q cloud_tower_capacity469.g > tower_capacity_469_fixed.out
    gap -q cloud_tower_capacity12.g > tower_capacity_12_maxD.out
    gap -q cloud_tower_floor12.g > tower_floor_12.out
    gap -q cloud_tower_lookahead.g > tower_lookahead_stride_full.out
    gap -q cloud_tower_beam.g > tower_beam_full.out

Probes:

    gap -q zero_probe.g            # all optimal children at base 81,12
    gap -q zero_probe6.g           # all optimal children at the order-729 group
    gap -q full_tradeoff_Q2.g      # all 2186 cocycles, (S0,S1) map

Transport, kernel and cloud states:

    python3 cloud_transport.py tower_base12_fisher.out
    python3 cloud_stats.py tower_base12_fisher.out > cloud_stats.out
    python3 cloud_stats_norm.py > cloud_stats_norm.out
    python3 transport_envelope.py
    gap -q candidate_clouds.g > candidate_clouds.out
    python3 kernel_geometry.py candidate_clouds.out
    gap -q candidate_clouds_base.g > candidate_clouds_base.out
    python3 kernel_geometry.py candidate_clouds_base.out 81 243
    gap -q invariant_probe.g > invariant_probe.out
    gap -q cloud_tower_states.g > tower_states.out
    gap -q cloud_tower_states12.g > tower_states12.out
    gap -q cloud_tower_states9.g > tower_states9.out
    gap -q cloud_tower_states297.g > tower_states297.out
    gap -q cloud_tower_transport.g > tower_transport_c1.out
    gap -q cloud_tower_transport_mass.g > tower_transport_mass.out
    gap -q tie_scan.g > tie_scan.out
    python3 tie_analysis.py tie_scan.out
    gap -q tie_scan243.g > tie_scan243.out
    python3 tie_analysis.py tie_scan243.out 243
    # balanced shards of the same scan, for wall-clock speed
    gap -q tie_scan243_s1.g > tie_scan243_s1.out
    gap -q tie_scan243_s2.g > tie_scan243_s2.out
    gap -q tie_scan243_s3.g > tie_scan243_s3.out
    python3 merge_tie_scan.py tie_scan243.out tie_scan243_s1.out \
        tie_scan243_s2.out tie_scan243_s3.out > tie_scan243_merged.out
    python3 tie_analysis.py tie_scan243_merged.out 243
    gap -q tie_scan729_d3.g > tie_scan729_d3.out
    gap -q tie_scan729_d4.g > tie_scan729_d4.out
    gap -q tie_scan729_d5.g > tie_scan729_d5.out
    gap -q tie_scan729_d3k57.g > tie_scan729_d3k57.out
    python3 tie_analysis.py tie_scan729_d4.out 729
    gap -q endpoint_probe.g > endpoint_probe.out
    python3 rstep_growth.py
    python3 cloud_automaton.py candidate_clouds.out 729 "27:648, 81:72, 729:9"
    python3 cloud_automaton.py candidate_clouds_base.out 81 "27:72, 81:9"

The two transport policy scripts are variants of `cloud_tower_fast.g`
and therefore run on the Gupta-Sidki base. They were stopped at `s = 17`
after the comparison was conclusive. The load policy matches the
Gupta-Sidki Fisher path there. The moved-mass policy diverges at
`s = 16`.

Tables:

    python3 parse_base_scan.py
    python3 parse_tower.py tower_slow_greedy.out tower_slow_greedy.csv
    python3 parse_fast.py tower_fast_fisher_rank.out tower_fast_fisher_rank.csv
    python3 parse_lookahead.py tower_lookahead_stride_full.out
    python3 make_csvs.py

The archived `tower_capacity_297_oldscanner.out` is from the earlier
two-argument scanner. Its later levels are contaminated by the scanner
interface change and are kept only as a historical record. Rerunning
the fixed `cloud_tower_capacity.g` produces valid data.

Concurrency note: the tower scripts use fixed temporary file names for
the scanner. Scripts that share a prefix must not run at the same time.
The prefixes are visible in the script headers: `/tmp/scan_in_cap.txt`
for the capacity family, `/tmp/la_` for the lookahead family, and
`/tmp/be_` for the beam. The variants capacity12, capacity469 and
lookahead469 use distinct prefixes.

Data map:

- `README.md`: this file, the results and the conditions.
- `base_scan.g`, `base_scan.out`, `base_scan.csv`: the capacity
  landscape of all groups of order 3^4 to 3^6.
- `scan_splitting.c`: the excess-stratified C scanner.
- `cloud_tower*.g`: the tower scripts (greedy, Fisher, capacity,
  floor, lookahead, beam, transport policies, cloud-state counts).
- `validate_*.g`: the method validations.
- `zero_probe*.g`, `full_tradeoff_Q2.g`: the forced-jump and trade-off
  probes.
- `candidate_clouds*.g`, `invariant_probe.g`, `endpoint_probe.g`: the
  full per-cocycle cloud and two-level profiles at the critical group,
  at the base, and the all-minimizers endpoint probe at
  `SmallGroup(243,2)`.
- `tie_scan.g`, `tie_scan243.g`, `tie_scan243_s*.g`,
  `merge_tie_scan.py`, `tie_analysis.py`: the exhaustive two-level
  trade-offs over the groups of order 81 and of order 243 with
  D <= 7, the balanced shards, and the shared-endpoint test.
- `rstep_growth.py`: the r-step growth windows along the best path.
- `cloud_automaton.py`: the first transition tables of the cloud
  automaton.
- `cloud_transport.py`, `cloud_stats.py`, `cloud_stats_norm.py`,
  `transport_envelope.py`, `kernel_geometry.py`: the transport,
  information and kernel analysis.
- `tower_*.out`, `tower_*.csv`: every run and its table.
- `candidate_clouds*.out`, `kernel_geometry*.out`,
  `tower_*_transport.csv`: the candidate datasets and their analysis.
- `gs3_full_spectra.*`: the full Gupta-Sidki spectra at levels 3 and 4.
- `module_dim2_order81.*`, `module_dim3_order243.*`: the module lift
  experiments.
- `correction_small.*`, `joint_Sc.*`, `power_test.*`: the capacity
  formula checks, the joint (S,c) frontier and the power-coordinate
  classification.

## C scan, constraint spectrum and the exact lifting rule

Date: 2026-12-09.

- The GAP `3^D` cocycle scan was replaced by the C kernel. The
  single-pass `scan_splitting2.c` is bit-identical to `scan_splitting`
  on a synthetic D=9, K=300 input and 3.7 times faster. The script
  `cloud_tower_base12_cscan.g` reproduces the recorded path exactly
  through level 11 (35, 41, 43, 97, 291, 313, 603). The dimension cap
  was raised to 13 and the tower was extended to level 19
  (`k=6507`, `S=1520`) and is computing level 20 (`D=8`, 6560
  cocycles). Caveat: the C kernel returns at most 256 minimal codes,
  so the Fisher tie-break over the sample diverges from the full GAP
  path at level 19, giving 6507 instead of the headline 4779. The
  headline tower remains the full-scan path.
- `TwoCocycles` and `TwoCohomology` are feasible at these orders: the
  whole setup is 11 s at `3^15`, 12 s at `3^17`, 39 s at `3^18` and
  59 s at `3^19`. No C kernel is needed for the cohomology.
- Constraint spectrum: for each class C, `d_C` is the rank of its
  centralizer constraint vectors in `H^2(Q)`. Classes with `d_C=0` are
  forced and split under every cocycle. Along the base-12 tower the
  spectrum at level 17 is `[1034, 360]`, and the split into level 18
  is exactly 1034. The big jump from 1395 to 3465 is forced by the
  centralizer spectrum, not by a tie-break. Level 18 has spectrum
  `[1252, 1720, 492]`, so the next split is at least 1252.
- The Nottingham quotient of order 729 is `SmallGroup(729,34)`. At
  that glue base, `D=5`, the minimum split is 0 and there are 72
  minimal lifts. Their children split into type A (`D(E)=5`, forced 0,
  spectrum [0,24,18], next minimal split 2, next class number 49) and
  type B (`D(E)=4`, forced 18, spectrum [18,24,0], next split 18, next
  class number 81). The recorded path is type A. The child `H^2`
  dimension is the cheap discriminator.
- `glue_spectrum_tower.g` screens by `D(E)`, then by forced count and
  next minimal split. It reproduces the recorded group-34 path,
  41, 43, 49, 99, 153, 171, 273, 819. At level 12 (k=273) the spectrum
  is `[272,0,0]`, so every class is forced and the full split to 819
  is unavoidable at that group. Avoidance has to happen at level 11 or
  earlier.
- `glue_spectrum_exact.g` evaluates every minimal candidate by its true
  next minimal split. At the base and level 7 it matches the recorded
  choices (code 90 then code 27, forced 24, next split 24). The early
  glue was already exact two-level optimal.
- `cloud_exact_tower.g` applies the exact rule to the base-12 cloud
  tower from `SmallGroup(81,12)`. It reproduces 35, 41, 43, 97 and
  finds no improvement: at the order-729 group the exact minimum next
  split over all 256 minimal candidates is 26, the recorded value, and
  at the order-2187 group it is 96. The recorded Fisher path was
  already exact two-level optimal at these levels.

- `scan_r2.c` and `r2_scan.g` enumerate all central `C_3^2`
  extensions of `SmallGroup(729,34)`. The exact minimum class number is
  81 (code 2322), equal to the lower bound `p^2 + 16*3 + 24`, where the
  spectrum has 16 rank-1 and 24 rank-2 classes. The sequential
  two-step floor from the same base is 49, so the central larger kernel
  is worse by 32. The identity contributes `p^2=9` central classes and
  the ranks are capped by `d_C`. The central-kernel lever is closed. A
  lower curve would need a non-central kernel, whose identity preimage
  can be fused, or a coherent tower along the absolute class number
  floor.

- Absolute-floor continuation: the floor over the known sector is 41,
  43, 49 and 99 at orders `3^6`, `3^7`, `3^8` and `3^9`. The 49-class
  group on the group-34 path has minimum next split 24, giving 99; the
  group-35 49-group gives 321. The recorded glue path 41, 43, 49, 99,
  153, 171, 273 follows the floor through `3^12`. The D=6 and D=7
  order-729 scans (`tie_scan729_d6.g`, `tie_scan729_d7.g`) have
  finished. The D=6 best is a two-level sum of 10 at group 229
  (`S0=8`, next split 2), giving 65. The D=7 best is a sum of 26 at
  groups 216 and 225, giving 97. Both are far above the 49-floor,
  which is confined to the D≤5 sector. At `3^9` the base-12 tower is
  at 291 and the natural Nottingham tower at 131, both above the floor
  99. The glue path is the floor path in the early range.

- Level-11 exact test (`glue_exact_level11.g`): the script follows the
  screened path to the order-177147 group (`k=171`, spectrum [50,120])
  and evaluates all 54 minimal candidates exactly. Every child is the
  same type: `k=273`, `D(E)=3`, 272 forced classes, next minimal split
  272, child spectrum [272,0,0,0]. The exact minimum is 272, against
  the threshold 32. The glue value at `3^13` is 819 against 339 for the
  natural Nottingham tower. The 273-class wall is hit by every minimal
  lift, so the glue is closed at level 11 and the natural tower is the
  best continuation. The whole run took 169 s.

- True Nottingham quotients (`make_nott_perms.py`, `true_n78.g`,
  `natural_scan9.g`, `true_n10.g`, `true_n11.g`, `true_n12.g`): the
  natural quotients are constructed independently as the left regular
  action of the substitutions `x -> x + a_2 x^2 + ... + a_t x^t` over
  F_3. The script writes the elementary generators as permutations of
  the `3^(t-1)` coefficient vectors, and GAP converts the permutation
  group to a pc group. The true quotients N6 to N12 were built and
  scanned. The true N9 has k=131 and strata {2:288, 10:216, 26:198,
  82:18}, while the split-target chain reconstruction of N9 had
  {2:216, 10:216, 26:126, 50:144, 82:18}. Matching class numbers do
  not identify the group, so the split-target search alone is not a
  faithful construction.

- True quotient data and minima (`true_quotients.csv`): the natural
  splits are 8, 26, 8, 26, 16, 26, 32 at N6 to N12, and the true
  minimum splits are 0, 2, 8, 2, 16, 2, 8. The natural tower is
  locally non-minimal at five of the seven levels, by a factor of four
  at N7, N9 and N12.

- Minimal-flat deviations: at the true N9 both the S=2 and the S=10
  branches die at 819 (`[131,137,171,417,819]` and
  `[131,153,171,417,819]`). At the true N11 the S=2 branch gives 225
  at `3^12` and a child with next split 8, giving 243 at `3^13`
  against 339. At the true N12 the minimum split is 8, giving 291 at
  `3^13`. Two exact central C_p routes beat the natural Nottingham
  value at `3^13`. The N11 lookahead over all 108 minimal lifts
  selected code 11, child 225, next split 8. Its greedy continuation
  gives 243 at `3^13` and 681 at `3^14`, so the N11 route wins at
  `3^12` and `3^13` and loses at `3^14` (natural 441). The N12 route
  is the open continuation: its 291-class group at `3^13` needs a next
  split below 74 to beat 441 at `3^14`.

- Abelian module kernels (`module_test.g`): the unipotent `F_3^2`
  module at 729,34 gives 225 classes at order 6561 for the zero and the
  basis cocycles, against 43 for the central `C_3` lift and 49 for the
  two-step. The orbit-count bound `k(E) >= (p+1)k(Q)` for abelian
  kernels of order `p^r`, `r >= 2`, while the central lift has
  `k(E) <= p k(Q)`, closes the abelian module family. The proof uses
  the affine action on the coset, so non-abelian kernels are not
  covered.

- Symbolic class validation (`symbolic_classes.py`): the substitution
  law alone gives 41 classes at order 729 with class sizes {1:3, 3:8,
  9:6, 27:24} and 59 classes at order 2187 with {1:3, 3:8, 9:6, 27:24,
  81:18}, identical to GAP. The class side of the symbolic calculus is
  validated.

- Continuous relaxation (`export_n12_arrangement.g`,
  `continuous_opt.py`): the arrangement of a lift is exported as the
  constraint vectors per class; the cocycle is relaxed to `R^D` with
  the smooth mod-p penalty `sum_w sin^2(pi alpha.w/p)`, optimised by
  L-BFGS-B under annealing, snapped to `F_p^D` and checked exactly.
  The transport diagnostic reports the soft class number and the
  Bhattacharyya coefficient. The first run on the true N12 arrangement
  (272 classes, D=6) found the exact minimum split 8 in all four
  restarts in 12 s, without enumerating the 360 cocycles of the scan;
  the transport diagnostic gives k(C)=291 and BC=0.999788. The smooth
  objective's continuous minimum can lie in the complement of the
  periodic flats, so the lattice snap and exact check certify the
  result.

- Sharded minimal-lift sweeps (`shard_n12_*.g`): the true N12 S=8 and
  S=32 strata are split into four ranges each and swept in parallel.
  The best splits found so far are 50 (S=8) and 26 (S=32), both giving
  393 at `3^14` against the natural 441.

- Base-12 lookahead tower (`cloud_tower_base12_lookahead.g`): the
  exact min-next-split choice among the top eight BC-tied cocycles
  improves the headline at `3^14` and `3^15` (1017 and 1179 against
  1209 and 1227), then loses at `3^16` (2241 against 1377) because
  the chosen 1179-class group has minimum split 530. A myopic
  lookahead can give back its gains, which motivates the exact
  dynamic-programming formulation on the flat menus.

Files: `scan_splitting2.c`, `cloud_tower_base12_cscan.g`,
`cloud_tower_base12_cscan_long.g`, `cloud_tower_base12_spec.g`,
`spectrum_candidates.g`, `glue_spectrum_tower.g`,
`glue_spectrum_exact.g`, `glue_exact_level11.g`, `cloud_exact_tower.g`,
`make_nott_perms.py`, `true_quotients.csv`, `true_n78.g`,
`natural_scan9.g`, `true_n10.g`, `true_n11.g`, `true_n12.g`,
`true_n11_lookahead.g`, `natural_dev9_lookahead.g`,
`natural_dev9_s10.g`, `true_chain.g`, `merge_deviations.g`,
`module_test.g`, `symbolic_classes.py`, `export_n12_arrangement.g`,
`continuous_opt.py`, `shard_n12_*.g`. The
generated permutation files `nott_perms_*.g` are large and are
regenerated by `make_nott_perms.py DEG out.g`.

The narrative record is in `results/logbook.md` under
"Reverse-engineering the lift recursion for class growth", and the
index entry is in `results/README.md`.
