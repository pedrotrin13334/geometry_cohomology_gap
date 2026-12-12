# From a meta-analysis to a moduli space

## A literature review for making the information manifold structural

The atlas now has coordinates, a metric, a shape operator, a canonical
section and a ledger of laws. It locates the branch region and it
predicts order and class information in the core. But the coordinates
are still finite-level statistics, the metric is estimated, and the
curvature is metric-dependent. The manifold describes groups. It does
not yet constrain them.

This review is about the gap between description and structure. It
identifies the four literatures that can turn each coordinate into a
limit invariant, and it proposes a single unifying interpretation: the
manifold should become the thermodynamic geometry of group extensions,
with the curvature measuring the failure of extensivity.

---

## 0. The short answer

The manifold becomes structural when three things happen.

1. Each coordinate is identified with a limit invariant of the
   infinite group, not with a finite-level statistic.
2. The metric is the pullback of a canonical metric on the space of
   those invariants, not a Fisher metric estimated from a convenience
   sample.
3. The curvature is interpreted as a composition defect, the
   obstruction to the information coordinates being additive under
   group extensions.

The four bridges are:

| coordinate | current statistic | structural invariant | literature |
|---|---|---|---|
| alpha | log k(G_n) / log abs(G_n) | abscissa of the representation zeta function | representation growth |
| q | variance of Laplacian eigenvalues | second cumulant of the KNS spectral measure, heat capacity | spectral graph limits, thermodynamics, KMS |
| iota | normalized extension information | cost defect, L2-Betti defect | measured group theory |
| the space | a point cloud in R3 | the Grigorchuk space of marked groups, or the moduli of boundary Dirichlet forms | Chabauty topology, fractal analysis |

The unifying picture: the coordinates are extensive variables, the
free energy is the logarithm of a partition function, the shape
operator is the interaction, and the curvature singularities are phase
transitions. The flat core is the ideal-gas regime. The curved branch
region is the interacting regime.

---

## 1. Diagnosis: why the present manifold is a chart, not a moduli space

The atlas has 88 families and 269 levels. Its coordinates are

    alpha = log2 k(G_n) / log2 abs(G_n),
    iota  = I_alpha^out / log2 abs(G_n),
    q     = Var(eigenvalues of the generating-set Laplacian).

The Fisher-like metric is estimated from the atlas sample. The shape
operator is computed on a grid. The principal curvatures are small in
the core, and the Gauss equation closes to about 0.01. The canonical
section recovers a point within 0.10 for 86 percent of the families.

These are real regularities. They are not yet structural. The reasons
are precise.

**The coordinates depend on choices.** alpha depends on the level n.
q depends on the generating set. iota depends on the chosen extension.
A change of generating set can change the spectral type of the KNS
measure, as Grigorchuk, Nagnibeda and Perez showed. A change of level
changes the class count. The coordinates are not invariants of the
group. They are invariants of a presentation of the group at a level.

**The metric is a model.** The Fisher metric is estimated from a
convenience sample dominated by automata. The shape operator depends
on the ridge parameter, the feature embedding and the metric weights.
The near-flatness of the core may be a property of the sample and the
normalization, not of the space of groups. The Gauss equation closes
because the embedding is quadratic, not because the manifold is
intrinsically flat.

**The coordinates are not independent.** At level 3 of the full-tree
group, q and alpha agree to 0.0003. At level 2 they differ by 0.045.
At levels 5 and 6 the sign changes. The coincidence is a level effect,
not a law. A three-dimensional manifold whose coordinates coincide on
a large region is effectively lower-dimensional there. The shape
operator is measuring the sampling, not the group.

**The canonical section is a gauge choice.** The inverse map is
many-to-one. The section picks a representative by a regularized
metric projection. That is a useful modeling device. It is not a
canonical object.

The criterion for a structural coordinate is therefore:

1. **Limit object.** It is defined at the infinite level, not at a
   finite truncation.
2. **Invariance.** It is invariant under the natural equivalence of
   the category, for example isomorphism, quasi-isometry, orbit
   equivalence, or measure equivalence.
3. **Functoriality.** It has a composition law under extensions,
   wreath products, or free products.
