LoadPackage("fr");;
trans := [[6,5],[5,6],[7,8],[8,7],[2,3],[1,4],[3,2],[4,1]];;
outs := [(),(1,2),(1,2),(),(),(1,2),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
for n in [16,18,20] do
  p1 := ActivityPerm(g1, n);;
  p2 := ActivityPerm(g2, n);;
  G := Group(p1, p2);;
  o := Size(G);;
  Print("level ", n, " order ", o, "\n");
  if o <= 100000 then
    t := Runtime();;
    cl := ConjugacyClasses(G);;
    Print("level ", n, " classes ", Length(cl),
          " time ", Runtime() - t, "\n");
  fi;
od;
QUIT;
