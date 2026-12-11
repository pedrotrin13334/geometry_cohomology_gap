LoadPackage("FR");;
LoadPackage("geometry_cohomology_gap");;
DoOne := function(G, name, m)
  local em, en, gm, gn, pcgs, imgs, pi, N, p;
  em := EpimorphismPcGroup(G,m);; en := EpimorphismPcGroup(G,m-1);;
  gm := Image(em);; gn := Image(en);;
  pcgs := Pcgs(gm);;
  imgs := List(pcgs, x -> Image(en, PreImagesRepresentative(em,x)));;
  pi := GroupHomomorphismByImagesNC(gm,gn,pcgs,imgs);;
  N := Kernel(pi);;
  p := SectionProfileC(gm, N, 1000000);;
  Print("SP\t", name, "\t", m, "\t", p.minDistinct, "\t", p.minimizingSections, "\t", p.sectionCount, "\t", p.complete, "\n");
end;;
DoOne(GrigorchukGroup, "grigorchuk", 3);;
DoOne(BasilicaGroup, "basilica", 3);;
QUIT;
