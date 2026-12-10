LoadPackage("fr");;
trans := [[6,5],[5,6],[7,8],[8,7],[2,3],[1,4],[3,2],[4,1]];;
outs := [(),(1,2),(1,2),(),(),(1,2),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
for n in [18,20,22,24] do
  p1 := ActivityPerm(g1, n);;
  p2 := ActivityPerm(g2, n);;
  G := Group(p1, p2);;
  iso := IsomorphismPcGroup(G);;
  P := Image(iso);;
  A := DerivedSubgroup(P);;
  Q := FactorGroup(P, A);;
  els := Elements(A);;
  t := Runtime();;
  orbs := Orbits(P, els, function(a, g) return a^g; end);;
  sizes := Collected(List(orbs, Length));;
  fixed := Intersection(A, Center(P));;
  Print("level ", n, " |A| ", Size(A), " |Q| ", Size(Q),
        " orbits ", Length(orbs), " sizes ", sizes,
        " fixed ", Size(fixed), " time ", Runtime() - t, "\n");
od;
QUIT;
