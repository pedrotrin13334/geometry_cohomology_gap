LoadPackage("fr");;
trans := [[21,6],[22,5],[24,8],[23,7],[19,4],[20,3],[18,2],[17,1],[29,14],[30,13],[32,16],[31,15],[27,12],[28,11],[26,10],[25,9],[5,22],[6,21],[8,24],[7,23],[3,20],[4,19],[2,18],[1,17],[13,30],[14,29],[16,32],[15,31],[11,28],[12,27],[10,26],[9,25]];;
outs := [(),(1,2),(1,2),(),(1,2),(),(),(1,2),(),(1,2),(1,2),(),(1,2),(),(),(1,2),(1,2),(),(),(1,2),(),(1,2),(1,2),(),(1,2),(),(),(1,2),(),(1,2),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
prev_order := 1024;;
prev_classes := 40;;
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
