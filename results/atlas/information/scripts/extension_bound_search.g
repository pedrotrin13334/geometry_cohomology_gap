# Small-group search for the extension-class bound
#   k(E) >= k(Q) k(K) / |A|,
# where 1 -> K -> E -> Q -> 1 and A is the image of E in Aut(K).
#
# For every group of order at most 64 and every proper nontrivial normal
# subgroup K we record k(E), k(Q), k(K), |A|, whether the extension splits,
# and whether K is abelian.
#
# Output:
#   BND eid orderE orderK kE kQ kK A bound holds split abelian

LoadPackage("smallgrp");;
SizeScreen([4096, 1000]);;

TestOne := function(G, eid)
    local kE, K, Q, kQ, kK, hom, a, bound, ok, split, comps, ab;
    kE := NrConjugacyClasses(G);
    for K in NormalSubgroups(G) do
        if Size(K) = 1 or Size(K) = Size(G) then
            continue;
        fi;
        Q := FactorGroup(G, K);
        kQ := NrConjugacyClasses(Q);
        kK := NrConjugacyClasses(K);
        hom := ActionHomomorphism(G, Elements(K), OnPoints);
        a := Size(Image(hom));
        bound := kQ * kK / a;
        ok := kE * a >= kQ * kK;
        split := fail;
        if IsSolvableGroup(G) then
            comps := ComplementClassesRepresentatives(G, K);
            split := Length(comps) > 0;
        fi;
        ab := IsAbelian(K);
        Print("BND\t", eid, "\t", Size(G), "\t", Size(K), "\t", kE, "\t",
              kQ, "\t", kK, "\t", a, "\t", bound, "\t", ok, "\t", split,
              "\t", ab, "\n");
    od;
end;;

for n in [8, 10, 12, 14, 16, 18, 20, 21, 22, 24, 26, 27, 28, 30, 32,
          33, 34, 36, 38, 39, 40, 42, 44, 45, 46, 48, 49, 50, 51, 52,
          54, 55, 56, 57, 58, 60, 62, 63, 64] do
    for i in [1 .. NrSmallGroups(n)] do
        TestOne(SmallGroup(n, i), Concatenation(String(n), ",", String(i)));
    od;
od;;
QUIT;
