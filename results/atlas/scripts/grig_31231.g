LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;
JoinL := function(l, sep) local s, i; s := "";; for i in [1..Length(l)] do if i > 1 then s := Concatenation(s, sep); fi; s := Concatenation(s, l[i]); od; return s; end;;
G := GrigorchukGroups([3,1,2,3,1]);;

for n in [1..5] do
  t0 := Runtime();;
  P := SelfSimilarLevelQuotient(G, n);;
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
    line := Concatenation("grig_31231", "\t", String(n), "\t", String(ord), "\t", String(k), "\t", abstr, "\t", String(d2), "\t", String(cen), "\t", specstr, "\t", String(t), "\tOK\n");;
    outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_family/grig_31231.tsv", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
  else
    t := Runtime() - t0;;
    line := Concatenation("grig_31231", "\t", String(n), "\t", String(ord), "\t0\t-\t-\t-\t-\t", String(t), "\tORDERCAP\n");;
    outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_family/grig_31231.tsv", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
  fi;
od;
QUIT;
