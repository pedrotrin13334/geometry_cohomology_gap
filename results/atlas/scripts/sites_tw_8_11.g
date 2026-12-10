LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;
JoinL := function(l, sep) local s, i; s := "";; for i in [1..Length(l)] do if i > 1 then s := Concatenation(s, sep); fi; s := Concatenation(s, l[i]); od; return s; end;;
A := TransitiveGroup(8, 11);;
G := A;;

for n in [1..1] do
  P := G;;
  gens := GeneratorsOfGroup(P);;
  t0 := Runtime();;
  deg := 8^n;;
  if deg = 0 or deg > 1024 or Length(gens) = 0 then
    line := Concatenation("tw_8_11", "\t", String(n), "\t", String(deg),
      "\t0\t0\t0\t0\t0\t0\t0\t0\t0\t\t0\t0\t",
      String(Runtime() - t0), "\tNOGENS\n");;
  else
    pts := [1..deg];;
    rank := OrbitalRank(P, pts);;
    cb := ColoredBettiNumbers(P, pts, gens);;
    theta := List(gens, i -> 1.0 / Length(gens));;
    b := GibbsBarcodeC(P, pts, gens, theta);;
    births := JoinL(List(b.births, x -> String(x)), ",");;
    line := Concatenation("tw_8_11", "\t", String(n), "\t", String(deg),
      "\t", String(rank), "\t", String(cb.b1), "\t",
      String(cb.vertexCount), "\t", String(cb.edgeCount), "\t",
      String(cb.coloredEdgeCount), "\t", String(cb.components), "\t",
      String(b.vertexCount), "\t", String(b.coloredEdgeCount), "\t",
      String(Length(b.births)), "\t", births, "\t",
      String(b.totalPersistence), "\t", String(b.entropy), "\t",
      String(Runtime() - t0), "\tOK\n");;
  fi;
  outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_sites/tw_8_11.tsv", true);;
  WriteAll(outstream, line);;
  CloseStream(outstream);;
  if n < 1 then G := WreathProduct(A, G);; fi;
od;
QUIT;
