LoadPackage("fr");;
trans := [[15,31],[32,32],[14,30],[29,29],[11,25],[28,26],[10,28],[25,27],[7,23],[24,24],[6,22],[21,21],[3,17],[20,18],[2,20],[17,19],[31,15],[16,16],[30,14],[13,13],[27,9],[12,10],[26,12],[9,11],[23,7],[8,8],[22,6],[5,5],[19,1],[4,2],[18,4],[1,3]];;
outs := [(),(1,2),(),(1,2),(1,2),(),(1,2),(),(),(1,2),(),(1,2),(1,2),(),(1,2),(),(),(1,2),(),(1,2),(1,2),(),(1,2),(),(),(1,2),(),(1,2),(1,2),(),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
prev_order := 1024;;
prev_classes := 40;;
for n in [16] do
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
