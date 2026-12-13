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
            A := IdentityMat(n, R); A[i][i] := One(R) + p^k * One(R);
            A[i+1][i+1] := One(R) - p^k * One(R); Add(gens, A);
        od;
    od;
    return gens;
end;;
AxisPerm := function(P)
    local N, k, alpha, gens, kk, Fix, F1, F2, F2p, trL, m2, q, D, C, Aord, Inord, iota;
    N := LargestMovedPoint(P); k := Length(ConjugacyClasses(P));
    alpha := Log(1.0*k)/Log(1.0*N);
    gens := GeneratorsOfGroup(P); kk := Length(gens);
    if kk = 0 then return [k,alpha,0.0,1,0.0]; fi;
    Fix := p -> Number([1..N], i -> i^p = i);
    F1 := Sum(gens, Fix);
    F2 := Sum([1..kk], s -> Sum([1..kk], t -> Fix(gens[s]*gens[t])));
    F2p := Sum([1..kk], s -> Sum([1..kk], t -> Fix(gens[s]*gens[t]^-1)));
    trL := N - F1/kk;
    m2 := (N - F1/kk + (F2+F2p)/(2*kk*kk))/N;
    q := m2 - (trL/N)^2;
    D := DerivedSubgroup(P);
    if Size(D) = 1 then iota := 0.0;
    else
        C := Centralizer(P, D);
        Aord := N/Size(C); Inord := Size(D)/Size(Intersection(D,C));
        iota := Log(1.0*Aord/Inord)/Log(2.0)/Log(1.0*N);
    fi;
    return [k,alpha,q,Size(D),iota];
end;;
Run := function(route, p, n, m, gens)
    local G, iso, P, Pr, k, order, alpha, ax, t0;
    t0 := Runtime();
    G := Group(gens); order := Size(G); iso := IsomorphismPcGroup(G);
    if iso = fail then Print("PROPFAIL\t",route,"\t",p,"\t",n,"\t",m,"\n"); return; fi;
    P := Image(iso); k := Length(ConjugacyClasses(P));
    alpha := Log(1.0*k)/Log(1.0*order);
    if order <= 4096 then
        Pr := Image(RegularActionHomomorphism(P));
        ax := AxisPerm(Pr);
        Print("PROPAX\t",route,"\t",p,"\t",n,"\t",m,"\t",order,"\t",ax[1],"\t",ax[2],"\t",ax[3],"\t",ax[4],"\t",ax[5],"\n");
    else
        Print("PROPSKIP\t",route,"\t",p,"\t",n,"\t",m,"\t",order,"\t",k,"\t",alpha,"\n");
    fi;
end;;
for p in [2,3] do for m in [2,3] do for n in [3,4,5] do
    if p=3 and n>=4 then continue; fi;
    if p=2 and n=5 and m=3 then continue; fi;
    R := ZmodnZ(p^m); Run("UT", p, n, m, UTgens(n,R,p,m));
od; od; od;
for p in [2,3] do for n in [3,4,5,6] do
    if p=3 and n>=6 then continue; fi;
    R := GF(p); Run("UT_FIELD", p, n, 1, UTgens(n,R,p,1));
od; od;
for p in [2,3] do for m in [2,3] do for n in [2,3,4] do
    if p=3 and n=3 and m=3 then continue; fi;
    if p=3 and n=4 then continue; fi;
    if p=2 and n=4 and m=3 then continue; fi;
    R := ZmodnZ(p^m); Run("CONG", p, n, m, CongGens(n,R,p,m));
od; od; od;
QUIT;
