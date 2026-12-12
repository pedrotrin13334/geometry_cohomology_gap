# Class data for PSL(n,q) for small n,q.
for n in [2,3,4] do
  for q in [2,3,4,5] do
    if n = 4 and q >= 4 then
      continue;
    fi;
    G := PSL(n,q);
    Print("PSL\t", n, "\t", q, "\t", Size(G), "\t", NrConjugacyClasses(G), "\n");
  od;
od;
QUIT;
