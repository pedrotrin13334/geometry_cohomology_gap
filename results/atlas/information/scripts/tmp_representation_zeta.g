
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
DoP := function(name, source, level, P)
    local irr, degs;
    irr := Irr(P);;
    degs := List(irr, DegreeOfCharacter);;
    Print("DEGS\t",name,"\t",source,"\t",level,"\t",Size(P),"\t",
          Length(irr),"\t",JoinL(List(degs,String),","),"\n");
end;;

e := EpimorphismPermGroup(GrigorchukGroup,1);; P := Image(e);; DoP("grigorchuk","named",1,P);;
e := EpimorphismPermGroup(GrigorchukGroup,2);; P := Image(e);; DoP("grigorchuk","named",2,P);;
e := EpimorphismPermGroup(GrigorchukGroup,3);; P := Image(e);; DoP("grigorchuk","named",3,P);;
e := EpimorphismPermGroup(GrigorchukGroup,4);; P := Image(e);; DoP("grigorchuk","named",4,P);;
e := EpimorphismPermGroup(BasilicaGroup,1);; P := Image(e);; DoP("basilica","named",1,P);;
e := EpimorphismPermGroup(BasilicaGroup,2);; P := Image(e);; DoP("basilica","named",2,P);;
e := EpimorphismPermGroup(BasilicaGroup,3);; P := Image(e);; DoP("basilica","named",3,P);;
e := EpimorphismPermGroup(BasilicaGroup,4);; P := Image(e);; DoP("basilica","named",4,P);;
e := EpimorphismPermGroup(HanoiGroup(3),1);; P := Image(e);; DoP("hanoi3","named",1,P);;
e := EpimorphismPermGroup(HanoiGroup(3),2);; P := Image(e);; DoP("hanoi3","named",2,P);;
e := EpimorphismPermGroup(FabrykowskiGuptaGroups(3),1);; P := Image(e);; DoP("fg3","named",1,P);;
e := EpimorphismPermGroup(FabrykowskiGuptaGroups(3),2);; P := Image(e);; DoP("fg3","named",2,P);;
e := EpimorphismPermGroup(FabrykowskiGuptaGroups(3),3);; P := Image(e);; DoP("fg3","named",3,P);;
e := EpimorphismPermGroup(GuptaSidkiGroups(3),1);; P := Image(e);; DoP("gs3","named",1,P);;
e := EpimorphismPermGroup(GuptaSidkiGroups(3),2);; P := Image(e);; DoP("gs3","named",2,P);;
e := EpimorphismPermGroup(GuptaSidkiGroups(3),3);; P := Image(e);; DoP("gs3","named",3,P);;
trans := [[2, 2, 1], [1, 2, 1]];; outs := [PermList([1,3,2]),PermList([2,3,1])];;
P := Group(List([1..2], i -> ActivityPerm(MealyElement(trans,outs,i),2)));;
DoP("auto_025434","channel",2,P);;
trans := [[1, 2, 2], [1, 2, 2]];; outs := [PermList([3,1,2]),PermList([2,1,3])];;
P := Group(List([1..2], i -> ActivityPerm(MealyElement(trans,outs,i),2)));;
DoP("auto_011953","channel",2,P);;
trans := [[3, 1, 3], [3, 1, 3], [3, 1, 3]];; outs := [PermList([1,3,2]),PermList([3,1,2]),PermList([3,1,2])];;
P := Group(List([1..3], i -> ActivityPerm(MealyElement(trans,outs,i),2)));;
DoP("auto_015357","channel",2,P);;
trans := [[4, 4, 1], [4, 4, 4], [1, 3, 1], [1, 2, 2]];; outs := [PermList([2,3,1]),PermList([1,3,2]),PermList([3,2,1]),PermList([1,3,2])];;
P := Group(List([1..4], i -> ActivityPerm(MealyElement(trans,outs,i),2)));;
DoP("auto_002498","channel",2,P);;
trans := [[4, 5, 5], [3, 4, 4], [5, 3, 3], [2, 2, 2], [1, 1, 1]];; outs := [PermList([2,3,1]),PermList([3,1,2]),PermList([2,1,3]),PermList([3,1,2]),PermList([2,3,1])];;
P := Group(List([1..5], i -> ActivityPerm(MealyElement(trans,outs,i),2)));;
DoP("auto_039152","channel",2,P);;
trans := [[1, 5, 5], [2, 2, 3], [4, 3, 3], [1, 3, 4], [5, 3, 5]];; outs := [PermList([2,1,3]),PermList([3,2,1]),PermList([3,1,2]),PermList([2,1,3]),PermList([3,1,2])];;
P := Group(List([1..5], i -> ActivityPerm(MealyElement(trans,outs,i),2)));;
DoP("auto_022118","channel",2,P);;
trans := [[1, 3, 2], [3, 1, 1], [3, 2, 1]];; outs := [PermList([3,1,2]),PermList([2,1,3]),PermList([3,2,1])];;
P := Group(List([1..3], i -> ActivityPerm(MealyElement(trans,outs,i),2)));;
DoP("auto_001223","channel",2,P);;
trans := [[2, 1, 4], [3, 2, 2], [1, 3, 3], [4, 4, 1]];; outs := [PermList([1,3,2]),PermList([1,3,2]),PermList([1,2,3]),PermList([2,1,3])];;
P := Group(List([1..4], i -> ActivityPerm(MealyElement(trans,outs,i),2)));;
DoP("auto_047678","channel",2,P);;
QUIT;
