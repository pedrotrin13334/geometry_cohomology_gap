#############################################################################
##
##  geometry_cohomology_gap.gd
##
##  Declarations for centralizer-cohomology computations.
##
#############################################################################

#############################################################################
##
##  <#GAPDoc Label="CentralizerSpectrum">
##  <ManSection>
##  <Func Name="CentralizerSpectrum" Arg="G"/>
##  <Returns>a record with the order, the number of conjugacy classes, and the
##  centralizer spectrum of <A>G</A>.</Returns>
##  <Description>
##  For a finite group <A>G</A>, the centralizer spectrum is the multiset
##  <M>\{ |C_G(g)| : g \in G \}</M>. The function computes it from the
##  conjugacy classes, so it does not enumerate the elements of <A>G</A>.
##  The result has components <C>order</C>, <C>classCount</C>, and
##  <C>spectrum</C>. The spectrum is a sorted list of pairs
##  <M>[c,m]</M>, where <M>c</M> is a centralizer size and <M>m</M> is its
##  multiplicity.
##  </Description>
##  </ManSection>
##  </#GAPDoc>
##
DeclareGlobalFunction( "CentralizerSpectrum" );

#############################################################################
##
##  <#GAPDoc Label="CloudDistanceMatrix">
##  <ManSection>
##  <Func Name="CloudDistanceMatrix" Arg="G"/>
##  <Returns>the matrix of squared Hellinger distances between the
##  conjugation clouds of <A>G</A>.</Returns>
##  <Description>
##  The entry <M>(i,j)</M> is
##  <M>2 - 2 |C_G(g_i^{-1} g_j)| / |G|</M>. The function enumerates the
##  elements of <A>G</A> and is intended for small groups. For large groups
##  use <Ref Func="CentralizerSpectrum"/>.
##  </Description>
##  </ManSection>
##  </#GAPDoc>
##
DeclareGlobalFunction( "CloudDistanceMatrix" );

#############################################################################
##
##  <#GAPDoc Label="ExtensionProfile">
##  <ManSection>
##  <Func Name="ExtensionProfile" Arg="E, N"/>
##  <Returns>a record describing the Fisher profile of the extension
##  <M>1 \to N \to E \to Q \to 1</M>.</Returns>
##  <Description>
##  The function enumerates the normalized sections <M>Q \to E</M>. For each
##  section it computes the Schreier cocycle, the number of distinct cocycle
##  values, and the multiset of centralizer sizes of those values. It returns
##  the minimum number of distinct values, the number of minimizing sections,
##  and the set of minimizing profiles.
##
##  The kernel <A>N</A> may be non-abelian. This is the case that
##  module-coefficient packages such as <Package>cohomolo</Package> do not
##  accept. For fixed <M>Q</M> the enumeration is polynomial in <M>|N|</M>
##  with exponent <M>|Q|-1</M>.
##  </Description>
##  </ManSection>
##  </#GAPDoc>
##
DeclareGlobalFunction( "ExtensionProfile" );

#############################################################################
##
##  <#GAPDoc Label="SelfSimilarLevelQuotient">
##  <ManSection>
##  <Func Name="SelfSimilarLevelQuotient" Arg="G, n"/>
##  <Returns>the action of the self-similar group <A>G</A> on level
##  <A>n</A> of the tree, as a pc group.</Returns>
##  <Description>
##  The argument <A>G</A> is an FR group object. The function requires the
##  <Package>FR</Package> package and returns <C>PcGroup(G,n)</C>.
##  </Description>
##  </ManSection>
##  </#GAPDoc>
##
DeclareGlobalFunction( "SelfSimilarLevelQuotient" );

#############################################################################
##
##  <#GAPDoc Label="GrigorchukLevel">
##  <ManSection>
##  <Func Name="GrigorchukLevel" Arg="n"/>
##  <Returns>the level-<A>n</A> quotient of the Grigorchuk group.</Returns>
##  <Description>
##  A shortcut for <C>SelfSimilarLevelQuotient(GrigorchukGroup,n)</C>.
##  </Description>
##  </ManSection>
##  </#GAPDoc>
##
DeclareGlobalFunction( "GrigorchukLevel" );

#############################################################################
##
##  <#GAPDoc Label="GrigorchukSpectrum">
##  <ManSection>
##  <Func Name="GrigorchukSpectrum" Arg="n"/>
##  <Returns>the centralizer spectrum of the level-<A>n</A> quotient.</Returns>
##  <Description>
##  A shortcut for <C>CentralizerSpectrum(GrigorchukLevel(n))</C>.
##  </Description>
##  </ManSection>
##  </#GAPDoc>
##
DeclareGlobalFunction( "GrigorchukSpectrum" );

