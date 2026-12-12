
LoadPackage("FR");;
SetPrintFormattingStatus("*stdout*", false);;
trans := [[1,2,2],[1,2,2]];;
outs := [[3,1,2],[2,1,3]];;
gs := List([1,2], i -> MealyElement(trans, outs, i));;
g1 := List(gs, g -> ActivityPerm(g,1));;
G1 := Group(g1);;
g2 := List(gs, g -> ActivityPerm(g,2));;
G2 := Group(g2);;
g3 := List(gs, g -> ActivityPerm(g,3));;
G3 := Group(g3);;
pi21 := GroupHomomorphismByImagesNC(G2, G1, g2, g1);;
pi32 := GroupHomomorphismByImagesNC(G3, G2, g3, g2);;
cc1 := ConjugacyClasses(G1);;
cc2 := ConjugacyClasses(G2);;
cc3 := ConjugacyClasses(G3);;
Print("K\t1\t", Length(cc1), "\t", Size(G1), "\n");
Print("K\t2\t", Length(cc2), "\t", Size(G2), "\n");
Print("K\t3\t", Length(cc3), "\t", Size(G3), "\n");
for c in cc2 do
  x := Image(pi21, Representative(c));;
  j := First([1..Length(cc1)], j -> x in cc1[j]);;
  Print("F\t2\t", Size(c), "\t", j, "\n");
od;
for c in cc3 do
  x := Image(pi32, Representative(c));;
  j := First([1..Length(cc2)], j -> x in cc2[j]);;
  Print("F\t3\t", Size(c), "\t", j, "\n");
od;
QUIT;