4. **Theorem.** It is connected to a proved statement, not only to a
   fit.

The current coordinates fail all four in the proved sense. The rest of
this review is about how to make them pass.

---

## 2. Bridge A: alpha is representation growth

### 2.1 The identity behind the coordinate

For a finite group, the number of conjugacy classes equals the number
of irreducible complex representations. Therefore

    k(G_n) = r(G_n),

where r(G_n) is the number of irreducible representations of G_n.
The class information alpha is a representation-counting exponent.
This is not an analogy. It is an identity.

For an infinite group, the right invariant is the representation
growth. Let r_n(G) be the number of irreducible complex
representations of dimension n. The representation zeta function is

    zeta_G(s) = sum_{n >= 1} r_n(G) n^{-s}.

The abscissa of convergence sigma_0(G) is the representation growth
exponent. If r_n grows polynomially, zeta_G converges for Re(s) large
enough. The finite-level alpha is a truncation of the same data.

### 2.2 What is proved

Bartholdi, in *Representation zeta functions of self-similar branched
groups* (Groups Geom. Dyn. 11 (2017), 29-56, arXiv:1303.1805), proves
that for a self-similar branched group:

* r_n grows polynomially,
* zeta_G has a finite positive abscissa of convergence,
* zeta_G is algebraic over Q[2^{-s},...,p^{-s}] and satisfies a
  system of functional equations,
* the functional equations give analytic continuation through root
  singularities to Re(s) > 0.

For the Grigorchuk group,

    zeta_G(s) = f(2^{-s}),
    f(q) = 8 + 10q + 29q^2 + 100q^3 + 413q^4 + 1990q^5 + ...,

with abscissa sigma_0(G) = 3.293330470. Gupta-Sidki groups are treated
by Rajeev (Düsseldorf, 2022). The literature on representation growth
of p-adic analytic groups (Avni-Klopsch-Onn-Voll, Larsen-Lubotzky,
Jaikin-Zapirain) supplies the arithmetic analogue.

The atlas alpha is a finite-level shadow of sigma_0. The structural
alpha is sigma_0 itself. The limit

    alpha_inf = lim_{n -> infinity} log2 r(G_n) / log2 abs(G_n)

is not the same as sigma_0 in general, but for a self-similar branched
group with polynomial representation growth, both are determined by
the same zeta function. The first structural theorem to aim for is a
comparison: the finite-level alpha converges to a quantity determined
by zeta_G.

### 2.3 q and iota in representation theory

The q coordinate also has a representation-theoretic reading. The
generating-set Laplacian is a class function. For a finite group, its
spectrum is the multiset of sums of Casimir eigenvalues over the
irreducible representations, weighted by dimensions. The variance q is
the second moment of the Plancherel measure of the Laplacian. The
full spectrum is a representation-theoretic object. q is one moment
of it.

The iota coordinate is the extension structure. For an extension

    1 -> N -> G -> Q -> 1,

Clifford theory describes the irreps of G in terms of those of N and
projective representations of Q. iota measures the outer action of Q
on N. The structural version of iota is the induction and restriction
functor, and the representation zeta function of the extension.

### 2.4 The composition law

Under extensions, the representation zeta function obeys an induction
formula. Under wreath products, it obeys a Clifford-theoretic formula.
The curvature of the manifold should be the failure of multiplicativity
of zeta_G. The flat core is the regime where the zeta function is
Euler-multiplicative. The curved branch region is where the interaction
terms dominate.

This gives a concrete interpretation of the shape operator. It is the
second derivative of the composition defect of the representation zeta
function.

### 2.5 The first experiment

Compute the representation degree distribution r_n(d) for the channel
class and the named groups, not only the total number of classes.
GAP can do this for level groups of order up to a few million. Then:

* fit the first coefficients of zeta_G,
* test the functional equation against Bartholdi's form,
* compare the abscissa with alpha_3 = 0.336 and the limit 0.287,
* compare the q moment with the Plancherel moment of the Laplacian.

This is feasible now. It would turn alpha from a class-counting
statistic into a representation-theoretic invariant.

---

## 3. Bridge B: q is the KNS spectral measure and the heat capacity

