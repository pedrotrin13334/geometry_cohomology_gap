# Search the modified family G_d = A_{m_d} wr G_{d-1}.
#
# Level 2 is A_m wr A_5.  The base A_m is perfect for m >= 5, so the
# abelianization is trivial at every level.  The level-2 groups should
# be 2-generated.  The level-3 group A_7 wr (A_6 wr A_5) is checked for
# its order and abelianization only, because the random subgroup order
# computation is heavier.
Check := function(label, B, T)
    local W, i, G;
    W := WreathProduct(B, T);
    Print("ORDER\t", label, "\t", Size(W), "\n");
    Print("AB\t", label, "\t", AbelianInvariants(W), "\n");
    for i in [1..30] do
        G := Group(Random(W), Random(W));
        if Size(G) = Size(W) then
            Print("GEN2\t", label, "\t", i, "\n");
            return;
        fi;
    od;
    Print("NOGEN2\t", label, "\n");
end;

A5 := AlternatingGroup(5);;
A6 := AlternatingGroup(6);;
A7 := AlternatingGroup(7);;

Check("A6wrA5", A6, A5);
Check("A7wrA5", A7, A5);

G2 := WreathProduct(A6, A5);;
G3 := WreathProduct(A7, G2);;
Print("ORDER\tA7wrG2\t", Size(G3), "\n");
Print("AB\tA7wrG2\t", AbelianInvariants(G3), "\n");
QUIT;
