LoadPackage("fr");;
trans := [[6,3],[21,20],[8,1],[23,18],[2,7],[17,24],[4,5],[19,22],[10,15],[25,32],[12,13],[27,30],[14,11],[29,28],[16,9],[31,26],[30,27],[13,12],[32,25],[15,10],[26,31],[9,16],[28,29],[11,14],[18,23],[1,8],[20,21],[3,6],[22,19],[5,4],[24,17],[7,2]];;
outs := [(),(1,2),(),(1,2),(1,2),(),(1,2),(),(),(1,2),(),(1,2),(1,2),(),(1,2),(),(),(1,2),(),(1,2),(1,2),(),(1,2),(),(),(1,2),(),(1,2),(1,2),(),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
prev_order := 64;;
prev_classes := 13;;
for n in [16,17,18,19,20] do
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