### 3.1 The spectral limit

The level Schreier graphs Gamma_n form a covering tower. The
Benjamini-Schramm limit is a random rooted orbital Schreier graph.
The spectral measures mu_n of the normalized Laplacians converge to
the Kesten-von Neumann-Serre (KNS) measure mu. Grigorchuk and Zuk
constructed the Ihara zeta function and the KNS measure for such
towers. Bartholdi and Grigorchuk computed spectra that are Cantor sets
or unions of intervals. Grigorchuk and Sunic studied the asymptotic
aspects of Schreier graphs. Nagnibeda's lectures survey the Laplacians
on these graphs. Dang, Grigorchuk and Nagnibeda use Schur
renormalization and spectral currents to compute the measures.

The q coordinate is the variance of mu_n. The limit q is the second
moment of mu. The gap is the mass of mu near zero. The full measure mu
is the structural object. q and the gap are two moments of it.

The canonical geometry is the space of probability measures on
[-1, 1] with the Wasserstein or Fisher-Rao metric. The map

    group -> mu

is the structural map. The manifold of groups is its image. The shape
operator is the curvature of the image. The structural questions are:

* Is the map continuous in the Benjamini-Schramm topology?
* Is mu a quasi-isometry invariant of the limit graph?
* Does the spectral type separate the branch region from the expander
  region?

### 3.2 Thermodynamic formalism

The heat capacity is not a metaphor. Define

    Z_n(beta) = Tr(exp(-beta L_n)) = sum_j exp(-beta lambda_j),
    F_n(beta) = (1/abs(V_n)) log Z_n(beta).

The heat capacity is

    q_n(beta) = beta^2 F_n''(beta).

At beta = 1 this is the variance of the Laplacian eigenvalues, which
is exactly the atlas q. The limit F(beta) is the pressure or free
energy. Its non-analyticities are phase transitions. The Ruppeiner
metric is the Hessian of the free energy. Its curvature measures the
interaction between the microscopic degrees of freedom. The
thermodynamic literature (Ruppeiner, Rev. Mod. Phys. 67 (1995) 605,
Weinhold, Quevedo, Bravetti, Janke-Johnston-Kenna) shows that
curvature singularities usually track second-order phase transitions.
It also shows the caveats: the Ruppeiner metric may stay finite at a
critical point, and Legendre-invariant metrics may be needed.

The shape operator of the atlas has a natural interpretation in this
language. Its curvature is the thermodynamic curvature. Its
singularities should be the phase transitions of the sequence of
level graphs.

### 3.3 KMS states and the operator-algebraic version

The groupoid C*-algebra of the self-similar action carries a gauge
action. The KMS_beta states are the equilibrium states at inverse
temperature beta. Laca, Raeburn, Ramagge and Whittaker (*Equilibrium
states on operator algebras associated to self-similar actions of
groupoids on graphs*, Adv. Math. 331 (2018)) computed the KMS states
for self-similar groupoid actions. Above a critical inverse
temperature, the KMS states are parametrized by traces on the groupoid
C*-algebra. At criticality they factor through the Cuntz-Pimsner
algebra. Laca, Larsen and Neshveyev (*Ground states of groupoid
C*-algebras, phase transitions and arithmetic subalgebras for Hecke
algebras*, J. Geom. Phys. 136 (2019), arXiv:1804.01733) classify
ground states and KMS states for Hecke algebras.

The critical temperature is a structural invariant. The q coordinate
should be the heat capacity of the KMS state. The gap-margin should be
a KMS stability condition. This is the rigorous operator-algebraic
version of the thermodynamic picture.

### 3.4 The composition law

There is a free-probability heuristic for wreath products: in the
limit, the spectral measure is expected to behave like a free
convolution of the base and quotient measures. The q coordinate is a
cumulant. The free probability literature (Voiculescu-Dykema-Nica)
supplies the relevant limit laws. Making this precise for the channel
class would be a structural result, and the curvature would be the
non-additivity of the free cumulants.

### 3.5 The first experiment

