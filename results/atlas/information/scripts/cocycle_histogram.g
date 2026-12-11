LoadPackage("FR");;
LoadPackage("geometry_cohomology_gap");;
SizeScreen([4096, 1000]);;
DoOne := function(G, name, m, limit)
  local em, en, gm, gn, pcgs, imgs, pi, N, p, hist, support, mx, tot, i;
  em := EpimorphismPcGroup(G,m);; en := EpimorphismPcGroup(G,m-1);;
  gm := Image(em);; gn := Image(en);;
  pcgs := Pcgs(gm);;
  imgs := List(pcgs, x -> Image(en, PreImagesRepresentative(em,x)));;
  pi := GroupHomomorphismByImagesNC(gm,gn,pcgs,imgs);;
  N := Kernel(pi);;
  p := SectionProfileC(gm, N, limit);;
  hist := p.cocycleHistogram;;
  support := Number(hist, h -> h > 0);;
  mx := Maximum(hist);;
  tot := Sum(hist);;
  Print("CH\t", name, "\t", m, "\t", Size(gm), "\t", Size(gn), "\t",
        Size(N), "\t", p.sectionsEvaluated, "\t", p.complete, "\t",
        p.cocycleEntropy, "\t", support, "\t", mx, "\t", tot, "\t",
        p.cpuMilliseconds, "\n");
  Print("CHH\t", name, "\t", m);
  for i in [1..Length(hist)] do
    if hist[i] > 0 then
      Print("\t", i, ":", hist[i]);
    fi;
  od;
  Print("\n");
end;;
DoOne(BasilicaGroup, "basilica", 3, 0);;
DoOne(GrigorchukGroup, "grigorchuk", 3, 2000000);;
QUIT;
