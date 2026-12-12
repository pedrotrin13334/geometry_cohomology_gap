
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

Print("TASK\tfr\tgrigorchuk\t1\n");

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
deg := 2;;
e := EpimorphismPermGroup(G,1);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tfr\tgrigorchuk\t2\n");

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
deg := 4;;
e := EpimorphismPermGroup(G,2);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tfr\tgrigorchuk\t3\n");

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
deg := 8;;
e := EpimorphismPermGroup(G,3);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tfr\tgrigorchuk\t4\n");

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
deg := 16;;
e := EpimorphismPermGroup(G,4);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tfr\tbasilica\t1\n");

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
deg := 2;;
e := EpimorphismPermGroup(G,1);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tfr\tbasilica\t2\n");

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
deg := 4;;
e := EpimorphismPermGroup(G,2);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tfr\tbasilica\t3\n");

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
deg := 8;;
e := EpimorphismPermGroup(G,3);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tfr\tbasilica\t4\n");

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
deg := 16;;
e := EpimorphismPermGroup(G,4);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tfr\thanoi3\t1\n");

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

G := HanoiGroup(3);;
deg := 3;;
e := EpimorphismPermGroup(G,1);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tfr\thanoi3\t2\n");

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

G := HanoiGroup(3);;
deg := 9;;
e := EpimorphismPermGroup(G,2);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tfr\tfg3\t1\n");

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
deg := 3;;
e := EpimorphismPermGroup(G,1);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tfr\tfg3\t2\n");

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
deg := 9;;
e := EpimorphismPermGroup(G,2);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tfr\tfg3\t3\n");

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
deg := 27;;
e := EpimorphismPermGroup(G,3);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tfr\tgs3\t1\n");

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
deg := 3;;
e := EpimorphismPermGroup(G,1);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tfr\tgs3\t2\n");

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
deg := 9;;
e := EpimorphismPermGroup(G,2);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tfr\tgs3\t3\n");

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
deg := 27;;
e := EpimorphismPermGroup(G,3);;
P := Image(e);;
gens := List(GeneratorsOfGroup(G), g -> Image(e,g));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_025434\t2\n");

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
deg := 9;;
outs := [PermList([1,3,2]),PermList([2,3,1])];;
gs := List([1..2], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,2)));;
gens := List(gs, g -> ActivityPerm(g,2));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_011953\t2\n");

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
deg := 9;;
outs := [PermList([3,1,2]),PermList([2,1,3])];;
gs := List([1..2], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,2)));;
gens := List(gs, g -> ActivityPerm(g,2));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_015357\t2\n");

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
deg := 9;;
outs := [PermList([1,3,2]),PermList([3,1,2]),PermList([3,1,2])];;
gs := List([1..3], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,2)));;
gens := List(gs, g -> ActivityPerm(g,2));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_002498\t2\n");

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
deg := 9;;
outs := [PermList([2,3,1]),PermList([1,3,2]),PermList([3,2,1]),PermList([1,3,2])];;
gs := List([1..4], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,2)));;
gens := List(gs, g -> ActivityPerm(g,2));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_039152\t2\n");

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
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_022118\t2\n");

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
deg := 9;;
outs := [PermList([2,1,3]),PermList([3,2,1]),PermList([3,1,2]),PermList([2,1,3]),PermList([3,1,2])];;
gs := List([1..5], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,2)));;
gens := List(gs, g -> ActivityPerm(g,2));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_001223\t2\n");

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
deg := 9;;
outs := [PermList([3,1,2]),PermList([2,1,3]),PermList([3,2,1])];;
gs := List([1..3], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,2)));;
gens := List(gs, g -> ActivityPerm(g,2));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\tchannel\tauto_047678\t2\n");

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
deg := 9;;
outs := [PermList([1,3,2]),PermList([1,3,2]),PermList([1,2,3]),PermList([2,1,3])];;
gs := List([1..4], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,2)));;
gens := List(gs, g -> ActivityPerm(g,2));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\trandom\tauto_3580\t4\n");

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

