# Route A34 light checks (degree <= 128, single-threaded)
MakeTriv := function(g0,g1,sz)
  local L,i;
  L:=[];
  for i in [1..sz] do Add(L, i^g0); od;
  for i in [1..sz] do Add(L, sz + (i^g1)); od;
  return PermList(L);
end;
MakeSwap := function(g0,g1,sz)
  local L,i;
  L:=[];
  for i in [1..sz] do Add(L, sz + (i^g0)); od;
  for i in [1..sz] do Add(L, i^g1); od;
  return PermList(L);
end;
BuildG := function(n,cand)
  local prev, a0,b0,c0,sz,a,b,c;
  if n=1 then
    if cand="b" then return [(), (1,2), (1,2)]; else return [(), (1,2), ()]; fi;
  fi;
  prev:=BuildG(n-1,cand); a0:=prev[1]; b0:=prev[2]; c0:=prev[3]; sz:=2^(n-1);
  if cand="b" then
    a:=MakeTriv(b0,a0,sz); b:=MakeSwap(c0,b0,sz); c:=MakeSwap(a0,a0,sz);
  else
    a:=MakeTriv(c0,b0,sz); b:=MakeSwap(b0,a0,sz); c:=MakeTriv(b0,a0,sz);
  fi;
  return [a,b,c];
end;
DerLogs := function(G)
  local logs,K;
  logs:=[LogInt(Size(G),2)]; K:=G;
  while Size(K)>1 do K:=DerivedSubgroup(K); Add(logs,LogInt(Size(K),2)); od;
  return logs;
end;
Section0Group := function(D, n)
  # D acts on depth n, lies in St(1); project onto branch 0 (half size 2^(n-1))
  local half,qgens,g,img;
  half:=2^(n-1); qgens:=[];
  for g in GeneratorsOfGroup(D) do
    img:=List([1..half], i -> i^g);
    if ForAny(img, x -> x>half) then Error("not in St(1)"); fi;
    Add(qgens, PermList(img));
  od;
  return Group(qgens);
end;
EvalWord := function(w, gens)
  local res,c,idx;
  res:=One(gens[1]);
  for c in w do
    if c='A' then res:=res*gens[1];
    elif c='B' then res:=res*gens[2];
    elif c='C' then res:=res*gens[3];
    elif c='a' then res:=res*gens[1]^-1;
    elif c='b' then res:=res*gens[2]^-1;
    elif c='c' then res:=res*gens[3]^-1;
    fi;
  od;
  return res;
end;
WordsFor := function(cand)
  if cand="b" then
    return ["bbAB","acBC","baAA","aaBA","baCA","caBA"];
  else
    return ["caBA","bbCB","cbCB","baBA","aaAB","bbBA"];
  fi;
end;
# M_n: root stabilizer R_n of Q_n (acting depth n-1), kernel of branch-0 section,
# image on branch-1.
ComputeRPi := function(Q, dep)
  local R, half, mgens, g, img, Qprev;
  R := Stabilizer(Q, 1);
  half := 2^(dep-1);
  if Size(R)=1 then return [R, Group(())]; fi;
  mgens := [];
  for g in GeneratorsOfGroup(R) do
    img := List([1..half], i -> i^g);
    if ForAny(img, x -> x>half) then Error("R not fixing branch0"); fi;
    Add(mgens, PermList(img));
  od;
  Qprev := Group(mgens);
  return [R, Qprev];
end;
ComputeM := function(Q, dep)
  local R, hom, ker, half, mgens, g, img, Qprev;
  R := Stabilizer(Q, 1);
  half := 2^(dep-1);
  if Size(R)=1 then return Group(()); fi;
  hom := ActionHomomorphism(R, [1..half], OnPoints);
  ker := Kernel(hom);
  if Size(ker)=1 then return Group(()); fi;
  mgens := [];
  for g in GeneratorsOfGroup(ker) do
    img := List([1..half], i -> (i+half)^g - half);
    Add(mgens, PermList(img));
  od;
  return Group(mgens);
end;
TestCand := function(cand)
  local n, gens, G, D, Q, Qw, qlogs, S, M, k, Gprev, Dprev, Sprev;
  Print("=== cand ", cand, " ===\n");
  # direct and word Q_n n=4..7, plus n=8 word only
  for n in [4..7] do
    gens:=BuildG(n,cand); G:=Group(gens); D:=DerivedSubgroup(G);
    Q:=Section0Group(D,n);
    gens:=BuildG(n-1,cand); Gprev:=Group(gens);
    Qw:=NormalClosure(Gprev, Subgroup(Gprev, List(WordsFor(cand), w -> EvalWord(w,gens))));
    Print("Q_",n," direct=",DerLogs(Q)," wordlog=",LogInt(Size(Qw),2)," eqsize=",Size(Q)=Size(Qw),"\n");
    if n<=6 then
      Print("  S_",n,"=",DerLogs(Section0Group(DerivedSubgroup(Q), n-1)),"\n");
    else
      Print("  S_",n,"=",DerLogs(Section0Group(DerivedSubgroup(Q), n-1)),"\n");
    fi;
    M:=ComputeM(Q,n-1);
    Print("  M_",n," logs=",DerLogs(M),"\n");
  od;
  # n=8 via words inside G_7 (degree 128)
  gens:=BuildG(7,cand); G:=Group(gens);
  Q:=NormalClosure(G, Subgroup(G, List(WordsFor(cand), w -> EvalWord(w,gens))));
  Print("Q_8 logs=",DerLogs(Q),"\n");
  S:=Section0Group(DerivedSubgroup(Q), 7);
  Print("S_8 logs=",DerLogs(S),"\n");
  M:=ComputeM(Q,7);
  Print("M_8 logs=",DerLogs(M),"\n");
  # containment comparisons for n=5..8: build G_{n-2}
  for n in [5..8] do
    gens:=BuildG(n-2,cand); Gprev:=Group(gens);
    Dprev:=DerivedSubgroup(Gprev);
    if n<=7 then
      gens:=BuildG(n,cand); D:=DerivedSubgroup(Group(gens)); Q:=Section0Group(D,n);
    else
      gens:=BuildG(7,cand); Q:=NormalClosure(Group(gens), Subgroup(Group(gens), List(WordsFor(cand), w -> EvalWord(w,BuildG(7,cand)))));
    fi;
    S:=Section0Group(DerivedSubgroup(Q), n-1);
    Print("n=",n," Slog=",LogInt(Size(S),2)," Dlog=",LogInt(Size(Dprev),2),
          " S<=D:",IsSubgroup(Dprev,S)," D<=S:",IsSubgroup(S,Dprev),
          " S'<=D':",IsSubgroup(DerivedSubgroup(Dprev),DerivedSubgroup(S)),
          " S contains D'':", IsSubgroup(S, DerivedSubgroup(DerivedSubgroup(Dprev))),"\n");
  od;
end;
TestCand("b");
TestCand("cc");
QUIT;
