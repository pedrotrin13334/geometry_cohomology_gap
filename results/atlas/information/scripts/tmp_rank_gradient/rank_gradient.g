
LoadPackage("FR");;
SetPrintFormattingStatus("*stdout*", false);;
trans := [[1,2,2],[1,2,2]];;
outs := [[3,1,2],[2,1,3]];;
gs := List([1,2], i -> MealyElement(trans, outs, i));;
g1 := List(gs, g -> ActivityPerm(g,1));;
G1 := Group(g1);;
for m in [2,3,4] do
  gm := List(gs, g -> ActivityPerm(g,m));;
  G := Group(gm);;
  pi := GroupHomomorphismByImagesNC(G, G1, gm, g1);;
  H := Kernel(pi);;
  ab := AbelianInvariants(H);;
  d := "na";;
  if m >= 3 then d := Length(MinimalGeneratingSet(H)); fi;
  Print("RG\t1\t", m, "\t", Size(G), "\t", Size(H), "\t",
        JoinStringsWithSeparator(List(ab, String), ","), "\t", d, "\n");
od;
g2 := List(gs, g -> ActivityPerm(g,2));;
G2 := Group(g2);;
for m in [3,4] do
  gm := List(gs, g -> ActivityPerm(g,m));;
  G := Group(gm);;
  pi := GroupHomomorphismByImagesNC(G, G2, gm, g2);;
  H := Kernel(pi);;
  ab := AbelianInvariants(H);;
  d := "na";;
  if m = 3 then d := Length(MinimalGeneratingSet(H)); fi;
  Print("RG\t2\t", m, "\t", Size(G), "\t", Size(H), "\t",
        JoinStringsWithSeparator(List(ab, String), ","), "\t", d, "\n");
od;
QUIT;
