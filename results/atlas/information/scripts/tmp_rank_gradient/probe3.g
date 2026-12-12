LoadPackage("FR");;
SetPrintFormattingStatus("*stdout*", false);;
trans := [[1,2,2],[1,2,2]];;
outs := [[3,1,2],[2,1,3]];;
gs := List([1,2], i -> MealyElement(trans, outs, i));;
g2 := List(gs, g -> ActivityPerm(g,2));;
G2 := Group(g2);;
for n in [3,4] do
  gn := List(gs, g -> ActivityPerm(g,n));;
  G := Group(gn);;
  pi := GroupHomomorphismByImagesNC(G, G2, gn, g2);;
  H := Kernel(pi);;
  Print("size2\t", n, "\t", Size(G), "\t", Index(G,H), "\t", Size(H), "\n");
  ab := AbelianInvariants(H);;
  Print("ab2\t", n, "\t", ab, "\n");
od;
QUIT;
