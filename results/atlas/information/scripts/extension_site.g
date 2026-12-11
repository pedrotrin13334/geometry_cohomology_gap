# Extension-site data for the level kernels of the Grigorchuk and Basilica
# towers.
#
# For each level m, the projection G_m -> G_{m-1} is built from the pc
# presentations and the FR preimages.  The kernel N is the relative level
# stabilizer R_{m-1}/R_m.  TwistPair computes the action defects and, when the
# section count is small, the cocycle defect.
#
# Output:
#   EXT name m order_m order_n kernel quotient Ialpha IalphaOut Ic split
#       minDistinct sectionCount complete

LoadPackage("FR");;
LoadPackage("geometry_cohomology_gap");;

ExtensionDatum := function(G, name, mmax, limit)
    local m, em, en, gm, gn, pcgs, imgs, pi, N, r, sectionCount,
          profile, complete, minDistinct;
    for m in [2..mmax] do
        em := EpimorphismPcGroup(G, m);
        en := EpimorphismPcGroup(G, m - 1);
        gm := Image(em);
        gn := Image(en);
        pcgs := Pcgs(gm);
        imgs := List(pcgs, x -> Image(en, PreImagesRepresentative(em, x)));
        pi := GroupHomomorphismByImagesNC(gm, gn, pcgs, imgs);
        N := Kernel(pi);
        r := TwistPair(gm, N);
        sectionCount := Size(N)^(Size(gn) - 1);
        complete := true;
        minDistinct := r.minDistinct;
        if r.Ic = fail and Size(gm) <= 4096 then
            profile := SectionProfileC(gm, N, limit);
            minDistinct := profile.minDistinct;
            complete := profile.complete;
        fi;
        Print("EXT\t", name, "\t", m, "\t", Size(gm), "\t", Size(gn), "\t",
              Size(N), "\t", Size(gn), "\t", r.Ialpha, "\t", r.IalphaOut,
              "\t", r.Ic, "\t", r.split, "\t", minDistinct, "\t",
              sectionCount, "\t", complete, "\n");
    od;
end;;

ExtensionDatum(GrigorchukGroup, "grigorchuk", 5, 1000000);;
ExtensionDatum(BasilicaGroup, "basilica", 4, 1000000);;
QUIT;
