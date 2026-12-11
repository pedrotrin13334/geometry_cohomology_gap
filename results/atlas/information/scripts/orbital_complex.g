LoadPackage("FR");;
LoadPackage("geometry_cohomology_gap");;
autos := [
rec(name:="a3_ccbad7d87f", trans:=[[3,1],[1,2],[2,1]], outs:=[(1,2),(),()]),
rec(name:="a3_7ec096660c", trans:=[[1,3],[3,1],[1,1]], outs:=[(),(),(1,2)]),
rec(name:="a3_beaa01f448", trans:=[[3,2],[3,2],[1,1]], outs:=[(1,2),(),(1,2)]),
rec(name:="a4b_a26cb93577", trans:=[[3,2],[3,2],[1,1],[1,1]], outs:=[(1,2),(),(1,2),()])
];;
for a in autos do
  gs := List([1..Length(a.trans)], i -> ActivityPerm(MealyElement(a.trans, a.outs, i), 4));;
  GG := Group(gs);;
  XX := [1..16];;
  r := OrbitalComplex(GG, XX);;
  Print("ORB\t", a.name, "\t", Size(GG), "\t", Length(r.orbitals), "\t", r.edgeCount, "\t", r.coloredEdgeCount, "\t", r.components, "\t", r.b1, "\n");
od;
QUIT;
