# Finite-level transitivity checks for the branch-group ledger.
LoadPackage("FR");;
SizeScreen([4096, 1000]);;
DoFR := function(G, name, d, mmax)
  local n, p, orb;
  for n in [1..mmax] do
    p := Image(EpimorphismPermGroup(G, n));
    orb := Orbits(p, [1..d^n]);
    Print("STRUCT\t", name, "\t", n, "\t", Size(p), "\t",
          Length(orb), "\t", List(orb, Length), "\n");
  od;
end;;
DoFR(BasilicaGroup, "basilica", 2, 4);;
DoFR(HanoiGroup(3), "hanoi3", 3, 3);;
DoFR(GuptaSidkiGroups(3), "gs3", 3, 3);;
DoFR(FabrykowskiGuptaGroups(3), "fg", 3, 3);;
QUIT;
