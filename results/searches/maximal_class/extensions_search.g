# Coclass tree generation with GAP's Extensions function.
# For a maximal class group P of order p^n, the maximal class
# descendants of order p^(n+1) are the extensions of P by the trivial
# one-dimensional module over GF(p) whose nilpotency class is n.

# p = 3: scan all maximal class groups of order 3^7 and collect the
# level-8 descendants.
p := 3; lev := 7;
allk := [];
for i in [386..391] do
  P := Image(IsomorphismPcGroup(SmallGroup(3^7, i)));
  mats := List(Pcgs(P), x -> IdentityMat(1, GF(p)));
  Mod := GModuleByMats(mats, GF(p));
  exts := Extensions(P, Mod);
  mcs := Filtered(exts, H -> NilpotencyClassOfGroup(H) = lev);
  kk := Set(List(mcs, H -> NrConjugacyClasses(H)));
  Print("id=", i, " k=", NrConjugacyClasses(P),
        " mc=", Length(mcs), " mck=", kk, "\n");
  Append(allk, kk);
od;
Print("global n=8 k values ", Set(allk), "\n");

# The k=305 branch is terminal at level 9.
P := Image(IsomorphismPcGroup(SmallGroup(3^7, 386)));
mats := List(Pcgs(P), x -> IdentityMat(1, GF(3)));
Mod := GModuleByMats(mats, GF(3));
exts := Extensions(P, Mod);
mcs := Filtered(exts, H -> NilpotencyClassOfGroup(H) = 7
                          and NrConjugacyClasses(H) = 305);
Print("k=305 groups at level 8: ", Length(mcs), "\n");
if Length(mcs) > 0 then
  H := mcs[1];
  mats2 := List(Pcgs(H), x -> IdentityMat(1, GF(3)));
  Mod2 := GModuleByMats(mats2, GF(3));
  exts2 := Extensions(H, Mod2);
  mcs2 := Filtered(exts2, K -> NilpotencyClassOfGroup(K) = 8);
  Print("level-9 maximal class descendants of a k=305 group: ",
        Length(mcs2), "\n");
fi;
QUIT;
