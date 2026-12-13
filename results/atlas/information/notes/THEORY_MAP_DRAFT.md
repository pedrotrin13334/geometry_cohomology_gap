# Theory map draft

Working draft, 2026-12-12 overnight run. Goal: turn the three-axis
atlas into a map from constructions to a property space, and a reverse
map from property profiles back to constructions. Status labels:
theorem, empirical, counterexample, open.

## 1. Coordinate space

The primary object is the level-axis sequence
\[
n\longmapsto (\alpha_n,\iota_n,q_n),
\]
with \(\alpha=\log k(G_n)/\log|G_n|\), \(\iota\) the normalized outer
action defect of the level kernel, and \(q\) the heat capacity of the
symmetrized Fisher-Laplacian. The scalar summary is
\[
\mathcal G=\sqrt{\alpha^2+\iota^2+q^2}.
\]
The level-order growth, the class-number growth, and the \(\alpha\)
trend or limit are separate coordinates.

Caveats that the map must carry:

- \(q\) is generating-set dependent. The canonical color-layer value is
  computed only for a few families. The profile is presentation-level.
- The axes are correlated. On the balanced sample, \(\alpha\)-\(q\) is
  about 0.53 and \(\alpha\)-\(\iota\) about 0.04.
- The axes are not the full cohomological objects. The \(H^2\) class,
  the path homology, the cloud permutation-module cohomology, and the
  cocycle histograms are richer. The profile is a summary.
- The level axis does not determine the infinite growth. The
  Houghton-like group is the counterexample to the naive inference: its
  finite quotients are class-poor, it is finitely presented, and its
  conjugacy growth is exponential.

## 2. Laws

### L1 Fixed-tower limit. Theorem under the stated dominance.

Let \(H\le S_d\) be finite and transitive, let
\(G_{n+1}=H\wr G_n\) with the top action of \(H\) on \(d\) points, and
let \(k_n=k(G_n)\). For \(k_n\gg|H|\) the exact wreath class recursion
gives
\[
\log k_{n+1}=d\log k_n-\log|H|+o(1).
\]
Hence
\[
\alpha_n\longrightarrow
\alpha_\infty(d,H)=\frac{(d^2-1)\alpha_2-1}{d^2},
\]
where \(\alpha_2\) is the level-2 class exponent. A sufficient condition
for a positive limit is
\[
k(H)^{\,d-1}>|H|.
\]
The values for \(A_d\) are \(0.2662,0.1874,0.1590,0.1360,0.1326,
0.1202,0.1127\) and for \(S_d\) they are \(0.2471,0.2054,0.1893,
0.1673,0.1565,0.1445,0.1369\), for \(d=4,\dots,10\). The level-3 exact
values agree with the recursion. The V(H) census gives the level-2 and
level-3 points for all 120 transitive groups of degree 2 to 9.

Consequence. For every fixed \(d\) the fixed tower \(V_d(A_d)\) has a
positive class-exponent floor. It is not class-poor. The infimum over
\(d\) is zero, but each fixed group is excluded. The positivity condition
fails for \(A_d\) and \(S_d\) in every degree, so no fixed local group in
this family is class-poor.

### L2 Local-group law. Theorem for the limit formula, empirical for the ordering.

At fixed \(d\), the limiting exponent increases with the class richness
of the local group. The V(H) census shows the regular local groups
\(C_4,V_4,D_8,Q_8,S_3\) with \(\alpha_2=0.646,0.673,0.578,0.577,0.411\),
against \(A_d,S_d\) at \(0.124\) to \(0.351\). The exact limits for
\(A_d\) and \(S_d\) order the same way. The \(S_d\) towers have
\(q/\alpha\approx0.62\) at level 3, while the \(A_d\) ratio rises from
0.29 at \(d=4\) to 0.52 at \(d=10\).

Prediction. Any finitely presented fixed-local tower with a local group
satisfying \(k(H)^{d-1}>|H|\) has a positive class-exponent floor. The
more class-rich the local action, the higher the floor.

### L3 Class-poor versus finitely presented. Structural, empirical on the axes.

