# Class numbers of unitriangular groups and congruence subgroups.

# Unitriangular groups UT_n(F_p): the Sylow p-subgroup of GL(n,p).
for p in [2,3] do
  for n in [3..7] do
    if p^n <= 3^6 or p = 2 then
      G := SylowSubgroup(GL(n,p), p);
      P := Image(IsomorphismPcGroup(G));
      Print("p=", p, " n=", n, " order=", Size(P));
      if Size(P) <= 3000000 then
        Print(" classes=", NrConjugacyClasses(P));
      fi;
      Print("\n");
    fi;
  od;
od;

# Sylow p-subgroups of SL_2(Z/p^n). The p-part of the order is
# p^(3n-2).
for p in [3,5] do
  for n in [2..4] do
    if p^(3*n-2) <= 100000 then
      R := Integers mod p^n;
      G := SL(2, R);
      P := SylowSubgroup(G, p);
      PC := Image(IsomorphismPcGroup(P));
      Print("SL2 p=", p, " n=", n, " order=", Size(PC),
            " classes=", NrConjugacyClasses(PC), "\n");
    fi;
  od;
od;

# Sylow p-subgroups of SL_3(Z/p^n).
for p in [2,3] do
  for n in [2,3] do
    if p^(8*(n-1)+3) <= 600000 then
      R := Integers mod p^n;
      G := SL(3, R);
      P := SylowSubgroup(G, p);
      PC := Image(IsomorphismPcGroup(P));
      Print("SL3 p=", p, " n=", n, " order=", Size(PC),
            " classes=", NrConjugacyClasses(PC), "\n");
    fi;
  od;
od;
QUIT;
