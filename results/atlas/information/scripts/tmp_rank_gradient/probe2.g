LoadPackage("FR");;
SetPrintFormattingStatus("*stdout*", false);;
trans := [[1,2,2],[1,2,2]];;
outs := [[3,1,2],[2,1,3]];;
gs := List([1,2], i -> MealyElement(trans, outs, i));;
g1 := List(gs, g -> ActivityPerm(g,1));;
G1 := Group(g1);;
for n in [2,3] do
  gn := List(gs, g -> ActivityPerm(g,n));;
  G := Group(gn);;
  pi := GroupHomomorphismByImagesNC(G, G1, gn, g1);;
  H := Kernel(pi);;
  Print("sizes\t", n, "\t", Size(G), "\t", Index(G,H), "\t", Size(H), "\n");
  ab := AbelianInvariants(H);;
  Print("ab\t", n, "\t", ab, "\n");
od;
QUIT;
