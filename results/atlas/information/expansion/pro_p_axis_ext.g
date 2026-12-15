SetPrintFormattingStatus("*stdout*", false);;

UTgens := function(n, R, p, m)
    local gens, i, j, k, A;
    gens := [];
    for i in [1..n] do for j in [i+1..n] do for k in [0..m-1] do
        A := IdentityMat(n, R); A[i][j] := p^k * One(R); Add(gens, A);
    od; od; od;
    return gens;
end;;

CongGens := function(n, R, p, m)
    local gens, i, j, k, A;
    gens := [];
    for k in [1..m-1] do
        for i in [1..n] do for j in [1..n] do
            if i = j then continue; fi;
            A := IdentityMat(n, R); A[i][j] := p^k * One(R); Add(gens, A);
        od; od;
        for i in [1..n-1] do
            A := IdentityMat(n, R);
            A[i][i] := One(R) + p^k * One(R);
            A[i+1][i+1] := One(R) - p^k * One(R);
            Add(gens, A);
        od;
    od;
    return gens;
end;;

# The regular action of P on itself has Fix(g) = order if g = 1 and 0
# otherwise, so the AxisPerm sums reduce to generator coincidences.
AxisPC := function(route, p, n, m, gens)
    local G, iso, P, order, k, alpha, gp, kk, idc, A, B, s, t, q, trL,
          m2, D, C, Aord, Inord, iota, t0;
    t0 := Runtime();
    G := Group(gens); order := Size(G);
    iso := IsomorphismPcGroup(G);
    if iso = fail then
        Print("PAXFAIL\t", route, "\t", p, "\t", n, "\t", m, "\n");
        return;
    fi;
    P := Image(iso);
    k := Length(ConjugacyClasses(P));
    alpha := Log(1.0*k) / Log(1.0*order);
    gp := GeneratorsOfGroup(P); kk := Length(gp);
    idc := Number(gp, g -> g = One(P));
    A := 0; B := 0;
    for s in [1..kk] do
        for t in [1..kk] do
            if gp[s] * gp[t] = One(P) then A := A + 1; fi;
            if gp[s] = gp[t] then B := B + 1; fi;
        od;
    od;
    trL := order - order * idc / kk;
    m2 := (order - order * idc / kk + order * (A + B) / (2.0 * kk * kk)) / order;
    q := m2 - (trL / order) * (trL / order);
    D := DerivedSubgroup(P);
    if Size(D) = 1 then
        iota := 0.0;
    else
        C := Centralizer(P, D);
        Aord := 1.0 * order / Size(C);
        Inord := 1.0 * Size(D) / Size(Intersection(D, C));
        iota := Log(1.0 * Aord / Inord) / Log(2.0) / Log(1.0 * order);
    fi;
    Print("PAX\t", route, "\t", p, "\t", n, "\t", m, "\t", order, "\t", k,
          "\t", alpha, "\t", q, "\t", Size(D), "\t", iota, "\t",
          Runtime() - t0, "\n");
end;;

for p in [2,3] do for m in [2,3] do for n in [3,4,5] do
    if p=3 and n>=4 then continue; fi;
    if p=2 and n=5 and m=3 then continue; fi;
    AxisPC("UT", p, n, m, UTgens(n, ZmodnZ(p^m), p, m));
od; od; od;

for p in [2,3] do for n in [3,4,5,6] do
    if p=3 and n>=6 then continue; fi;
    AxisPC("UT_FIELD", p, n, 1, UTgens(n, GF(p), p, 1));
od; od;

for p in [2,3] do for m in [2,3] do for n in [2,3,4] do
    if p=3 and n=3 and m=3 then continue; fi;
    if p=3 and n=4 then continue; fi;
    if p=2 and n=4 and m=3 then continue; fi;
    AxisPC("CONG", p, n, m, CongGens(n, ZmodnZ(p^m), p, m));
od; od; od;

QUIT;
