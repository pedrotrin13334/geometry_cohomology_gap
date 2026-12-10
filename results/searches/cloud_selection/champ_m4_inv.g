LoadPackage("fr");;
trans := [[15,15],[16,16],[14,14],[13,13],[11,9],[12,10],[10,12],[9,11],[7,7],[8,8],[6,6],[5,5],[3,1],[4,2],[2,4],[1,3]];;
outs := [(),(1,2),(),(1,2),(1,2),(),(1,2),(),(),(1,2),(),(1,2),(1,2),(),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
for n in [10,12,14,16,18,20] do
  p1 := ActivityPerm(g1, n);;
  p2 := ActivityPerm(g2, n);;
  G := Group(p1, p2);;
  o := Size(G);;
  iso := IsomorphismPcGroup(G);;
  P := Image(iso);;
  der := DerivedSubgroup(P);;
  Print("level ", n, " order ", o,
        " abinv ", AbelianInvariants(P),
        " derived ", Size(der),
        " metabelian ", IsAbelian(der),
        " center ", Size(Center(P)));
  if o <= 512 then
    Print(" id ", IdGroup(P));
  fi;
  Print("\n");
  if n <= 14 then
    Print("  nilpotency ", NilpotencyClassOfGroup(P), "\n");
  fi;
od;
QUIT;
