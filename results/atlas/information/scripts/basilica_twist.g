LoadPackage("FR");;
LoadPackage("geometry_cohomology_gap");;
G := BasilicaGroup;;
for m in [2,3] do
  em := EpimorphismPcGroup(G,m);; en := EpimorphismPcGroup(G,m-1);;
  gm := Image(em);; gn := Image(en);;
  pcgs := Pcgs(gm);;
  imgs := List(pcgs, x -> Image(en, PreImagesRepresentative(em,x)));;
  pi := GroupHomomorphismByImagesNC(gm,gn,pcgs,imgs);;
  N := Kernel(pi);;
  r := TwistPair(gm,N);;
  Print("BT\t", m, "\t", Size(gm), "\t", Size(gn), "\t", Size(N), "\t", r.Ialpha, "\t", r.IalphaOut, "\t", r.Ic, "\t", r.split, "\t", r.minDistinct, "\n");
od;
QUIT;
