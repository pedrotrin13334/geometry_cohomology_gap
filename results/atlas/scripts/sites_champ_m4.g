LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;
JoinL := function(l, sep) local s, i; s := "";; for i in [1..Length(l)] do if i > 1 then s := Concatenation(s, sep); fi; s := Concatenation(s, l[i]); od; return s; end;;
trans := [[15,15],[16,16],[14,14],[13,13],[11,9],[12,10],[10,12],[9,11],[7,7],[8,8],[6,6],[5,5],[3,1],[4,2],[2,4],[1,3]];; outs := [(),(1,2),(),(1,2),(1,2),(),(1,2),(),(),(1,2),(),(1,2),(1,2),(),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;


for n in [1..6] do
  G1 := ActivityPerm(g1, n);;
  G2 := ActivityPerm(g2, n);;
  P := Group(G1, G2);;
  gens := [G1, G2];;
  t0 := Runtime();;
  deg := 2^n;;
  if deg = 0 or deg > 1024 or Length(gens) = 0 then
    line := Concatenation("champ_m4", "\t", String(n), "\t", String(deg),
      "\t0\t0\t0\t0\t0\t0\t0\t0\t0\t\t0\t0\t",
      String(Runtime() - t0), "\tNOGENS\n");;
  else
    pts := [1..deg];;
    rank := OrbitalRank(P, pts);;
    cb := ColoredBettiNumbers(P, pts, gens);;
    theta := List(gens, i -> 1.0 / Length(gens));;
    b := GibbsBarcodeC(P, pts, gens, theta);;
    births := JoinL(List(b.births, x -> String(x)), ",");;
    line := Concatenation("champ_m4", "\t", String(n), "\t", String(deg),
      "\t", String(rank), "\t", String(cb.b1), "\t",
      String(cb.vertexCount), "\t", String(cb.edgeCount), "\t",
      String(cb.coloredEdgeCount), "\t", String(cb.components), "\t",
      String(b.vertexCount), "\t", String(b.coloredEdgeCount), "\t",
      String(Length(b.births)), "\t", births, "\t",
      String(b.totalPersistence), "\t", String(b.entropy), "\t",
      String(Runtime() - t0), "\tOK\n");;
  fi;
  outstream := OutputTextFile("/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/shards_sites/champ_m4.tsv", true);;
  WriteAll(outstream, line);;
  CloseStream(outstream);;
od;
QUIT;
