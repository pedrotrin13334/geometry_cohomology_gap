LoadPackage("geometry_cohomology_gap");;
LoadPackage("fr");;

out := OutputTextFile("results/grigorchuk/orbitals.csv", false);;
WriteAll(out, "n,degree,orbitalRank\n");
for n in [2..9] do
    P := PermGroup(GrigorchukGroup, n);
    WriteAll(out, Concatenation(
        String(n), ",", String(2^n), ",", String(OrbitalRank(P, [1..2^n])), "\n"));
od;
CloseStream(out);
Print("wrote results/grigorchuk/orbitals.csv\n");
QUIT;
