
LoadPackage("FR");;
SetPrintFormattingStatus("*stdout*", false);;
JoinL := function(l, sep)
    local s,i;
    s := "";
    for i in [1..Length(l)] do
        if i > 1 then s := Concatenation(s,sep); fi;
        s := Concatenation(s,l[i]);
    od;
    return s;
end;;

trans := [[4, 5, 5], [3, 4, 4], [5, 3, 3], [2, 2, 2], [1, 1, 1]];;
deg := 9;;
outs := [PermList([2,3,1]),PermList([3,1,2]),PermList([2,1,3]),PermList([3,1,2]),PermList([2,3,1])];;
gs := List([1..5], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,2)));;
gens := List(gs, g -> ActivityPerm(g,2));;

for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",NrConjugacyClasses(P),"\t",deg,"\n");
for c in ConjugacyClasses(P) do
  elts := Elements(c);;
  Print("CLASS\t",Length(elts),"\t",
        JoinL(List(elts,
          x -> JoinL(List(ListPerm(x,deg),String),",")),";"),"\n");
od;
QUIT;
