LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;
JoinL := function(l, sep) local s, i; s := "";; for i in [1..Length(l)] do if i > 1 then s := Concatenation(s, sep); fi; s := Concatenation(s, l[i]); od; return s; end;;
trans := [[3,1],[2,2],[1,1]];;
outs := [(1,2),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
g3 := MealyElement(trans, outs, 3);;

for n in [1..4] do
  G1 := ActivityPerm(g1, n);;
  G2 := ActivityPerm(g2, n);;
  G3 := ActivityPerm(g3, n);;
  P := Group(G1, G2, G3);;
  gens := [G1, G2, G3];;
  t0 := Runtime();;
  deg := 2^n;;
  if deg = 0 or deg > 1024 or Length(gens) = 0 then
    line := Concatenation("a3_0692245f3f", "\t", String(n), "\t", String(deg),
      "\t0\t0\t0\t0\t0\t0\t0\t0\t0\t\t0\t0\t",
      String(Runtime() - t0), "\tNOGENS\n");;
  else
    pts := [1..deg];;
    rank := OrbitalRank(P, pts);;
    cb := ColoredBettiNumbers(P, pts, gens);;
    theta := List(gens, i -> 1.0 / Length(gens));;
    b := GibbsBarcodeC(P, pts, gens, theta);;
    births := JoinL(List(b.births, x -> String(x)), ",");;
    line := Concatenation("a3_0692245f3f", "\t", String(n), "\t", String(deg),
      "\t", String(rank), "\t", String(cb.b1), "\t",
      String(cb.vertexCount), "\t", String(cb.edgeCount), "\t",
      String(cb.coloredEdgeCount), "\t", String(cb.components), "\t",
      String(b.vertexCount), "\t", String(b.coloredEdgeCount), "\t",
      String(Length(b.births)), "\t", births, "\t",
      String(b.totalPersistence), "\t", String(b.entropy), "\t",
      String(Runtime() - t0), "\tOK\n");;
  fi;
  outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_sites/a3_0692245f3f.tsv", true);;
  WriteAll(outstream, line);;
  CloseStream(outstream);;
od;
QUIT;
