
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

A := SymmetricGroup(3);;
for n in [1..6] do
  if n > 1 then A := WreathProduct(A, SymmetricGroup(3)); fi;
  deg := 3^n;;
  gens := GeneratorsOfGroup(A);;
  Print("TASK\t",n,"\n");
  for i in [1..Length(gens)] do
    Print("GEN\t",i,"\t",JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
  od;
  Print("META\t",deg,"\n");
od;
QUIT;
