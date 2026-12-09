LoadPackage("geometry_cohomology_gap");;
LoadPackage("fr");;
p := 3;;
WordOf := function(a)
  local w, i;
  w := [];
  for i in [1..Length(a)] do
    if a[i] <> 0 then Add(w, i); Add(w, a[i]); fi;
  od;
  return w;
end;;
AlphaVal := function(c, t)
  local s, i;
  s := Zero(GF(p));
  for i in [1..Length(t)] do
    if IsBound(t[i]) then s := s + c[i] * t[i][1][1]; fi;
  od;
  return s;
end;;
# replay chain: GS3 level2 then codes at s=4..8
m := FRMachine(["a","b"], [ [ [], [], [] ], [ [1], [1], [2] ] ], [ (1,2,3), () ]);;
G := SCGroup(m);;
Q := Image(IsomorphismPcGroup(PcGroup(G,2)));;
codes := [3,3,30,27,3];;
for code in codes do
  P := Pcgs(Q);;
  Mod := GModuleByMats(List(P, x -> IdentityMat(1, GF(p))), GF(p));;
  cs := TwoCocycles(Q, Mod);; cc := TwoCohomology(Q, Mod);;
  imgs := List(cs, x -> Image(cc.cohom, x));;
  Bo := Basis(VectorSpace(GF(p), imgs));; D := Length(Bo);;
  idx := List(Bo, b -> Position(imgs, b));;
  nn := code; coeffs := [];
  for j in [1..D] do Add(coeffs, nn mod p); nn := QuoInt(nn,p); od;
  c := 0*cs[1];
  for j in [1..D] do c := c + (coeffs[j]*One(GF(p)))*cs[idx[j]]; od;
  Q := Extension(Q, Mod, c);
od;
Print("Q order ", Size(Q), " k ", NrConjugacyClasses(Q), " rank ", Length(MinimalGeneratingSet(Q)), "\n");
P := Pcgs(Q);;
Mod := GModuleByMats(List(P, x -> IdentityMat(1, GF(p))), GF(p));;
C := CollectorSQ(Q, Mod, false);;
cs := TwoCocycles(Q, Mod);; cc := TwoCohomology(Q, Mod);;
imgs := List(cs, x -> Image(cc.cohom, x));;
Bo := Basis(VectorSpace(GF(p), imgs));; D := Length(Bo);;
idx := List(Bo, b -> Position(imgs, b));;
Print("D ", D, " cands ", p^D-1, "\n");
Om := Omega(Q, p);;
og := GeneratorsOfGroup(Om);;
Print("Omega order ", Size(Om), " gens ", Length(og), "\n");
# precompute p-power tails
ptails := [];;
for g in og do
  w := WordOf(ExponentsOfPcElement(P, g));
  r := CollectedWordSQ(C, w, w);;
  r := CollectedWordSQ(C, r, w);;
  Add(ptails, r.tail);
od;
for code in [0..p^D-1] do
  nn := code; coeffs := [];
  for j in [1..D] do Add(coeffs, nn mod p); nn := QuoInt(nn,p); od;
  c := 0*cs[1];
  for j in [1..D] do c := c + (coeffs[j]*One(GF(p)))*cs[idx[j]]; od;
  ok := false;
  for t in ptails do
    v := Zero(GF(p));
    for j in [1..D] do v := v + coeffs[j]*AlphaVal(cs[idx[j]], t); od;
    if v <> Zero(GF(p)) then ok := true; break; fi;
  od;
  ext := Extension(Q, Mod, c);
  rk := Length(MinimalGeneratingSet(ext));
  Print("code ", code, " frattiniOK ", ok, " actualrank ", rk,
        " matchNoNewGen ", (rk = Length(MinimalGeneratingSet(Q))) = ok, "\n");
od;
QUIT;
