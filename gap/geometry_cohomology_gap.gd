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