The class-poor level towers are the growing alternating tower, the fiber
tower, the pro-\(p\) self-similar families, and the growing-degree or
growing-local constructions. They have a vanishing \(\alpha\) trend and
are not finitely presented, or not finitely generated. The fixed towers
have a positive \(\alpha\) floor and are finitely presented. The
Houghton-like group is the exception that matters: finitely presented,
class-poor finite quotients, exponential conjugacy growth. So the
implication is one-way at best: finite presentability does not force a
positive \(\alpha\) floor, and a positive \(\alpha\) floor does not by
itself prove class poverty fails at the infinite level.

The trade-off table:

| construction | alpha trend | finite generation | finite presentation | infinite growth |
|---|---|---|---|---|
| alternating direct limit | \(\to0\) | no | no | not defined, the group is not FG |
| inverse-limit group | \(\to0\) | yes | no | open |
| fiber tower | \(\to0\) | yes | open | exponential word, conjugacy open |
| fixed tower \(V_d(A_d)\) | positive floor | yes | yes | exponential word, class-rich |
| Houghton-like \(H_3(G_\infty)\) | \(\to0\) on quotients | yes | yes | exponential word and conjugacy |

### L4 Cloud-Gibbs domination fails. Counterexample.

The 648 sibling has \(q_3=0.3747\) against \(\alpha_3=0.3194\), so
\(q>\alpha\). The V(H) census and the fixed-tower level-2 and level-3
data have no violation. The failure is not a local-group effect. It is a
level-3 self-similar effect, with a class distribution dominated by
small centralizers.

Consequence. There is no universal ordering \(q\le\alpha\). The three
axes are independent coordinates, not a chain. The index
\(\mathcal G\) is a magnitude, not a monotone complexity.

### L5 Axis ordering. Empirical.

The index ranks Basilica 0.786, Grigorchuk 0.756, GS3 0.730, Aleshin
0.629, sibling 0.671, FG 0.661, Hanoi 0.588, fiber 0.416, \(V_4(A_4)\)
0.376, the growing alternating 0.261, and \(V_{10}(A_{10})\) 0.154. This
is close to the intuitive complexity order, with the branch groups at
the top and the class-poor growing towers at the bottom. It is not a
theorem, and the order is coordinate dependent. The partial order
\((\alpha,\iota,q)\) is the invariant, the index is a convenience.

### L6 Word-group separation. Open, to test with the sweep.

The expectation is that finitely presented and non-finitely presented
word groups overlap on a single profile point. The separation, if any,
is on the \(\alpha\) trend or limit and the level-order growth, not on
one profile point. The word-group Monte Carlo is designed to test this.

## 3. Property map

The map table (to be filled by the sweep) has one row per family:

| column | meaning |
|---|---|
| family, type | construction name and class |
| level, \(\alpha,\iota,q,\mathcal G\) | deepest complete axis vector |
| alpha trend, alpha limit | slope and exact limit if known |
| word growth | polynomial, intermediate, exponential, unknown |
| conjugacy growth | polynomial, subexponential, exponential, unknown |
| finite generation, finite presentation | yes, no, open |
| branch, just-infinite, torsion | structural labels |
| class-poor level | alpha trend to zero or positive floor |
| Guba-Sapir status | counterexample, not a candidate, open |

The reverse map reads the table from the property columns to the
families and their axis regions.

## 4. Reverse map

Given a property profile, the candidate constructions are:

| profile | constructions | axis region |
|---|---|---|
| class-poor level, not FG | alternating direct limit, growing-degree towers | alpha, iota, q all small, index about 0.26 |
| class-poor level, FG, not FP | inverse-limit group, pro-\(p\) self-similar families | alpha small, iota small, q small, level orders slow |
| class-poor level, FP, exponential conjugacy | Houghton-like \(H_3(G_\infty)\) | alpha small on quotients, infinite growth exponential |
| FP, positive alpha floor | fixed towers \(V_d(A_d)\) | alpha 0.11 to 0.27, iota 0.10 to 0.24, q 0.03 to 0.05 |
| branch, exponential word, open conjugacy | Basilica, GS3, Hanoi, FG, Aleshin | alpha 0.41 to 0.65, q 0.17 to 0.34 |
| branch, intermediate word, exponential conjugacy | Grigorchuk | alpha 0.42, iota 0.55, q 0.31 |
| free-group behaviour | Aleshin (F3) | alpha 0.589, iota 0.143, q 0.167, index 0.629 at level 6 |
| FP, exponential word and conjugacy, not a counterexample | Thompson F, Houghton-like | need axis samples |

