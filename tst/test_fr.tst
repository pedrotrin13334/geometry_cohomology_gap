# The FR package emits syntax warnings on load. Run this file separately.
gap> LoadPackage("geometry_cohomology_gap");;
gap> LoadPackage("fr");;
gap> L := GrigorchukLevel(2);;
gap> Size(L);
8
gap> g := GrigorchukSpectrum(2);;
gap> g.spectrum;
[ [ 4, 6 ], [ 8, 2 ] ]
gap> R := OrbitalRank(PermGroup(GrigorchukGroup,3),[1..8]);;
gap> R;
4