#############################################################################
##
##  <#GAPDoc Label="OrbitalRank">
##  <ManSection>
##  <Func Name="OrbitalRank" Arg="G, X"/>
##  <Returns>the number of orbitals of the action of <A>G</A> on <A>X</A>.
##  </Returns>
##  <Description>
##  The orbitals are the orbits of <A>G</A> on <M>X \times X</M>.
##  </Description>
##  </ManSection>
##  </#GAPDoc>
##
DeclareGlobalFunction( "OrbitalRank" );

#############################################################################
##
##  <#GAPDoc Label="ColoredBettiNumbers">
##  <ManSection>
##  <Func Name="ColoredBettiNumbers" Arg="G, X, gens"/>
##  <Returns>a record with the vertex count, edge count, colored edge count,
##  number of components, and first colored Betti number.</Returns>
##  <Description>
##  The colored Schreier graph has vertex set <A>X</A> and one edge for each
##  pair <M>(v, v^{s_i})</M> with <M>v \ne v^{s_i}</M>, colored by the
##  generator position <M>i</M>. Loops are deleted. Parallel edges of
##  different colors are distinct colored edges. The first colored Betti
##  number is <M>E_{\mathrm{col}} - |X| + c</M>, where <M>c</M> is the number
##  of orbits of <A>G</A> on <A>X</A>.
##  </Description>
##  </ManSection>
##  </#GAPDoc>
##
DeclareGlobalFunction( "ColoredBettiNumbers" );

#############################################################################
##
##  <#GAPDoc Label="TwistPair">
##  <ManSection>
##  <Func Name="TwistPair" Arg="E, N"/>
##  <Returns>the twist pair and the split flag of the extension
##  <M>1 \to N \to E \to Q \to 1</M>.</Returns>
##  <Description>
##  The action defect is <M>I_\alpha = \log_2 |\alpha(Q)|</M>, where
##  <M>\alpha(Q) \le \Aut(N)</M> is the image of the conjugation action.
##  For non-abelian <M>N</M> the outer action defect
##  <M>I_\alpha^{\mathrm{out}}</M> is also returned. The cocycle defect
##  <M>I_c</M> is the logarithm of the minimum number of distinct cocycle
##  values over normalized sections. The split flag is true exactly when
##  <M>I_c = 0</M>.
##  </Description>
##  </ManSection>
##  </#GAPDoc>
##
DeclareGlobalFunction( "TwistPair" );

#############################################################################
##
##  <#GAPDoc Label="OrbitalComplex">
##  <ManSection>
##  <Func Name="OrbitalComplex" Arg="G, X"/>
##  <Returns>the orbitals, color sets, and colored Betti number of the
##  canonical Fisher-colored orbital complex.</Returns>
##  <Description>
##  For each orbital, the color set is the set of centralizer sizes of the
##  transporters. The function uses the conjugacy classes of <A>G</A> and is
##  intended for groups where the class computation is feasible.
##  </Description>
##  </ManSection>
##  </#GAPDoc>
##
DeclareGlobalFunction( "OrbitalComplex" );

#############################################################################
##
##  <#GAPDoc Label="ColoredSchreierBarcode">
##  <ManSection>
##  <Func Name="ColoredSchreierBarcode" Arg="G, X, gens, theta"/>
##  <Returns>the lower-star barcode of the Fisher-weighted colored Schreier
##  graph.</Returns>
##  <Description>
##  The function builds the symmetrized Laplacian
##  <M>L(\theta) = I - \frac12 \sum_i \theta_i (A_{s_i}+A_{s_i}^T)</M>,
##  computes the Gibbs state <M>\rho = e^{-L}/\operatorname{tr} e^{-L}</M>,
##  and runs Kruskal's algorithm on the colored edges with weights
##  <M>\max(p_u,p_v)</M>. The bars are born at the cycle-closing edge weights
##  and are infinite. The function is intended for small vertex sets.
##  </Description>
##  </ManSection>
##  </#GAPDoc>
##
DeclareGlobalFunction( "ColoredSchreierBarcode" );

#############################################################################
##
##  <#GAPDoc Label="ResidualLoss">
##  <ManSection>
##  <Func Name="ResidualLoss" Arg="pi, g"/>
##  <Returns>the defect before and after the projection, the transport
##  number, and the loss in bits.</Returns>
##  <Description>
##  The argument <A>pi</A> is a surjection <M>G_m \to G_n</M> and <A>g</A>
##  is an element of the source. The function computes
##  <M>D_m(g)</M>, <M>D_n(\pi(g))</M>, and
##  <M>r_{m,n}(g) = |[g]_{G_m} \cap gK|</M>, where <M>K = \ker\pi</M>.
##  </Description>
##  </ManSection>
##  </#GAPDoc>
##
DeclareGlobalFunction( "ResidualLoss" );