The reverse map is the lookup for future constructions: choose the
property profile, read the axis region, and look for a construction with
those coordinates and a known finiteness type.

## 5. Predictions

- P1. Fixed towers with \(k(H)^{d-1}>|H|\) have a positive class-exponent
  floor and are not class-poor.
- P2. Class-poor level towers require either growing local class
  exponents or a non-finitely-presented infinite structure.
- P3. The word-group sample will not separate finite presentation from
  non-finite presentation on a single profile point. The alpha trend and
  the level-order growth will do better.
- P4. \(q>\alpha\) is rare and tied to a class distribution with many
  small centralizers. The sibling is the first witness.
- P5. The V(H) limit ordering is monotone in the local class richness.
- P6. The reverse map gives the right family region for a requested
  property profile, up to the noted exceptions.

## 6. Ledger completion

The expert critique ledger has 18 rows, all marked satisfied. The new
evidence changes several of them and adds new rows:

- B1.1 branch and just-infinite. Add the V(H) census and the fixed-tower
  limits to the structural ledger evidence.
- B1.2 canonical Gibbs. The profile uses the generating-set \(q\), not
  the canonical color-layer value. The canonical values exist for six
  families. The ledger row stays satisfied only with that scope.
- B1.3 extension. Add the outer-action corrections and the new iota
  sequences.
- B1.4 fiber tower. Add the level-3 axis vector and the class-poor
  trend.
- G2.1 level versus infinite growth. Add the Houghton-like exception and
  the fixed-tower limits. The level-to-infinite transport remains open.
- G2.3 extension-class bound. The corrected bound stands. Add the D10
  counterexample and the small-group check.
- A8.1 A4-A7 spectra. Extend to the A8, A9, A10 level-2 class numbers
  and the V(H) census.
- A8.2 balance. Add the infinite families and the word-group sample.

New ledger rows:

- L1 fixed-tower limit. Theorem, with the dominance condition.
- L4 cloud-Gibbs failure. Counterexample, the sibling level 3.
- L5 axis ordering. Empirical.
- L6 word-group separation. Open.

## 7. Open problems

1. Prove the level-to-infinite transport for a class-poor level tower
   with exponential word growth. The Houghton-like and the alternating
   tower show the two extremes.
2. Compute the canonical color-layer \(q\) for more families, so the
   Gibbs axis is not presentation-level.
3. Resolve the finite-presentation status of the sibling, the fiber
   tower, and the Bishop-Schesler group.
4. Extend the branch-group level sequences to level 6 or beyond, where
   the class numbers are still computable.
5. Complete the word-group sample and test L6.
6. Decide whether the reverse map can be made into a theorem: which
   property profiles are realized by which axis regions, and which are
   impossible.
7. The Guba-Sapir conjecture remains open. No group in the atlas is a
   counterexample. The trade-off suggests that a counterexample needs a
   finitely presented group with a genuinely new level-to-infinite
   mechanism, not just class-poor quotients.

## 8. The statistical manifold of the axis

The manifold is the statistical manifold of the axis. Its points are the
axis vectors \(x=(\alpha,\iota,q)\), or the full level vectors
\((x_n)_{n\ge1}\) in the infinite-dimensional case. The metric is the
Fisher-Rao metric of the statistical model that defines the axes, the
same model whose symmetrized Fisher-Laplacian gives the Gibbs axis
\(q\). The tangent space \(T_x\mathcal M\) is the Fisher tangent space.
The connection is the Fisher-Rao (Levi-Civita) connection, with the
Kubo-Mori exponential connection as the dual choice.

The construction families are charts, \(\Phi:\mathcal P_k\to\mathcal
M\), with the fixed towers \(V_d(H)\), the pro-\(p\) matrices
\(UT_n(\mathbb Z/p^m)\), the automata, and the L-presentations as
coordinate systems. The axis map is not injective, so a chart is a
covering of its image, and the fiber of \(\Phi\) is the ambiguity class
of a point.

