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

lp := ConjugacyLiftProfile(G,N);;
if lp.classCount <> Length(ConjugacyClasses(G))
   or lp.quotientClassCount <> Length(ConjugacyClasses(FactorGroup(G,N))) then
    Error("ConjugacyLiftProfile(D8,C2xC2) failed");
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
    sh := SectionProfileC(G, N, 0);;
    if Length(sh.cocycleHistogram) <> Size(G) then
        Error("SectionProfileC histogram length failed");
    fi;
    if Sum(sh.cocycleHistogram)
       <> sh.sectionsEvaluated * (Size(FactorGroup(G,N)) - 1)^2 then
        Error("SectionProfileC histogram total failed");
    fi;
    if sh.cocycleEntropy < 0.0
       or sh.cocycleEntropy > Log(1.0*Size(N))/Log(2.0) + 1.0e-9 then
        Error("SectionProfileC cocycle entropy out of range");
    fi;
fi;

if IsBound(_GibbsBarcodeC) then
    C4p := CyclicGroup(IsPermGroup,4);;
    a4 := GeneratorsOfGroup(C4p)[1];;
    gb := GibbsBarcodeC(C4p,[1..4],[a4],[1.0]);;
    if Length(gb.births) <> 1
       or gb.totalPersistence < 0.749999 or gb.totalPersistence > 0.750001 then
        Error("GibbsBarcodeC(C4) failed");
    fi;
    gd := GibbsBarcodeC(Group((1,2)),[1..4],[(1,2)],[1.0]);;
    if Length(gd.births) <> 0 or gd.totalPersistence <> 0.0 then
        Error("GibbsBarcodeC(disconnected) failed");
    fi;
fi;

if IsBound(_NottinghamClassNumberC) then
    for pair in [[3,9],[4,11],[5,17],[10,131],[11,185]] do
        if NottinghamClassNumber(3,pair[1]).classes <> pair[2] then
            Error("NottinghamClassNumber failed");
        fi;
    od;
fi;

Print("core tests passed\n");
