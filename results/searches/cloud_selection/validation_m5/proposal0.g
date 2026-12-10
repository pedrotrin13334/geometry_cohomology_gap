LoadPackage("fr");;
trans := [[25,25],[26,26],[28,27],[27,28],[31,31],[32,32],[30,29],[29,30],[21,21],[22,22],[24,23],[23,24],[19,19],[20,20],[18,17],[17,18],[9,9],[10,10],[12,11],[11,12],[15,15],[16,16],[14,13],[13,14],[5,5],[6,6],[8,7],[7,8],[3,3],[4,4],[2,1],[1,2]];;
outs := [(),(1,2),(),(1,2),(1,2),(),(1,2),(),(1,2),(),(1,2),(),(),(1,2),(),(1,2),(),(1,2),(),(1,2),(1,2),(),(1,2),(),(1,2),(),(1,2),(),(),(1,2),(),(1,2)];;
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
