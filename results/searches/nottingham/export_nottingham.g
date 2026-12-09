# Runtime grows quickly: t=15 takes several minutes in the GAP kernel.
LoadPackage("geometry_cohomology_gap");;

Abundance := function(p, t, k)
    local exp, n, e;
    exp := t - 1;
    n := QuoInt(exp, 2);
    e := exp - 2 * n;
    return (k - (p^2 - 1) * n - p^e) / ((p^2 - 1) * (p - 1));
end;;

Print("orderExponent,order,classes,abundance\n");
for t in [3..15] do
    r := NottinghamClassNumber(3, t);
    Print(t - 1, ",", r.order, ",", r.classes, ",",
          Abundance(3, t, r.classes), "\n");
od;
QUIT;