Save the full spectra in the q pass, not only q and the gap. Compute
the empirical measures mu_n. Test convergence to a limit. Compute the
free energy F_n(beta) on a grid of beta. Look for a phase transition.
Compute the Ruppeiner curvature. Compare it with the shape operator
curvature. This is feasible with the existing data and modest
additional computation.

---

## 4. Bridge C: iota is cost and extension

### 4.1 The invariant

The extension information iota measures how the quotient acts on the
kernel. The structural invariants of an action or an extension are:

* the cost of the orbit equivalence relation (Gaboriau),
* the L2-Betti numbers beta_i^(2) (Atiyah, Gaboriau),
* the rank gradient.

Grigorchuk and Sunic's survey *Self-similarity and branching in group
theory* (LMS Lecture Note Ser. 339, 2007) relates the cost of the
boundary representation to the growth of the rank and the first
L2-Betti number. It connects the fixed price problem to the rank
versus Heegaard genus conjecture. Carderi, Gaboriau and de la Salle
(*Non-standard limits of graphs and some orbit equivalence
invariants*, Ann. Henri Lebesgue, 2021, arXiv:1812.00704) study cost,
beta-invariants and rank gradient via ultraproducts of p.m.p.
groupoids.

The cost-Betti inequality is

    Cost(R) - 1 >= beta_1^(2)(R) - beta_0^(2)(R).

The cost is an orbit equivalence invariant. The L2-Betti numbers are
measure equivalence invariants. The iota coordinate is a finite-level
shadow of the cost defect. The structural iota is the cost of the
boundary action, or the induction formula for the cost under
extensions.

### 4.2 The composition law

The cost has an induction formula under extensions. The cost of a
wreath product is computable. The curvature of the manifold should be
the failure of additivity of the cost under extensions. This is the
measured-group-theory analogue of the thermodynamic interaction.

### 4.3 The first experiment

Compute the cost and beta_1^(2) of the boundary action for the channel
class. This is hard, but there are formulas for self-similar groups in
the Grigorchuk-Sunic survey. Start with the level-2 group and the
boundary action. Compute the rank gradient. Compare it with iota.

---

## 5. Bridge D: the space is the Grigorchuk space or the boundary spectral triple

### 5.1 The space of marked groups

The space of marked n-generated groups is the set of pairs (G, S) up
to marked isomorphism, where S is an n-tuple of generators. It is
compact, totally disconnected and metrizable. It is the Grigorchuk
space, introduced by Grigorchuk in 1984 following Gromov, and it is
the Chabauty space of normal subgroups of the free group F_n. The
basic references are Grigorchuk, Gromov (*Asymptotic invariants of
infinite groups*, 1993), de la Harpe's notes, Champetier, and the
recent work of Minasyan, Osin and Witzel on quasi-isometric diversity.

The information map

    (G, S) -> (alpha, iota, q)

is a function on this compact space. The structural questions are:

* Is the map continuous?
* Does it factor through quasi-isometry?
* What are the fibers?
* Is the canonical section a continuous selector on a component?

The recent paper on connected components of the Grigorchuk space
(Ann. Inst. Fourier, aif.2984) shows that the first Grigorchuk group
has infinite girth and lies in the same connected component as free
groups. That is a structural fact about the space, not about a single
group. It suggests that the flat core of the atlas may correspond to a
connected component of the Grigorchuk space, and the curved branch
region to another.

### 5.2 The boundary spectral triple

The group acts on the boundary of the tree. The boundary carries a
self-similar measure and a Dirichlet form. Kigami's resistance forms,
Lau and Wang's boundary theory for random walks on trees, and
Kaimanovich's boundary theory supply the framework. The spectral
triple (A, H, D) has

* A = the groupoid C*-algebra of the boundary action,
* H = L2(boundary, measure),
* D = the Dirac operator associated with the Dirichlet form.

The coordinates become geometric invariants:

* alpha: the Hausdorff or conformal dimension of the boundary, or the
  representation growth exponent. These are different invariants. The
  manifold should distinguish them.
* q: the spectral dimension d_s of the Dirichlet form.
* iota: the cost or index of the equivalence relation.

The Einstein relation

    d_s = 2 d_H / d_w

