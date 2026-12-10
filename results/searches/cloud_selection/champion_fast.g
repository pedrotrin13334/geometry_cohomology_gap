LoadPackage("fr");;
trans := [[6,5],[5,6],[7,8],[8,7],[2,3],[1,4],[3,2],[4,1]];;
outs := [(),(1,2),(1,2),(),(),(1,2),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
prev_order := 16384;;
prev_classes := 160;;
for n in [21,22,23] do
  t := Runtime();;
  p1 := ActivityPerm(g1, n);;
  p2 := ActivityPerm(g2, n);;
  G := Group(p1, p2);;
  o := Size(G);;
  Print("level ", n, " order ", o, " size_time ", Runtime() - t, "\n");
  if o = prev_order then
    Print("level ", n, " classes ", prev_classes,
          " trivial_kernel true\n");
  else
    t := Runtime();;
    iso := IsomorphismPcGroup(G);;
    P := Image(iso);;
    cl := ConjugacyClasses(P);;
    k := Length(cl);;
    Print("level ", n, " classes ", k, " class_time ",
          Runtime() - t, "\n");
    prev_classes := k;
  fi;
  prev_order := o;
od;
QUIT;
