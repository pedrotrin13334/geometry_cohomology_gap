# Low-abundance path past Poland's threshold for p = 5.
# Starts from SmallGroup(5^7, 1287) (k = 3149), samples its cocycle
# space for maximal class descendants, finds a descendant with k = 3169
# (abundance 32), and tests the basis cocycles of that descendant.

Reset(GlobalMersenneTwister, 20261209);
P7 := Image(IsomorphismPcGroup(SmallGroup(5^7, 1287)));
mats7 := List(Pcgs(P7), x -> IdentityMat(1, GF(5)));
Mod7 := GModuleByMats(mats7, GF(5));
cs7 := TwoCocycles(P7, Mod7);
Print("level 7 k=", NrConjugacyClasses(P7),
      " cocycle basis ", Length(cs7), "\n");
found := fail;
for t in [1..80] do
  coeffs := List([1..Length(cs7)], i -> Random([0,1,2,3,4]));
  if ForAll(coeffs, x -> x = 0) then coeffs[1] := 1; fi;
  c := 0 * cs7[1];
  for i in [1..Length(cs7)] do
    c := c + (coeffs[i] * One(GF(5))) * cs7[i];
  od;
  H := Extension(P7, Mod7, c);
  if NilpotencyClassOfGroup(H) = 7 and NrConjugacyClasses(H) = 3169 then
    found := rec(G := H, coeffs := coeffs);
    Print("level 8 k=3169 found at t=", t, " coeffs=", coeffs, "\n");
    break;
  fi;
od;
if found = fail then
  Print("level 8 k=3169 group not found\n");
else
  P8 := found.G;
  mats8 := List(Pcgs(P8), x -> IdentityMat(1, GF(5)));
  Mod8 := GModuleByMats(mats8, GF(5));
  cs8 := TwoCocycles(P8, Mod8);
  Print("level 8 cocycle basis ", Length(cs8), "\n");
  for i in [1..Length(cs8)] do
    K := Extension(P8, Mod8, cs8[i]);
    Print("basis ", i, " class ", NilpotencyClassOfGroup(K));
    if NilpotencyClassOfGroup(K) = 8 then
      Print(" k=", NrConjugacyClasses(K));
    fi;
    Print("\n");
  od;
fi;
QUIT;
