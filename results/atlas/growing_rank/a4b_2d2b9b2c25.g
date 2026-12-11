LoadPackage("fr");;
trans := [[3,4],[2,2],[4,1],[1,1]];;
outs := [(1,2),(1,2),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
g3 := MealyElement(trans, outs, 3);;
g4 := MealyElement(trans, outs, 4);;
for n in [1..4] do
  G1 := ActivityPerm(g1, n);;
  G2 := ActivityPerm(g2, n);;
  G3 := ActivityPerm(g3, n);;
  G4 := ActivityPerm(g4, n);;
  P := Group(G1,G2,G3,G4);;
  sz := Size(P);;
  if sz <= 10000000000000000 then
    s := CompositionSeries(P);;
    orders := List([1..Length(s)-1],
                   i -> Size(s[i]) / Size(s[i+1]));;
    Print("RANK\ta4b_2d2b9b2c25\t", String(n), "\t", String(sz), "\t", orders,
          "\n");;
  else
    Print("RANK\ta4b_2d2b9b2c25\t", String(n), "\t", String(sz), "\tCAP\n");;
    break;;
  fi;;
od;;
QUIT;
