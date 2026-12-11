# Residual loss profiles for the Grigorchuk and Basilica towers.
#
# For a level projection G_m -> G_{m-1}, the residual loss theorem gives
#   D_{m-1}(image(g)) = D_m(g) - log2 r(g),
# where r(g) = |[g]_{G_m} cap gK| = |[g]_{G_m}| / |[image(g)]_{G_{m-1}}|.
#
# The script computes the exact distribution of r and the element-weighted
# expected loss, using the class sizes and one preimage per class.
#
# Output lines:
#   RL  m  order  classes  expected_loss  max_loss  zero_fraction
#   RLD m  r  loss  elements  classes  weight

LoadPackage("FR");;
LoadPackage("geometry_cohomology_gap");;

Log2Bits := x -> Log(1.0 * x) / Log(2.0);;

ResidualProfile := function(G, name, mmax)
    local m, em, en, gm, gn, cl, c, g, x, y, sm, sn, r, loss,
          total, expected, maxloss, zero, dist, d, weight, nclasses, pos;
    for m in [2..mmax] do
        em := EpimorphismPcGroup(G, m);
        en := EpimorphismPcGroup(G, m - 1);
        gm := Image(em);
        gn := Image(en);
        cl := ConjugacyClasses(gm);
        total := Size(gm);
        expected := 0.0;
        maxloss := 0.0;
        zero := 0;
        dist := [];
        for c in cl do
            g := Representative(c);
            x := PreImagesRepresentative(em, g);
            y := Image(en, x);
            sm := Size(c);
            sn := Size(ConjugacyClass(gn, y));
            r := QuoInt(sm, sn);
            loss := Log2Bits(r);
            weight := 1.0 * sm / total;
            expected := expected + weight * loss;
            if loss > maxloss then maxloss := loss; fi;
            if r = 1 then zero := zero + weight; fi;
            pos := PositionProperty(dist, d -> d[1] = r);
            if pos = fail then
                Add(dist, [r, sm, 1]);
            else
                dist[pos][2] := dist[pos][2] + sm;
                dist[pos][3] := dist[pos][3] + 1;
            fi;
        od;
        Print("RL\t", name, "\t", m, "\t", total, "\t", Length(cl), "\t",
              expected, "\t", maxloss, "\t", zero, "\n");
        nclasses := Length(cl);
        Sort(dist);
        for d in dist do
            r := d[1];
            Print("RLD\t", name, "\t", m, "\t", r, "\t", Log2Bits(r), "\t",
                  d[2], "\t", d[3], "\t", 1.0 * d[2] / total, "\n");
        od;
    od;
end;;

ResidualProfile(GrigorchukGroup, "grigorchuk", 5);;
if IsBound(BasilicaGroup) then
    ResidualProfile(BasilicaGroup, "basilica", 4);
fi;
QUIT;
