LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;
JoinL := function(l, sep) local s, i; s := "";; for i in [1..Length(l)] do if i > 1 then s := Concatenation(s, sep); fi; s := Concatenation(s, l[i]); od; return s; end;;
cnt := NrSmallGroups(242);;
for i in [1..cnt] do
  G := SmallGroup(242, i);;
  t0 := Runtime();;
  k := Length(ConjugacyClasses(G));;
  ab := AbelianInvariants(G);;
  d2 := Size(DerivedSubgroup(DerivedSubgroup(G)));;
  cen := Size(Center(G));;
  spec := CentralizerSpectrum(G).spectrum;;
  specstr := JoinL(List(spec, x -> Concatenation(String(x[1]), ":",
    String(x[2]))), ";");;
  abstr := JoinL(List(ab, String), ",");;
  t := Runtime() - t0;;
  line := Concatenation(String(242), "\t", String(i), "\t",
    String(Size(G)), "\t", String(k), "\t", abstr, "\t",
    String(d2), "\t", String(cen), "\t", specstr, "\t",
    String(t), "\tOK\n");;
  outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_census/order_242.tsv", true);;
  WriteAll(outstream, line);;
  CloseStream(outstream);;
od;
QUIT;
