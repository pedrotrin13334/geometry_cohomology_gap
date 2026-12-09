LoadPackage("geometry_cohomology_gap");;
LoadPackage("fr");;
p := 3;;
d := 2;;
m := FRMachine(["a","b"], [ [ [], [], [] ], [ [1], [1], [2] ] ], [ (1,2,3), () ]);;
G := SCGroup(m);;
Q := Image(IsomorphismPcGroup(PcGroup(G,2)));;
Print("Q order ", Size(Q), " k ", NrConjugacyClasses(Q), "\n");
Mod := GModuleByMats(List(Pcgs(Q), x -> IdentityMat(d, GF(p))), GF(p));;
cs := TwoCocycles(Q, Mod);; cc := TwoCohomology(Q, Mod);;
imgs := List(cs, x -> Image(cc.cohom, x));;
Bo := Basis(VectorSpace(GF(p), imgs));; D := Length(Bo);;
idx := List(Bo, b -> Position(imgs, b));;
Print("D ", D, " candidates ", p^D - 1, "\n");
bestk := -1; best := [];; hist := [];;
t0 := Runtime();;
for code in [1..p^D-1] do
  nn := code; coeffs := [];
  for j in [1..D] do Add(coeffs, nn mod p); nn := QuoInt(nn,p); od;
  c := 0*cs[1];
  for j in [1..D] do c := c + (coeffs[j]*One(GF(p)))*cs[idx[j]]; od;
  ext := Extension(Q, Mod, c);
  N := ModuleOfExtension(ext);
  lp := ConjugacyLiftProfile(ext, N);
  k := lp.classCount;
  Add(hist, k);
  if bestk = -1 or k < bestk then
    bestk := k; best := [[code, coeffs, k]];
  elif k = bestk then
    Add(best, [code, coeffs, k]);
  fi;
od;
Print("scan ms ", Runtime()-t0, "\n");
Print("k distribution ", Collected(hist), "\n");
Print("min k ", bestk, " minimizers ", Length(best), "\n");
Print("first minimizers ", best[1], " ... ", best[Minimum(3,Length(best))], "\n");
# build first minimizer and inspect cloud
code := best[1][1]; coeffs := best[1][2];;
c := 0*cs[1];;
for j in [1..D] do c := c + (coeffs[j]*One(GF(p)))*cs[idx[j]]; od;
ext := Extension(Q, Mod, c);;
N := ModuleOfExtension(ext);;
Print("best id? order ", Size(ext), " k ", NrConjugacyClasses(ext), " rank ", Length(MinimalGeneratingSet(ext)), "\n");
Print("cloud ", CentralizerSpectrum(ext).spectrum, "\n");
QUIT;
