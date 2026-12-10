LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;
JoinL := function(l, sep) local s, i; s := "";; for i in [1..Length(l)] do if i > 1 then s := Concatenation(s, sep); fi; s := Concatenation(s, l[i]); od; return s; end;;
A := TransitiveGroup(8, 10);;
G := A;;
for n in [1..6] do
  t0 := Runtime();;
  ord := Size(G);;
  if ord <= 5000000 then
    k := Length(ConjugacyClasses(G));;
    ab := AbelianInvariants(G);;
    d2 := Size(DerivedSubgroup(DerivedSubgroup(G)));;
    cen := Size(Center(G));;
    spec := CentralizerSpectrum(G).spectrum;;
    specstr := JoinL(List(spec, x -> Concatenation(String(x[1]), ":",
      String(x[2]))), ";");;
    abstr := JoinL(List(ab, String), ",");;
    t := Runtime() - t0;;
    line := Concatenation("tw_8_10", "\t", String(n), "\t",
      String(ord), "\t", String(k), "\t", abstr, "\t", String(d2),
      "\t", String(cen), "\t", specstr, "\t", String(t),
      "\tOK\n");;
    outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_towers/tw_8_10.tsv", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
    if n < 6 then
      G := WreathProduct(A, G);;
    fi;
  else
    t := Runtime() - t0;;
    line := Concatenation("tw_8_10", "\t", String(n), "\t",
      String(ord), "\t0\t-\t-\t-\t-\t", String(t),
      "\tORDERCAP\n");;
    outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_towers/tw_8_10.tsv", true);;
    WriteAll(outstream, line);;
    CloseStream(outstream);;
    break;;
  fi;
od;
QUIT;
