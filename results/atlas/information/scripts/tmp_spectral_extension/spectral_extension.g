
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

Print("TASK\tnamed\tgrigorchuk\t5\n");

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

G := GrigorchukGroup;;
deg := 32;;
e := EpimorphismPermGroup(G,5);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tnamed\tgrigorchuk\t6\n");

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

G := GrigorchukGroup;;
deg := 64;;
e := EpimorphismPermGroup(G,6);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tnamed\tbasilica\t5\n");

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

G := BasilicaGroup;;
deg := 32;;
e := EpimorphismPermGroup(G,5);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tnamed\tbasilica\t6\n");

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

G := BasilicaGroup;;
deg := 64;;
e := EpimorphismPermGroup(G,6);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tnamed\tfg3\t4\n");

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

G := FabrykowskiGuptaGroups(3);;
deg := 81;;
e := EpimorphismPermGroup(G,4);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tnamed\tgs3\t4\n");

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

G := GuptaSidkiGroups(3);;
deg := 81;;
e := EpimorphismPermGroup(G,4);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_025434\t3\n");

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

trans := [[2, 2, 1], [1, 2, 1]];;
deg := 27;;
outs := [PermList([1,3,2]),PermList([2,3,1])];;
gs := List([1..2], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,3)));;
gens := List(gs, g -> ActivityPerm(g,3));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_025434\t4\n");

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

trans := [[2, 2, 1], [1, 2, 1]];;
deg := 81;;
outs := [PermList([1,3,2]),PermList([2,3,1])];;
gs := List([1..2], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,4)));;
gens := List(gs, g -> ActivityPerm(g,4));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_011953\t3\n");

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

trans := [[1, 2, 2], [1, 2, 2]];;
deg := 27;;
outs := [PermList([3,1,2]),PermList([2,1,3])];;
gs := List([1..2], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,3)));;
gens := List(gs, g -> ActivityPerm(g,3));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_011953\t4\n");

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

trans := [[1, 2, 2], [1, 2, 2]];;
deg := 81;;
outs := [PermList([3,1,2]),PermList([2,1,3])];;
gs := List([1..2], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,4)));;
gens := List(gs, g -> ActivityPerm(g,4));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_015357\t3\n");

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

trans := [[3, 1, 3], [3, 1, 3], [3, 1, 3]];;
deg := 27;;
outs := [PermList([1,3,2]),PermList([3,1,2]),PermList([3,1,2])];;
gs := List([1..3], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,3)));;
gens := List(gs, g -> ActivityPerm(g,3));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_015357\t4\n");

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

trans := [[3, 1, 3], [3, 1, 3], [3, 1, 3]];;
deg := 81;;
outs := [PermList([1,3,2]),PermList([3,1,2]),PermList([3,1,2])];;
gs := List([1..3], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,4)));;
gens := List(gs, g -> ActivityPerm(g,4));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_002498\t3\n");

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

trans := [[4, 4, 1], [4, 4, 4], [1, 3, 1], [1, 2, 2]];;
deg := 27;;
outs := [PermList([2,3,1]),PermList([1,3,2]),PermList([3,2,1]),PermList([1,3,2])];;
gs := List([1..4], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,3)));;
gens := List(gs, g -> ActivityPerm(g,3));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_002498\t4\n");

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

trans := [[4, 4, 1], [4, 4, 4], [1, 3, 1], [1, 2, 2]];;
deg := 81;;
outs := [PermList([2,3,1]),PermList([1,3,2]),PermList([3,2,1]),PermList([1,3,2])];;
gs := List([1..4], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,4)));;
gens := List(gs, g -> ActivityPerm(g,4));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_039152\t3\n");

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
deg := 27;;
outs := [PermList([2,3,1]),PermList([3,1,2]),PermList([2,1,3]),PermList([3,1,2]),PermList([2,3,1])];;
gs := List([1..5], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,3)));;
gens := List(gs, g -> ActivityPerm(g,3));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_039152\t4\n");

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
deg := 81;;
outs := [PermList([2,3,1]),PermList([3,1,2]),PermList([2,1,3]),PermList([3,1,2]),PermList([2,3,1])];;
gs := List([1..5], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,4)));;
gens := List(gs, g -> ActivityPerm(g,4));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_022118\t3\n");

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

trans := [[1, 5, 5], [2, 2, 3], [4, 3, 3], [1, 3, 4], [5, 3, 5]];;
deg := 27;;
outs := [PermList([2,1,3]),PermList([3,2,1]),PermList([3,1,2]),PermList([2,1,3]),PermList([3,1,2])];;
gs := List([1..5], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,3)));;
gens := List(gs, g -> ActivityPerm(g,3));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_022118\t4\n");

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

trans := [[1, 5, 5], [2, 2, 3], [4, 3, 3], [1, 3, 4], [5, 3, 5]];;
deg := 81;;
outs := [PermList([2,1,3]),PermList([3,2,1]),PermList([3,1,2]),PermList([2,1,3]),PermList([3,1,2])];;
gs := List([1..5], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,4)));;
gens := List(gs, g -> ActivityPerm(g,4));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_001223\t3\n");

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

trans := [[1, 3, 2], [3, 1, 1], [3, 2, 1]];;
deg := 27;;
outs := [PermList([3,1,2]),PermList([2,1,3]),PermList([3,2,1])];;
gs := List([1..3], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,3)));;
gens := List(gs, g -> ActivityPerm(g,3));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_001223\t4\n");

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

trans := [[1, 3, 2], [3, 1, 1], [3, 2, 1]];;
deg := 81;;
outs := [PermList([3,1,2]),PermList([2,1,3]),PermList([3,2,1])];;
gs := List([1..3], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,4)));;
gens := List(gs, g -> ActivityPerm(g,4));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_047678\t3\n");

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

trans := [[2, 1, 4], [3, 2, 2], [1, 3, 3], [4, 4, 1]];;
deg := 27;;
outs := [PermList([1,3,2]),PermList([1,3,2]),PermList([1,2,3]),PermList([2,1,3])];;
gs := List([1..4], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,3)));;
gens := List(gs, g -> ActivityPerm(g,3));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_047678\t4\n");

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

trans := [[2, 1, 4], [3, 2, 2], [1, 3, 3], [4, 4, 1]];;
deg := 81;;
outs := [PermList([1,3,2]),PermList([1,3,2]),PermList([1,2,3]),PermList([2,1,3])];;
gs := List([1..4], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,4)));;
gens := List(gs, g -> ActivityPerm(g,4));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

QUIT;
