# wreath_profiles.g
#
# Centralizer cycle profiles for exact class numbers of wreath products
# A wr B, the engine behind the class-poor wreath tower families.
#
# For a permutation group B of degree d and a conjugacy class of B with
# representative sigma, let cyc(sigma) be the set of its cycles on d
# points.  An element c of the centralizer C_B(sigma) permutes
# cyc(sigma); let n(c) be the number of cycles of that permutation.  For
# a group A with cA conjugacy classes, the number of conjugacy classes
# of A wr B is
#
#   k(A wr B) = sum over classes [sigma] of B
#                 (1/|C_B(sigma)|) * sum_{c in C_B(sigma)} cA^{n(c)}.
#
# The profile of B is the list of its classes with |C_B(sigma)| and the
# histogram of n(c) over the centralizer.  The profile depends only on B,
# so one scan of the A4 level-2 group G2 = A4 wr A4 (degree 16, order
# 248832) gives the class number of A wr G2 for every class-poor base A.
#
# The script writes profile lines to wreath_profiles.tsv, validates the
# formula against GAP's class enumeration on small groups, and prints
# result lines for the tower families.

ALLDONE := false;;

PROFS := [];;

GetProf := function(name)
    local r;
    for r in PROFS do
        if r[1] = name then
            return r[3];
        fi;
    od;
    Error("no profile ", name);
end;;

# Histogram of the number of cycles of centralizer elements acting on
# the cycles of a class representative.

CycleProfile := function(B)
    local d, prof, cl, sigma, cyc, cycIndex, C, els, hist, c, perm, n, j;
    d := LargestMovedPoint(B);
    prof := [];
    for cl in ConjugacyClasses(B) do
        sigma := Representative(cl);
        cyc := Cycles(sigma, [1 .. d]);
        cycIndex := 0 * [1 .. d];
        for j in [1 .. Length(cyc)] do
            for c in cyc[j] do
                cycIndex[c] := j;
            od;
        od;
        C := Centralizer(B, sigma);
        els := Elements(C);
        hist := 0 * [1 .. Length(cyc)];
        for c in els do
            perm := List([1 .. Length(cyc)],
                         j -> cycIndex[cyc[j][1] ^ c]);
            n := Length(Cycles(PermList(perm), [1 .. Length(cyc)]));
            hist[n] := hist[n] + 1;
        od;
        Add(prof, rec(csize := Size(C), hist := hist,
                      cycles := Length(cyc)));
    od;
    return prof;
end;;

ClassFromProfile := function(cA, prof)
    local total, cr, s, n;
    total := 0;
    for cr in prof do
        s := 0;
        for n in [1 .. Length(cr.hist)] do
            s := s + cr.hist[n] * cA ^ n;
        od;
        total := total + s / cr.csize;
    od;
    return total;
end;;

WreathOrder := function(A, B)
    return Size(A) ^ LargestMovedPoint(B) * Size(B);
end;;

# Emit a machine-readable line to the profile file and to stdout.

Emit := function(line)
    WriteAll(out, line);
    Print(line);
end;;

# Compute a profile, store it, and append its serialization to stream.

AddProfile := function(B, name, stream)
    local prof, rec2, line, t0;
    t0 := Runtime();
    prof := CycleProfile(B);
    Add(PROFS, [name, LargestMovedPoint(B), prof]);
    for rec2 in prof do
        line := Concatenation("PROF\t", name, "\t", String(rec2.csize),
                              "\t", String(rec2.cycles), "\t",
                              JoinStringsWithSeparator(
                                  List(rec2.hist, String), ","), "\n");
        WriteAll(stream, line);
    od;
    line := Concatenation("PROFDONE\t", name, "\t", String(Length(prof)),
                          "\t", String(Runtime() - t0), "\n");
    WriteAll(stream, line);
    Print(line);
end;;

# Validate the profile formula against GAP's own class enumeration.

