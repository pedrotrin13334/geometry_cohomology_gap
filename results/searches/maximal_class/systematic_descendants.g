# Systematic capability scan of all central extensions by C_p of a
# maximal class pc group, via a basis of H^2.
#
# Usage: set p, parent id, shard number and number of shards at the top.
# The script enumerates all p^d cohomology classes (d = dim H^2),
# constructs the corresponding extension, keeps the maximal class ones,
# and tests whether each has a class-(n+1) extension.

p := 5;
parentId := 1287;
shard := 0;
shards := 8;

P := Image(IsomorphismPcGroup(SmallGroup(p^7, parentId)));
mats := List(Pcgs(P), x -> IdentityMat(1, GF(p)));
Mod := GModuleByMats(mats, GF(p));
cs := TwoCocycles(P, Mod);
cc := TwoCohomology(P, Mod);
imgs := List(cs, c -> Image(cc.cohom, c));
B := Basis(VectorSpace(GF(p), imgs));
idx := List(B, b -> Position(imgs, b));
d := Length(idx);
Print("parent ", parentId, " cohomology dimension ", d,
      " basis positions ", idx, "\n");

total := p^d;
found := false;
count := 0;
for code in [0..total-1] do
  if code mod shards = shard then
    n := code;
    coeffs := [];
    for j in [1..d] do
      Add(coeffs, n mod p);
      n := QuoInt(n, p);
    od;
    c := 0 * cs[1];
    for j in [1..d] do c := c + (coeffs[j] * One(GF(p))) * cs[idx[j]]; od;
    H := Extension(P, Mod, c);
    if NilpotencyClassOfGroup(H) = 7 then
      count := count + 1;
      kH := NrConjugacyClasses(H);
      mats8 := List(Pcgs(H), x -> IdentityMat(1, GF(p)));
      Mod8 := GModuleByMats(mats8, GF(p));
      cs8 := TwoCocycles(H, Mod8);
      cap := false;
      if Length(cs8) > 0 then
        for u in [1..2] do
          coeffs8 := List([1..Length(cs8)], j -> Random([0,1,2,3,4]));
          if ForAll(coeffs8, x -> x = 0) then coeffs8[1] := 1; fi;
          dd := 0 * cs8[1];
          for j in [1..Length(cs8)] do
            dd := dd + (coeffs8[j] * One(GF(p))) * cs8[j];
          od;
          K := Extension(H, Mod8, dd);
          if NilpotencyClassOfGroup(K) = 8 then
            cap := true;
            Print("CAPABLE parent=", parentId, " shard=", shard,
                  " code=", code, " coeffs=", coeffs,
                  " childk=", kH, " level9k=", NrConjugacyClasses(K), "\n");
            found := true;
            break;
          fi;
        od;
      fi;
      if cap then break; fi;
    fi;
  fi;
od;
Print("parent ", parentId, " shard ", shard, " class7 tested ", count,
      " found ", found, "\n");
QUIT;
