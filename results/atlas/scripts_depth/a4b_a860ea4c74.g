LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;
JoinL := function(l, sep) local s, i; s := "";; for i in [1..Length(l)] do if i > 1 then s := Concatenation(s, sep); fi; s := Concatenation(s, l[i]); od; return s; end;;
trans := [[3,2],[1,4],[4,1],[1,1]];;
outs := [(1,2),(1,2),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
g3 := MealyElement(trans, outs, 3);;
g4 := MealyElement(trans, outs, 4);;
for n in [5..8] do
  t0 := Runtime();;
  GG := Group(ActivityPerm(g1, n),ActivityPerm(g2, n),ActivityPerm(g3, n),ActivityPerm(g4, n));;
  ord := Size(GG);;
  if ord <= 10000000 then
    P := Image(IsomorphismPcGroup(GG));;
    k := Length(ConjugacyClasses(P));;
    ab := AbelianInvariants(P);;
    d2 := Size(DerivedSubgroup(DerivedSubgroup(P)));;
    cen := Size(Center(P));;
    spec := CentralizerSpectrum(P).spectrum;;
    specstr := JoinL(List(spec, x -> Concatenation(String(x[1]), ":",
      String(x[2]))), ";");;
    abstr := JoinL(List(ab, String), ",");;
    line := Concatenation("a4b_a860ea4c74", "\t", String(n), "\t",
      String(ord), "\t", String(k), "\t", abstr, "\t", String(d2),
      "\t", String(cen), "\t", specstr, "\t",
      String(Runtime() - t0), "\tOK\n");;
    outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_depth/a4b_a860ea4c74.tsv", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
  else
    line := Concatenation("a4b_a860ea4c74", "\t", String(n), "\t",
      String(ord), "\t0\t-\t-\t-\t-\t",
      String(Runtime() - t0), "\tORDERCAP\n");;
    outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_depth/a4b_a860ea4c74.tsv", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
    break;;
  fi;
od;
QUIT;