The free group \(F_k\) is the base point. It has no finite axis value,
so its point in \(\mathcal M\) is the law of the axis values over the
\(k\)-generated finite quotients, the universal law of the alphabet size
\(k\). The tangent space at \(F_k\) has two descriptions that agree
through \(d\Phi\): the deformation directions of the presentation, the
relation module \(N/[N,N]\), the Fox Jacobian, and the \(H^2\)
directions, and the Fisher tangent of the universal law.

The sheaf is the level-wise axis data over \(\mathcal M\). The stalk at
\(x\) is \((x_n)_{n\ge1}\), the restriction maps are the level
projections, and the transport and residual-loss formulas glue the
levels. The infinite axis is the limit section.

The flow is the geodesic flow of the Fisher-Rao connection, or the
integral curve of a vector field on \(\mathcal M\). Along a curve
\(x(t)\), parallel transport moves a tangent vector, and the endpoint
\(x(1)\) is an axis value. A lift of the curve through a chart,
\(\Phi(G_t)=x(t)\), is a family of constructions, and the endpoint
\(G_1\) is the word group. The inverse problem is to find a curve from
the base law to the target \(x\) with a lift ending at a word group.

The curvature and holonomy of the Fisher-Rao connection are the new
invariants. The holonomy around a loop of axis points measures the path
dependence of the construction. Two paths to the same axis point can
lift to different word groups, and the holonomy is the size of that
ambiguity. This is the quantitative form of the statement that the axis
carries finite information about the group.

The concrete experiment:

1. Build the Fisher metric of the axis from the atlas points, with the
   model that defines \(q\).
2. Compute the base law for \(k=2,3,4\), the law of the axis values over
   the \(k\)-generated finite quotients.
3. Compute the tangent map \(d\Phi\) on the \(V_d(H)\) and pro-\(p\)
   charts, and the relation-module directions at \(F_k\).
4. Compute the geodesics between families, the parallel transport of
   the tangent vectors, and the holonomy around a loop.
5. Solve the inverse problem for a target \(x\) and report the fiber.

## 9. The presentation connection

The many-to-one problem is solved by choosing a section, not by
inverting the axis map. The flow transports the section, and the free
group is the tangent to the presentation fiber.

**The presentation space.** Let \(\mathrm{Pres}_k\) be the set of finite
presentations on \(k\) generators, a pair \((X,R)\) with
\(R\subset F(X)\) finite. The axis map
\(\Phi_{\mathrm{ax}}:\mathrm{Pres}_k\to\mathcal M\) evaluates the axis
procedure on the presented group. The fiber over \(x\) is the set of
presentations of groups with axis \(x\). The natural equivalence is
Tietze equivalence, and the axis map factors through it.

**The free-group tangent.** At \(P=\langle X\mid R\rangle\) with normal
closure \(N=\langle\langle R\rangle\rangle\), the relation module is
\(N/[N,N]\). The free group \(F_R\) on the relator symbols maps onto
\(N\). A tangent vector at \(P\) is a word \(w\in F_R\), and adding it
means quotienting by \(\langle\langle w(R)\rangle\rangle\). The
abelianized tangent is the relation module modulo the syzygies. This is
the precise sense of "the tangent space is a free non-abelian group of
words."

**The connection.** A presentation connection on a chart
\(U\subset\mathcal M\) assigns to each \(x\in U\) and
\(v\in T_x\mathcal M\) a signed relator word \(w(x,v)\in F_R\) such
that
\[
\Phi_{\mathrm{ax}}\bigl(P(x)/\langle\langle w(x,v)\rangle\rangle\bigr)
= x+\epsilon v+O(\epsilon^2).
\]
The sign allows both adding a relation and removing one, so the flow can
move in every direction of the manifold. The flow is the solution of
\(\dot P=w(P,\dot x)\), and the horizontal lift of a curve \(x(t)\) is
the family \(P(t)\). The endpoint \(P(1)\) presents the word group.

