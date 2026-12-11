SizeScreen([4096, 1000]);;
# Pro-p Iwahori wreath experiment.
#
# Model: I_m = <u,l,t> in GL_2(Z/p^m), with
#   u = [[1,1],[0,1]], l = [[1,0],[p,1]], t = [[1+p,0],[0,1]].
# This is a p-subgroup of the preimage of the upper unitriangular matrices.
# It acts on the projective line P^1(Z/p^m), which has p^(m-1)(p+1) points.
#
# We compute k(UT_3(F_p) wr I_m) by the Burnside profile formula, using a
# pc presentation of I_m for the class and centralizer data and the
# projective-line permutations for the cycle counts.

ProjectivePoints := function(p, m)
    local R, pts, seen, xv, yv, x, y, can, pos;
    R := ZmodnZ(p^m);
    pts := []; seen := [];
    for xv in [0..p^m-1] do
        for yv in [0..p^m-1] do
            if Gcd(xv,p) <> 1 and Gcd(yv,p) <> 1 then continue; fi;
            x := xv * One(R); y := yv * One(R);
            if Gcd(xv,p) = 1 then
                can := [One(R), y*Inverse(x)];
            else
                can := [x*Inverse(y), One(R)];
            fi;
            if not can in seen then Add(seen, can); Add(pts, can); fi;
        od;
    od;
    pos := NewDictionary(pts, true);
    for x in [1..Length(pts)] do AddDictionary(pos, pts[x], x); od;
    return rec(points := pts, pos := pos);
end;;

Canonical := function(v, p, m, pos)
    local R, x, y, xv, yv, can;
    R := ZmodnZ(p^m); x := v[1]; y := v[2];
    xv := Int(x); yv := Int(y);
    if Gcd(xv,p) = 1 then
        can := [One(R), y*Inverse(x)];
    else
        can := [x*Inverse(y), One(R)];
    fi;
    return LookupDictionary(pos, can);
end;;

ProjPerms := function(p, m, gens, data)
    local perms, A, perm, i, v, w;
    perms := [];
    for A in gens do
        perm := [];
        for i in [1..Length(data.points)] do
            v := data.points[i];
            w := [v[1]*A[1][1]+v[2]*A[2][1], v[1]*A[1][2]+v[2]*A[2][2]];
            Add(perm, Canonical(w,p,m,data.pos));
        od;
        Add(perms, PermList(perm));
    od;
    return perms;
end;;

WreathClassCountAction := function(kA, G, hom, d)
    local total, cl, g, C, pg, cyc, cycSets, ncyc, s, clc, c, pc, img, perm, m;
    total := 0;
    for cl in ConjugacyClasses(G) do
        g := Representative(cl);
        C := Centralizer(G, g);
        pg := Image(hom, g);
        cyc := Cycles(pg, [1..d]);
        cycSets := List(cyc, Set);
        ncyc := Length(cyc);
        s := 0;
        for clc in ConjugacyClasses(C) do
            c := Representative(clc);
            pc := Image(hom, c);
            img := List(cycSets, x -> OnSets(x, pc));
            perm := List([1..ncyc], i -> Position(cycSets, img[i]));
            m := Length(Cycles(PermList(perm), [1..ncyc]));
            s := s + Size(clc) * kA^m;
        od;
        total := total + s / Size(C);
    od;
    return total;
end;;

DoOne := function(p, m)
    local R, u, l, t, gens, G, iso, P, data, perms, permgens, Pper, hom,
          d, kU, k, order, alpha, t0, pcgens, perms_pc, x, A;
    R := ZmodnZ(p^m);
    u := [[1,1],[0,1]]*One(R);
    l := [[1,0],[p,1]]*One(R);
    t := [[1+p,0],[0,1]]*One(R);
    gens := [u,l,t];
    G := Group(gens);
    iso := IsomorphismPcGroup(G);
    P := Image(iso);
    data := ProjectivePoints(p,m);
    d := Length(data.points);
    perms := ProjPerms(p,m,gens,data);
    pcgens := GeneratorsOfGroup(P);
    perms_pc := [];
    for x in pcgens do
        A := PreImagesRepresentative(iso, x);
        Add(perms_pc, ProjPerms(p,m,[A],data)[1]);
    od;
    Pper := Group(perms_pc);
    hom := GroupHomomorphismByImagesNC(P, Pper, pcgens, perms_pc);
    if hom = fail then
        Print("PIWAH_FAIL\t", p, "\t", m, "\n");
        return;
    fi;
    kU := p^2 + p - 1;
    t0 := Runtime();
    k := WreathClassCountAction(kU, P, hom, d);
    order := (p^3)^d * Size(P);
    alpha := Log(1.0*k) / Log(1.0*order);
    Print("PIWAH\t", p, "\t", m, "\t", d, "\t", Size(P), "\t",
          Length(ConjugacyClasses(P)), "\t", kU, "\t", k, "\t", order,
          "\t", alpha, "\t", Runtime()-t0, "\n");
end;;

for p in [2,3] do
    for m in [2,3] do
        DoOne(p,m);
    od;
od;;
QUIT;
