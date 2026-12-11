# Consecutive-conjugate subgroups in the diagonal product.
#
# In A_m with a=(1,2,3) and b=(2,3,...,m), the conjugate z=bab^-1 and
# the next conjugate z2=b^2ab^-2 satisfy <a,z>=A_4 and <a,z,z2>=A_5.
for m in [8, 16, 32] do
    a := (1,2,3);;
    b := CycleFromList([2..m]);;
    z := b*a*b^-1;;
    z2 := b^2*a*b^-2;;
    Print("CHAIN\t", m, "\t", Size(Group(a,z)), "\t",
          Size(Group(a,z,z2)), "\n");;
od;;
QUIT;
