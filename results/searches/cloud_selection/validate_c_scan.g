SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("geometry_cohomology_gap");;
p := 3;;
AlphaVal := function(c, t)
  local s, i;
  s := Zero(GF(p));
  for i in [1..Length(t)] do
    if IsBound(t[i]) then s := s + c[i] * t[i][1][1]; fi;
  od;
  return s;
end;;
WordOf := function(a)
  local w, i;
  w := [];
  for i in [1..Length(a)] do
    if a[i] <> 0 then Add(w, i); Add(w, a[i]); fi;
  od;
  return w;
end;;
Setup := function(Q)
  local P, Mod, cs, cc, imgs, Bo, D, idx;
  P := Pcgs(Q);
  Mod := GModuleByMats(List(P, x -> IdentityMat(1, GF(p))), GF(p));
  cs := TwoCocycles(Q, Mod); cc := TwoCohomology(Q, Mod);
  imgs := List(cs, x -> Image(cc.cohom, x));
  Bo := Basis(VectorSpace(GF(p), imgs)); D := Length(Bo);
  idx := List(Bo, b -> Position(imgs, b));
  return rec(P := P, Mod := Mod, cs := cs, cc := cc, D := D, idx := idx);
end;;
ApplyCode := function(Q, S, code)
  local nn, coeffs, c, j;
  nn := code; coeffs := [];
  for j in [1..S.D] do Add(coeffs, nn mod p); nn := QuoInt(nn,p); od;
  c := 0*S.cs[1];
  for j in [1..S.D] do c := c + (coeffs[j]*One(GF(p)))*S.cs[S.idx[j]]; od;
  return Extension(Q, S.Mod, c);
end;;
Q := Image(IsomorphismPcGroup(SmallGroup(81,12)));;
for code in [270, 261] do
  S := Setup(Q); Q := ApplyCode(Q, S, code);
od;
Print("Q order ", Size(Q), " k ", NrConjugacyClasses(Q), "\n");
S := Setup(Q);; D := S.D;;
qcls := ConjugacyClasses(Q);; reps := List(qcls, Representative);;
aexp := List(reps, q -> ExponentsOfPcElement(S.P, q));;
cgens := List(reps, q -> List(GeneratorsOfGroup(Centralizer(Q,q)), r -> ExponentsOfPcElement(S.P,r)));;
C := CollectorSQ(Q, S.Mod, false);;
wdata := [];;
for t in [1..Length(qcls)] do
  list := [];
  for de in cgens[t] do
    t1 := CollectedWordSQ(C, WordOf(aexp[t]), WordOf(de)).tail;;
    t2 := CollectedWordSQ(C, WordOf(de), WordOf(aexp[t])).tail;;
    w := [];
    for j in [1..D] do Add(w, AlphaVal(S.cs[S.idx[j]], t1) - AlphaVal(S.cs[S.idx[j]], t2)); od;
    Add(list, w);
  od;
  Add(wdata, list);
od;
# build C input for nonidentity classes
str := Concatenation(String(p), " ", String(D), " ", String(Length(qcls)-1), "\n");;
K := 0;;
for t in [1..Length(qcls)] do
  if reps[t] <> One(Q) then
    K := K + 1;
    str := Concatenation(str, String(Length(wdata[t])), " ");
    for w in wdata[t] do
      for j in [1..D] do
        str := Concatenation(str, String(IntFFE(w[j])), " ");
      od;
    od;
    str := Concatenation(str, "\n");
  fi;
od;
FileString("/tmp/scan_in.txt", str);;
Exec("sh -c '/home/pedro/Documents/code/geometry_cohomology_gap/results/searches/cloud_selection/scan_splitting /tmp/scan_in.txt /tmp/scan_out.txt 0'");;
Print("C says: ", StringFile("/tmp/scan_out.txt"));
# GAP exhaustive check
bestS := -1;;
for code in [0..p^D-1] do
  nn := code; coeffs := [];
  for j in [1..D] do Add(coeffs, nn mod p); nn := QuoInt(nn,p); od;
  Sx := 0;
  t := 0;
  for u in [1..Length(qcls)] do
    if reps[u] <> One(Q) then
      t := t + 1;
      ok := true;
      for w in wdata[u] do
        val := Zero(GF(p));
        for j in [1..D] do val := val + coeffs[j]*w[j]; od;
        if val <> Zero(GF(p)) then ok := false; break; fi;
      od;
      if ok then Sx := Sx + 1; fi;
    fi;
  od;
  if bestS = -1 or Sx < bestS then bestS := Sx; fi;
od;
Print("GAP min S ", bestS, " (D=", D, ", K=", K, ")\n");
QUIT;
