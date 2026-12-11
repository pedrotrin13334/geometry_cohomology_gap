# Level-3 generation test for the modified family.
# Constant top A5 first: G3 = A5 wr (A5 wr A5), the A5-tower level 3.
# Then the growing top A7 wr (A6 wr A5).
A5 := AlternatingGroup(5);;
A6 := AlternatingGroup(6);;
A7 := AlternatingGroup(7);;
G2c := WreathProduct(A5, A5);;
G3c := WreathProduct(A5, G2c);;
Print("ORDER\tA5wrG2c\t", Size(G3c), "\n");;
Print("AB\tA5wrG2c\t", AbelianInvariants(G3c), "\n");;
found := false;;
for i in [1..10] do
    h := Group(Random(G3c), Random(G3c));;
    if Size(h) = Size(G3c) then
        Print("GEN2\tA5wrG2c\t", i, "\n");;
        found := true;;
        break;;
    fi;;
od;;
if not found then Print("NOGEN2\tA5wrG2c\n");; fi;;
QUIT;
