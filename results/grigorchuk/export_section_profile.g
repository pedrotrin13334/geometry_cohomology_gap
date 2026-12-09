LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;

gens := GeneratorsOfGroup(GrigorchukGroup);;
e3 := EpimorphismPcGroup(GrigorchukGroup,3);;
e2 := EpimorphismPcGroup(GrigorchukGroup,2);;
G3 := Image(e3);;
G2 := Image(e2);;
hom := GroupHomomorphismByImages(G3, G2,
    List(gens, g -> Image(e3, g)),
    List(gens, g -> Image(e2, g)));;
N := Kernel(hom);;

t0 := Runtime();;
sp := SectionProfileC(G3, N, 0);;
Print("level=3 |G3|=", Size(G3), " |N|=", Size(N),
      " sections=", sp.sectionCount,
      " minDistinct=", sp.minDistinct,
      " minimizingSections=", sp.minimizingSections,
      " profile=", sp.profile,
      " complete=", sp.complete,
      " cpu_ms=", Runtime() - t0, "\n");
QUIT;
