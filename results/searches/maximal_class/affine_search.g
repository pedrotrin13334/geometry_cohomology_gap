# Affine extensions of UT_3(F_p) by its natural module F_p^3.
# Searches all groups of order p^6 for a normal elementary abelian
# subgroup N of order p^3 with G/N = UT_3 and C_G(N) = N (faithful
# natural action), then prints the class numbers.

for p in [2,3] do
  q := p^6;
  U3 := Image(IsomorphismPcGroup(SylowSubgroup(GL(3,p), p)));
  idU3 := IdGroup(U3);
  Print("p=", p, " UT3 id=", idU3,
        " k=", NrConjugacyClasses(U3), "\n");
  all := AllSmallGroups(q);
  Print("  total groups ", Length(all), "\n");
  hits := [];
  for G in all do
    ns := Filtered(NormalSubgroups(G),
                   N -> Size(N) = p^3 and AbelianInvariants(N) = [p,p,p]);
    for N in ns do
      Q := Image(NaturalHomomorphismByNormalSubgroup(G, N));
      if IdGroup(Q) = idU3 and Size(Centralizer(G, N)) = Size(N) then
        Add(hits, rec(id := IdGroup(G), k := NrConjugacyClasses(G)));
        break;
      fi;
    od;
  od;
  Print("  extensions found ", Length(hits), "\n");
  if Length(hits) > 0 then
    Print("  min k=", Minimum(List(hits, h -> h.k)),
          " values=", Set(List(hits, h -> h.k)), "\n");
    for h in hits do
      Print("    id=", h.id, " k=", h.k, "\n");
    od;
  fi;
od;
QUIT;
