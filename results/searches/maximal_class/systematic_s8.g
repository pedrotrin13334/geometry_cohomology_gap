# Systematic capability scan of the level-9 children of the p = 5
# mainline group S_8.
#
# S_7 is SmallGroup(5^7,1287). The mainline cocycle in the H^2 basis
# (positions 1,3,4,7,9 of the cocycle space) is (2,0,0,0,1). It gives
# S_8 with k = 15649 and abundance 162.
#
# S_8 has a five-dimensional cohomology space with basis positions
# 1,3,4,7,11. This script enumerates all 5^5 = 3125 cohomology classes
# in a shard, keeps the class-8 extensions, and tests whether each has a
# class-9 extension. Set shard and shards at the top.

shard := 0;
shards := 8;

P7 := Image(IsomorphismPcGroup(SmallGroup(5^7, 1287)));
mats7 := List(Pcgs(P7), x -> IdentityMat(1, GF(5)));
Mod7 := GModuleByMats(mats7, GF(5));
cs7 := TwoCocycles(P7, Mod7);
idx7 := [1,3,4,7,9];
coeffs7 := [2,0,0,0,1];
c7 := 0 * cs7[1];
for j in [1..5] do
  c7 := c7 + (coeffs7[j] * One(GF(5))) * cs7[idx7[j]];
od;
H := Extension(P7, Mod7, c7);
mats8 := List(Pcgs(H), x -> IdentityMat(1, GF(5)));
Mod8 := GModuleByMats(mats8, GF(5));
cs8 := TwoCocycles(H, Mod8);
idx8 := [1,3,4,7,11];

found := false;
count := 0;
for code in [0..3124] do
  if code mod shards = shard then
    n := code;
    coeffs := [];
    for j in [1..5] do
      Add(coeffs, n mod 5);
      n := QuoInt(n, 5);
    od;
    c := 0 * cs8[1];
    for j in [1..5] do
      c := c + (coeffs[j] * One(GF(5))) * cs8[idx8[j]];
    od;
    K := Extension(H, Mod8, c);
    if NilpotencyClassOfGroup(K) = 8 then
      count := count + 1;
      kK := NrConjugacyClasses(K);
      mats9 := List(Pcgs(K), x -> IdentityMat(1, GF(5)));
      Mod9 := GModuleByMats(mats9, GF(5));
      cs9 := TwoCocycles(K, Mod9);
      cap := false;
      if Length(cs9) > 0 then
        for u in [1..2] do
          coeffs9 := List([1..Length(cs9)], j -> Random([0,1,2,3,4]));
          if ForAll(coeffs9, x -> x = 0) then coeffs9[1] := 1; fi;
          d := 0 * cs9[1];
          for j in [1..Length(cs9)] do
            d := d + (coeffs9[j] * One(GF(5))) * cs9[j];
          od;
          L := Extension(K, Mod9, d);
          if NilpotencyClassOfGroup(L) = 9 then
            cap := true;
            Print("CAPABLE shard=", shard, " code=", code,
                  " coeffs=", coeffs, " childk=", kK,
                  " level10k=", NrConjugacyClasses(L), "\n");
            found := true;
            break;
          fi;
        od;
      fi;
      if cap then break; fi;
    fi;
  fi;
od;
Print("s8 shard ", shard, " class8 tested ", count, " found ", found, "\n");
QUIT;