trans := [[2, 2, 2], [1, 1, 1], [3, 3, 3]];;
deg := 81;;
outs := [PermList([3,2,1]),PermList([3,1,2]),PermList([2,1,3])];;
gs := List([1..3], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,4)));;
gens := List(gs, g -> ActivityPerm(g,4));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\trandom\tauto_8740\t2\n");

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

trans := [[3, 3, 3, 3], [4, 4, 4, 4], [1, 1, 1, 1], [2, 2, 2, 2]];;
deg := 16;;
outs := [PermList([1,3,4,2]),PermList([3,1,4,2]),PermList([2,3,1,4]),PermList([2,3,1,4])];;
gs := List([1..4], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,2)));;
gens := List(gs, g -> ActivityPerm(g,2));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\trandom\tauto_3062\t3\n");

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

trans := [[3, 3, 2], [3, 3, 2], [3, 3, 2]];;
deg := 27;;
outs := [PermList([2,3,1]),PermList([1,2,3]),PermList([3,2,1])];;
gs := List([1..3], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,3)));;
gens := List(gs, g -> ActivityPerm(g,3));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\trandom\tauto_5556\t6\n");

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

trans := [[2, 1], [2, 1], [2, 1], [2, 1], [2, 1]];;
deg := 64;;
outs := [PermList([2,1]),PermList([1,2]),PermList([2,1]),PermList([2,1]),PermList([1,2])];;
gs := List([1..5], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,6)));;
gens := List(gs, g -> ActivityPerm(g,6));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\trandom\tauto_4321\t4\n");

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

trans := [[2, 3, 2], [1, 1, 3], [1, 1, 3]];;
deg := 81;;
outs := [PermList([1,2,3]),PermList([1,2,3]),PermList([2,1,3])];;
gs := List([1..3], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,4)));;
gens := List(gs, g -> ActivityPerm(g,4));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\trandom\tauto_15354\t5\n");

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
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\trandom\tauto_5176\t4\n");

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

trans := [[1, 2, 1], [2, 1, 2]];;
deg := 81;;
outs := [PermList([2,1,3]),PermList([3,1,2])];;
gs := List([1..2], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,4)));;
gens := List(gs, g -> ActivityPerm(g,4));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\trandom\tauto_4431\t5\n");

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

trans := [[1, 1], [3, 2], [2, 4], [4, 3]];;
deg := 32;;
outs := [PermList([1,2]),PermList([1,2]),PermList([2,1]),PermList([1,2])];;
gs := List([1..4], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,5)));;
gens := List(gs, g -> ActivityPerm(g,5));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\trandom\tauto_2183\t3\n");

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

trans := [[1, 3, 3], [3, 4, 4], [2, 2, 2], [3, 4, 2]];;
deg := 27;;
outs := [PermList([1,2,3]),PermList([2,1,3]),PermList([1,2,3]),PermList([1,2,3])];;
gs := List([1..4], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,3)));;
gens := List(gs, g -> ActivityPerm(g,3));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\trandom\tauto_14715\t6\n");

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

trans := [[3, 1], [2, 3], [3, 3]];;
deg := 64;;
outs := [PermList([1,2]),PermList([1,2]),PermList([2,1])];;
gs := List([1..3], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,6)));;
gens := List(gs, g -> ActivityPerm(g,6));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\trandom\tauto_4820\t4\n");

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

trans := [[2, 2, 2], [1, 2, 1]];;
deg := 81;;
outs := [PermList([1,3,2]),PermList([1,2,3])];;
gs := List([1..2], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,4)));;
gens := List(gs, g -> ActivityPerm(g,4));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

Print("TASK\trandom\tauto_3943\t4\n");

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

trans := [[5, 1], [3, 3], [3, 2], [4, 2], [1, 5]];;
deg := 16;;
outs := [PermList([1,2]),PermList([2,1]),PermList([1,2]),PermList([1,2]),PermList([1,2])];;
gs := List([1..5], i -> MealyElement(trans,outs,i));;
P := Group(List(gs, g -> ActivityPerm(g,4)));;
gens := List(gs, g -> ActivityPerm(g,4));;


for i in [1..Length(gens)] do
  Print("GEN\t",i,"\t",
        JoinL(List(ListPerm(gens[i],deg),String),","),"\n");
od;
Print("META\t",Size(P),"\t",deg,"\n");

QUIT;
