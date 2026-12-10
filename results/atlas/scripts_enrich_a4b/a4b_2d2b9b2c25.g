LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;
JoinL := function(l, sep) local s, i; s := "";; for i in [1..Length(l)] do if i > 1 then s := Concatenation(s, sep); fi; s := Concatenation(s, l[i]); od; return s; end;;
trans := [[3,4],[2,2],[4,1],[1,1]];;
outs := [(1,2),(1,2),(1,2),()];;
  g1 := MealyElement(trans, outs, 1);;
  g2 := MealyElement(trans, outs, 2);;
  g3 := MealyElement(trans, outs, 3);;
  g4 := MealyElement(trans, outs, 4);;

for n in [1..4] do
  G1 := ActivityPerm(g1, n);;
  G2 := ActivityPerm(g2, n);;
  G3 := ActivityPerm(g3, n);;
  G4 := ActivityPerm(g4, n);;
  t0 := Runtime();;
  GG := Group(G1,G2,G3,G4);;
  gens := [G1,G2,G3,G4];;
  ord := Size(GG);;
  if ord <= 1000000 then
    P := Image(IsomorphismPcGroup(GG));;
    k := Length(ConjugacyClasses(P));;
    ab := AbelianInvariants(P);;
    d2 := Size(DerivedSubgroup(DerivedSubgroup(P)));;
    cen := Size(Center(P));;
    spec := CentralizerSpectrum(P).spectrum;;
    specstr := JoinL(List(spec, x -> Concatenation(String(x[1]), ":",
      String(x[2]))), ";");;
    abstr := JoinL(List(ab, String), ",");;
    t := Runtime() - t0;;
    line := Concatenation("a4b_2d2b9b2c25", "\t", String(n), "\t",
      String(ord), "\t", String(k), "\t", abstr, "\t", String(d2),
      "\t", String(cen), "\t", specstr, "\t", String(t),
      "\tOK\n");;
    outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_enrich_a4b/a4b_2d2b9b2c25.tsv", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
    deg := 2^n;;
    pts := [1..deg];;
    rank := OrbitalRank(GG, pts);;
    cb := ColoredBettiNumbers(GG, pts, gens);;
    theta := List(gens, i -> 1.0 / Length(gens));;
    b := GibbsBarcodeC(GG, pts, gens, theta);;
    births := JoinL(List(b.births, x -> String(x)), ",");;
    t := Runtime() - t0;;
    line := Concatenation("a4b_2d2b9b2c25", "\t", String(n), "\t",
      String(deg), "\t", String(rank), "\t", String(cb.b1), "\t",
      String(cb.vertexCount), "\t", String(cb.edgeCount), "\t",
      String(cb.coloredEdgeCount), "\t", String(cb.components), "\t",
      String(b.vertexCount), "\t", String(b.coloredEdgeCount), "\t",
      String(Length(b.births)), "\t", births, "\t",
      String(b.totalPersistence), "\t", String(b.entropy), "\t",
      String(t), "\tOK\n");;
    outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_enrich_a4b_sites/a4b_2d2b9b2c25.tsv", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
  else
    line := Concatenation("a4b_2d2b9b2c25", "\t", String(n), "\t",
      String(ord), "\t0\t-\t-\t-\t-\t", String(Runtime() - t0),
      "\tORDERCAP\n");;
    outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_enrich_a4b/a4b_2d2b9b2c25.tsv", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
    break;;
  fi;
od;
QUIT;
