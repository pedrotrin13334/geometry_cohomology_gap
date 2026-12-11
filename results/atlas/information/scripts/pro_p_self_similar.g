# Pro-p self-similar families from p-adic matrices.
#
# Route UT: UT_n(Z/p^m), the finite quotient of the pro-p unitriangular
# group UT_n(Z_p), which acts on the p-adic flag tree.
#
# Route CONG: K_{n,m} = ker(SL_n(Z/p^m) -> SL_n(F_p)), the finite quotient
# of the pro-p congruence subgroup of SL_n(Z_p), which acts on the p-adic
# lattice tree.
#
# Output: SELFSS route p n m order classes alpha runtime

UTgens := function(n, R, p, m)
    local gens, i, j, k, A;
    gens := [];
    for i in [1..n] do
        for j in [i+1..n] do
            for k in [0..m-1] do
                A := IdentityMat(n, R);
                A[i][j] := p^k * One(R);
                Add(gens, A);
            od;
        od;
    od;
    return gens;
end;;

CongGens := function(n, R, p, m)
    local gens, i, j, k, A;
    gens := [];
    for k in [1..m-1] do
        for i in [1..n] do
            for j in [1..n] do
                if i = j then continue; fi;
                A := IdentityMat(n, R);
                A[i][j] := p^k * One(R);
                Add(gens, A);
            od;
        od;
        for i in [1..n-1] do
            A := IdentityMat(n, R);
            A[i][i] := One(R) + p^k * One(R);
            A[i+1][i+1] := One(R) - p^k * One(R);
            Add(gens, A);
        od;
    od;
    return gens;
end;;

Run := function(route, p, n, m, gens)
    local G, iso, P, k, order, alpha, t0;
    t0 := Runtime();
    G := Group(gens);
    order := Size(G);
    iso := IsomorphismPcGroup(G);
    if iso = fail then
        Print("SELFSS_FAIL\t", route, "\t", p, "\t", n, "\t", m, "\n");
        return;
    fi;
    P := Image(iso);
    k := Length(ConjugacyClasses(P));
    alpha := Log(1.0*k) / Log(1.0*order);
    Print("SELFSS\t", route, "\t", p, "\t", n, "\t", m, "\t", order,
          "\t", k, "\t", alpha, "\t", Runtime()-t0, "\n");
end;;

# UT over Z/p^m, m >= 2.
for p in [2,3] do
    for m in [2,3] do
        for n in [3,4,5] do
            if p=3 and n>=4 then continue; fi;
            if p=2 and n=5 and m=3 then continue; fi;
            R := ZmodnZ(p^m);
            Run("UT", p, n, m, UTgens(n,R,p,m));
        od;
    od;
od;

# UT over the finite field, m = 1, as the baseline.
for p in [2,3] do
    for n in [3,4,5,6] do
        if p=3 and n>=6 then continue; fi;
        R := GF(p);
        Run("UT_FIELD", p, n, 1, UTgens(n,R,p,1));
    od;
od;

# Congruence subgroups K_{n,m}.
for p in [2,3] do
    for m in [2,3] do
        for n in [2,3,4] do
            if m=2 and n=4 and p=2 then
                # order 2^15, abelian, still useful as a baseline
            fi;
            if p=3 and n=3 and m=3 then continue; fi;
            if p=3 and n=4 then continue; fi;
            if p=2 and n=4 and m=3 then continue; fi;
            R := ZmodnZ(p^m);
            Run("CONG", p, n, m, CongGens(n,R,p,m));
        od;
    od;
od;
QUIT;