is a structural constraint. The manifold of groups is a moduli of
self-similar Dirichlet forms. The shape operator curvature is the
curvature of the spectral dimension.

### 5.3 Iterated monodromy groups

Nekrashevych's theory of iterated monodromy groups identifies many
self-similar groups with monodromy groups of rational maps. The
boundary is the Julia set. The Schreier graphs converge to the Julia
set. The book *Self-Similar Groups* (AMS Surveys and Monographs 117,
2005) is the standard reference. Nekrashevych's *C*-algebras and
self-similar groups* (2009) recovers the Julia set from the
Cuntz-Pimsner algebra of the IMG. Matte Bon, Nekrashevych and Zheng
proved that the IMGs of all hyperbolic rational functions are amenable.

If the channel class is an IMG, then alpha and q have dynamical
meanings: entropy, Lyapunov exponent, conformal dimension. Finite
presentability could correspond to the postcritically finite
condition. This is a deep connection, but it requires identifying the
group as an IMG first.

---

## 6. The unifying picture: thermodynamic geometry of extensions

The four bridges meet in one interpretation.

The coordinates (alpha, iota, q) are extensive variables. The free
energy is F(beta) = log Z(beta). The heat capacity is q. The
Ruppeiner metric is the Hessian of F. The curvature is the
interaction. The extension structure is the composition law. The
curvature is the failure of extensivity under extensions.

* The flat core is the ideal gas of groups. The coordinates compose
  additively. The representation zeta function is Euler-multiplicative.
  The spectral measures are free convolutions with vanishing
  cumulants. The cost is additive.
* The curved branch region is the interacting regime. The extension
  data and the class data couple. The zeta function has non-trivial
  interaction terms. The spectral measures have non-zero higher
  cumulants. The cost has a defect.
* The curvature singularities are phase transitions. They occur where
  the representation growth exponent crosses a threshold, where the
  spectral measure changes type, or where the cost defect changes
  sign.

The precise conjecture is:

> Let E: 1 -> N -> G -> Q -> 1 be an extension. The information
> coordinates satisfy a composition law with a defect C(E). The shape
> operator's second fundamental form is the derivative of C(E) with
> respect to the extension parameters. The curvature is the second
> derivative of C(E). The principal curvatures are the interaction
> eigenvalues. The curvature singularities are the phase transitions
> of zeta_G or mu_G.

This is testable. Vary N and Q in a metabelian extension, compute the
class numbers, spectra and costs, and measure the curvature. If the
curvature is a second derivative of a composition defect, the manifold
is structural. If it is not, the manifold is a chart.

---

## 7. How to manipulate the manifold: five operations

| operation | what changes | invariant | structural consequence |
|---|---|---|---|
| gauge | generating set | KNS spectral type, Kesten radius, critical temperature | a gauge-invariant manifold |
| limit | level n to infinity | representation zeta function, KNS measure, Dirichlet form | canonical limit objects |
| deformation | automaton or group | path in the Grigorchuk space | curvature as stability |
| duality | Legendre or Fisher-Rao | free energy, entropy, heat capacity | dually flat structure, phase transitions |
| composition | extension or wreath product | zeta induction, free convolution, cost | curvature as composition defect |

**Gauge.** The generating set is a choice. The q coordinate and the
KNS measure depend on it. The spectral type can change. The
gauge-invariant data are the Kesten spectral radius, the type of the
spectrum, the critical temperature, and the representation zeta
function. The manifold should be quotiented by the gauge group. The
canonical section is a gauge fixing. Manipulating the generating set
is how you explore the gauge orbit.

**Limit.** The finite-level statistics are approximations. The limit
objects are the representation zeta function, the KNS measure and the
Dirichlet form. The manifold should be computed on the limit objects.
The finite-level manifold is a sequence of approximations to the limit
manifold.

**Deformation.** The space of automata is a moduli space. A path in it
is a deformation of the group. The derivative of the information map
is the shape operator. The curvature is the stability of the
coordinates. A phase transition is a point where the coordinates jump.
The Grigorchuk group in the free group component is an example of a
deformation that changes the asymptotic profile.

