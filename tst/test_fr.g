LoadPackage("fr");;
LoadPackage("geometry_cohomology_gap");;

L := GrigorchukLevel(2);;
if Size(L) <> 8 then
    Error("GrigorchukLevel(2) order failed");
fi;
g := GrigorchukSpectrum(2);;
if g.spectrum <> [[4,6],[8,2]] then
    Error("GrigorchukSpectrum(2) failed");
fi;

P := PermGroup(GrigorchukGroup,3);;
if OrbitalRank(P,[1..8]) <> 4 then
    Error("OrbitalRank(Grigorchuk level 3) failed");
fi;

Print("FR tests passed\n");
