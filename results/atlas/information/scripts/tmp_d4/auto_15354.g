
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

trans := [[5, 1], [5, 2], [3, 2], [2, 5], [2, 4]];;
deg := 32;;
outs := [PermList([1,2]),PermList([1,2]),PermList([2,1]),PermList([1,2]),PermList([1,2])];;
gs := List([1..5], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,5)));;
gens := List(gs, g -> ActivityPerm(g,5));;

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
