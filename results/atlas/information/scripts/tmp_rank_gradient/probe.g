LoadPackage("FR");;
SetPrintFormattingStatus("*stdout*", false);;
trans := [[1,2,2],[1,2,2]];;
outs := [[3,1,2],[2,1,3]];;
gs := List([1,2], i -> MealyElement(trans, outs, i));;
for n in [2,3] do
  gl := List(gs, g -> ActivityPerm(g,n));;
  G := Group(gl);;
  H := Stabilizer(G, [1,2,3], OnTuples);;
  ab := AbelianInvariants(H);;
  d := Length(MinimalGeneratingSet(H));;
  Print("RG\t", n, "\t", Size(G), "\t", Size(H), "\t", d, "\t", ab, "\n");
od;
QUIT;
