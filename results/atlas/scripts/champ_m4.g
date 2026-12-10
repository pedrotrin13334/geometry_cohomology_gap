LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;
JoinL := function(l, sep) local s, i; s := "";; for i in [1..Length(l)] do if i > 1 then s := Concatenation(s, sep); fi; s := Concatenation(s, l[i]); od; return s; end;;
trans := [[15,15],[16,16],[14,14],[13,13],[11,9],[12,10],[10,12],[9,11],[7,7],[8,8],[6,6],[5,5],[3,1],[4,2],[2,4],[1,3]];; outs := [(),(1,2),(),(1,2),(1,2),(),(1,2),(),(),(1,2),(),(1,2),(1,2),(),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;

for n in [1..6] do
  t0 := Runtime();;
  GG := Group(ActivityPerm(g1, n), ActivityPerm(g2, n));;
  P := Image(IsomorphismPcGroup(GG));;
  ord := Size(P);;
  if ord <= 5000000 then
    k := Length(ConjugacyClasses(P));;
    ab := AbelianInvariants(P);;
    d2 := Size(DerivedSubgroup(DerivedSubgroup(P)));;
    cen := Size(Center(P));;
    spec := CentralizerSpectrum(P).spectrum;;
    specstr := JoinL(List(spec, x -> Concatenation(String(x[1]), ":", String(x[2]))), ";");;
    abstr := JoinL(List(ab, String), ",");;
    t := Runtime() - t0;;
    line := Concatenation("champ_m4", "\t", String(n), "\t", String(ord), "\t", String(k), "\t", abstr, "\t", String(d2), "\t", String(cen), "\t", specstr, "\t", String(t), "\tOK\n");;
    outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards/champ_m4.tsv", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
  else
    t := Runtime() - t0;;
    line := Concatenation("champ_m4", "\t", String(n), "\t", String(ord), "\t0\t-\t-\t-\t-\t", String(t), "\tORDERCAP\n");;
    outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards/champ_m4.tsv", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
  fi;
od;
QUIT;
