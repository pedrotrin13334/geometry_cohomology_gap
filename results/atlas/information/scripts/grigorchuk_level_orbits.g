# Level transitivity of the Grigorchuk group.
LoadPackage("FR");;
SizeScreen([4096, 1000]);;
for n in [1..6] do
  p := Image(EpimorphismPermGroup(GrigorchukGroup, n));;
  Print("GRIGORB\t", n, "\t", Size(p), "\t",
        Length(Orbits(p, [1..2^n])), "\t",
        List(Orbits(p, [1..2^n]), Length), "\n");
od;
QUIT;
