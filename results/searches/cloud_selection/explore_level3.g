# One-step lookahead at the order-729 branch point of the cloud tower.
# Replays the greedy tower to the order-729 group, then evaluates every
# minimising extension (order 2187) by its own H2 dimension, forced
# classes, and generator rank.

LoadPackage("geometry_cohomology_gap");;
LoadPackage("fr");;
p := 3;;

ForcedCount := function(Q)
  local n, cl, q, C;
  n := 0;
  for cl in ConjugacyClasses(Q) do
    q := Representative(cl);
    C := Centralizer(Q, q);
    if IsCyclic(C) and Size(Subgroup(Q, [q])) = Size(C) then
      n := n + 1;
    fi;
  od;
  return n;
end;;

H2Dim := function(Q)
  local Mod, cs, cc;
  Mod := GModuleByMats(List(Pcgs(Q), x -> IdentityMat(1, GF(p))), GF(p));
  cs := TwoCocycles(Q, Mod);
  cc := TwoCohomology(Q, Mod);
  if Length(cs) = 0 then return 0; fi;
  return Dimension(VectorSpace(GF(p), List(cs, c -> Image(cc.cohom, c))));
end;;

GenRank := function(Q)
  return Length(MinimalGeneratingSet(Q));
end;;

ApplyCode := function(Q, code, Mod, cs, cc, d, idx)
  local n, coeffs, c, j;
  n := code; coeffs := [];
  for j in [1..d] do Add(coeffs, n mod p); n := QuoInt(n,p); od;
  c := 0*cs[1];
  for j in [1..d] do c := c + (coeffs[j]*One(GF(p)))*cs[idx[j]]; od;
  return Extension(Q, Mod, c);
end;;

Setup := function(Q)
  local Mod, cs, cc, imgs, B, d, idx;
  Mod := GModuleByMats(List(Pcgs(Q), x -> IdentityMat(1, GF(p))), GF(p));
  cs := TwoCocycles(Q, Mod); cc := TwoCohomology(Q, Mod);
  imgs := List(cs, c -> Image(cc.cohom, c));
  B := Basis(VectorSpace(GF(p), imgs)); d := Length(B);
  idx := List(B, b -> Position(imgs, b));
  return rec(Mod := Mod, cs := cs, cc := cc, d := d, idx := idx);
end;;

m := FRMachine(["a","b"], [ [ [], [], [] ], [ [1], [1], [2] ] ], [ (1,2,3), () ]);;
G := SCGroup(m);;
Q := Image(IsomorphismPcGroup(PcGroup(G,2)));;
for code in [3, 3] do
  S := Setup(Q);
  Q := ApplyCode(Q, code, S.Mod, S.cs, S.cc, S.d, S.idx);
od;
Print("branch Q order ", Size(Q), " k ", NrConjugacyClasses(Q),
      " d ", GenRank(Q), " forced ", ForcedCount(Q), " H2 ", H2Dim(Q), "\n");
sQ := CentralizerSpectrum(Q);;
Print("cloud ", sQ.spectrum, "\n");

S := Setup(Q);;
Print("branch H2 dim ", S.d, " candidates ", p^S.d - 1, "\n");
t0 := Runtime();;
minK := -1; mins := [];;
for code in [1..p^S.d - 1] do
  ext := ApplyCode(Q, code, S.Mod, S.cs, S.cc, S.d, S.idx);
  N := ModuleOfExtension(ext);
  lp := ConjugacyLiftProfile(ext, N);
  if minK = -1 or lp.classCount < minK then
    minK := lp.classCount; mins := [code];
  elif lp.classCount = minK then
    Add(mins, code);
  fi;
od;
Print("scan ms ", Runtime()-t0, " min k ", minK, " minimizers ", Length(mins), "\n");

rows := [];;
for code in mins do
  ext := ApplyCode(Q, code, S.Mod, S.cs, S.cc, S.d, S.idx);
  h2 := H2Dim(ext);
  fc := ForcedCount(ext);
  rk := GenRank(ext);
  Add(rows, [code, h2, fc, rk]);
  Print("child code ", code, " H2 ", h2, " forced ", fc, " rank ", rk, "\n");
od;
Sort(rows, function(a,b)
  if a[2] <> b[2] then return a[2] > b[2]; fi;
  return a[3] < b[3];
end);
Print("TOP by H2 desc, forced asc:\n");
for r in rows{[1..Minimum(12, Length(rows))]} do Print(r, "\n"); od;
QUIT;
