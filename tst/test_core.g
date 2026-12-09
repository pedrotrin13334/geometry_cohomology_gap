LoadPackage("smallgrp");;
LoadPackage("geometry_cohomology_gap");;

G := SmallGroup(8,3);;
s := CentralizerSpectrum(G);;
if s.spectrum <> [[4,6],[8,2]] then
    Error("CentralizerSpectrum(D8) failed");
fi;

M := CloudDistanceMatrix(G);;
if M[1][1] <> 0 then
    Error("CloudDistanceMatrix(D8) failed");
fi;

N := First(NormalSubgroups(G), N -> Size(N)=4 and IdGroup(N)=[4,2]);;
r := ExtensionProfile(G,N);;
if r.minDistinct <> 1 or r.profiles[1] <> [[8,4]] then
    Error("ExtensionProfile(D8,C2xC2) failed");
fi;

C4 := Group([(1,2,3,4)]);;
if ColoredBettiNumbers(C4,[1..4],[(1,2,3,4)]).b1 <> 1 then
    Error("ColoredBettiNumbers(C4,a) failed");
fi;
if ColoredBettiNumbers(C4,[1..4],[(1,2,3,4),(1,3)(2,4)]).b1 <> 3 then
    Error("ColoredBettiNumbers(C4,a,a2) failed");
fi;
if OrbitalRank(C4,[1..4]) <> 4 then
    Error("OrbitalRank(C4) failed");
fi;

if IsBound(_SectionProfileC) then
    sp := SectionProfileC(G,N);;
    if sp.minDistinct <> r.minDistinct
       or sp.minimizingSections <> r.minimizingSections
       or sp.profile <> r.profiles[1] then
        Error("SectionProfileC(D8,C2xC2) disagrees with ExtensionProfile");
    fi;
    Q8 := QuaternionGroup(IsPcGroup,8);;
    i := First(GeneratorsOfGroup(Q8), g -> Order(g)=4);;
    rq := ExtensionProfile(Q8, Subgroup(Q8,[i]));;
    sq := SectionProfileC(Q8, Subgroup(Q8,[i]));;
    if sq.minDistinct <> 2 or sq.minDistinct <> rq.minDistinct then
        Error("SectionProfileC(Q8,C4) failed");
    fi;
fi;

Print("core tests passed\n");