**Duality.** The coordinates are conjugate to potentials. The free
energy F(beta) gives the entropy by Legendre transform. The Fisher-Rao
metric is the Hessian of the free energy. The manifold has a dually
flat structure. The canonical divergence is the KL or Renyi divergence
between the spectral measures or the zeta functions. The Maxwell
relations are the commutativity of the second derivatives. The phase
transitions are the singularities of the free energy.

**Composition.** The coordinates should compose under extensions and
wreath products. The representation zeta function has an induction
formula. The spectral measure has a free convolution. The cost has an
induction formula. The curvature is the failure of these composition
laws to be exact. This is the deepest operation, because it turns the
manifold from a list of points into a functor.

---

## 8. A prioritized program

### Phase 0, feasible now

1. **Representation degree distributions.** For the channel class and
   the named groups, compute r_n(d), the number of irreps of degree d
   at level n, not only the total class number. GAP can do this for
   level groups of order up to a few million. Fit the first
   coefficients of zeta_G. Compare with Bartholdi's functional
   equation.
2. **Full spectral measures.** Extend the q pass to save the full
   eigenvalue lists. Compute the empirical measures mu_n. Test
   convergence. Compute the free energy F_n(beta) and its
   finite-difference curvature.
3. **Continuity tests.** Perturb the generators of the channel
   automata and recompute the coordinates. Test continuity of the
   information map on a small neighborhood in the Grigorchuk space.
4. **Composition defects.** For a family of extensions with known
   N and Q, compute the class numbers, spectra and costs. Measure the
   defect C(E). Test whether the shape operator curvature is the
   second derivative of C(E).

### Phase 1, harder

5. **KNS limit and spectral type.** Identify the limit measure for the
   named groups and the channel class. Determine whether the spectrum
   is absolutely continuous, singular continuous or pure point.
6. **KMS states.** Compute the KMS simplex of the finite-level
   self-similar groupoids. Locate the critical inverse temperature.
   Compare with the spectral gap and the heat capacity.
7. **Ruppeiner curvature.** Compute the thermodynamic curvature of
   the free energy. Compare its singularities with the phase
   transitions of the spectral measure.
8. **Cost and L2-Betti.** Use the Grigorchuk-Sunic formulas to compute
   the cost and beta_1^(2) of the boundary action. Compare with iota.

### Phase 2, research-level

9. **Dirichlet form on the boundary.** Construct the self-similar
   Dirichlet form for the channel class. Compute the spectral
   dimension, the walk dimension and the Hausdorff dimension. Test the
   Einstein relation d_s = 2 d_H / d_w.
10. **IMG identification.** Determine whether the channel class is an
    iterated monodromy group. If so, compute the entropy, the
    Lyapunov exponent and the conformal dimension of the rational map.
11. **Functoriality.** Prove the composition law for the information
    coordinates under extensions and wreath products. Identify the
    curvature with the second derivative of the defect.

### The theorems to aim for

* **Theorem A.** The finite-level alpha converges to a quantity
  determined by the representation zeta function. The abscissa sigma_0
  is a limit invariant of the atlas.
* **Theorem B.** The q coordinate is the second cumulant of the KNS
  spectral measure. The free energy has a phase transition at a
  critical inverse temperature.
* **Theorem C.** The iota coordinate is the cost defect of the
  boundary action. The cost-Betti inequality is the composition law of
  the manifold.
* **Theorem D.** The shape operator curvature is the second derivative
  of the composition defect. Its singularities are the phase
  transitions of the representation growth or the spectral measure.

Any one of these would make the manifold structural. Theorem D is the
deepest. Theorem A is the most feasible.

---

## 9. What would falsify the program

The program is falsifiable at each bridge.

* **Representation bridge.** If the finite-level alpha does not
  converge to a quantity determined by zeta_G, or if the level zeta
  functions do not satisfy a functional equation of Bartholdi's form,
  then alpha is not representation growth in the structural sense.
* **Spectral bridge.** If the empirical measures mu_n do not converge,
  or if the limit is trivial, or if the free energy has no
  non-analyticity, then q is not a thermodynamic invariant.
* **Cost bridge.** If the cost of the boundary action is not related
  to iota, or if the cost-Betti inequality is vacuous for the channel
  class, then iota is not a measured-group-theory invariant.
