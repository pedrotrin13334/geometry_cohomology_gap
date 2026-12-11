# Check the alternating-top family at level 2.
#
# W = A5 wr A6.  The wreath product is perfect.  A double transposition
# in the first base block and a 5-cycle in the top generate the finite
# lamplighter C2 wr C5, the finite witness of the lamplighter mechanism.

A5 := AlternatingGroup(5);;
A6 := AlternatingGroup(6);;
W := WreathProduct(A5, A6);;
Print("AB\t", AbelianInvariants(W), "\n");;

d := (1,2)(3,4);;
t := (1,2,3,4,5);;

d1 := PermList(List([1..30], function(x)
    local i, j;
    i := QuoInt(x-1,5)+1;;
    j := (x-1) mod 5+1;;
    if i = 1 then return j^d; else return x; fi;;
end));;

top := PermList(List([1..30], function(x)
    local i, j;
    i := QuoInt(x-1,5)+1;;
    j := (x-1) mod 5+1;;
    return (i^t-1)*5+j;;
end));;

H := Group(d1, top);;
Print("SIZE\t", Size(H), "\n");;
Print("STRUCT\t", StructureDescription(H), "\n");;
QUIT;