Validate := function(A, B, bname, aname)
    local k, actual, t0;
    k := ClassFromProfile(NrConjugacyClasses(A), GetProf(bname));
    t0 := Runtime();
    actual := NrConjugacyClasses(WreathProduct(A, B));
    Emit(Concatenation("VALID\t", aname, "_wr_", bname, "\t", String(k),
                       "\t", String(actual), "\t",
                       String(Runtime() - t0), "\n"));
end;;

Eval := function(aname, A, bname, B, note)
    local k, ord;
    k := ClassFromProfile(NrConjugacyClasses(A), GetProf(bname));
    ord := WreathOrder(A, B);
    Emit(Concatenation("RESULT\t", aname, "\t", bname, "\t",
                       String(NrConjugacyClasses(A)), "\t", String(ord),
                       "\t", String(k), "\t", note, "\n"));
end;;

out := OutputTextFile(
    "/home/pedro/Documents/code/geometry_cohomology_gap/results/atlas/wreath_profiles.tsv",
    false);;

# Base groups and top groups.
C2 := CyclicGroup(IsPermGroup, 2);;
C3 := CyclicGroup(IsPermGroup, 3);;
A4 := AlternatingGroup(4);;
A5 := AlternatingGroup(5);;
A6 := AlternatingGroup(6);;
A7 := AlternatingGroup(7);;
A8 := AlternatingGroup(8);;
M11 := MathieuGroup(11);;
P7 := TransitiveGroup(7, 5);;    # PSL(2,7) on 7 points
S3 := SymmetricGroup(3);;
S4 := SymmetricGroup(4);;
S5 := SymmetricGroup(5);;
S6 := SymmetricGroup(6);;
S7 := SymmetricGroup(7);;
G2 := WreathProduct(A4, A4);;    # A4 level 2, degree 16, order 248832

AddProfile(C2, "C2", out);
AddProfile(C3, "C3", out);
AddProfile(S3, "S3", out);
AddProfile(S4, "S4", out);
AddProfile(S5, "S5", out);
AddProfile(S6, "S6", out);
AddProfile(S7, "S7", out);
AddProfile(A4, "A4", out);
AddProfile(A5, "A5", out);
AddProfile(A6, "A6", out);
AddProfile(A7, "A7", out);
AddProfile(A8, "A8", out);
AddProfile(M11, "M11", out);
AddProfile(P7, "P7", out);
AddProfile(G2, "G2", out);

# Validation against GAP's class enumeration (small groups only).
Validate(C2, C2, "C2", "C2");
Validate(C3, C2, "C2", "C3");
Validate(A4, A4, "A4", "A4");
Validate(A4, S3, "S3", "A4");
Validate(A4, S4, "S4", "A4");
Validate(A4, S5, "S5", "A4");
Validate(A5, S3, "S3", "A5");
Validate(C2, S3, "S3", "C2");
Validate(C2, S4, "S4", "C2");
Validate(C2, S5, "S5", "C2");
Validate(C2, S6, "S6", "C2");

# Level-2 simple-base wreath products.
Eval("A5", A5, "A5", A5, "level2");
Eval("P7", P7, "P7", P7, "level2");
Eval("A6", A6, "A6", A6, "level2");
Eval("A7", A7, "A7", A7, "level2");
Eval("A8", A8, "A8", A8, "level2");
Eval("M11", M11, "M11", M11, "level2");
Eval("A5", A5, "A4", A4, "level2_mixed");
Eval("P7", P7, "S7", S7, "level2_rank");
Eval("A6", A6, "S6", S6, "level2_rank");
Eval("A5", A5, "S5", S5, "level2_rank");
Eval("A4", A4, "S4", S4, "level2_rank");

# Level-3 mixed tower over the A4 level-2 group.  The A4 row is the
# independent recomputation of the known k(G_3) = 3105414.
Eval("A4", A4, "G2", G2, "level3_validate");
Eval("A5", A5, "G2", G2, "level3");
Eval("P7", P7, "G2", G2, "level3");
Eval("A6", A6, "G2", G2, "level3");
Eval("A7", A7, "G2", G2, "level3");
Eval("A8", A8, "G2", G2, "level3");
Eval("M11", M11, "G2", G2, "level3");

CloseStream(out);
Print("ALLDONE\n");
QUIT;
