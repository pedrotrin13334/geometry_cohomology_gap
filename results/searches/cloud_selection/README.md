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
