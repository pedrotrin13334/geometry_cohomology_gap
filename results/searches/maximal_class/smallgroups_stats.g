# Maximal class tree statistics from the SmallGroups library.
# For each prime p and level n, filters the groups of maximal class of
# order p^n and prints their class numbers and the class number of the
# parent G/Z(G).

for p in [3,5,7] do
  for n in [3..7] do
    if p = 3 and n > 7 then continue; fi;
    if p = 5 and n > 7 then continue; fi;
    if p = 7 and n > 6 then continue; fi;
    q := p^n;
    if not SmallGroupsAvailable(q) then continue; fi;
    all := AllSmallGroups(q);
    mc := Filtered(all, G -> NilpotencyClassOfGroup(G) = n-1);
    Print("p=", p, " n=", n,
          " total=", Length(all),
          " maximalclass=", Length(mc), "\n");
    if Length(mc) > 0 then
      ks := List(mc, NrConjugacyClasses);
      Print("  min=", Minimum(ks), " values=", Set(ks), "\n");
      for i in [1..Length(mc)] do
        G := mc[i];
        Zent := Center(G);
        Q := Image(NaturalHomomorphismByNormalSubgroup(G, Zent));
        Print("    id=", IdGroup(G)[2],
              " k=", ks[i],
              " parentk=", NrConjugacyClasses(Q), "\n");
      od;
    fi;
  od;
od;
QUIT;