* **Composition bridge.** If the curvature is not stable under gauge
  and limit, or if it is not the second derivative of a composition
  defect, then the manifold is a chart, not a moduli space.

The q-alpha coincidence at level 3 is an early warning. It shows that
the coordinates can agree for reasons that are not structural. The
program should treat such coincidences as tests, not as discoveries.

---

## 10. References and sources

Representation growth and zeta functions:

* L. Bartholdi, *Representation zeta functions of self-similar branched
  groups*, Groups Geom. Dyn. 11 (2017), 29-56.
  https://arxiv.org/abs/1303.1805
* K. Rajeev, *Representations of GGS-groups and generalisations of the
  Basilica group*, dissertation, Düsseldorf, 2022.
* N. Avni, B. Klopsch, U. Onn, C. Voll, *Representation growth of
  compact p-adic analytic groups*, in New Directions in Locally
  Compact Groups, LMS Lecture Note Ser. 447 (2018).
* A. Larsen, A. Lubotzky, *Representation growth of linear groups*,
  J. Eur. Math. Soc. 10 (2008), 351-390.
* A. Jaikin-Zapirain, *Zeta function of representations of compact
  p-adic analytic groups*, J. Amer. Math. Soc. 19 (2006), 91-118.

Spectral measures, Schreier graphs and KNS:

* R. Grigorchuk, A. Zuk, *The Ihara zeta function of infinite graphs,
  the KNS spectral measure and integrable maps*.
  https://www.degruyterbrill.com/document/doi/10.1515/9783110198089.1.141/html
* R. Grigorchuk, Z. Sunic, *Self-similarity and branching in group
  theory*, LMS Lecture Note Ser. 339 (2007).
* T. Nagnibeda, *Laplacians on graphs associated with self-similar
  group actions*, ESI lecture notes.
  https://www.esi.ac.at/uploads/3fe63ed3-b4af-45fd-a552-11b78413dc6d.pdf
* D. Dang, R. Grigorchuk, T. Nagnibeda, *Self-similar groups and
  holomorphic dynamics: renormalization, integrability, and spectrum*,
  Arnold Math. J. 9 (2023), 505-597. https://arxiv.org/abs/2010.00675
* L. Bartholdi, R. Grigorchuk, *On the spectrum of Hecke type operators
  related to some fractal groups*, 2000.
* B. Kesten, *Symmetric random walks on groups*, Trans. Amer. Math.
  Soc. 92 (1959), 336-354.
* I. Benjamini, O. Schramm, *Recurrence of distributional limits of
  finite planar graphs*, Electron. J. Probab. 6 (2001).
* R. Lyons, Y. Peres, *Probability on Trees and Networks*, Cambridge
  University Press, 2016.

Thermodynamic geometry and KMS:

* G. Ruppeiner, *Riemannian geometry in thermodynamic fluctuation
  theory*, Rev. Mod. Phys. 67 (1995), 605.
* F. Weinhold, *Classical and geometrical theory of chemical and phase
  thermodynamics*, Adv. Chem. Phys. 114 (2000).
* H. Quevedo, *Geometrothermodynamics*, J. Math. Phys. 48 (2007),
  013506.
* A. Bravetti, *Contact geometry and thermodynamics*, Int. J. Geom.
  Methods Mod. Phys. 16 (2019).
* E. Janke, D. Johnston, R. Kenna, *Geometrothermodynamics of the
  Kehagias-Sfetsos black hole*, J. Phys. A 43 (2010), 425206.
  https://arxiv.org/abs/1005.3392
* M. Laca, I. Raeburn, J. Ramagge, M. Whittaker, *Equilibrium states
  on operator algebras associated to self-similar actions of groupoids
  on graphs*, Adv. Math. 331 (2018).
* M. Laca, N. Larsen, S. Neshveyev, *Ground states of groupoid
  C*-algebras, phase transitions and arithmetic subalgebras for Hecke
  algebras*, J. Geom. Phys. 136 (2019).
  https://arxiv.org/abs/1804.01733

Fractal analysis and Dirichlet forms:

