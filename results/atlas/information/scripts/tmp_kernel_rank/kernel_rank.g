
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
DoKernel := function(name, level, gs)
  local gl, gl1, P, P1, pi, N, ab, d;
  gl := List(gs, g -> ActivityPerm(g,level));;
  gl1 := List(gs, g -> ActivityPerm(g,level-1));;
  P := Group(gl);; P1 := Group(gl1);;
  pi := GroupHomomorphismByImagesNC(P,P1,gl,gl1);;
  N := Kernel(pi);;
  ab := AbelianInvariants(N);;
  d := Length(MinimalGeneratingSet(N));;
  Print("KR\t",name,"\t",level,"\t",Size(P1),"\t",Size(P),"\t",
        Size(N),"\t",d,"\t",JoinL(List(ab,String),","),"\n");
end;;

trans := [[2, 2, 1], [1, 2, 1]];; outs := [PermList([1,3,2]),PermList([2,3,1])];;
gs := List([1..2], i -> MealyElement(trans,outs,i));;
DoKernel("auto_025434", 2, gs);;
DoKernel("auto_025434", 3, gs);;
trans := [[1, 2, 2], [1, 2, 2]];; outs := [PermList([3,1,2]),PermList([2,1,3])];;
gs := List([1..2], i -> MealyElement(trans,outs,i));;
DoKernel("auto_011953", 2, gs);;
DoKernel("auto_011953", 3, gs);;
trans := [[3, 1, 3], [3, 1, 3], [3, 1, 3]];; outs := [PermList([1,3,2]),PermList([3,1,2]),PermList([3,1,2])];;
gs := List([1..3], i -> MealyElement(trans,outs,i));;
DoKernel("auto_015357", 2, gs);;
DoKernel("auto_015357", 3, gs);;
trans := [[4, 4, 1], [4, 4, 4], [1, 3, 1], [1, 2, 2]];; outs := [PermList([2,3,1]),PermList([1,3,2]),PermList([3,2,1]),PermList([1,3,2])];;
gs := List([1..4], i -> MealyElement(trans,outs,i));;
DoKernel("auto_002498", 2, gs);;
DoKernel("auto_002498", 3, gs);;
DoKernel("auto_002498", 4, gs);;
trans := [[4, 5, 5], [3, 4, 4], [5, 3, 3], [2, 2, 2], [1, 1, 1]];; outs := [PermList([2,3,1]),PermList([3,1,2]),PermList([2,1,3]),PermList([3,1,2]),PermList([2,3,1])];;
gs := List([1..5], i -> MealyElement(trans,outs,i));;
DoKernel("auto_039152", 2, gs);;
DoKernel("auto_039152", 3, gs);;
trans := [[1, 5, 5], [2, 2, 3], [4, 3, 3], [1, 3, 4], [5, 3, 5]];; outs := [PermList([2,1,3]),PermList([3,2,1]),PermList([3,1,2]),PermList([2,1,3]),PermList([3,1,2])];;
gs := List([1..5], i -> MealyElement(trans,outs,i));;
DoKernel("auto_022118", 2, gs);;
DoKernel("auto_022118", 3, gs);;
trans := [[1, 3, 2], [3, 1, 1], [3, 2, 1]];; outs := [PermList([3,1,2]),PermList([2,1,3]),PermList([3,2,1])];;
gs := List([1..3], i -> MealyElement(trans,outs,i));;
DoKernel("auto_001223", 2, gs);;
DoKernel("auto_001223", 3, gs);;
trans := [[2, 1, 4], [3, 2, 2], [1, 3, 3], [4, 4, 1]];; outs := [PermList([1,3,2]),PermList([1,3,2]),PermList([1,2,3]),PermList([2,1,3])];;
gs := List([1..4], i -> MealyElement(trans,outs,i));;
DoKernel("auto_047678", 2, gs);;
DoKernel("auto_047678", 3, gs);;
QUIT;
