LoadPackage("fr");;
trans := [[31,31],[32,16],[30,30],[29,13],[27,25],[28,10],[26,28],[25,11],[23,23],[24,8],[22,22],[21,5],[19,17],[20,2],[18,20],[17,3],[15,15],[16,32],[14,14],[13,29],[11,9],[12,26],[10,12],[9,27],[7,7],[8,24],[6,6],[5,21],[3,1],[4,18],[2,4],[1,19]];;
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