* J. Kigami, *Harmonic calculus on limits of networks and its
  application to dendrites*, J. Funct. Anal. 128 (1995), 48-86.
* J. Kigami, *Analysis on Fractals*, Cambridge Tracts in Mathematics
  143, Cambridge University Press, 2001.
* J. Kigami, *Resistance forms, quasisymmetric maps and heat kernel
  estimates*, Mem. Amer. Math. Soc. 216 (2012).
* M. Barlow, *Diffusions on fractals*, in Lectures on Probability
  Theory and Statistics, Lecture Notes in Mathematics 1690, Springer,
  1998.
* K.-S. Lau, and the boundary theory of random walks on trees,
  including the work with Wang on induced Dirichlet forms.
  https://www2.math.uconn.edu/~teplyaev/cornell4/Lau.pdf
* V. Kaimanovich, boundary theory of random walks on trees.

Marked groups, cost and L2-Betti:

* R. Grigorchuk, *On the topological and metric properties of the space
  of finitely generated groups*, 1984.
* M. Gromov, *Asymptotic invariants of infinite groups*, 1993.
* P. de la Harpe, *Topics in Geometric Group Theory*, University of
  Chicago Press, 2000, and the updated notes on the space of marked
  groups.
* C. Champetier, *L'espace des groupes de type fini*, Topology 39
  (2000).
* A. Minasyan, D. Osin, D. Witzel, *Quasi-isometric diversity of marked
  groups*, 2019.
* *Connected components of the Grigorchuk space*, Ann. Inst. Fourier,
  aif.2984.
* D. Gaboriau, *Around the orbit equivalence theory, measure
  equivalence, cost and l2 Betti numbers*, lecture notes, ENS Lyon.
  https://perso.ens-lyon.fr/gaboriau/Travaux-Publi/ME-Cost-L2-Lectures/ME-Cost-L2-lectures.pdf
* A. Carderi, D. Gaboriau, M. de la Salle, *Non-standard limits of
  graphs and some orbit equivalence invariants*, Ann. Henri Lebesgue,
  2021. https://arxiv.org/abs/1812.00704

Self-similar groups, dynamics and operator algebras:

* V. Nekrashevych, *Self-Similar Groups*, AMS Mathematical Surveys and
  Monographs 117, 2005.
* V. Nekrashevych, *C*-algebras and self-similar groups*, J. Reine
  Angew. Math. 630 (2009), 59-123.
* V. Nekrashevych, *Iterated monodromy groups*, in Groups St Andrews
  2009, LMS Lecture Note Ser. 387 (2011).
* N. Matte Bon, V. Nekrashevych, D. Zheng, *Amenability of groups
  acting on trees from iterated monodromy groups of hyperbolic rational
  functions*, Invent. Math.
* L. Bartholdi, V. Nekrashevych, *Thurston equivalence of topological
  polynomials*, 2006.
* J. Milnor, *Geometry and dynamics of quadratic rational maps*,
  Experiment. Math. 2 (1993), 37-83.

Conjugacy growth:

* V. Guba, M. Sapir, *On the conjugacy growth functions of groups*,
  Illinois J. Math. 54 (2010), 301-313. https://arxiv.org/abs/1003.1293

Information geometry:

* S. Amari, H. Nagaoka, *Methods of Information Geometry*, AMS, 2000.
* S. Amari, *Information Geometry and Its Applications*, Springer,
  2016.
* F. Otto, *The geometry of dissipative evolution equations*,
  Comm. Partial Differential Equations 26 (2001).
* C. Villani, *Optimal Transport: Old and New*, Springer, 2009.
* J. Lott, C. Villani, *Ricci curvature for metric-measure spaces via
  optimal transport*, Ann. of Math. 169 (2009), 903-991.
* K.-T. Sturm, *On the geometry of metric measure spaces I, II*, Acta
  Math. 196 (2006).

The direct literature on an information-geometric manifold of groups is
sparse. The atlas is a new construction of this kind. The four bridges
above are the places where it can meet established mathematics. The
program is not to add more coordinates. It is to make the existing
three survive the three tests of limit, invariance and composition.
That is what would make the curvature mean something.
