LoadPackage("geometry_cohomology_gap");;
LoadPackage("fr");;
p := 3;;
m := FRMachine(["a","b"], [ [ [], [], [] ], [ [1], [1], [2] ] ], [ (1,2,3), () ]);;
G := SCGroup(m);;
Q := Image(IsomorphismPcGroup(PcGroup(G,2)));;
P := Pcgs(Q);; n := Length(P);;
qcls := ConjugacyClasses(Q);; kQ := Length(qcls);;
reps := List(qcls, Representative);;
aexp := List(reps, q -> ExponentsOfPcElement(P,q));;
cgens := List(reps, q -> List(GeneratorsOfGroup(Centralizer(Q,q)), r -> ExponentsOfPcElement(P,r)));;
Mod := GModuleByMats(List(P, x -> IdentityMat(1, GF(p))), GF(p));;
C := CollectorSQ(Q, Mod, false);;
cs := TwoCocycles(Q, Mod);; cc := TwoCohomology(Q, Mod);;
imgs := List(cs, x -> Image(cc.cohom, x));;
B := Basis(VectorSpace(GF(p), imgs));; D := Length(B);;
idx := List(B, b -> Position(imgs, b));;
d := 1;;

WordOf := function(a)
  local w, i;
  w := [];
  for i in [1..Length(a)] do
    if a[i] <> 0 then Add(w, i); Add(w, a[i]); fi;
  od;
  return w;
end;;
TailOf := function(aq, ar)
  return CollectedWordSQ(C, WordOf(aq), WordOf(ar)).tail;
end;;
# vector of length d: alpha_j = sum_{i,k} c[(i-1)d+k] * tail[i][j][k]
AlphaVec := function(c, t)
  local av, j, i, k;
  av := List([1..d], j -> Zero(GF(p)));
  for i in [1..Length(t)] do
    if IsBound(t[i]) then
      for j in [1..d] do
        for k in [1..d] do
          av[j] := av[j] + c[(i-1)*d+k] * t[i][j][k];
        od;
      od;
    fi;
  od;
  return av;
end;;

wdata := [];;
for t in [1..kQ] do
  q := reps[t];
  add := [];
  for de in cgens[t] do
    t1 := TailOf(aexp[t], de);
    t2 := TailOf(de, aexp[t]);
    w := [];
    for j in [1..D] do
      Add(w, AlphaVec(cs[idx[j]], t1) - AlphaVec(cs[idx[j]], t2));
    od;
    Add(add, w);
  od;
  Add(wdata, add);
od;

SOf := function(coeffs)
  local S, t, add, w, ok, j, k, val;
  S := 0;
  for t in [1..kQ] do
    if reps[t] <> One(Q) then
      ok := false;
      for w in wdata[t] do
        for k in [1..d] do
          val := Zero(GF(p));
          for j in [1..D] do val := val + coeffs[j]*w[j][k]; od;
          if val <> Zero(GF(p)) then ok := true; break; fi;
        od;
        if ok then break; fi;
      od;
      if not ok then S := S + 1; fi;
    fi;
  od;
  return S;
end;;

for code in [1..p^D-1] do
  nn := code; coeffs := [];
  for j in [1..D] do Add(coeffs, nn mod p); nn := QuoInt(nn,p); od;
  c := 0*cs[1];
  for j in [1..D] do c := c + (coeffs[j]*One(GF(p)))*cs[idx[j]]; od;
  ext := Extension(Q, Mod, c);
  N := ModuleOfExtension(ext);
  lp := ConjugacyLiftProfile(ext, N);
  S := SOf(coeffs);
  Print("code ", code, " coeffs ", coeffs, " actual ", lp.classCount,
        " S ", S, " predicted ", kQ+(p-1)*(1+S),
        " match ", lp.classCount = kQ+(p-1)*(1+S), "\n");
od;
QUIT;
