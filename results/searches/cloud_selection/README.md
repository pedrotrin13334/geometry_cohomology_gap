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
construction to the splitting set, the Fisher mass identity that
separates class count from cloud movement, and the precise conditions
that a successful custom construction must satisfy. The next decisive
test is a longer tower, or a proof that the splitting fraction has a
positive limit.
