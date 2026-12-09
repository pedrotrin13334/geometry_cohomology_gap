# Dimension-3 central module lift of the order-243 tower group.
# The score counts the lift cost from the translation spans on each
# centralizer, then samples cocycles and verifies the best by building
# the extension.

SetPrintFormattingStatus("*stdout*", false);;
LoadPackage("geometry_cohomology_gap");;
LoadPackage("fr");;
p := 3;;
d := 3;;

WordOf := function(a)
  local w, i;
  w := [];
  for i in [1..Length(a)] do
    if a[i] <> 0 then Add(w, i); Add(w, a[i]); fi;
  od;
  return w;
end;;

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

RankOf := function(vecs)
  local M, r, v, i, j, piv, f, tmp;
  M := List(vecs, ShallowCopy);
  r := 0;
  for j in [1..d] do
    piv := 0;
    for i in [r+1..Length(M)] do
      if M[i][j] <> Zero(GF(p)) then piv := i; break; fi;
    od;
    if piv = 0 then continue; fi;
    r := r + 1;
    tmp := M[r]; M[r] := M[piv]; M[piv] := tmp;
    f := M[r][j]^-1;
    M[r] := List(M[r], x -> x*f);
    for i in [1..Length(M)] do
      if i <> r and M[i][j] <> Zero(GF(p)) then
        f := M[i][j];
        M[i] := List([1..d], k -> M[i][k] - f*M[r][k]);
      fi;
    od;
  od;
  return r;
end;;

# build Q = order 243 (GS3 level 2 then code 3)
m := FRMachine(["a","b"], [ [ [], [], [] ], [ [1], [1], [2] ] ], [ (1,2,3), () ]);;
G := SCGroup(m);;
Q := Image(IsomorphismPcGroup(PcGroup(G,2)));;
Mod1 := GModuleByMats(List(Pcgs(Q), x -> IdentityMat(1, GF(p))), GF(p));;
cs1 := TwoCocycles(Q, Mod1);; cc1 := TwoCohomology(Q, Mod1);;
imgs1 := List(cs1, x -> Image(cc1.cohom, x));;
Bo1 := Basis(VectorSpace(GF(p), imgs1));; idx1 := List(Bo1, b -> Position(imgs1, b));;
c1 := cs1[idx1[2]];;  # code 3 = coeffs [0,1,0]
Q := Extension(Q, Mod1, c1);;
Print("Q order ", Size(Q), " k ", NrConjugacyClasses(Q), " rank ", Length(MinimalGeneratingSet(Q)), "\n");

P := Pcgs(Q);; n := Length(P);;
qcls := ConjugacyClasses(Q);; kQ := Length(qcls);;
reps := List(qcls, Representative);;
aexp := List(reps, q -> ExponentsOfPcElement(P, q));;
cgens := List(reps, q -> List(GeneratorsOfGroup(Centralizer(Q, q)),
                               r -> ExponentsOfPcElement(P, r)));;
Mod := GModuleByMats(List(P, x -> IdentityMat(d, GF(p))), GF(p));;
C := CollectorSQ(Q, Mod, false);;
cs := TwoCocycles(Q, Mod);; cc := TwoCohomology(Q, Mod);;
imgs := List(cs, x -> Image(cc.cohom, x));;
Bo := Basis(VectorSpace(GF(p), imgs));; D := Length(Bo);;
idx := List(Bo, b -> Position(imgs, b));;
Print("D ", D, " samples will be random\n");

# precompute for each class and centralizer generator a D-list of module vectors
wdata := [];;
for t in [1..kQ] do
  list := [];
  for de in cgens[t] do
    t1 := CollectedWordSQ(C, WordOf(aexp[t]), WordOf(de)).tail;;
    t2 := CollectedWordSQ(C, WordOf(de), WordOf(aexp[t])).tail;;
    v := [];
    for j in [1..D] do
      Add(v, AlphaVec(cs[idx[j]], t1) - AlphaVec(cs[idx[j]], t2));
    od;
    Add(list, v);
  od;
  Add(wdata, list);
od;

Score := function(coeffs)
  local total, t, w, vecs, r, val, j, k;
  total := p^d;  # identity class
  for t in [1..kQ] do
    if reps[t] <> One(Q) then
      vecs := [];
      for w in wdata[t] do
        val := List([1..d], k -> Zero(GF(p)));
        for j in [1..D] do
          for k in [1..d] do
            val[k] := val[k] + coeffs[j]*w[j][k];
          od;
        od;
        Add(vecs, val);
      od;
      r := RankOf(vecs);
      total := total + p^(d-r);
    fi;
  od;
  return total;
end;;

# deterministic pseudo-random sampling
seed := 123456789;;
nextrand := function()
  seed := (1103515245*seed + 12345) mod 2147483648;
  return seed;
end;;
best := fail; bestscore := -1; bestcoeffs := [];;
t0 := Runtime();;
for trial in [1..4000] do
  coeffs := List([1..D], j -> nextrand() mod p);
  if ForAll(coeffs, x -> x = 0) then coeffs[1] := 1; fi;
  sc := Score(coeffs);
  if bestscore = -1 or sc < bestscore then
    bestscore := sc; bestcoeffs := ShallowCopy(coeffs);
  fi;
od;
Print("sampling ms ", Runtime()-t0, " best score ", bestscore,
      " coeffs ", bestcoeffs, "\n");

# coordinate descent
improved := true;;
while improved do
  improved := false;
  for j in [1..D] do
    for val in [0..p-1] do
      if val <> bestcoeffs[j] then
        trial := ShallowCopy(bestcoeffs); trial[j] := val;
        sc := Score(trial);
        if sc < bestscore then
          bestscore := sc; bestcoeffs := trial; improved := true;
        fi;
      fi;
    od;
  od;
od;
Print("after descent score ", bestscore, " coeffs ", bestcoeffs, "\n");

# build and verify
c := 0*cs[1];;
for j in [1..D] do c := c + (bestcoeffs[j]*One(GF(p)))*cs[idx[j]]; od;
ext := Extension(Q, Mod, c);;
N := ModuleOfExtension(ext);;
lp := ConjugacyLiftProfile(ext, N);;
Print("actual k ", lp.classCount, " predicted ", bestscore,
      " match ", lp.classCount = bestscore, "\n");
Print("child order ", Size(ext), " rank ", Length(MinimalGeneratingSet(ext)), "\n");
Print("lift counts ", Collected(lp.liftCounts), "\n");
QUIT;