#############################################################################
##
##  <#GAPDoc Label="SectionProfileC">
##  <ManSection>
##  <Func Name="SectionProfileC" Arg="E, N[, limit]"/>
##  <Returns>the exact cocycle profile of the extension
##  <M>1 \to N \to E \to Q \to 1</M>, computed by the kernel extension.</Returns>
##  <Description>
##  The function streams through the normalized sections with an odometer in
##  <C>src/section_profile.c</C> and never materializes the Cartesian product
##  of the fibers. It returns the minimum number of distinct cocycle values,
##  the number of minimizing sections among those evaluated, the profile of
##  the first minimizing section, the number of sections evaluated, and a
##  flag <C>complete</C>. It also returns <C>cocycleHistogram</C>, the
##  histogram of cocycle values pooled over all evaluated sections and all
##  nonidentity pairs, and <C>cocycleEntropy</C>, the base-2 entropy of that
##  histogram. The optional <A>limit</A> bounds the number of sections
##  (default <C>100000000</C>). With a bound below the total number of
##  sections, the result is a certified lower bound and
##  <C>complete = false</C>.
##  <P/>
##  The multiplication table of <A>E</A> is built on the GAP side, so the
##  function is intended for groups of moderate order with a large number of
##  sections. For small instances, <Ref Func="ExtensionProfile"/> is the
##  reference implementation.
##  </Description>
##  </ManSection>
##  </#GAPDoc>
##
DeclareGlobalFunction( "SectionProfileC" );

#############################################################################
##
##  <#GAPDoc Label="GibbsBarcodeC">
##  <ManSection>
##  <Func Name="GibbsBarcodeC" Arg="G, X, gens, theta"/>
##  <Returns>the lower-star barcode of the Fisher-weighted colored Schreier
##  graph, computed by the kernel extension.</Returns>
##  <Description>
##  The kernel computes <M>e^{-L}</M> for
##  <M>L = I - \frac12 \sum_i \theta_i (A_{s_i}+A_{s_i}^T)</M> by scaling and
##  squaring, with the Taylor Horner steps applied in <M>O(g n^2)</M>, and
##  then runs Kruskal's algorithm on the colored edges. It supports up to
##  1024 vertices, compared with 64 for the pure GAP implementation in
##  <Ref Func="ColoredSchreierBarcode"/>.
##  </Description>
##  </ManSection>
##  </#GAPDoc>
##
DeclareGlobalFunction( "GibbsBarcodeC" );

#############################################################################
##
##  <#GAPDoc Label="ConjugacyLiftProfile">
##  <ManSection>
##  <Func Name="ConjugacyLiftProfile" Arg="E, N"/>
##  <Returns>the number of conjugacy classes of <A>E</A> over each class of
##  the quotient, computed by the extension recursion.</Returns>
##  <Description>
##  For the extension <M>1 \to N \to E \to Q \to 1</M>, the classes of
##  <M>E</M> over a class <M>C</M> of <M>Q</M> with representative
##  <M>q</M> are the orbits of <M>\pi^{-1}(C_Q(q))</M> on the fiber
##  <M>\pi^{-1}(q)</M>. The function counts these orbits directly and
##  returns the list of counts together with their sum. It does not call
##  <C>ConjugacyClasses</C> on <A>E</A>.
##  </Description>
##  </ManSection>
##  </#GAPDoc>
##
DeclareGlobalFunction( "ConjugacyLiftProfile" );

#############################################################################
##
##  <#GAPDoc Label="NottinghamClassNumber">
##  <ManSection>
##  <Func Name="NottinghamClassNumber" Arg="p, t"/>
##  <Returns>the number of conjugacy classes of the finite Nottingham
##  quotient of order <M>p^{t-1}</M>.</Returns>
##  <Description>
##  The quotient consists of the substitutions
##  <M>x \mapsto x + a_2 x^2 + \cdots + a_t x^t</M> over the field with
##  <M>p</M> elements. The function calls the kernel extension, which
##  enumerates the elements as base-<M>p</M> coefficient vectors and counts
##  the orbits of the conjugation action. It is intended for order
##  exponents beyond the reach of the GAP class algorithm.
##  </Description>
##  </ManSection>
##  </#GAPDoc>
##
DeclareGlobalFunction( "NottinghamClassNumber" );
