LoadPackage("fr");;
trans := [[6,5],[5,6],[7,8],[8,7],[2,3],[1,4],[3,2],[4,1]];;
outs := [(),(1,2),(1,2),(),(),(1,2),(1,2),()];;
g1 := MealyElement(trans, outs, 1);;
g2 := MealyElement(trans, outs, 2);;
for n in [8,10,12,14,16,18] do
  p1 := ActivityPerm(g1, n);;
  p2 := ActivityPerm(g2, n);;
  G := Group(p1, p2);;
  iso := IsomorphismPcGroup(G);;
  P := Image(iso);;
  der := DerivedSubgroup(P);;
  Print("level ", n, " order ", Size(P),
        " abinv ", AbelianInvariants(P),
        " derived ", Size(der),
        " metabelian ", IsAbelian(der),
        " center ", Size(Center(P)), "\n");
  if n <= 14 then
    Print("  nilpotency ", NilpotencyClassOfGroup(P),
          " frattini ", Size(FrattiniSubgroup(P)), "\n");
  fi;
od;
QUIT;
