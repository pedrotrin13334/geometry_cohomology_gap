gap> LoadPackage("smallgrp");;
gap> LoadPackage("geometry_cohomology_gap");;
gap> G := SmallGroup(8,3);;
gap> s := CentralizerSpectrum(G);;
gap> s.spectrum;
[ [ 4, 6 ], [ 8, 2 ] ]
gap> M := CloudDistanceMatrix(G);;
gap> M[1][1];
0
gap> N := First(NormalSubgroups(G), N -> Size(N)=4 and IdGroup(N)=[4,2]);;
gap> r := ExtensionProfile(G,N);;
gap> r.minDistinct;
1
gap> r.profiles[1];
[ [ 8, 4 ] ]
gap> C4 := Group([(1,2,3,4)]);;
gap> ColoredBettiNumbers(C4,[1..4],[(1,2,3,4)]).b1;
1
gap> ColoredBettiNumbers(C4,[1..4],[(1,2,3,4),(1,3)(2,4)]).b1;
3