**The section.** A section
\(\sigma:\mathcal M\supset A\to\mathrm{Pres}_k\) with
\(\Phi_{\mathrm{ax}}\circ\sigma=\mathrm{id}\) on the attainable set
\(A\) picks one group per point. The connection is the derivative of the
section, the relators that express the change of \(\sigma(x)\) along
the curve. The many-to-one ambiguity is confined to the fiber of
\(\Phi_{\mathrm{ax}}\), the gauge.

**The gauge kernel.** The differential
\(d\Phi_{\mathrm{ax}}:T_P\mathrm{Pres}\to T_x\mathcal M\) has kernel the
relator directions that preserve the axis. The rank of
\(d\Phi_{\mathrm{ax}}\) is the effective dimension of the axis
information, and the kernel is its redundancy. A presentation carries
more information than its axis exactly by the kernel.

**The holonomy.** Around a loop in \(\mathcal M\), the horizontal lift
returns to a presentation with the same axis, possibly different. The
difference is an element of the gauge group, the relators that preserve
the axis. The holonomy measures the path dependence, and it is the
quantitative form of the many-to-one ambiguity.

**Two levels.** The discrete level is a graph connection on the graph
of presentations, with edges the Tietze moves, labeled by the axis
change. This is rigorous and computable. The continuous level is a
smooth connection on a chart where the axis is given by the closed
formulas, such as \(\alpha_\infty(d,H)\) on the fixed towers. The
discrete connection is the sampled version of the continuous one.

**The construction from the atlas.** The charts give the section:
\(V_d(H)\) with its standard presentation, \(UT_n(\mathbb Z/p^m)\) with
the commutator presentation, the automata with their L-presentations.
The flow along a path in the chart is the sequence of standard
presentations, and the relator differences generate the gauge
directions. The verification is the computed axis at each step.

**The algorithm.**

1. Point to group: choose the chart containing the point, take the
   standard presentation, and verify the axis.
2. Path: interpolate the chart parameters, take the difference of the
   relator sets between consecutive presentations, and record the added
   and removed relators.
3. Flow: the free group on the difference symbols is the tangent, and
   the sequence of quotients is the horizontal lift.
4. Verification: compute the axis at each step, and the residual is the
   connection error.
5. Holonomy: around a loop, the product of the relator differences in
   the gauge group.

**The formal statement.** On the attainable set, a presentation
connection exists by construction from the charts. The flow along any
path produces a finitely presented group at the endpoint with the axis
values of the path. The many-to-one ambiguity is the gauge kernel, and
the holonomy measures the path dependence. The statement is a
definition and a construction, not a theorem about all groups, and that
is the right scope.

## 10. The measured section and flow

The procedure of section 9 was run on the atlas. The registry has 613
complete axis points on 468 distinct triples. The largest fiber has 14
groups, 76 fibers are multi-point, and 68 points are shared by
different group names. The section \(\sigma\) verifies on all 468
points under two tie-breaks, lexicographic and Occam. The leave-one-out
exact-hit rate is 36.1 percent and the split-half rate is 24.8 percent.
The residual median is 0.039 in the local Fisher metric and 0.051 in
the global Mahalanobis metric. The exact-hit structure is metric
independent.

The chart extension was tested on the fixed towers at \(d=11,12\),
held out and then constructed. The new points are
\((0.114963, 0.083333, 0.073731)\) and
\((0.110754, 0.076923, 0.059016)\) on the alternating side, and
\((0.138259, 0.083333, 0.087229)\) and
\((0.131608, 0.076923, 0.082453)\) on the symmetric side. Their
residuals to the old cloud are 0.149, 0.121, 0.071 and 0.128. The
\(\alpha_2\) extrapolation misses the alternating side by 0.009 and
0.011, so the chart extension must run the exact level count.

The flow along \(d=4..12\) is stable on the symmetric towers, with step
cosines 0.974 to 0.997, and oscillatory on the alternating towers, with
cosines 0.83 to -0.21 and a parity oscillation of \(q\). The local
group controls the connection, and the Gibbs coordinate detects the
parity.

The measured facts fix the interpretation of the section. The fiber of
\(\Phi_{\mathrm{ax}}\) is the gauge, and its size is the information
the point loses. The section is a choice of gauge, and the flow is the
transport of that choice along a chart. The relator-level transport
remains open because the atlas stores presentation metadata, not
relator lists.



