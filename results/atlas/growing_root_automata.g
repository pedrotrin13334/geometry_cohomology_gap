# Verify the level-dependent growing-root construction.
#
# The tree has root degree n and fixed degree d below, where d is the
# degree of the block group B.  The permutations are
#   sigma : cycle the n root blocks,
#   tau   : swap blocks 1 and 2,
#   e1(g) : apply g inside block 1, fix the other blocks.
# The group <sigma, tau, e1(B)> should be B wr S_n, of order
# |B|^n n!.  At level 2, B is the finite group A acting on d points.
# At level 3, B is the level-2 tower group A wr A acting on d^2 points.

RootGroup := function(n, B)
    local d, sigma, tau, e1, gens;
    d := LargestMovedPoint(B);
    sigma := PermList(List([1..n * d], function(x)
        local i, j;
        i := QuoInt(x - 1, d) + 1;
        j := (x - 1) mod d + 1;
        return (i mod n) * d + j;
    end));
    tau := PermList(List([1..n * d], function(x)
        local i, j;
        i := QuoInt(x - 1, d) + 1;
        j := (x - 1) mod d + 1;
        if i = 1 then
            return d + j;
        elif i = 2 then
            return j;
        else
            return x;
        fi;
    end));
    e1 := function(g)
        return PermList(List([1..n * d], function(x)
            local i, j;
            i := QuoInt(x - 1, d) + 1;
            j := (x - 1) mod d + 1;
            if i = 1 then
                return j^g;
            else
                return x;
            fi;
        end));
    end;
    gens := List(GeneratorsOfGroup(B), e1);
    return Group(Concatenation([sigma, tau], gens));
end;

Check := function(label, n, B, level)
    local G, expected, ok, classes;
    G := RootGroup(n, B);
    expected := Size(B)^n * Factorial(n);
    ok := Size(G) = expected;
    Print("ROOT\t", label, "\t", level, "\t", n, "\t",
          Size(G), "\t", expected, "\t", ok, "\n");
    if Size(G) <= 20000 then
        classes := NrConjugacyClasses(G);
        Print("CLASSES\t", label, "\t", level, "\t", n, "\t",
              classes, "\n");
    fi;
    return G;
end;

# Level 2: block group A itself.
C2 := Group((1,2));
A4 := AlternatingGroup(4);
A5 := AlternatingGroup(5);

for n in [3, 4, 5] do
    Check("C2", n, C2, 2);
od;
for n in [3, 4] do
    Check("A4", n, A4, 2);
od;
for n in [3] do
    Check("A5", n, A5, 2);
od;

# Level 3: block group A wr A, acting on d^2 points.
B_C2 := WreathProduct(C2, C2);
B_A4 := WreathProduct(A4, A4);
B_A5 := WreathProduct(A5, A5);

for n in [3, 4] do
    Check("C2", n, B_C2, 3);
od;
for n in [3] do
    Check("A4", n, B_A4, 3);
    Check("A5", n, B_A5, 3);
od;

# Level 4 for the binary case: the block group is the level-3 tower.
B_C2_3 := WreathProduct(B_C2, C2);
for n in [3, 4] do
    Check("C2", n, B_C2_3, 4);
od;

QUIT;
