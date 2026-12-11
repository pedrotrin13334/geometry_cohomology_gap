# More 2-generation trials for the growing level-3 group
# A7 wr (A6 wr A5), which is perfect of order about 4.0e116.
A5 := AlternatingGroup(5);;
A6 := AlternatingGroup(6);;
A7 := AlternatingGroup(7);;
G2 := WreathProduct(A6, A5);;
G3 := WreathProduct(A7, G2);;
s3 := Size(G3);;
Print("ORDER\tA7wrG2\t", s3, "\n");;
Print("AB\tA7wrG2\t", AbelianInvariants(G3), "\n");;
for i in [1..5] do
    h := Group(Random(G3), Random(G3));;
    sh := Size(h);;
    Print("TRIAL\t", i, "\t", sh, "\t", sh = s3, "\n");;
    if sh = s3 then
        Print("GEN2\tA7wrG2\t", i, "\n");;
        break;;
    fi;;
od;;
QUIT;
